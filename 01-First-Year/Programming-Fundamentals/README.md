# Y1-01 | Programming Fundamentals
Status: QA accepted under D14; published and independently hash verified. Build source: build.py. Approved visual framework: RC2 (D13). Target: 12 slides, editable PPTX and matching PDF. Final acceptance requires published hashes and full-page visual QA.
## Coverage and sources
| Slide | Concept | Primary reference |
|---|---|---|
| 1 | Values, bindings, data types and collections | [Python data model](https://docs.python.org/3/reference/datamodel.html), [tutorial](https://docs.python.org/3/tutorial/datastructures.html) |
| 2 | Static and dynamic type checking | [Python data model](https://docs.python.org/3/reference/datamodel.html), [C++ fundamental types](https://learn.microsoft.com/en-us/cpp/cpp/fundamental-types-cpp) |
| 3 | Value copying, aliasing, mutation, shallow copy | [Python data model](https://docs.python.org/3/reference/datamodel.html), [assignment](https://docs.python.org/3/reference/simple_stmts.html#assignment-statements) |
| 4 | Expressions and operators | [Python expressions](https://docs.python.org/3/reference/expressions.html) |
| 5–6 | Branching, iteration, boundary cases | [Python control flow](https://docs.python.org/3/tutorial/controlflow.html) |
| 7–8 | Functions, parameters, scope, lifetime | [Python execution model](https://docs.python.org/3/reference/executionmodel.html), [C++ functions](https://learn.microsoft.com/en-us/cpp/cpp/functions-cpp) |
| 9 | Recursion, base case, stack use | [Python recursion limit](https://docs.python.org/3/library/sys.html#sys.getrecursionlimit) |
| 10 | Input, parsing, validation, output | [Python input/output](https://docs.python.org/3/tutorial/inputoutput.html) |
| 11 | Errors, exceptions, debugging | [Python errors and exceptions](https://docs.python.org/3/tutorial/errors.html), [pdb](https://docs.python.org/3/library/pdb.html) |
| 12 | Procedural, OO, functional, event-driven paradigms | [Python tutorial](https://docs.python.org/3/tutorial/), [functional HOWTO](https://docs.python.org/3/howto/functional.html), [Node.js events](https://nodejs.org/api/events.html) |
Language choices are pedagogical, not claims of identical semantics across languages. Detailed compiler/interpretation stages belong to Y2-10; deep memory representation to Y1-04/Y2-08; object-oriented design to Y2-01. Examples use Python 3 unless marked C++. The factorial example assumes a non-negative integer. Currency arithmetic needs exact decimal or fixed-point types in real applications; examples are illustrative.
Verification: build.py runs representative Python assertions, not exhaustive language conformance tests. The C++ snippets are illustrative; no native compiler check claimed yet. Cloud run 46464411790 succeeded; see [build evidence](build-evidence.json), [visual review](visual-review.json), [PDF](Programming-Fundamentals.pdf) and [PPTX](Programming-Fundamentals.pptx). All 12 page renders inspected; all 14 file hashes matched. No separate owner sign-off required.
