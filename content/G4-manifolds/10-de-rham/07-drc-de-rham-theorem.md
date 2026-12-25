---
title: De Rham's theorem
---

On the torus, a closed $1$-form $\omega$ has a class that the two numbers $\int_a \omega$ and $\int_b \omega$ determine (@prop:drc-torus). The loops $a$ and $b$ do not depend on any form. They are the two independent cycles of the torus, the closed curves that do not bound. De Rham's theorem says that this holds on every manifold. The de Rham groups are dual to groups built from cycles, which depend only on the topology.

## Integration over chains

N2 integrated forms over singular cubes and chains of cubes (@def:singular-cube) and proved Stokes's theorem for them (@thm:stokes-cube). The same definitions work on a manifold $M$. A smooth singular $k$-cube in $M$ is a smooth map $c \colon [0, 1]^k \to M$, and a $k$-chain is a formal sum of such cubes with real coefficients. The integral of a $k$-form over a cube is $\int_c \omega = \int_{[0,1]^k} c^*\omega$, and the boundary $\partial c$ is the alternating sum of the faces. Since $c^*$ commutes with $d$, Stokes's theorem for cubes gives
$$ \int_c d\eta = \int_{\partial c} \eta $$ {#eq:drc-chain-stokes}
for each chain $c$ in $M$. A chain $z$ is a cycle if $\partial z = 0$ and a boundary if $z = \partial c$. In the cubical theory one also divides out the degenerate cubes, those that do not depend on one of their variables. Their integrals are $0$.

Let $\omega$ be closed and $z$ a cycle. By @eq:drc-chain-stokes, $\int_z (\omega + d\eta) = \int_z \omega + \int_{\partial z} \eta = \int_z \omega$, and $\int_{z + \partial c} \omega = \int_z \omega + \int_c d\omega = \int_z \omega$. So the integral depends only on the class $[\omega]$ and on the class of $z$ in the smooth singular homology $H_k(M; \mathbb{R})$, the cycles modulo the boundaries. The integrals $\int_z \omega$ over cycles are the periods of $\omega$ (@fig:drc-chains).

::: figure fig:drc-chains {fig=g4-drc-chains width=1.0}
Periods on the torus. (a) The torus with the two cycles $a$ and $b$ and a third loop $a + b$ that winds once in each direction, each drawn at a homologous position. (b) The square $[0, 2\pi]^2$ of the angles, where the loops are segments. For the closed form $\omega = (2 + \cos\theta) \, d\theta - d\varphi$ the periods are $4\pi$ on $a$, $-2\pi$ on $b$, and their sum $2\pi$ on $a + b$.
:::

## The de Rham map

The pairing gives the de Rham map
$$ I \colon H^k(M) \to \operatorname{Hom}\big( H_k(M; \mathbb{R}), \mathbb{R} \big), \qquad I[\omega](z) = \int_z \omega . $$ {#eq:drc-de-rham-map}
On $S^1$ the homology $H_1$ is spanned by the circle, and $I$ is the isomorphism @eq:drc-circle. On $T^2$ it is spanned by $a$ and $b$, and $I$ is the isomorphism of @prop:drc-torus. The proof of the general case uses covers in which all the pieces and all their overlaps are as simple as a ball.

::: definition def:drc-good-cover (Good cover)
A **good cover** of a manifold $M$ of dimension $n$ is an open cover $\{U_\alpha\}$ of $M$ in which each nonempty finite intersection $U_{\alpha_1} \cap \dots \cap U_{\alpha_r}$ is diffeomorphic to $\mathbb{R}^n$.
:::

::: lean def:drc-good-cover
:::

Each manifold has a good cover. Choose a Riemannian metric, and cover $M$ by small geodesically convex balls. An intersection of such balls is again geodesically convex, and a geodesically convex open set is diffeomorphic to $\mathbb{R}^n$ [@bott1982, Theorem 5.1]. A compact manifold has a finite good cover. The circle has the good cover by three arcs, but not by two, since two arcs meet in two pieces.

::: theorem thm:drc-de-rham (De Rham's theorem) {lean="none: Mathlib has no de Rham cohomology"}
For each manifold $M$ and each $k$, the de Rham map @eq:drc-de-rham-map is an isomorphism. It maps the wedge product @eq:drc-wedge to the cup product of singular cohomology.
:::

This is the **de Rham theorem**. We do not prove it [@lee2013, Chapter 18]. The idea is an induction on the number of open sets of a good cover. Both sides have a Mayer-Vietoris sequence, and $I$ commutes with the two sequences up to sign. Both sides are $\mathbb{R}$ in degree $0$ and $0$ above for $\mathbb{R}^n$, by @thm:drc-poincare-lemma on the left and by a cone construction on the right. The five lemma of homological algebra moves the isomorphism from $U$, $V$ and $U \cap V$ to $U \cup V$.

The same induction with Mayer-Vietoris proves a part of the theorem. If $M$ has a finite good cover, then each $H^k(M)$ has finite dimension, since @eq:drc-mayer-vietoris gives $\dim H^k(U \cup V) \le \dim H^k(U) + \dim H^k(V) + \dim H^{k-1}(U \cap V)$. So a compact manifold has finite Betti numbers. Singular homology is defined with continuous maps and is the same for homeomorphic spaces. So by @thm:drc-de-rham, the Betti numbers of compact manifolds are topological invariants: homeomorphic manifolds have the same Betti numbers, even with different smooth structures.

## Poincaré duality

The Betti numbers in @fig:drc-betti-table are symmetric for the orientable manifolds: $1, 0, 1$ for $S^2$, $1, 2, 1$ for $T^2$, and $1, 0, 0, 1$ for $SO(3)$. The wedge product explains this.

::: proposition prop:drc-poincare-duality (Poincaré duality) {lean="none: the statement uses de Rham cohomology, which Mathlib does not have"}
Let $M$ be a compact connected oriented manifold of dimension $n$ without boundary. Then the pairing
$$ H^k(M) \times H^{n-k}(M) \to \mathbb{R}, \qquad \big( [\omega], [\eta] \big) \mapsto \int_M \omega \wedge \eta $$ {#eq:drc-poincare-pairing}
is well defined and nondegenerate. So $b_k(M) = b_{n-k}(M)$ for each $k$.
:::

The pairing is well defined by @eq:drc-wedge and @prop:stk-exact-zero. That it is nondegenerate is **Poincaré duality**, which we do not prove [@bott1982, Section 5]. The proof uses Mayer-Vietoris on a good cover, as for @thm:drc-de-rham, with forms of compact support on the open sets. On $S^2$, it pairs the constant $1$ with the area form. On $T^2$, $\int_{T^2} d\theta \wedge d\varphi = 4\pi^2$, while $d\theta \wedge d\theta = 0$, so $[d\theta]$ pairs with $[d\varphi]$. For $\mathbb{R}P^2$ duality fails, since $b_0 = 1$ and $b_2 = 0$. The orientation is needed.

If $n$ is odd, the terms $(-1)^k b_k$ and $(-1)^{n-k} b_{n-k}$ of @eq:drc-euler-characteristic cancel, so $\chi(M) = 0$ for each compact orientable manifold of odd dimension. For $\mathbb{R}P^3$ and $T^3$ this agrees with the values above.

## Betti numbers by computer

De Rham's theorem also gives a finite way to find the Betti numbers. Let $M$ be triangulated, as the surfaces of G3 are. The simplicial chains have the simplices as a basis, and the boundary maps are integer matrices. Their homology over $\mathbb{R}$ is the singular homology [@hatcher2002, Theorem 2.27]. So $b_k(M)$ is the dimension of the cycles modulo the boundaries in degree $k$, which rank and nullity give.

::: algorithm alg:drc-betti (Betti numbers from boundary matrices)
Input: the top simplices of a finite simplicial complex of dimension $d$; a field, the rationals or the integers modulo $2$.

1. List all faces of the simplices, and sort the $k$-simplices for each $k$. Let $n_k$ be their number.
2. For $1 \le k \le d$, build the boundary matrix $\partial_k$, with the entry $(-1)^i$ in the row of the face without the vertex $v_i$.
3. Compute $r_k = \operatorname{rank} \partial_k$ over the field by Gaussian elimination, with $r_0 = r_{d+1} = 0$.

Output: $b_k = n_k - r_k - r_{k+1}$ for $0 \le k \le d$.
:::

```go file=examples/G4/cohomology/cohomology.go region=betti
// Boundary is the matrix of the boundary map from the k-chains to the (k-1)-chains, for k >= 1. The column of the
// k-simplex [v0, ..., vk] has the entry (-1)^i in the row of the face without vi, and 0 elsewhere.
func (c Complex) Boundary(k int) [][]int {
    row := map[string]int{}
    for i, f := range c.Faces[k-1] {
        row[key(f)] = i
    }
    m := make([][]int, len(c.Faces[k-1]))
    for i := range m {
        m[i] = make([]int, len(c.Faces[k]))
    }
    for j, s := range c.Faces[k] {
        for i := range s {
            face := append(append(Simplex(nil), s[:i]...), s[i+1:]...)
            m[row[key(face)]][j] = 1 - 2*(i%2)
        }
    }
    return m
}

// Betti returns b_0, ..., b_d over the field of the rank function: b_k = n_k - r_k - r_(k+1), where n_k is the
// number of k-simplices, r_k is the rank of the boundary matrix of degree k, and r_0 = r_(d+1) = 0.
func (c Complex) Betti(rank func([][]int) int) []int {
    d := len(c.Faces) - 1
    r := make([]int, d+2)
    for k := 1; k <= d; k++ {
        r[k] = rank(c.Boundary(k))
    }
    b := make([]int, d+1)
    for k := 0; k <= d; k++ {
        b[k] = len(c.Faces[k]) - r[k] - r[k+1]
    }
    return b
}
```

The formula in the output is rank and nullity: the cycles have the dimension $n_k - r_k$, and the boundaries the dimension $r_{k+1}$. Over $\mathbb{Q}$ the tests give $1, 0, 1$ for the tetrahedron, $1, 2, 1$ for a torus with $9$ vertices, $1, 1, 0$ for a Klein bottle with $16$ vertices, and $1, 0, 0$ for $\mathbb{R}P^2$ with $6$ vertices. These are the de Rham Betti numbers. Over the integers modulo $2$ the last two become $1, 2, 1$ and $1, 1, 1$. The boundary matrices of the nonorientable surfaces have entries that cancel modulo $2$, and the rank drops. De Rham cohomology works over $\mathbb{R}$, so it does not see this difference.

::: check chk:drc-de-rham-theorem
1. Find the periods of $\omega = (2 + \cos\theta) \, d\theta - d\varphi$ of @fig:drc-chains on $a$, $b$ and $a + b$.
2. Why is the cover of $S^2$ by the two sets $S^2 \setminus \{N\}$ and $S^2 \setminus \{S\}$ not a good cover?
3. A compact connected oriented manifold of dimension $4$ has $b_1 = 0$ and $b_2 = 5$. Find $b_3$, $b_4$ and $\chi$.
:::
