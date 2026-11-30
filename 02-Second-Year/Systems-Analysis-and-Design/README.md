# Y2-06 | Systems Analysis and Design
Status: V3 QA accepted under D14; first year frozen under D15. Approved RC2 framework; 13 slides.
## Coverage
| Slides | Concepts |
|---|---|
| 1–3 | Analysis versus design, elicitation, functional and quality requirements |
| 4–6 | Use case diagram, use case description, stories, acceptance criteria |
| 7–9 | Process modelling, UML class and sequence models |
| 10–13 | Traceability, prototyping, usability, accessible interfaces, validation |

Reference basis: [OMG UML 2.5.1](https://www.omg.org/spec/UML/2.5.1/), [Agile Alliance user stories](https://agilealliance.org/glossary/user-stories/), [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/), [Nielsen Norman Group usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/). Original illustrative campus room booking case, not a deployed system or a report of stakeholder research. UC1 assumes authenticated student and an existing slot; booking is only confirmed if the atomic persistence operation succeeds. The process diagram is a simplified UML activity model with initial and final nodes, guarded branches and an abstract atomic reservation attempt; it omits swimlanes and detailed exception handling. Class diagram models active reservations only, with zero or one active booking per slot; historical cancellations are outside its scope. Sequence messages abstract implementation details and omit activation bars; the store operation is conceptually atomic. The sequential Python example does not implement or prove concurrency safety; real enforcement requires a transactional uniqueness constraint or equivalent. R3 is an illustrative proposed performance target, to be agreed under defined workload and measurement conditions. R4 is a partial accessibility requirement, not a claim of WCAG conformance. No real user tests, load tests or accessibility audits were conducted. Traceability links planned verification; only trace structure and sequential model assertions execute in CI. Native Windows PowerPoint rendering untested.

## V1 review and V2 revision
Run 46496016614 passed structural and example checks; all 15 hashes independently matched and 13 full-page renders inspected. V2 increases activity and class diagram footer clearance, removes inherited shadows on native UML shapes and clarifies the validation title. [V1 PDF](Systems-Analysis-and-Design.pdf) | [V1 PPTX](Systems-Analysis-and-Design.pptx) | [Build evidence](build-evidence.json) | [Visual review](visual-review.json). Original outputs preserved; acceptance pending.

## V2 review and V3 revision
Run 46496883478 passed. All 15 hashes independently matched; slides 7, 8 and 13 directly inspected, 10 unchanged renders matched prior reviewed hashes. Spacing and title corrections pass. The renderer retained inherited shadows; V3 removes the local flat helper override and uses the approved framework's effect-clearing helper. [V2 PDF](Systems-Analysis-and-Design-v2.pdf) | [V2 PPTX](Systems-Analysis-and-Design-v2.pptx) | [V2 build](build-evidence-v2.json) | [V2 visual review](visual-review-v2.json). Both prior versions preserved; acceptance pending.

## V3 acceptance
Run 46497673388 passed. Independent hashes: 15/15. Slides 4 and 7 directly inspected; eleven unchanged renders matched prior inspected hashes. Flat shapes and spacing pass. [Accepted PDF](Systems-Analysis-and-Design-v3.pdf) | [Accepted PPTX](Systems-Analysis-and-Design-v3.pptx) | [Build evidence](build-evidence-v3.json) | [Visual review](visual-review-v3.json).
