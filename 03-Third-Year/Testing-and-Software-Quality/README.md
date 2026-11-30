# Y3-05 | Testing and Software Quality

Status: source prepared; cloud generation and QA pending. RC2 framework, D14 routine production; D15 first-year freeze preserved.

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
