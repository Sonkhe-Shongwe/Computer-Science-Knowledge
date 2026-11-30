# Design standard v1.0-rc2
## Intent
Premium editorial engineering reference, not classroom lectures. Short definitions, visual mechanisms, use cases and limitations where relevant. Group related concepts, 20 slides maximum unless approved otherwise; no unnecessary cover or ending slides.
## Visual system
16:9, 13.333 x 7.5 inches; 0.65-inch margins. Porcelain canvas, ink text, blue structure, teal application and amber caution. Do not use colour as the sole distinction. Body typically 18–20 pt, title 36 pt, subtitle 19 pt, diagram details 15 pt, metadata 10–13 pt. Use meaningful labels, readable code, ample negative space. IBM Plex Sans/Mono preferred; validated RC2 uses Liberation Sans/Mono fallback. No em dashes.
## Whitespace and spacing (mandatory)
Whitespace is intentional, not wasted space. Prioritise visual breathing room over maximum content per slide. Keep the established 0.65-inch outer margins, consistent alignment, clear column gutters, and visible separation between unrelated groups, headings, diagrams, labels and footer strips. As practical starting points, use 0.30–0.45-inch column gutters and 0.20–0.30-inch gaps between separate content blocks; increase where the composition needs it. Related items may sit closer when their relationship is clear. Keep text and diagram labels comfortably inside their allocated areas. Avoid crowding, accidental overlaps, awkward wrapping and tightly packed clusters. Never fill empty areas merely to occupy space. Shorten wording, simplify diagrams, rebalance columns or distribute related concepts across more slides before reducing type size or spacing. Respect the slide ceiling; do not treat it as a target. Inspect every rendered slide at normal size for comfortable spacing and legibility; reject crowded slides even if structural checks pass.
## Layouts
1. Concept anatomy: purpose, use and trade-off alongside a meaningful visual.
2. Technical comparison: side-by-side dimensions with practical decision cue.
3. Process and lifecycle: numbered stages, arrows, caveats.
4. Architecture map: components, dependencies and trade-off; identify diagrams as conceptual or formal.
5. Code and implementation: concise real code with mechanism, importance and limitations.
6. Decision reference: options, use cases and trade-offs.
## QA gates
Technical correctness, adequate concept coverage, visual clarity, concise content, workplace/interview value. Inspect every render at normal viewing size; reject misleading diagrams, collisions, clipped text, missing essential content or unreadable output. Match PPTX/PDF page count and verify editable objects. Source research: Mayer multimedia learning principles; Microsoft PowerPoint accessibility guidance; IBM Carbon design system; C4 model diagram guidance; ByteByteGo engineering guides. These are inspirations rather than copied designs.

RC2 is the owner-approved visual benchmark (D13). Flat shapes, clear connector labels, adaptable text block heights, and adequate footer/table clearance are expected. One or two detailed concepts per slide where appropriate; no universal hard count if a comparison or overview remains clear.

Keep the top reference metadata on one line, safely above the header divider. Use a shortened topic label where needed; never let wrapping collide with the divider.
