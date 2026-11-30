# Y3-04 | Concurrent and Distributed Computing

Status: V1 QA accepted. RC2 framework, D14 routine production. D15 first-year freeze preserved.

## Coverage
14 slides: concurrency versus parallelism (1), threads (2), race conditions (3), synchronisation primitives (4), executable Python lock example (5), deadlock and progress failures (6), async I/O (7), Amdahl's law (8), distributed execution (9), message passing (10), failure models (11), consensus and coordination (12), retries/idempotency (13), durable workflow and fault tolerance (14). Native editable conceptual diagrams. The displayed lock example is executed with four threads and Amdahl arithmetic asserted by the build; no real parallel speed benchmark or distributed deployment.

## Reference basis
- [Python threading](https://docs.python.org/3/library/threading.html) and [asyncio](https://docs.python.org/3/library/asyncio.html) documentation.
- Amdahl (1967), *Validity of the single processor approach to achieving large scale computing capabilities*, DOI 10.1145/1465482.1465560.
- [Raft paper](https://raft.github.io/raft.pdf), leader election and replicated log.
- Tanenbaum and Van Steen, *Distributed Systems*, failure models, communication and coordination.
- [AWS Builders' Library: Timeouts, retries and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/).
- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), idempotency semantics.

Examples are original; consensus illustration is not a complete protocol or proof. Native Windows rendering untested. [Source](build.py).

## Accepted V1
[PDF](Concurrent-and-Distributed-Computing.pdf) | [PowerPoint](Concurrent-and-Distributed-Computing.pptx) | [Build evidence](build-evidence.json) | [Visual review](visual-review.json). Run 46513604986; publication 244af8e1bf7d7c8f5d074b14ca01a65ca92afea7. 14 slides, 388 editable shapes, 16/16 independent SHA-256 matches, 14/14 renders inspected. QA 96/100 under D14; no explicit owner approval. Minor grammar, containment and conceptual simplification caveats recorded in review; no blocking defects.
