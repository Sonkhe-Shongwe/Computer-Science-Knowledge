# Y2-05 | SQL and Querying
Status: QA accepted under D14; first year frozen under D15. Approved RC2 framework; 13 slides.
## Coverage
| Slides | Concepts |
|---|---|
| 1–3 | SELECT, CRUD, logical query processing |
| 4–5 | Joins, cardinality, grouping, aggregates |
| 6–8 | Subqueries, CTEs, window functions |
| 9–11 | NULL, set operations, views |
| 12–13 | Parameter binding, result validation |

Reference basis: [PostgreSQL SQL language](https://www.postgresql.org/docs/current/sql.html), [SQLite SELECT](https://sqlite.org/lang_select.html), [SQLite window functions](https://sqlite.org/windowfunctions.html), [Python sqlite3](https://docs.python.org/3/library/sqlite3.html). Original examples use Customer(id,name) and Orders(id,customer_id,total) with integer totals representing example units, not floating-point currency. SQL is largely portable; examples execute in SQLite using Python's standard library. SQL Server uses TOP or OFFSET/FETCH instead of LIMIT, and parameter placeholder syntax depends on the driver. SQL logical processing is a simplified conceptual order; window evaluation precedes DISTINCT, and engine-specific alias rules vary. For scalar subqueries use a single value; multiple-row behaviour differs by engine. SUM ignores NULLs and returns NULL on no non-null inputs. The displayed bound-parameter example does not promise row order unless ORDER BY is present; the test query orders by id. Right/full outer join availability and set operation variants depend on engine. A left join can lose unmatched rows through a null-rejecting WHERE predicate. A window's ORDER BY is independent of result order. Ordinary views are named queries; materialised views have different storage/refresh semantics. Tests verify representative results and injection-shaped input binding, not exhaustive security. Native Windows PowerPoint rendering untested. Physical tuning and transaction internals belong in later references.

## Acceptance
Run 46494967767 passed. Independent hashes: 15/15. All 13 full-page renders directly inspected and accepted. [PDF](SQL-and-Querying.pdf) | [PPTX](SQL-and-Querying.pptx) | [Build evidence](build-evidence.json) | [Visual review](visual-review.json).
