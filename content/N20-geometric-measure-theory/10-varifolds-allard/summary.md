---
title: Summary
---

- A varifold is a Radon measure on pairs of a point and a plane (@def:vrfd-varifold). A surface with multiplicities gives a rectifiable varifold, and limits can have several directions at a point (@ex:vrfd-zigzag).
- The first variation $\int \operatorname{div}_S X \, dV$ is the derivative of the mass (@thm:vrfd-first-variation). For a smooth surface it is $- \int \vec H \cdot X$ plus a term at the boundary (@prop:vrfd-smooth).
- For $|\vec H| \le \Lambda$ the function $e^{\Lambda r} r^{-m} \lVert V \rVert(B(x, r))$ does not decrease (@thm:vrfd-monotonicity). So the density exists and is upper semicontinuous (@cor:vrfd-density).
- Bounded masses give a convergent subsequence, and bounds for the mean curvature pass to the limit (@thm:vrfd-compactness).
- The height bounds the tilt (@lem:vrfd-caccioppoli). A nearly flat integral varifold is a Lipschitz graph up to a set of measure $C E$ (@lem:vrfd-lipschitz-approximation).
- The graph is nearly harmonic, so the excess falls by the factor $\theta^{2\alpha}$ (@thm:vrfd-decay). Repeated at every point, this gives a graph of class $C^{1,\alpha}$ (@thm:vrfd-allard).
- Regular points are open and dense (@cor:vrfd-dense), but the singular set can have positive measure (@ex:vrfd-big-singular).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbf{G}(n, m)$, $P_S$ | the space of the $m$-dimensional linear subspaces of $\mathbb{R}^n$, and the orthogonal projection onto $S$ | @sec:vrfd-varifolds |
| $\lVert V \rVert$ | the weight of a varifold $V$ | @sec:vrfd-varifolds |
| $\mathbf{v}(M, \theta)$ | the varifold of a set $M$ with the multiplicity $\theta$ | @sec:vrfd-varifolds |
| $\operatorname{div}_S X$ | the divergence of the field $X$ along the plane $S$ | @sec:vrfd-first-variation |
| $\delta V$ | the first variation of $V$ | @sec:vrfd-first-variation |
| $\vec{H}$ | the generalized mean curvature | @sec:vrfd-first-variation |
| $E(x, r, T)$ | the tilt excess in $B(x, r)$ for the plane $T$ | @sec:vrfd-excess |
