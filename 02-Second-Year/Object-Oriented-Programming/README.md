# Y2-01 | Object-Oriented Programming
Status: in production under D14; cloud candidate published, independent verification pending. RC2 approved visual framework; 11 slides.
## Coverage and reference basis
| Slides | Coverage |
|---|---|
| 1–2 | Classes, objects, state, behaviour and encapsulation |
| 3–4 | Abstraction, interfaces, inheritance and substitutability |
| 5–6 | Runtime polymorphism, virtual functions, overriding and overloading |
| 7–8 | Composition, delegation, ownership and generic programming with templates |
| 9 | Exceptions and RAII resource lifetime |
| 10–11 | Object relationships and practical design decisions |
Reference basis: [Microsoft C++ language reference](https://learn.microsoft.com/cpp/cpp/cpp-language-reference), [classes and structs](https://learn.microsoft.com/en-us/cpp/cpp/classes-and-structs-cpp), [virtual functions](https://learn.microsoft.com/en-us/cpp/cpp/virtual-functions), [abstract classes](https://learn.microsoft.com/en-us/cpp/cpp/abstract-classes-cpp), [cppreference classes](https://en.cppreference.com/cpp/language/classes), and [access specifiers](https://en.cppreference.com/cpp/language/access).
Examples use C++17, with original conceptual vehicle, account and payment scenarios. The class examples are fragments, not complete standalone programs; a combined executable tests deposit validation, dynamic dispatch, template instantiation and exceptions with g++ and warnings treated as errors. No production-grade account implementation is claimed; positive deposits must also guard overflow in production. RAII cleanup assumes normal destruction or stack unwinding, not abrupt process termination. Composition is used as an implementation design principle; ownership is discussed separately, and strict UML composition is a stronger lifetime relationship. Diagrams are conceptual, not formal UML. More detailed patterns, SOLID and UML belong to Y3-01, Y2-07 and Y2-06. Native Windows PowerPoint rendering remains untested. Final acceptance requires verified cloud output, hashes and all visual checks.

Cloud run 46478898605 succeeded; the build evidence reports 11 slides/pages, 261 native shapes, 11/11 text parity and representative C++17 tests passed. The 13 listed files are present at 0f21192213d469ef2bea835b175355fa1397a52f. Independent hash and full-page visual QA remain pending. [Build evidence](build-evidence.json) | [Candidate PDF](Object-Oriented-Programming.pdf) | [Candidate PPTX](Object-Oriented-Programming.pptx).
