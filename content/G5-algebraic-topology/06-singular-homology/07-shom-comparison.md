---
title: Simplicial and singular
---

We now have two homology theories. Simplicial homology is finite and computable, but it depends on a Delta complex. Singular homology depends only on the space, but its chains are uncountable. This section maps the first to the second, states that the map is an isomorphism, and draws the consequences: the Betti numbers and the Euler characteristic are invariants of the space.

## The comparison map

Let $X$ be a Delta complex with the space $|X|$. Each $n$-simplex $x$ has its characteristic map $\sigma_x \colon \Delta^n \to |X|$, a singular simplex of $|X|$. Define $\theta \colon C^\Delta_n(X) \to C_n(|X|)$ on the basis by $\theta(x) = \sigma_x$.

::: lemma lem:shom-comparison-chain-map (The comparison map is a chain map) {lean="none: the statement uses the space of a Delta complex, which this library has not defined yet"}
For each $n$-simplex $x$ and each $i$, $\sigma_x \circ \delta_i = \sigma_{d_i x}$. So $\theta$ is a chain map, and it induces homomorphisms $\theta_* \colon H^\Delta_n(X) \to H_n(|X|)$.
:::

::: proof
For $t \in \Delta^{n-1}$, the relation of @def:shom-delta-complex gives $\sigma_x(\delta_i t) = [x, \delta_i t] = [d_i x, t] = \sigma_{d_i x}(t)$. So
$$ \partial \theta(x) = \sum_i (-1)^i \sigma_x \circ \delta_i = \sum_i (-1)^i \sigma_{d_i x} = \theta(\partial x) , $$
and @prop:shom-chain-map-homology gives $\theta_*$.
:::

::: theorem thm:shom-simplicial-singular (Simplicial and singular homology agree) {lean="none: the statement uses the space of a Delta complex, which this library has not defined yet"}
For each Delta complex $X$ and each $n$, the map $\theta_* \colon H^\Delta_n(X) \to H_n(|X|)$ is an isomorphism.
:::

Section 7.3 proves the theorem. The proof needs the long exact sequence of a pair and excision, which compare the homology of $|X|$ with that of its skeleta. Its first case is visible now. For $n = 0$, the vertices of $X$ that are joined by a chain of edges have the same class in $H^\Delta_0(X)$, and these classes are the path components of $|X|$. So $H^\Delta_0(X) \cong H_0(|X|)$ by @thm:shom-h0. For $n = 1$ and a connected $X$, @thm:shom-hurewicz and @prop:cw-presentation give $H_1(|X|)$ from the $2$-skeleton, and the Smith normal form gives the same group from the simplicial boundaries.

## Consequences

With the theorem we can read singular homology from any Delta complex structure. From @ex:shom-tetrahedron, @prop:shom-torus, @prop:shom-rp2 and @prop:shom-klein,
$$ H_n(S^2) \cong \mathbb{Z}, 0, \mathbb{Z} , \qquad H_n(T^2) \cong \mathbb{Z}, \mathbb{Z}^2, \mathbb{Z} , $$
$$ H_n(\mathbb{R}P^2) \cong \mathbb{Z}, \mathbb{Z}/2, 0 , \qquad H_n(K) \cong \mathbb{Z}, \mathbb{Z} \oplus \mathbb{Z}/2, 0 $$
for $n = 0, 1, 2$, and $H_n = 0$ for $n \ge 3$. In particular $S^2$ is not contractible, since $H_2(S^2) \ne 0$, and $S^2$, $T^2$, $\mathbb{R}P^2$ and $K$ have four different homotopy types. Chapter 3 found the same from $\pi_1$, but here the groups are abelian and come from matrices.

Three more consequences follow at once. First, two Delta complexes with homeomorphic spaces have isomorphic simplicial homology, since both are the singular homology of the space. The $7$-vertex torus of @fig:shom-snf and the torus with one vertex give the same groups, as the program found. Second, if $X$ has no simplices of dimension above $d$, then $H_n(|X|) = 0$ for $n > d$, since $C^\Delta_n(X) = 0$. Third, if $X$ is finite, all groups $H_n(|X|)$ are finitely generated. The definition of singular homology does not show any of these facts.

## Betti numbers

::: definition def:shom-betti (Betti number)
Let $X$ be a space whose homology groups are finitely generated. The **Betti number of a space** $X$ in degree $n$ is the rank $b_n(X)$ of $H_n(X)$ (@def:fab-rank). The invariant factors of the torsion subgroup of $H_n(X)$ are its torsion coefficients.
:::

::: lean def:shom-betti
:::

By @thm:fab-structure, $H_n(X) \cong \mathbb{Z}^{b_n(X)} \oplus \mathbb{Z}/d_1 \oplus \cdots \oplus \mathbb{Z}/d_k$, with the torsion coefficients $d_1 \mid d_2 \mid \cdots \mid d_k$ larger than $1$. These numbers determine the group. The Betti number $b_n$ is also the dimension of the vector space $H_n(X) \otimes \mathbb{Q}$, and @thm:shom-snf-homology gives $b_n = c_n - r_n - r_{n+1}$ for a finite complex.

::: proposition prop:shom-euler (The Euler characteristic) {lean="none: this library has not stated it yet"}
Let $C$ be a chain complex with $C_n = \mathbb{Z}^{c_n}$, and $c_n = 0$ for $n < 0$ and $n > N$. Then
$$ \sum_{n=0}^{N} (-1)^n c_n = \sum_{n=0}^{N} (-1)^n \operatorname{rank} H_n(C) . $$
:::

::: proof
By @thm:shom-snf-homology, $\operatorname{rank} H_n(C) = c_n - r_n - r_{n+1}$, with $r_0 = r_{N+1} = 0$. In the alternating sum of $r_n + r_{n+1}$ each $r_n$ with $1 \le n \le N$ occurs twice, with the signs $(-1)^n$ and $(-1)^{n-1}$. So it cancels, and the sum of $(-1)^n (r_n + r_{n+1})$ is $0$.
:::

For a finite Delta complex $X$, the number $\chi(X) = \sum_n (-1)^n c_n$, with $c_n$ the number of $n$-simplices, is the Euler characteristic. By @prop:shom-euler and @thm:shom-simplicial-singular,
$$ \chi(X) = \sum_n (-1)^n b_n(|X|) , $$ {#eq:shom-euler}
which depends only on the space $|X|$. This is the reason for Euler's count of @sec:shom-examples. Each triangulation of the sphere has $V - E + F = b_0 - b_1 + b_2 = 1 - 0 + 1 = 2$. Each triangulation of the torus has $V - E + F = 1 - 2 + 1 = 0$. The same holds for each finite CW complex with $c_n$ cells of dimension $n$, which Chapter 8 proves with cellular homology. For a word of a polygon, @eq:shom-euler explains the number $\chi(w)$ of Chapter 5.

## The surfaces

The Euler characteristic gives $b_2$ of each closed surface. Put a new vertex at the centre of the polygon of $M_g$, with $4 g$ sides, and join it to the corners. This cuts the polygon into $4 g$ triangles, and with the centre last in each triangle we get a Delta complex. It has $2$ vertices, $2 g + 4 g$ edges and $4 g$ triangles, so $\chi = 2 - 2 g$. With $b_0 = 1$ and $b_1 = 2 g$ from @cor:shom-h1-examples, @eq:shom-euler gives $b_2(M_g) = 1$. In the same way the polygon of $N_h$ gives $\chi = 2 - 3 h + 2 h = 2 - h$, and with $b_1(N_h) = h - 1$ we get $b_2(N_h) = 0$. Since $H_2$ of a complex of dimension $2$ is the group of $2$-cycles, a subgroup of a free group, it has no torsion.

| Space | $b_0$ | $b_1$ | $b_2$ | Torsion of $H_1$ | $\chi$ |
| --- | --- | --- | --- | --- | --- |
| point | $1$ | $0$ | $0$ | none | $1$ |
| $S^1$ | $1$ | $1$ | $0$ | none | $0$ |
| $S^2$ | $1$ | $0$ | $1$ | none | $2$ |
| $T^2$ | $1$ | $2$ | $1$ | none | $0$ |
| $M_g$ | $1$ | $2 g$ | $1$ | none | $2 - 2 g$ |
| $\mathbb{R}P^2$ | $1$ | $0$ | $0$ | $\mathbb{Z}/2$ | $1$ |
| $K$ | $1$ | $1$ | $0$ | $\mathbb{Z}/2$ | $0$ |
| $N_h$ | $1$ | $h - 1$ | $0$ | $\mathbb{Z}/2$ | $2 - h$ |

The orientable surfaces have $b_2 = 1$ and no torsion. The others have $b_2 = 0$ and the torsion $\mathbb{Z}/2$. The torus and the Klein bottle have the same Euler characteristic but differ in both $b_1$ and the torsion. Poincaré used exactly these numbers, the Betti numbers and the torsion coefficients, as the invariants of a space. Noether later saw that they are the invariants of one object, the group $H_n$, and the change from numbers to groups is the change of view of this chapter.

The Betti numbers over a field differ from those over $\mathbb{Z}$ when there is torsion. Over $\mathbb{Z}/2$ the projective plane has the boundary matrices of @prop:shom-rp2 reduced modulo $2$, and the rank of $\partial_2$ drops from $2$ to $1$. So it gets the Betti numbers $1, 1, 1$ modulo $2$, with the alternating sum $1$, the same $\chi$. Chapter 9 makes this precise with homology with coefficients.

::: check chk:shom-comparison
1. Which Betti numbers does a finite graph with $V$ vertices, $E$ edges and $k$ components have?
2. A Delta complex has $c = (1, 3, 2)$ and $b_1 = 1$. What is $b_2$?
3. Show from the table that no two of $S^2$, $T^2$, $\mathbb{R}P^2$ and $K$ have the same homology.
:::
