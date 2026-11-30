# Y3-05 | Testing and Software Quality

Status: V1 QA accepted. RC2 framework, D14 routine production; D15 first-year freeze preserved.

## Coverage
12 slides: verification/validation (1), unit/integration/system/acceptance levels (2), regression and smoke (3), equivalence and boundary analysis (4), executable Python unittest example (5), test doubles (6), statement and branch coverage (7), CI regression pipeline (8), debugging (9), profiling (10), observability (11), risk-based delivery quality (12). The integer quantity rule assumes already validated integer input; its displayed unit test and six boundary checks are executed by the build. Profiling figures are illustrative, not collected benchmark data.

## Reference basis
- ISTQB Certified Tester Foundation Level syllabus, test levels, types, black-box techniques and coverage: https://www.istqb.org/certifications/certified-tester-foundation-level
- Python unittest documentation: https://docs.python.org/3/library/unittest.html
- Martin Fowler, Test Double: https://martinfowler.com/bliki/TestDouble.html
- Python profiling documentation: https://docs.python.org/3/library/profile.html
- OpenTelemetry signals: https://opentelemetry.io/docs/concepts/signals/
- Google SRE, Monitoring Distributed Systems: https://sre.google/sre-book/monitoring-distributed-systems/

Examples are original; test pyramid is a heuristic, not a required distribution. No real production telemetry or performance benchmark. Native Windows rendering untested. [Source](build.py).

## Accepted V1
[PDF](Testing-and-Software-Quality.pdf) | [PowerPoint](Testing-and-Software-Quality.pptx) | [Build evidence](build-evidence.json) | [Visual review](visual-review.json). Run 46514866727; publication 79a2bee9720d67016d23a3112e542314e0ad983e. 12 slides, 320 editable shapes; 14/14 independent hashes matched; 12/12 renders inspected. QA 97/100 under D14, not explicitly owner-approved. System/acceptance distinction and explicit statement coverage formula elaborated in review; no blocking defects.
