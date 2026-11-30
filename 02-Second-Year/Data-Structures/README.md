# Y2-02 | Data Structures
Status: in production under D14; first year remains frozen under D15. Approved RC2 framework; 12 slides.
## Coverage
| Slides | Concepts |
|---|---|
| 1–2 | Arrays, dynamic arrays, singly and doubly linked lists, representation and complexity |
| 3–4 | Stacks, queues, deques, circular buffers |
| 5–6 | Hash maps, sets, collisions, binary search trees and balance |
| 7–9 | Binary heaps, priority queues, tries, graphs and representations |
| 10–12 | Complexity, Python container examples, workload-based selection |

Reference basis: [Open Data Structures](https://opendatastructures.org/), [NIST Dictionary of Algorithms and Data Structures](https://xlinux.nist.gov/dads/), [Python collections](https://docs.python.org/3/library/collections.html), [Python heapq](https://docs.python.org/3/library/heapq.html), and [C++ containers](https://en.cppreference.com/w/cpp/container.html). Original diagrams are conceptual, not exact memory addresses. Complexity assumes the stated representation; hash expectations depend on distribution and load, geometric resizing yields amortised append bounds, and linked-list constant-time updates require the necessary links. Stack operations may be amortised when array-backed. Trie O(L) assumes constant-time child lookup and a fixed or suitable alphabet representation; enumeration costs additional time. Graph adjacency lists for undirected graphs store each edge twice; O(V+E) space remains valid. Heap insert/remove assumes standard binary heap; dynamic-array growth may add occasional resizing costs. Python examples test representative behaviour rather than formally prove asymptotic bounds. More advanced searching, traversal and algorithm analysis belong to Y2-03. Native Windows PowerPoint rendering remains untested. Acceptance requires independent hashes and all visual checks.
