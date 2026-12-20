---
title: Summary
---

- On a space that is not complete, a family of bounded functionals can be bounded at each point with unbounded norms, as the difference quotients on the polynomials show (@prop:omap-polynomials). On a Banach space the uniform boundedness principle forbids this (@sec:omap-examples).
- Operators converge strongly if they converge at each point (@def:omap-strong-convergence). Between Banach spaces, this holds exactly when the norms are bounded and the operators converge on a dense set (@thm:omap-banach-steinhaus). The Fourier partial sums have the norms $L_n \to \infty$ (@alg:omap-lebesgue). Quadrature rules converge for each continuous function exactly when the sums $\sum_j |w_{n, j}|$ are bounded and the rules converge on polynomials (@prop:omap-quadrature), so the Gauss rules converge and the Newton-Cotes rules do not (@alg:omap-weights). Weakly bounded sets are bounded (@prop:omap-weakly-bounded), and separately continuous bilinear maps on a Banach space are continuous (@prop:omap-bilinear).
- A bounded operator of a Banach space onto a Banach space maps open sets to open sets (@thm:omap-open-mapping). The proof uses Baire for a ball in the closure of $T(B_X)$, and successive approximation to remove the closure.
- A bounded bijection between Banach spaces has a bounded inverse, and a one to one operator with a closed range is bounded below (@thm:omap-bounded-inverse). Two complete norms, one bounded by the other, are equivalent (@prop:omap-equivalent-norms). The Fourier map of $L^1[-\pi, \pi]$ into $c_0$ is one to one and not onto (@prop:omap-fourier-not-onto). Each separable Banach space is a quotient of $\ell^1$ (@prop:omap-quotient-ell1).
- An operator with a domain is closed if its graph is closed (@def:omap-closed-operator). A closed operator defined on all of a Banach space is bounded (@thm:omap-closed-graph). The derivative on $C^1[0, 1]$ is closed and not bounded (@prop:omap-derivative-closed). A symmetric operator defined on all of a Hilbert space is bounded (@thm:omap-hellinger-toeplitz).
- A projection with a closed range and a closed kernel is bounded, so a closed subspace is complemented exactly when it is the range of a bounded projection (@thm:omap-complemented). Each closed subspace of a Hilbert space is complemented, and $c_0$ is not complemented in $\ell^\infty$ (@sec:omap-complemented).
- In the inverse function theorem a bijective derivative is enough (@cor:omap-inverse-function). For $u + V(u^2) = g$ on $C[0, 1]$ each derivative is a bijection, and Newton's method converges quadratically (@alg:omap-newton).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $B_X$ | the open unit ball of $X$ | @sec:omap-open-mapping |
| $L_n$ | the Lebesgue constant, the norm of the $n$th Fourier partial sum | @sec:omap-banach-steinhaus |
| $C_{2\pi}$ | the continuous functions on $[-\pi, \pi]$ with $f(-\pi) = f(\pi)$ | @sec:omap-banach-steinhaus |
| $\operatorname{dom} T$ | the domain of an operator $T$ | @sec:omap-closed-graph |
| $\Gamma_T$ | the graph of $T$ in $X \times Y$ | @sec:omap-closed-graph |
