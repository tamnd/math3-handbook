---
title: Notes
---

## History

For surfaces the geometry behind the theorem is older than Hadamard. His paper says in a footnote that Jacobi stated that near geodesics on a surface with $K < 0$ do not meet twice. It names von Mangoldt [@vonmangoldt1881] for a proof that on a simply connected surface two geodesics that meet do not meet again. Hadamard [@hadamard1898] studied surfaces with $K < 0$ that need not be simply connected. He proved that each homotopy class of curves between two points contains exactly one geodesic. He also studied closed geodesics and asymptotic ones. Cartan's book [@cartan1928] has a note on the geodesics of spaces with $K \le 0$ of each dimension.

The survey [@bridson1999] reports that Cartan found the fixed point of a compact group, and that he used another centre than the one of the smallest ball. Bruhat and Tits used the smallest ball later. Preissmann [@preissmann1943] studied the groups of closed manifolds with $K < 0$ and proved @thm:chad-preissmann. The extension to solvable groups in @exr:chad-byers is due to Byers [@byers1970], and the exponential growth in @exr:chad-milnor to Milnor [@milnor1968].

For $K \le 0$ the group of a compact manifold can contain $\mathbb{Z}^k$. Gromoll and Wolf [@gromollwolf1971] and Lawson and Yau [@lawsonyau1972] showed that the manifold then contains a flat torus of dimension $k$, as a totally geodesic image. In dimension $2$ this comes from flat strips that fill a plane.

## Where it goes

Chapter 9 compares triangles for $K \ge k$, where the inequalities have the other direction, and it uses rays. Chapter 10 builds manifolds with $K = -1$ as quotients of $\mathbb{H}^n$. Chapter 11 shows that the positive definite matrices of determinant $1$ form a Hadamard manifold. It uses @thm:chad-cartan-fixed-point to find the maximal compact subgroups of $\mathrm{SL}(n, \mathbb{R})$, and it computes the point with the least mean of squared distances.

## Other books

[@docarmo1992, Chapter 7] proves the theorem of Cartan and Hadamard, and Chapter 12 of that book treats the groups of manifolds with $K < 0$. [@petersen2016, Chapter 6] and [@lee2018, Chapter 12] cover both topics. [@bridsonhaefliger1999, Part II] works with metric spaces from the start: Chapter II.2 has the centre of a bounded set, II.6 the axes, II.7 the flat torus theorem, and II.8 the points at infinity.

Mathlib has covering maps as `IsCoveringMap` and the parallelogram law, which is the case of $\mathbb{R}^n$ of @eq:chad-cat0 with $t = \frac{1}{2}$. It does not yet have sectional curvature or the theorem of Cartan and Hadamard [@mathlib2026].
