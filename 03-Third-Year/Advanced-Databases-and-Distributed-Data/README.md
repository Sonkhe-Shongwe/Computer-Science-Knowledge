# Y3-03 | Advanced Databases and Distributed Data

Status: V1 QA accepted. Approved RC2 framework; D14 routine production. D15 first-year freeze preserved.

## Coverage
14 slides: transactions and ACID (1–2), anomalies, isolation, locks and MVCC (3–5), indexes and query plans (6–7), NoSQL data models (8), replication and partitioning (9–10), consistency and CAP (11–12), distributed transaction trade-offs and sagas (13), design decision reference (14). Conceptual editable diagrams, not engine-specific architecture specifications. SQLite example tests index selection and rollback, not performance or cross-engine equivalence.

## Reference basis
- PostgreSQL documentation: [transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html), [explicit locking](https://www.postgresql.org/docs/current/explicit-locking.html), [indexes](https://www.postgresql.org/docs/current/indexes.html).
- SQLite: [EXPLAIN QUERY PLAN](https://sqlite.org/eqp.html), [transactions](https://sqlite.org/lang_transaction.html).
- Gilbert and Lynch (2002), *Brewer's conjecture and the feasibility of consistent, available, partition-tolerant web services*, DOI 10.1145/564585.564601.
- Kleppmann (2017), *Designing Data-Intensive Applications*; replication, partitioning, consistency and distributed transactions.
- Garcia-Molina and Salem (1987), *Sagas*, DOI 10.1145/38713.38742.

Examples are original and simplified. SQL standard isolation table states permitted phenomena, not every engine's behaviour. No real database deployment or distributed failure benchmark. Native Windows rendering untested. [Source](build.py).

## Accepted V1
[PDF](Advanced-Databases-and-Distributed-Data.pdf) | [PowerPoint](Advanced-Databases-and-Distributed-Data.pptx) | [Build evidence](build-evidence.json) | [Visual review](visual-review.json). Run 46512598737; publication 0aca4bd52b84e4d8c25f99f91d008b769ba21981. 14 slides, 390 editable shapes; 16/16 independent hashes matched; 14/14 renders directly inspected. QA 96/100, accepted under D14, not explicitly owner-approved. Slide 7 scan/search wording is simplified; see review for precision. Minor spacing limitations on slides 4 and 10 are non-blocking.
