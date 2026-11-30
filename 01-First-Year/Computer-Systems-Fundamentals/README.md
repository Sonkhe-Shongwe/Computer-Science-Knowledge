# Y1-04 | Computer Systems Fundamentals
Status: QA accepted under D14. Approved RC2 framework; 12 slides.
## Coverage and reference basis
| Slides | Coverage |
|---|---|
| 1 | Hardware, software, CPU, memory, storage and I/O |
| 2–3 | Binary, hexadecimal, byte units, signed and unsigned integers, overflow |
| 4–5 | Binary32, precision, encodings, text, images, audio and Boolean data |
| 6 | Logic gates, truth tables, half adder, combinational and sequential logic |
| 7–8 | CPU components, registers, instruction cycle, instruction set and pipelining |
| 9–10 | Locality, memory hierarchy, volatility, RAM, SSD, HDD and backups |
| 11 | Device controllers, polling, interrupts, DMA |
| 12 | Latency, throughput, CPU time and energy |
Reference basis: [Nand2Tetris](https://www.nand2tetris.org/) (digital logic and CPU architecture), [Berkeley CS61C](https://cs61c.org/) (representation, architecture and memory), [Unicode Standard](https://www.unicode.org/standard/standard.html), [Python struct documentation](https://docs.python.org/3/library/struct.html) (IEEE binary32 example), [C++ arithmetic operators](https://en.cppreference.com/w/cpp/language/operator_arithmetic.html) (overflow). CPU, I/O and instruction diagrams are simplified conceptual models, not a specific ISA or microarchitecture. CPU time formula assumes average cycles per instruction and a constant clock rate. Cache/memory latency trends are qualitative. Integer wrap example assumes 8-bit unsigned modulo arithmetic; language-specific promotions can change actual expression behaviour. Further organisation, assembly, OS and concurrency topics belong to Y2-08 and Y3-04. Representative executable tests check conversions, binary32, UTF-8, gate arithmetic and CPU-time arithmetic; they do not simulate a processor. Native Windows rendering remains untested. Cloud run 46472852356 succeeded. All 12 rendered pages inspected and all 14 asset hashes independently verified. See [PDF](Computer-Systems-Fundamentals.pdf), [PPTX](Computer-Systems-Fundamentals.pptx), [build evidence](build-evidence.json) and [visual review](visual-review.json).
