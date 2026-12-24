---
title: Summary
---

- The open ball $B(\mathbf{a}, r)$ is the set of the points at distance less than $r$ from $\mathbf{a}$. A set is open if it contains a ball around each of its points. A closed set is a set whose complement is open (@def:open-set, @def:closed-set).
- Unions of open sets and finite intersections of open sets are open sets. Intersections and finite unions of closed sets are closed sets (@prop:top-unions-intersections).
- The interior $\operatorname{int} A$ is the largest open set inside $A$, the closure $\overline{A}$ is the smallest closed set that contains $A$, and the boundary is $\partial A = \overline{A} \setminus \operatorname{int} A$ (@prop:top-interior-closure).
- A sequence in $\mathbb{R}^n$ converges if and only if each coordinate converges (@prop:coordinatewise-convergence). A set is closed if and only if it contains the limits of its convergent sequences (@prop:top-closed-sequences), and each Cauchy sequence converges (@prop:top-cauchy-complete).
- Each bounded sequence in $\mathbb{R}^n$ has a convergent subsequence (@thm:bolzano-weierstrass-rn). A set is compact if each sequence in it has a subsequence that converges in the set, and the compact sets are the closed bounded sets (@thm:heine-borel).
- We define limits and continuity with norms as in N1. Sums, products, quotients and compositions of continuous functions are continuous (@prop:top-continuity-rules). A limit must hold along all paths to the point, not only along lines (@ex:top-limit-along-lines).
- Preimages of open sets under continuous maps are open, and the same holds for closed sets (@prop:top-preimages). So sets such as $\{g < c\}$ are open, and the level sets $\{g = c\}$ of a continuous $g$ are closed sets.
- A continuous function on a compact set that is not empty has a largest and a smallest value (@thm:extreme-value-rn), and it is uniformly continuous (@thm:uniform-continuity-rn).
- A set is path-connected if a path in the set joins each two of its points. Each convex set has this property, and a continuous function on a path-connected set takes each value between two of its values (@prop:path-connected-ivt).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $B(\mathbf{a}, r)$ | the open ball of radius $r$ around a point $\mathbf{a}$ of $\mathbb{R}^n$ | @sec:top-open-sets |
| $\overline{B}(\mathbf{a}, r)$ | the closed ball of radius $r$ around a point $\mathbf{a}$ of $\mathbb{R}^n$ | @sec:top-open-sets |
| $\operatorname{int} A$ | the interior of a set $A$ of $\mathbb{R}^n$ | @sec:top-open-sets |
| $\overline{A}$ | the closure of a set $A$ of $\mathbb{R}^n$ | @sec:top-open-sets |
| $\partial A$ | the boundary of a set $A$ of $\mathbb{R}^n$ | @sec:top-open-sets |
