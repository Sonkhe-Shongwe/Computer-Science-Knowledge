# Y1-02 | Computational Thinking
Status: QA accepted under D14. Approved RC2 visual framework; 9 slides.
## Coverage and reference basis
- Slides 1–3: decomposition, pattern recognition and abstraction, applied to order processing. See [BBC Bitesize computational thinking](https://www.bbc.co.uk/bitesize/guides/zp92mp3/revision/1) and [CS2023 knowledge areas](https://csed.acm.org/knowledge-areas/).
- Slides 4–5: algorithms, input/output contracts, pseudocode and flowcharts. Flowchart is a simplified decision fragment, not a full program flowchart. See [NIST Dictionary of Algorithms and Data Structures](https://xlinux.nist.gov/dads/).
- Slides 6–7: tracing, loop invariants, termination and correctness. See [MIT OpenCourseWare Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/).
- Slides 8–9: normal, boundary and invalid input tests, correctness and efficiency. See [ISTQB glossary](https://glossary.istqb.org/) and the MIT course above.
Examples are original pedagogical illustrations. Fee rule assumes integer cents; zero is valid and negatives are rejected before applying the fee rule. In the loop example, n is length(A), the range is inclusive, and the variant n-i decreases by one each iteration. A[0:i] denotes the prefix excluding i. Representative executable checks run in build.py; full acceptance requires cloud evidence and visual QA. More advanced algorithms belong to Y2-03.

## Visual review and revision
Original v1 run 46465389698 passed structural, example and parity checks; all 11 published assets independently hash verified. Full visual inspection found a repeated header-divider collision. See visual-review.json. v2 shortens the header and strengthens the contract and loop reasoning; original source and binaries retained. v2 passed full visual and technical QA, nine page inspections and 11/11 independent SHA-256 checks. See [review](visual-review-v2.json), [build evidence](build-evidence-v2.json), [PDF](Computational-Thinking-v2.pdf) and [PPTX](Computational-Thinking-v2.pptx). v1 is historical.
