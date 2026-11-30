# Y3-01 | Design Patterns

## Historical accepted RC2 (owner-approved benchmark)
[PDF](Design-Patterns-RC2.pdf) | [PowerPoint](Design-Patterns-RC2.pptx) | [Build evidence](../../Design-System/Quality-Assurance/rc2-build.json) | [Visual review](../../Design-System/Quality-Assurance/rc2-visual-review.json)
15 slides, 23 GoF patterns, 571 native editable shapes. Cloud run 46461929443; publication commit fe28c531014f78dbf8993ed6821aa476858ad569. Explicitly owner-approved under D13; 15/15 pages reviewed. Minor refinements and limitations remain documented in the review.

## Historical pilot
Pilot: 11 slides, 23 GoF patterns. Editable PPTX and directly exported PDF generated and render-reviewed locally. Conceptual diagrams are simplified, not formal UML.

## Historical prototype files (original local version, not uploaded)
- Design-Patterns.pptx | SHA-256: `23dacada1ca916793d4a103330f6f5776a283161e76649d549c05c4ae51fc506`
- Design-Patterns.pdf | SHA-256: `3a4d8cdeafc7490cc2befaa5c825cc09930d7519b1f9fdc615ef0d28c045f5e3`

## Historical prototype validation
PPTX ZIP integrity passed; 11 PPTX slides and 11 rendered PDF pages. Visual review corrected heading and table spacing and improved branching diagrams. At this historical checkpoint, owner review and publication of the original local prototype were pending.

## Historical local RC1 reference (30 November 2026)
- Design-Patterns-RC1.pptx | SHA-256: `a653fc6ffec51537c17041cf975639f29a2b103a2a64df0c70b5d29670f65bf1`
- Design-Patterns-RC1.pdf | SHA-256: `5c7b4bce94324b522173ef3631a56d7df84b112d499efea147a5c6d742b666cc`

Generated with the local RC1 framework. 12 slides, all 23 GoF pattern names present in the pattern pages, 535 native editable shapes, PPTX ZIP integrity and 16:9 checks passed, zero out-of-canvas objects or PDF text blocks, matching 12 PDF pages with extractable text. All rendered pages inspected in a montage; spacing and label corrections made. Diagrams are simplified conceptual relationships, not formal UML. Font fallback is Liberation Sans/Mono. Native Windows PowerPoint rendering not tested. At this local checkpoint, owner approval and publication were pending; original prototype preserved. No additional cost.

## Historical RC1 cloud publication
Build #2 (run 46457096697) published the RC1 cloud rebuild PPTX/PDF and overview at commit b4d8edf5027a950e1f51d83bac4c3c7b36662660. All five cloud assets independently SHA-256 verified on read-back against Design-System/Quality-Assurance/ci-benchmark-build.json. Original local hashes above are historical; cloud hashes differ. 12 slides, 23 pattern names in both formats, 535 native shapes, zero structural errors. At that publication checkpoint, visual review and approval were pending; later full-page review found spacing defects (see ../../Design-System/Quality-Assurance/cloud-visual-review.json).

## RC2 publication provenance
[PDF](Design-Patterns-RC2.pdf) | [PowerPoint](Design-Patterns-RC2.pptx). Run 46461929443 succeeded; publication commit fe28c531014f78dbf8993ed6821aa476858ad569. 15 slides, 23 GoF patterns, 571 editable native shapes, zero structural errors. All 15 pilot pages inspected individually; design review passed with minor local spacing refinements documented in ../../Design-System/Quality-Assurance/rc2-visual-review.json. Owner approval was subsequently recorded in D13. RC1 preserved as historical evidence.

Owner explicitly approved RC2 on 2026-11-30 (D13). This is the approved benchmark; historical RC1 status above does not govern production.

## V2 production update (owner-requested)
The approved RC2 files and original benchmark evidence remain unchanged. V2 is a distinct 19-slide candidate, retaining all 23 GoF patterns, using the same approved framework. Separate Factory Method, Abstract Factory, Chain of Responsibility and Command for diagram breathing room; refine paired-panel text spacing and definitions; add two executable Python examples (Strategy and Adapter). Diagrams remain conceptual, not formal UML. Source: [build_v2.py](build_v2.py). Reference basis: Gamma, Helm, Johnson and Vlissides, *Design Patterns: Elements of Reusable Object-Oriented Software* (1994), with original examples. Strategy uses callable injection and illustrative integer pricing, not a financial calculation policy. Adapter translates whole rand units to cents; no actual payment is executed. The tests execute the displayed snippets and assert delegation, units and outcomes, not complete GoF correctness. Flyweight intrinsic state is shared and generally immutable; extrinsic state is supplied by the caller. Candidate is not yet QA accepted or individually owner-approved. Existing approved release remains current until successful QA; owner approval applies specifically to the historical RC2 benchmark.

## V2 QA and V3 refinement
Run 46507652356 passed; all 21 published asset hashes independently matched and all 19 renders inspected. Both displayed examples executed. V3 shortens definitions on slides 2, 14, 16, clarifies Singleton access on slide 5, depicts Composite child containment on slide 8, corrects Mediator connector on slide 12 and reflows the decision table on slide 19. [V2 PDF](Design-Patterns-v2.pdf) | [V2 PPTX](Design-Patterns-v2.pptx) | [Build evidence](build-evidence-v2.json) | [Visual review](visual-review-v2.json). V2 remains preserved; RC2 was the accepted release until V3 acceptance.

## Current accepted reference: V3
[PDF](Design-Patterns-v3.pdf) | [PowerPoint](Design-Patterns-v3.pptx) | [Build evidence](build-evidence-v3.json) | [Visual review](visual-review-v3.json). Run 46509152628, publication 4d36704c7f4f7871df6046f76802603e5f5d8901. 19 slides, 23 GoF patterns, 638 native shapes, 21/21 independent SHA-256 matches, 7 changed renders inspected and 12 exact hash-matched V2 inspections reused. QA 97/100; accepted under D14, not explicitly owner-approved. RC2 approval under D13 remains unchanged and historical; all prior candidates preserved. Native Windows rendering untested.
