# Y2-03 | Algorithms and Complexity
Status: QA accepted under D14; first year frozen under D15. Approved RC2 framework; 13 slides.
## Coverage
| Slides | Concepts |
|---|---|
| 1–2 | Asymptotic upper, lower and tight bounds; time and space; growth |
| 3–4 | Linear/binary search; comparison sorting, stability and auxiliary memory |
| 5–6 | Divide and conquer, merge sort, recursion and stack complexity |
| 7–8 | BFS, DFS, Dijkstra and alternative shortest-path choices |
| 9–11 | Greedy selection, dynamic programming, backtracking |
| 12–13 | Correctness, contracts, invariants, termination, algorithm selection |

Reference basis: [MIT 6.006 readings](https://www.ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/pages/readings/), [MIT lecture notes](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/pages/lecture-notes/), [GWU design and analysis of algorithms](https://www2.seas.gwu.edu/~ayoussef/cs6212/). Original examples and diagrams. O, Omega and Theta refer to asymptotic bounds on non-negative resource functions; specify case separately. Sorting comparisons assume standard array implementations, conventional stable merge and insertion, in-place partition quicksort with average O(log n) recursion depth (worst-case O(n)), in-place iterative heapsort; insertion can be O(n) best case. Binary search assumes sorted random-access data. DFS/BFS traverse the reachable component; full traversal across disconnected components needs restart from unseen vertices. Dijkstra diagram is undirected; predecessor recovery and distances tested. Lazy binary heap implementation may hold O(E) queue entries and take O((V+E) log(V+E)) time, unlike indexed decrease-key variants; negative cycles can prevent finite shortest paths. Greedy interval example uses half-open intervals; earliest-finish rule optimises cardinality, not weighted value. DP counts arithmetic operations; integer bit complexity grows as values grow. Backtracking example uses distinct items and excludes repeats by construction; enumerating permutations is factorial in count. Examples check representative cases rather than prove universal correctness. Native Windows PowerPoint rendering remains untested. Publication and full QA required.

## Acceptance
Cloud run 46491379653 passed. Independent SHA-256 checks: 15/15. All 13 full-page renders directly inspected and accepted. [PDF](Algorithms-and-Complexity.pdf) | [PPTX](Algorithms-and-Complexity.pptx) | [Build evidence](build-evidence.json) | [Visual review](visual-review.json).
