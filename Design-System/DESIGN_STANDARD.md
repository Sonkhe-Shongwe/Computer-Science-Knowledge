# Design standard v1.0-rc1
## Intent
Premium editorial engineering reference, not classroom lectures. Short definitions, visual mechanisms, use cases and limitations where relevant. Group related concepts, 20 slides maximum unless approved otherwise; no unnecessary cover or ending slides.
## Visual system
16:9, 13.333 x 7.5 inches; 0.65-inch margins. Porcelain canvas, ink text, blue structure, teal application and amber caution. Do not use colour as the sole distinction. Body typically 18–20 pt, title 36 pt, subtitle 19 pt, diagram details 15 pt, metadata 10–13 pt. Use meaningful labels, readable code, ample negative space. IBM Plex Sans/Mono preferred; validated RC1 uses Liberation Sans/Mono fallback. No em dashes.
## Layouts
1. Concept anatomy: purpose, use and trade-off alongside a meaningful visual.
2. Technical comparison: side-by-side dimensions with practical decision cue.
3. Process and lifecycle: numbered stages, arrows, caveats.
4. Architecture map: components, dependencies and trade-off; identify diagrams as conceptual or formal.
5. Code and implementation: concise real code with mechanism, importance and limitations.
6. Decision reference: options, use cases and trade-offs.
## QA gates
Technical correctness, adequate concept coverage, visual clarity, concise content, workplace/interview value. Inspect every render at normal viewing size; reject misleading diagrams, collisions, clipped text, missing essential content or unreadable output. Match PPTX/PDF page count and verify editable objects. Source research: Mayer multimedia learning principles; Microsoft PowerPoint accessibility guidance; IBM Carbon design system; C4 model diagram guidance; ByteByteGo engineering guides. These are inspirations rather than copied designs.
