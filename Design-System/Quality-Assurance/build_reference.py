"""Build one authorised reference from the checked-in request; never overwrite.
Run only from trusted main in the public-repository production workflow.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from collections import Counter
from pathlib import Path
import fitz
from pptx import Presentation

ROOT=Path(__file__).resolve().parents[2]
QA=ROOT/"Design-System/Quality-Assurance"
GEN=ROOT/"Design-System/Generator"
req=json.loads((QA/"production-request.json").read_text())
state=json.loads((ROOT/"CONTINUATION_STATE.json").read_text())
if not state["production_readiness"]["benchmark_owner_approved"]:
    raise SystemExit("Owner benchmark approval required")
rid=req["id"]; rel=req["path"]; stem=req["stem"]; count=req["slides"]
# D15: reject frozen reference requests and any drift from the baseline tree.
def verify_frozen_paths():
    for lock in state.get("locked_years", []):
        path=lock["path"].rstrip("/")
        if rel==path or rel.startswith(path+"/") or (path=="01-First-Year" and rid.startswith("Y1-")):
            raise SystemExit("Frozen reference path: "+path)
        actual=subprocess.check_output(["git","rev-parse","HEAD:"+path],cwd=ROOT,text=True).strip()
        dirty=subprocess.check_output(["git","status","--porcelain","--untracked-files=all","--",path],cwd=ROOT,text=True)
        if actual!=lock["git_tree_sha"] or dirty:
            raise SystemExit("Frozen path integrity check failed: "+path)
verify_frozen_paths()
if not re.fullmatch(r"Y[123]-\d{2}",rid) or not re.fullmatch(r"0[123]-(First|Second|Third)-Year/[A-Za-z0-9-]+",rel) or not re.fullmatch(r"[A-Za-z0-9-]+",stem):
    raise SystemExit("Invalid request path/id")
if int(rel[1])!=int(rid[1]) or not 1<=count<=20:
    raise SystemExit("Reference year or count mismatch")
reg=json.loads((ROOT/"PROGRESS_REGISTER.json").read_text())
if not any(x["id"]==rid and x.get("status")=="in production" and x.get("path","").rstrip("/")==rel for x in reg["references"]):
    raise SystemExit("Request is not the active authorised reference")
topic=ROOT/rel
revision=req.get("revision")
if revision is not None and not re.fullmatch(r"v[2-9][0-9]*|v1[0-9]+",revision):
    raise SystemExit("Invalid revision")
suffix="-"+revision if revision else ""
source=topic/("build_"+revision+".py" if revision else "build.py")
review=topic/("Review"+suffix); manifest=topic/("build-evidence"+suffix+".json")
targets=[topic/(stem+ext) for ext in (".pptx",".pdf")]
if any(p.exists() for p in targets+[review,manifest]):
    raise SystemExit("Existing outputs: reconcile before retry; no overwrite")
def run(*args):
    return subprocess.check_output([str(x) for x in args],cwd=ROOT,text=True)
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def signature(s):
    return Counter(c for c in unicodedata.normalize("NFKC",s) if not c.isspace() and c not in "\u00ad\u200b")
with tempfile.TemporaryDirectory(prefix="cs-reference-") as tmp:
    work=Path(tmp)
    pptx=work/(stem+".pptx");pdf=work/(stem+".pdf")
    log=run(sys.executable,source,pptx);print(log,flush=True)
    print(run(sys.executable,GEN/"export.py",pptx,"--outdir",work),flush=True)
    v=json.loads(run(sys.executable,QA/"validate.py",pptx,pdf))
    if not v["pass"] or v["pdf_pages"]!=count or v["pptx_slides"]!=count:
        raise RuntimeError("Structural validation failed: "+json.dumps(v))
    deck=Presentation(pptx)
    evidence={"id":rid,"framework":"1.0-rc2","source_commit":run("git","rev-parse","HEAD").strip(),"run_id":os.getenv("GITHUB_RUN_ID"),"python":sys.version,"libreoffice":run("libreoffice","--version").strip(),"font":run("fc-match","-f","%{family}","Liberation Sans").strip(),"structural":v,"example_log":log.strip(),"visual_review":"pending","text_parity_method":"per-slide Unicode NFKC non-whitespace character multisets (order-independent; not semantic equivalence)","text_parity":[],"files_sha256":{}}
    outputs={targets[0]:pptx,targets[1]:pdf}
    with fitz.open(pdf) as doc:
        for i,(slide,page) in enumerate(zip(deck.slides,doc),1):
            a=" ".join(sh.text for sh in slide.shapes if sh.has_text_frame)
            b=page.get_text()
            # Header metadata must remain above the 0.59-inch divider.
            for word in page.get_text("words"):
                x0,y0,x1,y1=word[:4]
                if y0<42.48 and y1>39.5:
                    raise RuntimeError(f"Slide {i} metadata touches header divider: {word[4]}")
            sa,sb=signature(a),signature(b)
            if sa!=sb:
                raise RuntimeError(f"Slide {i} text parity failed; missing={dict(sa-sb)} extra={dict(sb-sa)}")
            evidence["text_parity"].append(i)
            p=work/f"page-{i:02d}.png";page.get_pixmap(dpi=120,alpha=False).save(p)
            outputs[review/p.name]=p
    verify_frozen_paths()
    for dest,src in outputs.items():
        evidence["files_sha256"][dest.relative_to(ROOT).as_posix()]=sha(src)
    for dest,src in outputs.items():
        dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open("xb") as out:out.write(src.read_bytes())
    with manifest.open("x") as out:json.dump(evidence,out,indent=2);out.write("\n")
    print(json.dumps(evidence,indent=2))
