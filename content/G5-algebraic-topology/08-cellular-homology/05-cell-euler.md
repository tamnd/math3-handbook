---
title: The Euler characteristic
---

The icosahedron and the sphere with two cells gave the same number $2$ in @sec:cell-examples. Cellular homology explains why, and it shows that no other cell structure on the sphere can give another number.

::: definition def:cell-euler (Euler characteristic of a CW complex)
Let $X$ be a finite CW complex with $c_k$ cells of dimension $k$. The **Euler characteristic of a CW complex** $X$ is the integer
$$ \chi(X) = \sum_{k \ge 0} (-1)^k c_k = c_0 - c_1 + c_2 - \cdots . $$
:::

::: lean def:cell-euler
:::

As defined, $\chi(X)$ depends on the cells. The next theorem shows that it depends only on the homology of $X$, hence only on its homotopy type. This is the promise of G3, Section 10.4, where the number $V - E + F$ of a triangulated surface was shown to be the same for all triangulations by curvature, for smooth surfaces only.

::: theorem thm:cell-euler-invariance (The Euler characteristic is a homotopy invariant) {lean="none: the proof needs cellular homology, which Mathlib does not have"}
Let $X$ be a finite CW complex. Then
$$ \chi(X) = \sum_{k \ge 0} (-1)^k b_k(X) , $$ {#eq:cell-euler-betti}
where $b_k(X)$ is the Betti number of @def:shom-betti. So two finite CW complexes of the same homotopy type have the same Euler characteristic, whatever their cells are.
:::

::: proof
Let $N$ be the dimension of $X$, and let $D_k$ be the integer matrix of $d_k$ in the basis of the cells, with $c_{k-1}$ rows and $c_k$ columns. View $D_k$ as a linear map $\mathbb{Q}^{c_k} \to \mathbb{Q}^{c_{k-1}}$, with the rank $r_k$ and the nullity $z_k = \dim \ker D_k$. Put $r_0 = r_{N+1} = 0$. By rank and nullity, $c_k = z_k + r_k$ for each $k$.

The rank $r_k$ is also the number of invariant factors of $D_k$, since the Smith normal form is reached by invertible row and column operations. So @thm:shom-snf-homology and @thm:cell-cellular-singular give $b_k(X) = c_k - r_k - r_{k+1} = z_k - r_{k+1}$. Hence
$$ \sum_k (-1)^k c_k = \sum_k (-1)^k (b_k + r_{k+1} + r_k) = \sum_k (-1)^k b_k + \sum_k (-1)^k (r_k + r_{k+1}) . $$
In the last sum each $r_k$ with $1 \le k \le N$ appears twice, with the signs $(-1)^k$ and $(-1)^{k-1}$, so the sum is $0$. Homotopy equivalent spaces have isomorphic homology (@thm:shom-homotopy-invariance), so the right side of @eq:cell-euler-betti depends only on the homotopy type.
:::

The same computation is @prop:shom-euler for any finite free chain complex. Over a field it is the statement of @exr:quo-alternating-proof, applied to the exact sequences $0 \to \ker D_k \to \mathbb{Q}^{c_k} \to \operatorname{im} D_k \to 0$. The step $c_k = z_k + r_k$ is the one that @exr:cell-lean-rank-nullity checks in Lean.

::: algorithm alg:cell-euler (Euler characteristic two ways)
1. input: the numbers $c_0, \ldots, c_N$ of cells and the boundary matrices $D_1, \ldots, D_N$ of a finite CW complex
2. let $\chi_1 = \sum_k (-1)^k c_k$
3. find the Betti numbers $b_k$ by @alg:shom-homology, and let $\chi_2 = \sum_k (-1)^k b_k$
4. return $\chi_1$ and $\chi_2$; by @thm:cell-euler-invariance they are equal
:::

The functions `EulerCells` and `EulerBetti` of the package `cellular` compute $\chi_1$ and $\chi_2$. For $\mathbb{R}P^n$ the cells give $1 - 1 + 1 - \cdots \pm 1$, which is $1$ for $n$ even and $0$ for $n$ odd. The Betti numbers of @prop:cell-rpn give the same: $b_0 = 1$, and $b_n = 1$ for $n$ odd. For $\mathbb{C}P^n$ both give $n + 1$. The surfaces of @prop:cell-surfaces give $\chi(S^2) = 2$, $\chi(M_g) = 1 - 2 g + 1 = 2 - 2 g$ and $\chi(N_h) = 2 - h$. The torus $T^n$ with $n \ge 1$ gives $\sum_k (-1)^k \binom{n}{k} = 0$.

## Polyhedra

A convex polyhedron $P$ in $\mathbb{R}^3$ has $V$ vertices, $E$ edges and $F$ faces. Choose a point $o$ inside $P$. Each ray from $o$ meets the boundary $\partial P$ in exactly one point, by convexity, and this gives a homeomorphism from $\partial P$ onto the unit sphere round $o$. The vertices, the open edges and the open faces are the cells of a CW structure on $\partial P$. Each face is a convex polygon, a closed disc whose boundary is a cycle of edges.

::: corollary cor:cell-euler-polyhedra (Euler's formula) {lean="none: the proof needs the invariance of the Euler characteristic, which this library has not stated yet"}
For a convex polyhedron with $V$ vertices, $E$ edges and $F$ faces, $V - E + F = 2$.
:::

::: proof
The cells of $\partial P$ give $\chi(\partial P) = V - E + F$. By @thm:cell-euler-invariance this equals $\chi$ of the structure on $S^2$ with one point and one $2$-cell, which is $1 + 1 = 2$.
:::

@fig:cell-polyhedra lists the five Platonic solids. They have $(V, E, F)$ equal to $(4, 6, 4)$, $(8, 12, 6)$, $(6, 12, 8)$, $(20, 30, 12)$ and $(12, 30, 20)$, and each gives $2$. Euler stated the formula in 1758 for all convex polyhedra. The convexity matters only through the homeomorphism with $S^2$. A polyhedral torus, such as a picture frame built from square tubes, has $V - E + F = 0 = \chi(T^2)$.

::: figure fig:cell-polyhedra {fig=g5-cell-polyhedra width=1}
The five Platonic solids with their numbers of vertices, edges and faces. Tetrahedron $4 - 6 + 4$, cube $8 - 12 + 6$, octahedron $6 - 12 + 8$, dodecahedron $20 - 30 + 12$, icosahedron $12 - 30 + 20$. Each alternating sum is $2$, the Euler characteristic of the sphere.
:::

The same argument works in each dimension. The boundary of a convex polytope of dimension $d$ is homeomorphic to $S^{d-1}$, and its faces of dimension $k < d$ are the cells. If it has $f_k$ faces of dimension $k$, then
$$ f_0 - f_1 + f_2 - \cdots + (-1)^{d-1} f_{d-1} = \chi(S^{d-1}) = 1 + (-1)^{d-1} . $$ {#eq:cell-euler-poincare}
The $4$-cube has $16$ vertices, $32$ edges, $24$ squares and $8$ cubes on its boundary, and $16 - 32 + 24 - 8 = 0$. Poincaré proved the formula @eq:cell-euler-betti for his complexes [@poincare1895; @poincare1899b], and @eq:cell-euler-poincare was among its first applications. @exr:cell-compute-polytopes checks it on more examples.

## Coverings

A covering of a finite complex with $k$ sheets lifts each cell $k$ times. So it multiplies every count $c_n$ by $k$.

::: proposition prop:cell-covering-euler (Euler characteristic of a covering) {lean="none: this library has not stated it yet"}
Let $X$ be a connected finite CW complex, and let $p \colon \tilde{X} \to X$ be a covering map with $k$ sheets, $1 \le k < \infty$. Then $\tilde{X}$ is a finite CW complex with $k c_n$ cells of dimension $n$, where $c_n$ is the number of $n$-cells of $X$. Hence $\chi(\tilde{X}) = k \, \chi(X)$.
:::

::: proof
Let $\Phi_\alpha \colon D^n \to X$ be a characteristic map. The disc $D^n$ is simply connected and locally path connected. So for each of the $k$ points $\tilde{x}$ over $\Phi_\alpha(0)$ there is exactly one lift $\tilde{\Phi}$ of $\Phi_\alpha$ with $\tilde{\Phi}(0) = \tilde{x}$ (@cor:covr-simply-connected-lift). Two of these lifts that agree at one point are equal, by the uniqueness in @thm:covr-lifting-criterion, so their images of the open disc are disjoint. Each point $\tilde{y}$ over the open cell $e_\alpha$ lies in one of these images. Indeed, if $p(\tilde{y}) = \Phi_\alpha(u)$, the lift with $\tilde{\Phi}(u) = \tilde{y}$ is one of the $k$ lifts. On the open disc each lift is injective, since $\Phi_\alpha$ is.

So $\tilde{X}$ is the disjoint union of the $k c_n$ open cells $\tilde{\Phi}(\operatorname{int} D^n)$. Put $\tilde{X}^n = p^{-1}(X^n)$. Each lift maps $S^{n-1}$ into $\tilde{X}^{n-1}$, since $\Phi_\alpha$ maps it into $X^{n-1}$. The space $X$ is compact Hausdorff (@prop:cw-finite-hausdorff). A covering space of a Hausdorff space is Hausdorff, and $\tilde{X}^n$ is a finite union of the compact images $\tilde{\Phi}(D^m)$ with $m \le n$. So @lem:cw-recognize shows that $\tilde{X}^n$ comes from $\tilde{X}^{n-1}$ by attaching the lifted cells along their restrictions to $S^{n-1}$. The complex is finite, so condition 3 of @def:cw-complex holds. The count of cells gives $\chi(\tilde{X}) = \sum_n (-1)^n k c_n = k \, \chi(X)$.
:::

@fig:cell-covering shows a double covering $M_3 \to M_2$. Put $M_3$ in space with a rotation $\rho$ by $\pi$ about an axis through its middle hole, which meets the surface in no point. The orbit space is $M_2$. The covering multiplies the Euler characteristic $-2$ of $M_2$ by $2$, to $-4 = \chi(M_3)$. In general $\chi(\tilde{X}) = k \chi(X)$ forces $2 - 2 \tilde{g} = k (2 - 2 g)$ for a covering $M_{\tilde{g}} \to M_g$. So $\tilde{g} = k (g - 1) + 1$, and a surface $M_{\tilde{g}}$ covers the torus only when $\tilde{g} = 1$. The sphere covers no surface $M_g$ or $N_h$ other than itself and $N_1 = \mathbb{R}P^2$, since $2 = k \chi(X)$ forces $k \le 2$.

::: figure fig:cell-covering {fig=g5-cell-covering width=0.9}
A double covering of the surface $M_2$ of genus $2$ by the surface $M_3$ of genus $3$. The rotation by $\pi$ about the vertical axis through the middle hole of $M_3$ has no fixed point on the surface. It swaps the two outer handles and maps the middle handle to itself. Each cell of $M_2$ has two lifts, and $\chi(M_3) = -4 = 2 \chi(M_2)$.
:::

The proposition gives the rank of a subgroup of a free group once more. Let $X$ be the bouquet of $n$ circles, with one vertex and $n$ edges, so $\chi(X) = 1 - n$ and $\pi_1(X) = F_n$. A subgroup $H$ of index $k$ belongs to a connected covering $\tilde{X} \to X$ with $k$ sheets (@thm:covr-classification, @prop:covr-sheets). The cover is a connected graph, its Schreier graph (@prop:covr-schreier). By @prop:cw-graph-bouquet it has the homotopy type of a bouquet of $1 - \chi(\tilde{X})$ circles: the edges outside a maximal tree, which has $c_0 - 1$ edges. So $H \cong \pi_1(\tilde{X})$ is free of rank
$$ 1 - \chi(\tilde{X}) = 1 - k (1 - n) = k (n - 1) + 1 , $$
the formula of @prop:pres-schreier-index. For $n = 2$ and $k = 2$ the rank is $3$: a subgroup of index $2$ in $F_2$ is free on three elements.

::: check chk:cell-euler
1. Find $\chi$ of $S^1 \times S^1 \times S^2$ from the cells and from the Betti numbers.
2. A soccer ball is sewn from pentagons and hexagons, with three faces at each vertex. Use $V - E + F = 2$ to show that it has $12$ pentagons.
3. Can the Klein bottle $N_2$ cover $\mathbb{R}P^2$? Can $N_3$ cover $N_2$?
:::
