---
title: Summary
---

- The cube $I^n$ has a homeomorphism onto the ball $D^n$ that carries $\partial I^n$ onto $S^{n-1}$. So each map of $I^n$ into itself has a fixed point (@lem:eucd-cube-ball).
- If $L_i$ is a partition between the opposite faces $A_i$ and $B_i$ of $I^n$ for $i = 1, \dots, n$, then $L_1 \cap \dots \cap L_n \ne \varnothing$. The proof pushes each point along the $i$-th axis by its distance to $L_i$ and takes a fixed point (@thm:eucd-faces).
- Lebesgue's bricks cover $\mathbb{R}^n$ with order exactly $n$ (@lem:eucd-bricks, @exr:eucd-brick-order).
- For $X = I^n$, $\mathbb{R}^n$ and $S^n$ we have $\operatorname{ind} X = \operatorname{Ind} X = \dim X = n$. A polyhedron whose largest simplices have $n + 1$ vertices has dimension $n$. Hence $\mathbb{R}^n$ and $\mathbb{R}^m$ are not homeomorphic for $n \ne m$ (@thm:eucd-fundamental, @cor:eucd-invariance).
- A finite closed cover of $I^n$ in which no member meets two opposite faces has a point in $n + 1$ members. The proof reads the cover as a KKM labelling of a simplex (@thm:eucd-lebesgue, @cor:eucd-small-covers).
- A subset of $\mathbb{R}^n$, $I^n$ or $S^n$ has dimension $n$ exactly when it has interior points. The proof pushes a set with empty interior off all rational points (@prop:eucd-interior, @cor:eucd-interior-sphere).
- Each compactum of dimension $n \ge 1$ contains an $n$-dimensional Cantor-manifold, a compactum that no closed set of dimension at most $n - 2$ separates. The cube is one (@def:eucd-cantor-manifold, @thm:eucd-cantor-manifold, @prop:eucd-cube-cantor).
- A set of dimension at most $0$ does not cut a region of the plane, even when it is not closed. Mazurkiewicz's theorem says the same for dimension $n - 2$ in $\mathbb{R}^n$ (@prop:eucd-plane-cuts, @rem:eucd-mazurkiewicz).
- The Hilbert cube is strongly infinite-dimensional, with its pairs of faces. So it is not a countable union of finite-dimensional subspaces (@prop:eucd-q-strongly, @thm:eucd-hilbert-cube).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I^n$ | the cube $[0, 1]^n$ with the Euclidean metric | @sec:eucd-faces |
| $A_i, B_i$ | the opposite faces $x_i = 0$ and $x_i = 1$ of $I^n$, or $s_i = 0$ and $s_i = 1$ of $Q$ | @sec:eucd-faces |
| $D^n$ | the closed unit ball of $\mathbb{R}^n$ | @sec:eucd-faces |
| $\partial I^n$ | the boundary of the cube, the union of its faces | @sec:eucd-faces |
| $\lVert y \rVert_\infty$ | the largest of the numbers $\lvert y_i \rvert$ | @sec:eucd-faces |
| $B_k$ | the brick of $k \in \mathbb{Z}^n$ | @sec:eucd-fundamental |
| $s_i(k)$ | the shift of the $i$-th side of the brick $B_k$ | @sec:eucd-fundamental |
| $\psi$ | the map of $\Delta^n$ onto $I^n$ in the proof of Lebesgue's theorem | @sec:eucd-lebesgue |
| $\Delta_0$ | the part of $\Delta^n$ where $t_0$ is the largest coordinate | @sec:eucd-lebesgue |
| $\mathbb{P}$ | the set of the irrational numbers | @sec:eucd-interior |
| $\mathbb{Q}^n$ | the points of $\mathbb{R}^n$ with all coordinates rational | @sec:eucd-interior |
| $I_n$ | the copy of $I^n$ in $Q$ where $s_j = 0$ for $j > n$ | @sec:eucd-infinite |
| $\iota_n$ | the homeomorphism of $I^n$ onto $I_n$ | @sec:eucd-infinite |
| $Q_f$ | the points of $Q$ with finitely many nonzero coordinates | @sec:eucd-infinite |
