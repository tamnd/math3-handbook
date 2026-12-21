---
title: "Link: Weyl's theorem in N10"
---

This section compares Section 4.4 with the ergodic proof of N10. Nothing later depends on it.

## Equidistribution and rotations {#sec:fwrk-n10-link link=N10}

N10 calls a sequence in $[0, 1)$ equidistributed when each interval gets its share of the terms (@def:erg-equidistributed). This is the uniform distribution modulo $1$ of @def:fwrk-uniform-distribution, applied to the fractional parts. N10 states Weyl's criterion with the same three conditions (@thm:erg-weyl). Its proofs that (1) implies (2) and (2) implies (3) are those of @thm:fwrk-weyl-criterion. The step from (3) to (2) uses the density of the trigonometric polynomials, by Stone-Weierstrass in N10 and by Fejér's theorem here.

For the multiples $n\alpha$, N10 bounds the geometric sums @eq:fwrk-geometric in the same way (@eq:erg-rotation-sum). It also views $n\alpha$ as the orbit of $0$ under the rotation $R_\alpha(x) = x + \alpha$ modulo $1$, which for irrational $\alpha$ has only one invariant integral (@thm:erg-rotation). This unique ergodicity gives more: the averages $\frac1N \sum_{n} \varphi(x + n\alpha)$ tend to $\int_0^1 \varphi$ uniformly in the starting point $x$, for every continuous $\varphi$ of period $1$.

N10 also measures how fast the counts approach their limits, by the star discrepancy $D_N^*$ (@alg:erg-discrepancy). For $n\sqrt2$, $n = 1, \dots, 1000$, it is $0.0016944$. The sums in condition (3) of the criterion control it. The inequality of Erdős and Turán bounds $D_N^*$ by a weighted sum of them over $1 \le k \le K$, plus a term of order $1/K$ [@kuipers1974, Chapter 2]. So the geometric sums @eq:fwrk-geometric give rates, which depend on how well $\alpha$ is approximated by fractions.
