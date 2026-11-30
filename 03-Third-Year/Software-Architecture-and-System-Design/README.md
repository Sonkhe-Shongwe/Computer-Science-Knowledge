# Y3-02 | Software Architecture and System Design

Status: in production; source prepared; cloud generation and QA pending. Approved RC2 framework under D13; routine production authorised under D14. First-year D15 freeze unaffected.

## Coverage
15 slides: quality attributes (1), system boundaries and context/container views (2), layers and tiers (3), MVC (4), modular monoliths and microservices (5), events (6), APIs (7), scalability (8), latency/throughput and performance measurement (9), caching (10), queues (11), availability/reliability and recovery (12), web/mobile/desktop (13), embedded real-time constraints (14), integrated design decision and transactional outbox (15). All diagrams are conceptual and editable, not formal UML/C4 models. Examples are illustrative, not deployed benchmarks. No slide-ceiling exception required.

## Reference basis
- Microsoft Azure Architecture Center: [architecture styles](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/), [event-driven architecture](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven), [microservices](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices), [cache-aside](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside), [queue-based load levelling](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling).
- Google SRE: [Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/), quality signals and tail latency.
- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), HTTP semantics and idempotency.
- [C4 model notation](https://c4model.com/diagrams/notation), context and container views.
- Standard software architecture concepts: MVC, modularity, platform constraints, real-time scheduling and transactional outbox; original concise examples, not framework-specific tutorials.

Source: [build.py](build.py). The availability illustration asserts 30-day time-based downtime arithmetic (43.2 minutes at 99.9%); no operational SLO is claimed. No executable service example is displayed; implementation/runtime verification is out of scope. Final acceptance requires successful cloud build, independent hashes and visual QA. Native Windows rendering remains untested.

## V1 QA and V2 correction
Run 46510753080 succeeded at ab00940c3d7c4bfb1ce94b7430acbaf93aed0f54; 17/17 independent asset hashes matched; all 15 slides directly inspected. [V1 PDF](Software-Architecture-and-System-Design.pdf) | [V1 PPTX](Software-Architecture-and-System-Design.pptx) | [Build evidence](build-evidence.json) | [Visual review](visual-review.json). V1 revision required: clarify acknowledgement after durable result and improve local spacing. V2 source [build_v2.py](build_v2.py) preserves 15 slides and RC2 framework. Acceptance pending.
