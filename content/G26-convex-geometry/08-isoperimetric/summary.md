---
title: Summary
---

- The surface area of a convex body is $S(K) = nV(K[n-1], B)$ (@def:isym-surface-area). It is continuous and monotone, and for a polytope it is the sum of the facet areas. It equals the Minkowski content and, up to the constant $c_{n-1}$, the Hausdorff measure of the boundary (@prop:isym-surface-area).
- The isoperimetric inequality $S(K)^n \ge n^n \kappa_n \operatorname{vol}(K)^{n-1}$ follows from Minkowski's first inequality, and only balls give equality (@thm:isym-isoperimetric). The same bound holds for the Minkowski content of compact sets (@cor:isym-content). The deficit $\delta(K)$ measures the gap (@def:isym-deficit).
- The Steiner symmetral keeps the volume, is monotone, and does not increase the surface area, the diameter or the circumradius (@prop:isym-steiner). A suitable sequence of symmetrizations tends to the ball with the same volume (@thm:isym-convergence), and this gives a second proof of the inequality.
- A compact set of diameter $d$ has at most the volume of a ball of diameter $d$ (@thm:isym-isodiametric). A convex body of mean width $w$ has at most the volume of a ball of diameter $w$ (@thm:isym-urysohn).
- A plane convex body has $L^2 - 4\pi A \ge \pi^2 (R - r)^2$ (@thm:isym-bonnesen). The proof counts the points where circles meet the boundary.
- Among the polytopes with given facet normals, those circumscribed about a ball have the least surface area for their volume (@thm:isym-lindelof).
- For sets of finite volume, the deficit of the perimeter bounds the square of the Fraenkel asymmetry (@thm:isym-stability, stated without proof).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S(K)$ | the surface area $nV(K[n-1], B)$ of a convex body | @sec:isym-surface |
| $c_{n-1}$ | the constant with $\mathcal{H}^{n-1}(\partial K) = c_{n-1} S(K)$ | @sec:isym-surface |
| $B_K$ | the ball with the same volume as $K$ | @sec:isym-theorem |
| $\delta(K)$ | the isoperimetric deficit of $K$ | @sec:isym-theorem |
| $\operatorname{St}_u K$ | the Steiner symmetral of $K$ in the direction $u$ | @sec:isym-steiner |
| $r(K)$, $R(K)$ | the inradius and the circumradius of $K$ | @sec:isym-steiner |
| $\rho(K)$ | the largest norm $\max_{x \in K} \lvert x \rvert$ of a point of $K$ | @sec:isym-steiner |
| $\alpha(E)$ | the Fraenkel asymmetry of a set $E$ | @sec:isym-stability |
| $P(E)$, $\delta_P(E)$ | the perimeter of a set $E$ and its deficit | @sec:isym-stability |
