# Y2-04 | Relational Database Design
Status: in production under D14; first year frozen under D15. Approved RC2 framework; 12 slides.
## Coverage
| Slides | Concepts |
|---|---|
| 1–2 | Relations, entities, attributes, grain, candidate/primary/alternate/composite/foreign keys |
| 3–4 | ERDs, multiplicity, optionality, M:N resolution |
| 5–6 | Integrity and functional dependencies |
| 7–10 | 1NF, 2NF, 3NF, BCNF, lossless join and dependency preservation |
| 11–12 | Constraints, validation and design workflow |

Reference basis: [Database Design, 2nd edition (BCcampus)](https://opentextbc.ca/dbdesign01/), [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html), [SQLite foreign keys](https://sqlite.org/foreignkeys.html). ERD diagrams use numerical multiplicities at association ends, not Crow's Foot symbols. Example business rules: each order belongs to one customer; customers, orders and products may exist with zero related lines where applicable; an order has at most one line per product. If repeated products are required, choose a different grain/key. Example assumes non-null business keys and the stated functional dependencies; no claim that arbitrary observed samples establish dependencies. 2NF/3NF definitions use candidate keys and prime attributes; a superkey uniquely identifies a row but need not be minimal. 1NF is interpreted relative to the intended atomic domains. Normalisation is distinct from physical performance tuning. SQLite examples enable FK enforcement and use standard integer affinity; production engines may differ in strict typing, NULL handling and referential actions. The displayed quantity constraint enforces positivity, not integer storage class in non-STRICT SQLite; the test data use integers. Tests check representative constraints and one reconstruction example, not a general proof of losslessness. Native Windows PowerPoint rendering untested. SQL query patterns belong to Y2-05.
