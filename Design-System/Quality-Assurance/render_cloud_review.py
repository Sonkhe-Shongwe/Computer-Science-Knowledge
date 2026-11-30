"""Render the exact published benchmark PDFs for full-page visual QA."""
import hashlib
import json
from pathlib import Path
import tempfile
import fitz

ROOT = Path(__file__).resolve().parents[2]
QA = ROOT / "Design-System" / "Quality-Assurance"
OUT = QA / "Cloud-Review"
evidence = json.loads((QA / "ci-benchmark-build.json").read_text())
specs = [
    ("preview", "Design-System/Templates/CS-Design-System-Preview.pdf", 6),
    ("pilot", "03-Third-Year/Design-Patterns/Design-Patterns-RC1.pdf", 12),
]
if OUT.exists():
    raise SystemExit("Review renders already exist; preserve them and reconcile state.")
result = {"source_run": evidence["run_id"], "dpi": 120,
          "purpose": "Full-page visual QA inputs only; not a visual acceptance decision",
          "files": {}, "source_pdf_sha256": {}}
with tempfile.TemporaryDirectory() as temp:
    work = Path(temp)
    for label, path, expected_count in specs:
        pdf = ROOT / path
        actual = hashlib.sha256(pdf.read_bytes()).hexdigest()
        if actual != evidence["files_sha256"][path]:
            raise RuntimeError("Published PDF hash mismatch: " + path)
        result["source_pdf_sha256"][path] = actual
        with fitz.open(pdf) as doc:
            if len(doc) != expected_count:
                raise RuntimeError("Page count mismatch: " + path)
            for i, page in enumerate(doc, 1):
                name = f"{label}-{i:02d}.png"
                pix = page.get_pixmap(dpi=120, alpha=False)
                pix.save(work / name)
                result["files"][name] = {
                    "sha256": hashlib.sha256((work / name).read_bytes()).hexdigest(),
                    "width": pix.width, "height": pix.height,
                }
    OUT.mkdir()
    for name in result["files"]:
        (OUT / name).write_bytes((work / name).read_bytes())
    (OUT / "render-manifest.json").write_text(json.dumps(result, indent=2) + "\n")
print("Rendered and hashed", len(result["files"]), "individual cloud PDF pages.")
