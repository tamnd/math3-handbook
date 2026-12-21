---
title: "Link: Weyl's theorem in N10"
---

This section compares Section 4.4 with the proof of Weyl's theorem by ergodic theory in N10. The later chapters do not depend on it.

## Equidistribution and rotations {#sec:fwrk-link-n10 link=N10}

N10 calls a sequence in $[0, 1)$ equidistributed when each interval gets its share of the terms (@def:erg-equidistributed). This is the uniform distribution modulo $1$ of @def:fwrk-uniform-distribution, applied to the fractional parts. N10 states Weyl's criterion with the same three conditions (@thm:erg-weyl). Its proofs that (1) implies (2) and (2) implies (3) are those of @thm:fwrk-weyl-criterion. The step from (3) to (2) uses the density of the trigonometric polynomials, by Stone-Weierstrass in N10 and by Fejér's theorem here.

The difference lies in how N10 reaches the multiples $n\alpha$. It views them as the orbit of $0$ under the rotation $R_\alpha(x) = x + \alpha$ modulo $1$. A continuous map of a compact space has invariant integrals, and N10 proves that for irrational $\alpha$ the rotation has only one, the integral over $[0, 1]$ (@thm:erg-rotation). The key step is the identity $e_k \circ R_\alpha = e^{2\pi i k \alpha} e_k$ for $e_k(x) = e^{2\pi i k x}$, which is the geometric sum @eq:fwrk-geometric in another form. Unique ergodicity then gives more than @thm:fwrk-equidistribution. The averages $\frac1N \sum_{n} \varphi(x + n\alpha)$ tend to $\int_0^1 \varphi$ uniformly in the starting point $x$, for every continuous $\varphi$ of period $1$. The Fourier proof sees one sequence at a time. The ergodic proof sees all starting points at once, and it applies to other maps whose invariant integral is unique.

N10 also asks how fast the counts approach their limits. The star discrepancy $D_N^*$ is the largest error of the counts over the intervals $[0, t)$, and @alg:erg-discrepancy computes it by sorting the points. For $n\sqrt2$, $n = 1, \dots, 1000$, it is $0.0016944$. The count $501$ in $[0, \frac12)$ is one case of this error. The sums in condition (3) of the criterion also control the discrepancy. The inequality of Erdős and Turán bounds $D_N^*$ by a weighted sum of them over $1 \le k \le K$, plus a term of order $1/K$ [@kuipers1974, Chapter 2]. So the geometric sums @eq:fwrk-geometric give rates, which depend on how well $\alpha$ is approximated by fractions.
