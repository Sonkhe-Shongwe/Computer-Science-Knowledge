# Y1-06 | Mathematics and Statistics
Status: QA accepted under D14. RC2 approved visual framework; 13 slides.
## Coverage and reference basis
| Slides | Coverage |
|---|---|
| 1–2 | Vectors, magnitude, dot products, matrix dimensions, multiplication and linear transformations |
| 3–5 | Derivatives, integration, gradients, learning rate and optimisation |
| 6 | Floating-point precision, cancellation and exact decimal arithmetic |
| 7 | Descriptive statistics, centre, range, variance and standard deviation |
| 8–9 | Probability, conditional events, independence and common distributions |
| 10–12 | Sampling, selection bias, confidence intervals, uncertainty and hypothesis testing |
| 13 | Pearson correlation, regression, residuals and causality |
Reference basis: [MIT OpenCourseWare Linear Algebra (18.06)](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/), [OpenStax Calculus Volume 1](https://openstax.org/details/books/calculus-volume-1), [OpenStax Calculus Volume 3](https://openstax.org/details/books/calculus-volume-3), [OpenStax Introductory Statistics 2e](https://openstax.org/details/books/introductory-statistics-2e), [Python floating-point tutorial](https://docs.python.org/3/tutorial/floatingpoint.html). Examples and diagrams are original illustrations. The 95% confidence interval example uses a normal approximation with a suitable standard error; small-sample mean intervals with estimated variance generally use a t critical value under the relevant assumptions. Distribution models require assumptions, including constant event rate and independent increments for a homogeneous Poisson process. The historical v1 regression line was schematic; v2 computes the ordinary least-squares line. Derivative and integral diagrams are schematic. The descriptive variance uses population denominator n. A p-value depends on a specified null model and extremeness criterion. Tests check representative arithmetic rather than prove universal theorems. More advanced ML evaluation and statistical modelling belong to Y3-08 and Y3-10.
Native Windows PowerPoint rendering untested. Final acceptance requires published hashes, structural and text checks, and full-page visual review.

## Versioned correction
V1 run 46474977125 succeeded; all 13 pages inspected and 15/15 asset hashes independently verified. Slide 3 graph label collisions and slide 5 takeaway overflow require correction. V2 source preserves v1, moves the graph labels, shortens the takeaway, aligns the matrix rows and clarifies statistical assumptions. V2 regression line uses Python statistics.linear_regression (ordinary least squares), unlike the historical schematic v1 trend. See [v1 visual review](visual-review.json). V2 passed all 15 read-back hash checks and all 13 visual checks (eight changed, five byte-identical). [PDF](Mathematics-and-Statistics-v2.pdf) | [PPTX](Mathematics-and-Statistics-v2.pptx) | [Build](build-evidence-v2.json) | [Review](visual-review-v2.json).
