---
title: Summary
---

- For two nonempty compact sets $A, B \subseteq \mathbb{R}^n$ the sum $A + B$ is compact and $\operatorname{vol}(A + B)^{1/n} \ge \operatorname{vol}(A)^{1/n} + \operatorname{vol}(B)^{1/n}$ (@thm:brmk-compact). The proof starts with two boxes (@lem:brmk-boxes) and cuts unions of boxes by hyperplanes.
- The inequality holds for measurable sets with a measurable sum, and it has a form with weights and a multiplicative form (@cor:brmk-measurable).
- For a convex body $K$ the root $v(s)^{1/(n-1)}$ of the $(n - 1)$-dimensional volume of its sections $K(s)$ is concave (@thm:brmk-sections), so the central section of a symmetric body is the largest (@cor:brmk-symmetric-section).
- Each closed half-space that contains the centroid $c(K)$ holds at least the part $(n/(n + 1))^n > 1/e$ of the volume of $K$ (@thm:brmk-grunbaum).
- For convex bodies with interior points, equality holds in the inequality with weights exactly when $L = \lambda K + x$ with $\lambda > 0$ (@thm:brmk-equality). The proof joins the sections of the two bodies that cut off equal volumes (@lem:brmk-match).
- The first variation $D(K, L)$ of the volume exists and is at least $n \operatorname{vol}(K)^{(n-1)/n} \operatorname{vol}(L)^{1/n}$ (@thm:brmk-first). For $L = B$ this gives a lower bound for the Minkowski content $\mathcal{M}(A)$ of each compact set, with equality for balls (@prop:brmk-content).
- The difference body satisfies $2^n \operatorname{vol}(K) \le \operatorname{vol}(K - K) \le \binom{2n}{n} \operatorname{vol}(K)$ (@thm:brmk-rogers-shephard), and a simplex gives equality on the right.
- If the two sides of the inequality are almost equal, then the bodies are almost homothetic, with the square of the asymmetry bounded by the deficit (@thm:brmk-stability, stated without proof).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{vol}(A)$ | the Lebesgue measure of a measurable set $A \subseteq \mathbb{R}^n$ | @sec:brmk-opening |
| $K(s)$ | the section of a body $K$ at the height $s$ in a fixed direction | @sec:brmk-sections |
| $v(s)$ | the $(n - 1)$-dimensional volume of the section $K(s)$ | @sec:brmk-sections |
| $c(K)$ | the centroid of a body $K$ with interior points | @sec:brmk-sections |
| $D(K, L)$ | the first variation of the volume of $K$ in the direction of $L$ | @sec:brmk-content |
| $\kappa_n$ | the volume of the unit ball $B$ of $\mathbb{R}^n$ | @sec:brmk-content |
| $\mathcal{M}(A)$ | the outer Minkowski content of a compact set $A$ | @sec:brmk-content |
| $K - K$ | the difference body of a convex body $K$ | @sec:brmk-difference |
