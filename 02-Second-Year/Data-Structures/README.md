# Y2-02 | Data Structures
Status: V3 QA accepted under D14; first year remains frozen under D15. Approved RC2 framework; 12 slides.

[Original PPTX](Data-Structures.pptx) | [Original PDF](Data-Structures.pdf) | [v1 build evidence](build-evidence.json) | [v1 visual review](visual-review.json). V1 is not QA accepted. V2 aligns hash arrows with bucket 2, illustrates chaining for colliding keys, qualifies the balanced search tree cue and adds non-colour word-end markers. Original outputs retained.
## Coverage
| Slides | Concepts |
|---|---|
| 1–2 | Arrays, dynamic arrays, singly and doubly linked lists, representation and complexity |
| 3–4 | Stacks, queues, deques, circular buffers |
| 5–6 | Hash maps, sets, collisions, binary search trees and balance |
| 7–9 | Binary heaps, priority queues, tries, graphs and representations |
| 10–12 | Complexity, Python container examples, workload-based selection |

Reference basis: [Open Data Structures](https://opendatastructures.org/), [NIST Dictionary of Algorithms and Data Structures](https://xlinux.nist.gov/dads/), [Python collections](https://docs.python.org/3/library/collections.html), [Python heapq](https://docs.python.org/3/library/heapq.html), and [C++ containers](https://en.cppreference.com/w/cpp/container.html). Original diagrams are conceptual, not exact memory addresses. Complexity assumes the stated representation; hash expectations depend on distribution and load, geometric resizing yields amortised append bounds, and linked-list constant-time updates require the necessary links. Stack operations may be amortised when array-backed. Trie O(L) assumes constant-time child lookup and a fixed or suitable alphabet representation; enumeration costs additional time. Graph adjacency lists for undirected graphs store each edge twice; O(V+E) space remains valid. Heap insert/remove assumes standard binary heap; dynamic-array growth may add occasional resizing costs. Python examples test representative behaviour rather than formally prove asymptotic bounds. More advanced searching, traversal and algorithm analysis belong to Y2-03. Native Windows PowerPoint rendering remains untested. Acceptance requires independent hashes and all visual checks.

## V2 build recovery
Run 46486798570 stopped before generation: the builder requires the exact register status `in production`. The descriptive status has been moved to `production_detail`; the original candidate, revision source and validation rules are unchanged. Publication was skipped. Retry only after this metadata checkpoint is verified.

## V2 result and V3 correction
Run 46486798570 attempt 2 succeeded. V2 assets independently hash verified (14/14); three changed renders inspected and nine unchanged renders matched prior inspected hashes. Slide 5 and 8 corrections pass. Slide 6 principle text wraps outside the takeaway strip, requiring a shorter sentence; V3 preserves all academic content and both earlier versions. [V2 PDF](Data-Structures-v2.pdf) | [V2 PPTX](Data-Structures-v2.pptx) | [V2 build](build-evidence-v2.json) | [V2 visual review](visual-review-v2.json).

## V3 acceptance
Cloud run 46489554038 passed. Independent SHA-256 checks: 14/14. Slide 6 inspected and passes; 11 unchanged renders independently match previously inspected V2 images. Original V1 and V2 preserved. [Accepted PDF](Data-Structures-v3.pdf) | [Accepted PPTX](Data-Structures-v3.pptx) | [Build evidence](build-evidence-v3.json) | [Visual review](visual-review-v3.json).
