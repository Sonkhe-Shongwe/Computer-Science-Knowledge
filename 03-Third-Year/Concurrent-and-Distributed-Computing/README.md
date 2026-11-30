# Y3-04 | Concurrent and Distributed Computing

Status: source prepared; cloud generation and QA pending. RC2 framework, D14 routine production. D15 first-year freeze preserved.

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
