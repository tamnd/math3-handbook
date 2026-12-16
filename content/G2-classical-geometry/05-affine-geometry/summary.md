---
title: Summary
---

- An affine space is a set of points with a vector space of translations (@def:afg-affine-space). A sum of points with weights of sum $1$ is a point, and an affine basis gives unique barycentric coordinates (@prop:afg-combination-origin, @thm:afg-barycentric-unique).
- An affine subspace is a point plus a subspace of directions, and it is closed under affine combinations (@def:afg-affine-subspace, @prop:afg-subspace-combinations). Parallel subspaces have nested directions (@def:afg-parallel).
- An affine map is a linear map plus a translation, and the images of an affine basis fix it (@def:afg-affine-map, @thm:afg-maps-basis). $\mathrm{AGL}_n(F) \cong F^n \rtimes \mathrm{GL}_n(F)$ (@prop:afg-semidirect), and affine maps keep the ratios of parallel segments (@prop:afg-ratio-kept).
- A bijection of $\mathbb{R}^n$, $n \ge 2$, that maps lines onto lines is affine (@thm:afg-fundamental), since the only automorphism of $\mathbb{R}$ is the identity (@lem:afg-real-automorphism).
- Three cevians meet or are parallel when the product of the signed ratios is $1$ (@thm:afg-ceva), and three points on the side lines are on one line when it is $-1$ (@thm:afg-menelaus).
- The convex hull is the set of convex combinations (@def:afg-convex-hull), and $n + 1$ points suffice (@thm:afg-caratheodory). Any $n + 2$ points have a Radon partition (@thm:afg-radon), and convex sets that meet $n + 1$ at a time all meet (@thm:afg-helly).
- @alg:afg-hull computes the convex hull of $N$ points of the plane in time proportional to $N \log N$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $(x : y : z)$ | the point with barycentric coordinates proportional to $(x, y, z)$ | @sec:afg-ceva-menelaus |
| $\operatorname{aff} X$ | the affine span of $X$ | @sec:afg-subspaces |
| $S \vee T$ | the join of two affine subspaces | @sec:afg-subspaces |
| $\mathrm{AGL}_n(F)$ | the affine group of $F^n$ | @sec:afg-maps |
| $\operatorname{conv} X$ | the convex hull of $X$ | @sec:afg-convexity |
