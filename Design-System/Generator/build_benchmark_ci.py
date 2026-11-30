"""Rebuild RC1 benchmark candidates from the checked-in source on a clean runner.
No original binary is overwritten. Automated validation is not visual/owner approval.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import fitz
from PIL import Image, ImageOps
from pptx import Presentation

ROOT = Path(__file__).resolve().parents[2]
GEN = ROOT / "Design-System" / "Generator"
QA = ROOT / "Design-System" / "Quality-Assurance"
TOPIC = ROOT / "03-Third-Year" / "Design-Patterns"
PREVIEW = ROOT / "Design-System" / "Templates"
EVIDENCE = QA / "ci-benchmark-build.json"
PATTERNS = (
    "Factory Method", "Abstract Factory", "Builder", "Prototype", "Singleton",
    "Adapter", "Facade", "Proxy", "Decorator", "Composite", "Bridge", "Flyweight",
    "Strategy", "State", "Template Method", "Iterator", "Observer", "Mediator",
    "Chain of Responsibility", "Command", "Memento", "Visitor", "Interpreter",
)

def run(*cmd):
    return subprocess.check_output([str(v) for v in cmd], cwd=ROOT, text=True)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def text_normalise(s):
    return " ".join(s.split())

def montage(pdf, out):
    with fitz.open(pdf) as doc:
        tiles = []
        for page in doc:
            pix = page.get_pixmap(matrix=fitz.Matrix(0.75, 0.75), alpha=False)
            im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            tiles.append(ImageOps.expand(im, border=1, fill="#CBD5E1"))
        w, h = tiles[0].size
        gap, cols = 16, 3
        rows = (len(tiles) + cols - 1) // cols
        sheet = Image.new("RGB", (cols*w+(cols+1)*gap, rows*h+(rows+1)*gap), "#E2E8F0")
        for i, im in enumerate(tiles):
            sheet.paste(im, (gap+(i%cols)*(w+gap), gap+(i//cols)*(h+gap)))
        sheet.save(out)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--publish-candidates", action="store_true")
    args = p.parse_args()
    source_manifest = json.loads((QA / "publication-manifest.json").read_text())
    for name, expected in source_manifest["source_git_blob_sha1_verified"].items():
        actual = run("git", "hash-object", ROOT / name).strip()
        if actual != expected:
            raise RuntimeError("RC1 source changed: " + name)
    specs = [
        ("preview", GEN/"demo.py", PREVIEW, "CS-Design-System-Preview", 6, 213),
        ("pilot", TOPIC/"build_design_patterns.py", TOPIC, "Design-Patterns-RC1", 12, 535),
    ]
    targets = [dest/(stem+ext) for _,_,dest,stem,_,_ in specs for ext in (".pptx",".pdf")]
    targets += [TOPIC/"Design-Patterns-RC1-Overview.png", EVIDENCE]
    if args.publish_candidates and any(path.exists() for path in targets):
        if all(path.is_file() for path in targets):
            existing = json.loads(EVIDENCE.read_text())
            expected = existing["files_sha256"]
            if set(expected) == {path.relative_to(ROOT).as_posix() for path in targets if path != EVIDENCE} and all(
                sha(path) == expected[path.relative_to(ROOT).as_posix()] for path in targets if path != EVIDENCE
            ):
                print("Existing CI benchmark files match recorded hashes; no overwrite required.")
                return
        raise RuntimeError("Refusing to overwrite existing or incomplete benchmark files; reconcile the publication state first.")
    with tempfile.TemporaryDirectory(prefix="cs-benchmark-") as tmp:
        work = Path(tmp)
        evidence = {
            "source_commit": run("git", "rev-parse", "HEAD").strip(),
            "run_id": os.environ.get("GITHUB_RUN_ID"),
            "run_attempt": os.environ.get("GITHUB_RUN_ATTEMPT"),
            "python": sys.version,
            "libreoffice": run("libreoffice", "--version").strip(),
            "font": run("fc-match", "-f", "%{family}", "Liberation Sans").strip(),
            "status": "structurally validated rebuild candidate",
            "visual_review": "pending for this runner's rendering",
            "owner_approved": False,
            "original_binary_hashes_preserved_in": str((QA/"publication-manifest.json").relative_to(ROOT)),
            "decks": {},
            "files_sha256": {},
        }
        outputs = {}
        for name, script, dest, stem, count, shapes in specs:
            pptx = work/(stem+".pptx")
            pdf = work/(stem+".pdf")
            cmd = [sys.executable, script, "--output", pptx] if name=="preview" else [sys.executable, script, pptx]
            print(run(*cmd), flush=True)
            print(run(sys.executable, GEN/"export.py", pptx, "--outdir", work), flush=True)
            v = json.loads(run(sys.executable, QA/"validate.py", pptx, pdf))
            if not v["pass"] or v["pptx_slides"] != count or v["pdf_pages"] != count or v["native_shapes"] != shapes:
                raise RuntimeError("Benchmark validation/count mismatch: " + json.dumps(v))
            if name == "pilot":
                pres = Presentation(pptx)
                with fitz.open(pdf) as doc:
                    pdf_text = text_normalise(" ".join(page.get_text() for page in doc))
                ppt_text = text_normalise(" ".join(sh.text for slide in pres.slides for sh in slide.shapes if sh.has_text_frame))
                missing = [x for x in PATTERNS if x not in ppt_text or x not in pdf_text]
                if missing:
                    raise RuntimeError("Missing pattern names in PPTX or PDF: " + repr(missing))
                v["classic_pattern_names_present"] = len(PATTERNS)
                overview = work/(stem+"-Overview.png")
                montage(pdf, overview)
                outputs[dest/overview.name] = overview
            evidence["decks"][name] = v
            outputs[dest/pptx.name] = pptx
            outputs[dest/pdf.name] = pdf
        for dest, src in outputs.items():
            evidence["files_sha256"][dest.relative_to(ROOT).as_posix()] = sha(src)
        print(json.dumps(evidence, indent=2))
        if args.publish_candidates:
            for dest, src in outputs.items():
                dest.parent.mkdir(parents=True, exist_ok=True)
                with dest.open("xb") as f:
                    f.write(src.read_bytes())
            with EVIDENCE.open("x", encoding="utf-8") as f:
                json.dump(evidence, f, indent=2)
                f.write("\n")

if __name__ == "__main__":
    main()
