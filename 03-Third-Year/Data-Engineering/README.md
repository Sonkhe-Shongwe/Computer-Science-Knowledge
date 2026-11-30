# Y3-09 | Data Engineering

Status: source prepared; cloud generation and QA pending. Approved RC2; D14 routine production; D15 freeze preserved.

## Coverage
12 slides: pipelines (1), ETL/ELT (2), warehouse/lake/lakehouse (3), batch/streaming (4), full/incremental ingestion and CDC (5), executable versioned upsert (6), data quality (7), orchestration and DAG (8), retries/recovery (9), lineage (10), governance (11), operating checklist (12). Synthetic SQLite example tests versioned upsert, repeated/older events and a new key; assumes a stable identifier and immutable updates per version. No delete handling or distributed exactly-once claim.

## Reference basis
- Kleppmann, Designing Data-Intensive Applications (2017), batch, stream and distributed data processing.
- Kimball and Ross, The Data Warehouse Toolkit, 3rd edition, analytical modelling.
- SQLite UPSERT documentation: https://sqlite.org/lang_upsert.html
- Apache Airflow core concepts: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/
- OpenLineage documentation: https://openlineage.io/docs/
- DAMA-DMBOK, 2nd edition, data governance and quality.

Conceptual diagrams and original examples. No real pipeline, vendor deployment or performance benchmark. Native Windows rendering untested. [Source](build.py).
