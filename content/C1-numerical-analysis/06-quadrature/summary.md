---
title: Summary
---

- The forward difference has the error $O(h)$ and the central difference $O(h^{2})$ (@prop:qdr-central-error). Rounding adds an error of the order $\varepsilon/h$, so the best step is about $u^{1/3}$ for the central difference, which then gives about 10 digits (@prop:qdr-best-step). The complex step subtracts nothing and gives full accuracy (@def:qdr-complex-step).
- A rule $Q_n(f) = \sum_j w_j f(x_j)$ has the degree of exactness $d$ if it is exact for all polynomials of degree at most $d$ (@def:qdr-degree-exactness). With $n$ fixed nodes, the interpolatory rule has degree at least $n - 1$ and weights $\int \omega \ell_j$ (@prop:qdr-interpolatory).
- The closed Newton-Cotes formulas use equispaced nodes (@def:qdr-newton-cotes). From $n = 8$ some weights are negative, so high order rules amplify errors and can diverge.
- The Peano kernel $K(t)$ writes the error of a rule of degree $m$ as $\int K f^{(m + 1)}$ (@thm:qdr-peano). If $K$ keeps one sign, the error is $E(x^{m + 1}) f^{(m + 1)}(\xi)/(m + 1)!$, which gives the exact constants of the trapezoidal and Simpson rules.
- The Euler-Maclaurin formula expands the error of the composite trapezoidal rule in even powers of $h$, with the Bernoulli numbers as coefficients and the derivatives at the ends (@thm:qdr-euler-maclaurin). It explains Romberg's method and the fast convergence for periodic functions over a full period.
- The Gauss rule with $n$ nodes at the zeros of the orthogonal polynomial is exact for degree $2n - 1$ (@thm:qdr-gauss-exact), which is the most possible. Its weights are positive (@prop:qdr-gauss-weights-positive), its error is $f^{(2n)}(\xi)/(2n)! \int \omega \ell^{2}$, where $\ell$ is the monic node polynomial (@thm:qdr-gauss-error), and it converges for every continuous $f$ (@thm:qdr-gauss-convergence). The nodes and weights are the eigenvalues and eigenvector entries of the Jacobi matrix (@prop:qdr-golub-welsch).
- Clenshaw-Curtis quadrature integrates the Chebyshev interpolant with one FFT (@def:qdr-clenshaw-curtis). Its weights are positive (@prop:qdr-clenshaw-curtis-weights), and it is nearly as accurate as Gauss for most functions.
- Adaptive quadrature estimates the error on each subinterval from two rules and divides only where the estimate is too large (@def:qdr-adaptive, @alg:qdr-adaptive-simpson). The estimate can be wrong, and no rule that uses finitely many values is safe against a narrow spike. In $d$ dimensions product rules need $m^{d}$ values.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Q_{n}(f)$ | a quadrature rule with $n$ values of $f$ | @sec:qdr-interpolatory |
| $K(t)$ | the Peano kernel of the error of a rule | @sec:qdr-peano |
| $B_{k}$ | the Bernoulli number $B_k(0)$ | @sec:qdr-euler-maclaurin |
| $B_{k}(x)$ | the Bernoulli polynomial of degree $k$ | @sec:qdr-euler-maclaurin |
