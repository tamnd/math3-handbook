---
title: Summary
---

- The sphere, the torus, the projective plane and the rotation group each need more than one chart. Where two charts overlap, the transition map $\varphi_\beta \circ \varphi_\alpha^{-1}$ compares them. For the two stereographic charts of $S^2$ it is the inversion $\mathbf{u} \mapsto \mathbf{u}/\lVert \mathbf{u} \rVert^2$, with the Jacobian determinant $-1/\lVert \mathbf{u} \rVert^4$ (@prop:smf-stereographic-transition).
- Two charts are smoothly compatible when both transition maps are smooth. A smooth atlas is a family of compatible charts that cover a topological manifold. Each smooth atlas lies in exactly one maximal atlas (@thm:smf-maximal-atlas), and a smooth manifold is a topological manifold with a maximal atlas, its smooth structure (@def:smf-smooth-manifold).
- The chart $t \mapsto t^3$ of $\mathbb{R}$ is not compatible with the identity, so it gives a second smooth structure (@prop:smf-cube-root). The line with two origins satisfies every condition but the Hausdorff property (@prop:smf-two-origins).
- The smooth manifold chart lemma builds a manifold from a set and maps with open images, smooth transition maps, a countable cover and a separation condition (@thm:smf-chart-lemma).
- Open subsets, such as $\mathrm{GL}_n(\mathbb{R})$, graphs of smooth maps and products of manifolds are manifolds. The sphere $S^n$ has two stereographic charts and $2n + 2$ graph charts, and they give one smooth structure (@thm:smf-sphere).
- The real projective space $\mathbb{R}P^n$ has the $n + 1$ affine charts, with rational transition maps (@thm:smf-projective). The Grassmannian $\mathrm{Gr}(k, \mathbb{R}^n)$ of the $k$-dimensional subspaces has the charts by graphs of linear maps, and it is a manifold of dimension $k(n - k)$ (@prop:smf-grassmannian-dimension).
- The rotation group $SO(3)$ is the closed ball of radius $\pi$ with opposite boundary points glued, which is $\mathbb{R}P^3$ (@prop:smf-so3-ball). The Cayley charts make it a compact smooth manifold of dimension $3$, and four of them cover it (@thm:smf-so3).
- A manifold with boundary has charts into the closed upper half-space $\mathbb{H}^n$. Its boundary $\partial M$ is a manifold of dimension $n - 1$ without boundary, and its interior is a manifold of dimension $n$ (@thm:smf-boundary-manifold). The closed ball has the boundary $S^{n-1}$, and the square has corners that these charts do not allow.
- Each regular surface of G3 is a smooth $2$-manifold, with its parametrizations as the inverses of charts (@prop:smf-regular-surface).
- By computer, a transition map and its Jacobian can be tested at many points, and the axis and the angle of a rotation, its point of the ball and its Cayley vector can be computed (@alg:smf-transition, @alg:smf-axis-angle).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbb{R}P^n$ | the real projective space of dimension $n$ | @sec:smf-projective |
| $\mathrm{Gr}(k, \mathbb{R}^n)$ | the Grassmannian, the set of the $k$-dimensional subspaces of a vector space, as $\mathrm{Gr}(k, V)$ | @sec:smf-projective |
| $\mathbb{H}^n$ | the closed upper half-space of $\mathbb{R}^n$, the points with $x^n \geq 0$ | @sec:smf-boundary |
| $\partial M$ | the boundary of a manifold with boundary $M$ | @sec:smf-boundary |
| $\operatorname{Int} M$ | the interior of a manifold with boundary $M$ | @sec:smf-boundary |
