# Y2-08 | Computer Organisation and Operating Systems
Status: V2 QA accepted under D14; first year frozen under D15. Approved RC2 framework; 15 slides.
## Coverage
| Slides | Concepts |
|---|---|
| 1–2 | Assembly, registers, ISA, addressing modes |
| 3–5 | System calls, protection, processes, threads, context switching |
| 6–7 | Scheduling policies and round robin |
| 8–9 | Paging, TLB, virtual memory, faults |
| 10–11 | Files, descriptors, persistence, device I/O |
| 12–13 | Concurrency, mutexes, deadlock |
| 14–15 | Virtualisation, isolation and real-time constraints |

Reference basis: [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/), [Stanford CS107 x86-64 guide](https://web.stanford.edu/class/archive/cs/cs107/cs107.1268/guide/x86-64.html), [Linux man-pages](https://man7.org/linux/man-pages/). Original illustrations and examples. Assembly uses Intel syntax, GNU assembler directives in the executable test and the Linux x86-64 System V ABI; not Windows x64 or DOS. EAX arithmetic is 32-bit and wraps at the machine level; the C test uses small in-range signed values. The CI example requires x86-64 Linux and a C compiler (cc); compilation and execution must pass, not merely a model assertion. Paging example uses 4 KiB pages, decimal addresses and a hypothetical page-to-frame mapping. A protection violation can be a kind of page fault, not a mutually exclusive category. TLB handling depends on architecture. Scheduling is an idealised single-core example with all arrivals at zero and no switch overhead. Threads share process resources but some OS resources are thread-specific. File API example assumes an existing readable file; short reads are legal. A file descriptor refers to an open file description on POSIX systems. DMA figure is conceptual and omits the device controller and IOMMU. Mutex assertions check a representative protected counter, not general thread safety; Python runtime details vary. The deadlock diagram illustrates single-instance locks; the four necessary conditions apply to classical resource deadlock. Priority inheritance mitigates priority inversion but does not prove deadlines. Hard real-time guarantees require a bounded system and schedulability analysis. Native Windows PowerPoint rendering untested. Advanced concurrency and distributed systems follow in Y3-04.

Terminology: ABI = application binary interface; ISA = instruction set architecture; FCFS = first come, first served; SJF = shortest job first; SRTF = shortest remaining time first; TLB = translation lookaside buffer; DMA = direct memory access. RIP-relative addressing uses the next instruction address as its base. Starvation is prolonged denial of progress to a participant; livelock involves activity without useful progress.

## V1 review and V2 revision
Run 46499997756 passed native assembly, scheduling, paging, file API, mutex and structural checks. All 17 hashes independently matched and all 15 renders directly inspected. V2 widens slide 5 diagram clearance, clarifies and extends addressing modes on slide 2, and makes slide 12 counter snippet self-contained. [V1 PDF](Computer-Organisation-and-Operating-Systems.pdf) | [V1 PPTX](Computer-Organisation-and-Operating-Systems.pptx) | [Build evidence](build-evidence.json) | [Visual review](visual-review.json). Original outputs preserved; V2 acceptance pending.

## V2 acceptance
Run 46501269320 passed. Independent hashes: 17/17. Slides 2, 5 and 12 directly inspected; twelve unchanged renders matched previously inspected hashes. [Accepted PDF](Computer-Organisation-and-Operating-Systems-v2.pdf) | [Accepted PPTX](Computer-Organisation-and-Operating-Systems-v2.pptx) | [Build evidence](build-evidence-v2.json) | [Visual review](visual-review-v2.json).
