# Y3-08 | Data Analytics and Business Intelligence

Status: source prepared; cloud generation and QA pending. Approved RC2; D14 routine production; D15 freeze preserved.

## Coverage
15 slides: decision workflow (1), cleaning (2), KPIs (3), fact grain (4), star schema (5), SQL measures (6), descriptive and diagnostic analytics (7), visual encoding and chart selection (8–9), coordinate systems (10), raster/vector (11), rendering (12), interactive filter context (13), interpretation and recommendations (14), validation checklist (15). Graphics topics are included as required by MASTER_INDEX.md. Synthetic order-line fixture, no real business data. SQLite checks the exact displayed query, filtered total, empty-set semantics and coordinate transform. Rendering and interactive BI diagrams are conceptual, not live dashboards. No vendor-specific DAX or graphics API dependency.

## Reference basis
- Kimball and Ross, The Data Warehouse Toolkit, 3rd edition (dimensional modelling and grain).
- Microsoft Learn, star schema guidance: https://learn.microsoft.com/en-us/power-bi/guidance/star-schema
- SQLite aggregate functions: https://sqlite.org/lang_aggfunc.html
- Munzner, Visualization Analysis and Design (2014), visual encoding and task abstraction.
- W3C SVG 2 coordinate systems: https://www.w3.org/TR/SVG2/coords.html
- Foley et al., Computer Graphics: Principles and Practice, 3rd edition (coordinate transforms, sampling and rasterisation).

Source: [build.py](build.py). Native Windows PowerPoint rendering untested. No production data or external service used.
