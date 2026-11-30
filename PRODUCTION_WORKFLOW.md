# Production workflow v2
## Entry and authority
Read START_HERE.md and governing files at live main HEAD. Reconcile state and actual artifacts. D13 approves RC2; D14 authorises routine production without individual sign-off; D15 freezes the entire first-year directory. Verify the frozen tree before and after writes. Never regenerate, edit or add files under the frozen path without explicit owner unlock. Work only on authorised unfrozen references.

## Per reference
1. Select the next unfinished ID from PROGRESS_REGISTER.json and MASTER_INDEX.md. Reconcile any active build or published candidate before creating another.
2. Map coverage to authoritative sources; check definitions, examples, language/runtime distinctions, diagram semantics and trade-offs. Integrate workplace and interview cues.
3. Apply DOCUMENTATION_STANDARD.md and Design-System/DESIGN_STANDARD.md: smallest suitable set of layouts, meaningful diagrams, consistent spacing, no decorative filler. Usually 3–10 slides, up to 15 for broad topics, 16–20 only when justified; over 20 requires owner approval.
4. Commit versioned source and topic coverage README; export PDF directly from editable PPTX. Keep files together under stable year/topic path.
5. Validate file integrity, 16:9, counts, object bounds, extractable text, representative runnable examples and factual accuracy. Inspect every full-page render (reuse prior visual inspection only for independently hash-matched identical images). Check margins, gutters, label/connector collisions, table and footer clearance, text clipping, density and readability. Record renderer, font and limits. Fix critical faults regardless of score.
6. Record evidence-backed rubric: accuracy 30, coverage 25, visual 20, readability 15, workplace/interview 10. Target 90/100; never fabricate scores. Technical QA acceptance is separate from owner approval.
7. Verify published bytes against SHA-256 manifest and record run ID, publication commit, current version and slide count. If publication fails, diagnose and recover; preserve original versions, no force push. If blocked, preserve a portable upload package and mark unpublished.
8. Update topic README, unfrozen year index, progress register and continuation state; read back checkpoint. Report distinct families published, QA accepted, locally verified and explicitly owner-approved. Advance only after QA acceptance. Stop on unresolved permission or quality gates.

## Current cloud pipeline
- Workflow: .github/workflows/build-reference.yml
- Builder: Design-System/Quality-Assurance/build_reference.py
- Request: Design-System/Quality-Assurance/production-request.json
- Approved framework source: Design-System/Generator/framework_rc2.py
Use public repository standard free ubuntu-24.04 hosted runner; no paid services or personal tokens. Verify runner status and visibility. Commit inputs and state before triggering; change request last (id, path, stem, slides, optional revision). No concurrent writes to main during generation/publication. The pipeline exports PDF, checks structural integrity, header clearance and per-slide Unicode-normalised non-whitespace character multisets, then publishes both formats, 120-DPI review PNGs and build-evidence.json. Multiset parity does not establish order or semantic equality; visual and technical QA remain required. All seven first-year references completed using this pipeline. Do not run it on frozen first year.
For revisions use a distinct stem, revision v2/v3 etc., build_v2.py, Review-v2/ and build-evidence-v2.json; never overwrite earlier outputs. If non-fast-forward, inspect latest HEAD and safely reconcile; never force push. Manual ZIP transfer is fallback only. Historical benchmark workflows and manifests remain evidence, not routine production instructions.

## Reproduction and limitations
Install Design-System/requirements.txt and LibreOffice Impress; use repository-relative paths. Historical local toolchain: Python 3.13.5, python-pptx 1.0.2, PyMuPDF 1.26.7, LibreOffice 25.2.3.2 and Liberation Sans/Mono. Current cloud environment is recorded per build (e.g. Python 3.12.3 and LibreOffice 24.2.7.2). Rebuild hashes may differ due to metadata; compare rendered pages and text. Native Windows PowerPoint remains untested. See Design-System/README.md.
