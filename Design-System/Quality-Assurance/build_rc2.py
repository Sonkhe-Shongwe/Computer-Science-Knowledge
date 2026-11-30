"""Build a versioned RC2 candidate, retain RC1, and render all review pages."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import fitz

ROOT=Path(__file__).resolve().parents[2]
GEN=ROOT/"Design-System/Generator"
QA=ROOT/"Design-System/Quality-Assurance"
TOPIC=ROOT/"03-Third-Year/Design-Patterns"
PREVIEW=ROOT/"Design-System/Templates"
REVIEW=QA/"Cloud-Review-RC2"
EVIDENCE=QA/"rc2-build.json"
specs=[
    ("preview",GEN/"demo_rc2.py",PREVIEW,"CS-Design-System-Preview-RC2",6),
    ("pilot",TOPIC/"build_design_patterns_rc2.py",TOPIC,"Design-Patterns-RC2",15),
]
patterns=("Factory Method","Abstract Factory","Builder","Prototype","Singleton","Adapter","Facade","Proxy","Decorator","Composite","Bridge","Flyweight","Strategy","State","Template Method","Iterator","Observer","Mediator","Chain of Responsibility","Command","Memento","Visitor","Interpreter")
def run(*cmd):
    return subprocess.check_output([str(x) for x in cmd],cwd=ROOT,text=True)
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
targets=[dest/(stem+ext) for _,_,dest,stem,_ in specs for ext in (".pptx",".pdf")]
if any(p.exists() for p in targets+[REVIEW,EVIDENCE]):
    raise SystemExit("Existing RC2 assets: reconcile before rebuilding; no overwrite.")
evidence={"version":"1.0-rc2","source_commit":run("git","rev-parse","HEAD").strip(),"run_id":os.getenv("GITHUB_RUN_ID"),"python":sys.version,"libreoffice":run("libreoffice","--version").strip(),"font":run("fc-match","-f","%{family}","Liberation Sans").strip(),"visual_review":"pending","owner_approved":False,"decks":{},"files_sha256":{},"review_pages":{}}
with tempfile.TemporaryDirectory() as tmp:
    work=Path(tmp)
    outputs={}
    for label,script,dest,stem,count in specs:
        pptx=work/(stem+".pptx");pdf=work/(stem+".pdf")
        args=["--output",pptx] if label=="preview" else [pptx]
        print(run(sys.executable,script,*args))
        print(run(sys.executable,GEN/"export.py",pptx,"--outdir",work))
        v=json.loads(run(sys.executable,QA/"validate.py",pptx,pdf))
        if not v["pass"] or v["pdf_pages"]!=count or v["pptx_slides"]!=count:
            raise RuntimeError("Invalid RC2 deck: "+json.dumps(v))
        with fitz.open(pdf) as doc:
            if label=="pilot":
                body=" ".join(" ".join(p.get_text() for p in doc).split())
                missing=[p for p in patterns if p not in body]
                if missing: raise RuntimeError("Missing pattern names: "+repr(missing))
                v["classic_pattern_names_present"]=len(patterns)
            for i,page in enumerate(doc,1):
                name=f"{label}-{i:02d}.png"
                p=work/name
                pix=page.get_pixmap(dpi=120,alpha=False);pix.save(p)
                evidence["review_pages"][name]={"sha256":sha(p),"width":pix.width,"height":pix.height}
                outputs[REVIEW/name]=p
        evidence["decks"][label]=v
        outputs[dest/pptx.name]=pptx;outputs[dest/pdf.name]=pdf
    for dest,src in outputs.items():
        evidence["files_sha256"][dest.relative_to(ROOT).as_posix()]=sha(src)
    print(json.dumps(evidence,indent=2))
    for dest,src in outputs.items():
        dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open("xb") as out:out.write(src.read_bytes())
    with EVIDENCE.open("x") as out:json.dump(evidence,out,indent=2);out.write("\n")
