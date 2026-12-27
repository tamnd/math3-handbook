---
title: Consequences of duality
---

This section draws the consequences of @thm:pdual-closed. The cup product pairs the cohomology in complementary degrees, and the pairing is perfect. It gives the symmetry of the Betti numbers, the Euler characteristic of odd-dimensional manifolds, the intersection form, and the ring of $\mathbb{C}P^n$.

Let $M$ be a closed $n$-manifold. Each compact manifold has finitely generated homology [@hatcher2002, Corollaries A.8 and A.9]. So the Betti numbers $b_k = b_k(M)$ of @def:shom-betti are defined, and $H_k(M; F)$ has finite dimension for each field $F$.

## The pairing

By part 2 of @prop:pdual-cap-cup, $\langle a \smile b, [M] \rangle = \langle b, a \frown [M] \rangle$. So the pairing of cup products is the duality map followed by the evaluation.

::: theorem thm:pdual-pairing (The cup product pairing) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
Let $M$ be a closed $R$-oriented $n$-manifold, and consider
$$ H^k(M; R) \times H^{n-k}(M; R) \to R , \qquad (a, b) \mapsto \langle a \smile b, [M] \rangle . $$ {#eq:pdual-pairing}

1. If $R$ is a field, the pairing is nondegenerate. For each $a \ne 0$ there is $b$ with $\langle a \smile b, [M] \rangle \ne 0$, and for each $b \ne 0$ there is $a$ with the same property.
2. If $R = \mathbb{Z}$, let $\mathcal{T}^k$ be the torsion subgroup of $H^k(M)$. Then the pairing induces a pairing of $H^k(M) / \mathcal{T}^k$ and $H^{n-k}(M) / \mathcal{T}^{n-k}$. Its matrix in any two bases is square with determinant $\pm 1$.
:::

::: proof
1. Let $a \ne 0$. Then $D a = a \frown [M] \ne 0$ by @thm:pdual-closed. The cochains $\operatorname{Hom}(C_k(M), R)$ are the $R$-linear maps on $C_k(M; R)$, and the dual of an exact sequence of vector spaces is exact. So the evaluation $H^{n-k}(M; R) \to \operatorname{Hom}_R(H_{n-k}(M; R), R)$ is an isomorphism, and some $b$ has $\langle b, D a \rangle \ne 0$. For the other side, $a \smile b = \pm b \smile a$ by @thm:cup-commutative, and the same argument applies to $b$.
2. The value of a torsion class on a cycle is a torsion element of $\mathbb{Z}$, so it is $0$. Hence the pairing passes to the quotients. By @eq:coh-uct-z, evaluation gives an isomorphism $H^{n-k}(M) / \mathcal{T}^{n-k} \cong \operatorname{Hom}(H_{n-k}(M), \mathbb{Z})$. Each homomorphism to $\mathbb{Z}$ kills the torsion of $H_{n-k}(M)$. By @thm:pdual-closed, $D$ induces an isomorphism $H^k(M) / \mathcal{T}^k \cong H_{n-k}(M) / \text{torsion}$. Together they give an isomorphism $b \mapsto (a \mapsto \langle b, D a \rangle)$ from $H^{n-k}(M) / \mathcal{T}^{n-k}$ to $\operatorname{Hom}(H^k(M) / \mathcal{T}^k, \mathbb{Z})$. Both groups are free of the same rank. In bases, the matrix of this map is the matrix of the pairing, and an integer matrix that gives an isomorphism of $\mathbb{Z}^r$ has determinant $\pm 1$.
:::

Part 1 holds for every closed manifold with $F = \mathbb{Z}/2$. On $\mathbb{R}P^2$ the pairing $H^1 \times H^1 \to \mathbb{Z}/2$ is the matrix $(1)$, so $\alpha \smile \alpha \ne 0$, in accordance with @ex:cup-rp2.

## Betti numbers and the Euler characteristic

::: corollary cor:pdual-betti-symmetry (Symmetry of the Betti numbers) {lean="none: the proof needs Poincaré duality, which Mathlib does not have"}
Let $M$ be a closed connected orientable $n$-manifold. Then $b_k = b_{n-k}$ for each $k$, and the torsion subgroups of $H_k(M)$ and $H_{n-k-1}(M)$ are isomorphic. For every closed $M$, $\dim H_k(M; \mathbb{Z}/2) = \dim H_{n-k}(M; \mathbb{Z}/2)$.
:::

::: proof
Let $T_j$ be the torsion subgroup of $H_j(M)$. By @thm:pdual-closed and @eq:coh-uct-z,
$$ H_k(M) \cong H^{n-k}(M) \cong \mathbb{Z}^{b_{n-k}} \oplus T_{n-k-1} . $$
A finitely generated abelian group is the sum of its torsion subgroup and a free group, and both are determined up to isomorphism. So $b_k = b_{n-k}$ and $T_k \cong T_{n-k-1}$. The last statement follows from @thm:pdual-closed with $\mathbb{Z}/2$ and the field case of the proof of @thm:pdual-pairing.
:::

For a closed connected orientable $3$-manifold this gives $H_3 \cong \mathbb{Z}$, $H_2 \cong \mathbb{Z}^{b_1}$ free, and $H_0 \cong \mathbb{Z}$. All the torsion sits in $H_1$. The lens space $L(m, r)$ has $H_\bullet = \mathbb{Z}, \mathbb{Z}/m, 0, \mathbb{Z}$. For $\mathbb{R}P^2$ the groups $\mathbb{Z}, \mathbb{Z}/2, 0$ do not have the symmetry, but the dimensions $1, 1, 1$ over $\mathbb{Z}/2$ do.

::: example ex:pdual-three-torus (The torus of dimension 3)
By @prop:cup-tn, $H^*(T^3)$ has the basis $1$; $\alpha_1, \alpha_2, \alpha_3$; $\alpha_{23}, \alpha_{13}, \alpha_{12}$; $\alpha_{123}$, with $\alpha_{jk} = \alpha_j \alpha_k$. So $H^3(T^3) \cong \mathbb{Z}$. By @eq:coh-uct-z, $H^3(T^3)$ is the sum of $\mathbb{Z}^{b_3}$ and the torsion subgroup of $H_2(T^3)$. Thus $b_3 = 1$, and $T^3$ is orientable by part 2 of @thm:pdual-top-homology. Choose the orientation with $\langle \alpha_{123}, [T^3] \rangle = 1$.

The Betti numbers are $1, 3, 3, 1$, as @cor:pdual-betti-symmetry requires. The pairing $H^1 \times H^2 \to \mathbb{Z}$ of @thm:pdual-pairing sends $(a, b)$ to $\langle a \smile b, [T^3] \rangle$. A product $\alpha_i \alpha_j \alpha_k$ is $0$ when two indices are equal, since $\alpha_i^2 = 0$. Otherwise it is $\pm \alpha_{123}$, and each exchange of two neighbours changes the sign. So
$$ \alpha_1 \alpha_{23} = \alpha_{123} , \qquad \alpha_2 \alpha_{13} = - \alpha_{123} , \qquad \alpha_3 \alpha_{12} = \alpha_{123} . $$
In the bases $\alpha_1, \alpha_2, \alpha_3$ and $\alpha_{23}, \alpha_{13}, \alpha_{12}$ the matrix of the pairing is diagonal with the entries $1, -1, 1$. Its determinant is $-1$, so the pairing is unimodular, as @thm:pdual-pairing states. The duality map sends the basis $\alpha_{23}, \alpha_{13}, \alpha_{12}$ of $H^2$ to a basis of $H_1(T^3)$, and the basis $\alpha_1, \alpha_2, \alpha_3$ of $H^1$ to a basis of $H_2(T^3)$.
:::

The [[euler-characteristic-cw|Euler characteristic]] of a closed manifold is $\chi(M) = \sum_k (-1)^k b_k$. By @thm:cell-euler-invariance this is the number of @def:cell-euler when $M$ is a finite CW complex.

::: proposition prop:pdual-odd-euler (Odd dimensions) {lean="none: the proof needs Poincaré duality, which Mathlib does not have"}
Let $M$ be a closed $n$-manifold. Then $\chi(M) = \sum_k (-1)^k \dim H_k(M; \mathbb{Z}/2)$. If $n$ is odd, then $\chi(M) = 0$.
:::

::: proof
Let $t_k$ be the number of cyclic summands of even order in $H_k(M)$. By @thm:coh-uct-homology, $H_k(M; \mathbb{Z}/2)$ is the sum of $H_k(M) \otimes \mathbb{Z}/2$, of dimension $b_k + t_k$, and $\operatorname{Tor}(H_{k-1}(M), \mathbb{Z}/2)$, of dimension $t_{k-1}$. In the alternating sum each $t_k$ appears once with the sign $(-1)^k$ and once with the sign $(-1)^{k+1}$, so the $t_k$ cancel. Now let $n$ be odd and $d_k = \dim H_k(M; \mathbb{Z}/2)$. Then $d_k = d_{n-k}$ by @cor:pdual-betti-symmetry, and $(-1)^{n-k} = - (-1)^k$. So the terms of $k$ and $n - k$ cancel, and the sum is $0$.
:::

The proof needs no orientation. For example $\mathbb{R}P^3$ has $b_\bullet = 1, 0, 0, 1$ and $\chi = 0$, and each closed $3$-manifold has $\chi = 0$. In even dimensions there is no such rule: $\chi(S^2) = 2$ and $\chi(T) = 0$.

## The intersection form

Let $M$ be a closed oriented manifold of even dimension $n = 2m$, and let $\mathcal{T}^m$ be the torsion subgroup of $H^m(M)$.

::: definition def:pdual-intersection-form (Intersection form) {lean="none: the definition uses singular cohomology, which Mathlib does not have"}
The **intersection form** of $M$ is the bilinear form
$$ Q_M \colon H^m(M) / \mathcal{T}^m \times H^m(M) / \mathcal{T}^m \to \mathbb{Z} , \qquad Q_M(a, b) = \langle a \smile b, [M] \rangle . $$ {#eq:pdual-intersection-form}
:::

By @thm:cup-commutative, $Q_M(b, a) = (-1)^{m^2} Q_M(a, b) = (-1)^m Q_M(a, b)$. So $Q_M$ is symmetric when $m$ is even. When $m$ is odd, $2 \, Q_M(a, a) = 0$, so $Q_M$ is alternating (@def:form-alternating). By @thm:pdual-pairing its matrix has determinant $\pm 1$: the form is unimodular. Changing the orientation changes the sign of $Q_M$. When $m$ is even, the [[signature|signature]] of $Q_M$ over $\mathbb{R}$ (@def:form-signature) is the signature $\sigma(M)$ of $M$.

The name comes from the curves. On the torus, $\alpha$ and $\beta$ are dual to the loops $a$ and $b$. By @prop:cup-surfaces, $Q_T(\alpha, \beta) = 1$, so
$$ Q_T = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} . $$
The two curves meet once, as in @fig:pdual-intersection-torus and @fig:cup-intersection. In general $Q_M(a, b)$ counts with signs the points where two cycles dual to $a$ and $b$ cross, but this chapter does not prove that.

::: figure fig:pdual-intersection-torus {fig=g5-pdual-intersection-torus width=0.75}
The torus as a square with opposite sides identified. The curves $a$ and $b$ cross once. The matrix of $Q_T$ in the basis $\alpha$, $\beta$ dual to $a$ and $b$ has determinant $1$.
:::

For the surface $M_g$, @prop:cup-surfaces gives the block matrix with $g$ blocks $Q_T$ on the diagonal. The curves $a_i$ and $b_i$ cross once, and curves from different handles do not meet (@fig:pdual-genus-two-form). Over a field, @thm:form-symplectic-basis says that each nondegenerate alternating form has a matrix of this shape. For $\mathbb{C}P^2$, @prop:pdual-cpn below shows that $x^2$ generates $H^4$, so $Q_{\mathbb{C}P^2} = (1)$ for the orientation with $\langle x^2, [\mathbb{C}P^2] \rangle = 1$, and then $\sigma(\mathbb{C}P^2) = 1$.

::: figure fig:pdual-genus-two-form {fig=g5-pdual-genus-two-form width=0.85}
The surface of genus $2$ with the curves $a_1$, $b_1$, $a_2$, $b_2$. Each $a_i$ crosses $b_i$ once, and the other pairs do not meet. The matrix of the intersection form has two blocks.
:::

::: algorithm alg:pdual-pairing (The matrix of the pairing)
1. input: a closed surface given as an ordered simplicial complex, and a modulus $\ell$, with $\ell = 0$ for $\mathbb{Z}$
2. find a fundamental class $z$ by @alg:pdual-orient; if $\ell = 0$ and the triangles cannot be oriented coherently, stop
3. compute cocycles $\alpha_1, \ldots, \alpha_r$ of degree $1$ whose classes form a basis of $H^1$
4. for each pair $(i, j)$, compute $\alpha_i \smile \alpha_j$ by @alg:cup-aw and set $t_{i j} = (\alpha_i \smile \alpha_j)(z)$, reduced modulo $\ell$
5. return the matrix $(t_{i j})$ and its determinant
:::

The functions `Pairing` and `Det` of `examples/G5/duality/duality.go` follow the algorithm. On the torus with $7$ vertices they give $\left( \begin{smallmatrix} 0 & -1 \\ 1 & 0 \end{smallmatrix} \right)$, in a basis other than $\alpha$, $\beta$, with determinant $1$. On a surface of genus $2$ with $11$ vertices the $4 \times 4$ matrix has determinant $1$. On $\mathbb{R}P^2$ with $6$ vertices the program stops for $\ell = 0$ and gives $(1)$ for $\ell = 2$.

## The ring of the projective spaces

::: proposition prop:pdual-cpn (The rings of the projective spaces by duality) {lean="none: the statement uses singular cohomology, which Mathlib does not have"}
1. $H^*(\mathbb{C}P^n) \cong \mathbb{Z}[x] / (x^{n+1})$, with $x$ a generator of $H^2(\mathbb{C}P^n)$.
2. $H^*(\mathbb{R}P^n; \mathbb{Z}/2) \cong \mathbb{Z}/2[\alpha] / (\alpha^{n+1})$, with $\alpha$ the generator of $H^1(\mathbb{R}P^n; \mathbb{Z}/2)$.
:::

::: proof
*Part 1.* The space $\mathbb{C}P^n$ is compact and Hausdorff, and the sets $\{ z_i \ne 0 \}$ are open and homeomorphic to $\mathbb{C}^n$. So it is a closed $2n$-manifold. By @prop:cell-cpn it has one cell in each even dimension up to $2n$, and its $2$-skeleton is $\mathbb{C}P^1 = S^2$. The other cells have dimension at least $4$, so $\pi_1(\mathbb{C}P^n) \cong \pi_1(S^2) = 1$ by @prop:svk-higher-cells. Then @prop:pdual-orientation-cover shows that $\mathbb{C}P^n$ is orientable. By @prop:cell-cpn and @prop:coh-free-case, $H^{2k}(\mathbb{C}P^n) \cong \mathbb{Z}$ for $0 \le k \le n$, and the other groups are $0$.

We show by induction on $n$ that $x^k$ generates $H^{2k}(\mathbb{C}P^n)$ for $k \le n$. For $n = 1$ this holds. Let $n \ge 2$, and let $i \colon \mathbb{C}P^{n-1} \to \mathbb{C}P^n$ be the inclusion. It contains all cells but the top one, so $\mathbb{C}P^{n-1}$ is the $(2n-1)$-skeleton of $\mathbb{C}P^n$. By part 1 of @lem:cell-skeleta, $H_j(\mathbb{C}P^n, \mathbb{C}P^{n-1})$ is $\mathbb{Z}$ for $j = 2n$ and $0$ otherwise. So @thm:coh-uct, applied to the free complex $C_\bullet(\mathbb{C}P^n, \mathbb{C}P^{n-1})$, gives $H^j(\mathbb{C}P^n, \mathbb{C}P^{n-1}) = 0$ for $j < 2n$. By the exact sequence of the pair, $i^*$ is an isomorphism in degrees up to $2n - 2$. It preserves cup products, so $x^k$ generates $H^{2k}(\mathbb{C}P^n)$ for $k \le n - 1$ by induction. Now $H^2$ and $H^{2n-2}$ are $\mathbb{Z}$, with no torsion, and part 2 of @thm:pdual-pairing says that their pairing has a $1 \times 1$ matrix with determinant $\pm 1$. So $\langle x \smile x^{n-1}, [\mathbb{C}P^n] \rangle = \pm 1$, and $x^n$ generates $H^{2n}$. Hence $x^k$ generates $H^{2k}$ for all $k \le n$, and $x^{n+1} = 0$ since $H^{2n+2} = 0$.

*Part 2.* As for $\mathbb{C}P^n$, the space $\mathbb{R}P^n$ is compact and Hausdorff, and the sets $\{ x_i \ne 0 \}$ are open and homeomorphic to $\mathbb{R}^n$, so it is a closed $n$-manifold. The same induction works with $\mathbb{R}P^{n-1} \subset \mathbb{R}P^n$, the groups $\mathbb{Z}/2$ of @prop:coh-rpn in the degrees $0$ to $n$, and part 1 of @thm:pdual-pairing with $\mathbb{Z}/2$. The space $\mathbb{R}P^n$ need not be orientable, but its $\mathbb{Z}/2$ fundamental class exists by @thm:pdual-fundamental-class. Since $H^1 = \{ 0, \alpha \}$ and $\alpha^{n-1} \ne 0$, nondegeneracy gives $\alpha^{n-1} \smile \alpha \ne 0$.
:::

This proof uses only the cup product and duality, and not the geometry of @thm:cup-projective in Section 10.5.

::: proposition prop:pdual-wedge (A wedge that is not a manifold) {lean="none: the proof needs the cup product, which Mathlib does not have"}
$\mathbb{C}P^2$ is not homotopy equivalent to $S^2 \vee S^4$. More generally, $S^2 \vee S^4$ is not homotopy equivalent to any closed $4$-manifold.
:::

::: proof
Let $X = S^2 \vee S^4$. Its groups are $\mathbb{Z}$, $0$, $\mathbb{Z}$, $0$, $\mathbb{Z}$, the same as for $\mathbb{C}P^2$. By @prop:cup-wedge, the square of each class $a \in H^2(X)$ is $r^* (c \smile c)$ for some $c \in H^2(S^2)$, and $c \smile c \in H^4(S^2) = 0$. So every product of two classes of degree $2$ is $0$. Suppose that $X$ is homotopy equivalent to a closed $4$-manifold $M$. Then $M$ is connected with $H_4(M) \cong \mathbb{Z}$, so $M$ is orientable by @thm:pdual-top-homology. The pairing $H^2(M) \times H^2(M) \to \mathbb{Z}$ is then $0$ on $\mathbb{Z} \times \mathbb{Z}$, but its determinant must be $\pm 1$ by @thm:pdual-pairing. This is a contradiction. In particular $M = \mathbb{C}P^2$ is impossible.
:::

::: check chk:pdual-consequences
1. Find all Betti numbers of a closed connected orientable $4$-manifold $M$ with $b_1 = 1$ and $b_2 = 3$, and find $\chi(M)$.
2. Write the matrix of $Q_{M_2}$ and compute its determinant.
3. In the proof of @prop:pdual-cpn for $n = 2$, which pairing shows that $x^2$ generates $H^4(\mathbb{C}P^2)$?
:::
