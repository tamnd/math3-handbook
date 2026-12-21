---
title: Summary
---

- The icosahedron needs $62$ simplices for $S^2$, and a CW structure needs two cells. Cellular homology has one generator for each cell. For the projective plane and the torus, the boundary of the $2$-cell counts how often its attaching loop runs over each edge (@sec:cell-examples).
- The degree of a map $f \colon S^n \to S^n$ is the integer by which $f_*$ multiplies $H_n(S^n)$. It is multiplicative and a homotopy invariant, it does not change under suspension, and a reflection has degree $-1$ (@def:cell-degree, @thm:cell-degree-properties).
- The antipodal map of $S^n$ has degree $(-1)^{n+1}$, and a map without fixed points is homotopic to it. So $S^n$ has a tangent vector field with no zero exactly when $n$ is odd. The degree is the sum of the local degrees at the points of a finite preimage (@prop:cell-antipodal, @prop:cell-hairy-ball, @def:cell-local-degree, @lem:cell-local-sum).
- The pair $(X^k, X^{k-1})$ has homology only in degree $k$, free on the $k$-cells. The connecting maps of these pairs form the cellular chain complex, and its homology is the singular homology of $X$ (@lem:cell-skeleta, @def:cell-cellular-complex, @thm:cell-cellular-singular).
- The coefficient of the cell $e_\beta$ in $d_k(e_\alpha)$ is the degree of the attaching map of $e_\alpha$ followed by the collapse onto the sphere $X^{k-1} / (X^{k-1} \setminus e_\beta)$ (@thm:cell-boundary-formula).
- The cellular boundary of $\mathbb{R}P^n$ is $0$ and $\pm 2$ in turn, so $H_k(\mathbb{R}P^n)$ is $\mathbb{Z}/2$ for odd $k < n$. All boundaries of $\mathbb{C}P^n$ are $0$. A closed surface gets its homology from the twisted letters of its word (@prop:cell-rpn, @prop:cell-cpn, @alg:cell-projective, @prop:cell-surfaces).
- The Euler characteristic of a finite CW complex is the alternating sum of the numbers of cells. It equals the alternating sum of the Betti numbers, so it does not depend on the cells, and it gives Euler's $V - E + F = 2$ (@def:cell-euler, @thm:cell-euler-invariance, @alg:cell-euler, @cor:cell-euler-polyhedra).
- A covering with $k$ sheets of a finite CW complex multiplies the Euler characteristic by $k$. This restricts the coverings among surfaces and gives the rank of the subgroups of finite index of a free group (@prop:cell-covering-euler).
- Each map of CW complexes is homotopic to a cellular map, which sends each skeleton into the skeleton of the same dimension. So each map $S^k \to S^n$ with $k < n$ is homotopic to a constant (@def:cell-cellular-map, @thm:cell-approximation, @cor:cell-spheres-homotopy).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\deg(f)$ | the degree of a map $f$ of spheres or of closed oriented surfaces, the integer with $f_*[X] = \deg(f) [Y]$ | @sec:cell-degree |
| $\deg f \vert_x$ | the local degree of a map $f$ at an isolated point $x$ of the preimage of a point | @sec:cell-degree |
| $C^{\mathrm{CW}}_n(X)$ | the group of cellular $n$-chains of a CW complex $X$, $H_n(X^n, X^{n-1})$ | @sec:cell-cellular |
| $H^{\mathrm{CW}}_n(X)$ | the $n$-th cellular homology of a CW complex $X$ | @sec:cell-cellular |
| $\chi(X)$ | the Euler characteristic of a finite CW complex, the alternating sum of the numbers of cells | @sec:cell-euler |
