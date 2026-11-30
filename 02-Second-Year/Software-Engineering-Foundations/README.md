# Y2-07 | Software Engineering Foundations
Status: QA accepted under D14; first year frozen under D15. Approved RC2 framework; 12 slides.
## Coverage
| Slides | Concepts |
|---|---|
| 1–3 | SDLC, delivery approaches, Agile |
| 4–6 | Scrum accountabilities, events, artefacts and commitments |
| 7 | Modularity, cohesion and coupling |
| 8–10 | SOLID and dependency injection |
| 11–12 | DRY, KISS, YAGNI and technical debt |

Reference basis: [Agile Manifesto principles](https://agilemanifesto.org/principles.html), [2020 Scrum Guide](https://scrumguides.org/scrum-guide), [Microsoft design for evolution](https://learn.microsoft.com/en-us/azure/architecture/guide/design-principles/design-for-evolution), [Software Engineering Guide: design principles](https://software-engineering-guide.github.io/en-us/topics/02-02-software-design-principles/). Original simplified room-booking examples. The SDLC diagram is conceptual, not a prescribed standard or one-way process. Scrum wording paraphrases the 2020 Guide; the Daily Scrum occurs each working day of the Sprint and is for Developers. The Sprint Review is a working session with stakeholders; releases may occur before the end of a Sprint. Scrum artefacts and commitments are distinct from the optional user-story format. SOLID is primarily object-oriented design guidance; substitutability requires preservation of behavioural contracts, not merely method names. DRY concerns duplicated knowledge rather than every similar line of code. Technical debt is a metaphor for future costs and risk, not a claim that every defect is debt. The Python example illustrates dependency injection only; it does not implement booking persistence, notification retries or prove full SOLID compliance. Two independent fake instances are tested; no actual notification delivery. Native Windows PowerPoint rendering untested. Detailed patterns, architecture and testing belong to later references.

Terminology: SDLC = software development lifecycle; DRY = Don't Repeat Yourself; KISS = Keep It Simple, Stupid (a simplicity heuristic); YAGNI = You Aren't Gonna Need It.

## Acceptance
Run 46498654930 passed. Independent hashes: 14/14. All 12 full-page renders directly inspected and accepted. [PDF](Software-Engineering-Foundations.pdf) | [PPTX](Software-Engineering-Foundations.pptx) | [Build evidence](build-evidence.json) | [Visual review](visual-review.json).
