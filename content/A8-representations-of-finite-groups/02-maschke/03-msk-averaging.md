---
title: The averaging operator
---

The proof of Maschke's theorem averaged a linear map over $G$. The simplest average is the average of the group elements themselves, an element of $k[G]$.

::: definition def:msk-averaging (Averaging element and averaging operator)
Let $\operatorname{char} k$ not divide $|G|$. The **averaging element** of $k[G]$ is
$$ e = \frac{1}{|G|} \sum_{g \in G} g . $$
On a representation $V$ it acts by the **averaging operator** $\rho(e) = \frac{1}{|G|}\sum_g \rho(g)$, also called the Reynolds operator.
:::

::: lean def:msk-averaging
:::

The element $e$ is $N/|G|$, for the $N$ of @prop:msk-converse. It has three properties.

1. $he = e = eh$ for every $h \in G$, since $hg$ and $gh$ run over $G$ when $g$ does. So $e$ commutes with every element of $k[G]$, and $e$ is central.
2. $e^2 = e$, so $e$ is an idempotent (A4, @def:rng-idempotent): $e^2 = \frac{1}{|G|}\sum_h he = \frac{1}{|G|} \cdot |G|e = e$.
3. $\rho(e)$ is a projection of $V$ onto the invariant vectors $V^G$ (@def:rgal-invariants), and an intertwining map. Indeed $\rho(h)\rho(e)v = \rho(he)v = \rho(e)v$, so $\rho(e)$ maps $V$ into $V^G$. For $v \in V^G$, each term $\rho(g)v$ is $v$, so $\rho(e)v = v$. And $\rho(e)$ commutes with each $\rho(h)$ since $e$ is central.

So $V = V^G \oplus \ker\rho(e)$, and both parts are subrepresentations. This is Maschke's theorem for the subrepresentation $V^G$, with $\bar{\pi} = \rho(e)$.

::: example ex:msk-permutation-average (Orbit sums)
Let $G$ act on a finite set $X$, and let $V = k^X$ be the permutation representation. For $x \in X$ with the orbit $Gx$ and the stabilizer $G_x$, each $y \in Gx$ is $gx$ for exactly $|G_x|$ elements $g$. So
$$ \rho(e)e_x = \frac{1}{|G|}\sum_{g} e_{gx} = \frac{|G_x|}{|G|}\sum_{y \in Gx} e_y = \frac{1}{|Gx|}\sum_{y \in Gx} e_y . $$
The orbit sums $\sum_{y \in O} e_y$, one for each orbit $O$, have disjoint supports, so they are independent, and they span the image of $\rho(e)$. Thus $\dim V^G$ is the number of orbits.
:::

## Counting invariants with traces

The trace of a projection is its rank. Taking the trace of $\rho(e)$ gives a formula for $\dim V^G$ in terms of the numbers $\operatorname{tr}\rho(g)$.

::: proposition prop:msk-invariants-dim (Dimension of the invariants)
Let $k$ have characteristic $0$, and let $V$ be a representation of $G$ over $k$. Then
$$ \dim V^G = \frac{1}{|G|}\sum_{g \in G} \operatorname{tr}\rho(g) . $$ {#eq:msk-invariants-dim}
:::

::: proof
By the third property, $\rho(e)$ is a projection with image $V^G$. In a basis made of a basis of $V^G$ followed by a basis of $\ker\rho(e)$, its matrix is diagonal with $\dim V^G$ ones and then zeros. So $\operatorname{tr}\rho(e) = \dim V^G$, as an element of $k$. The trace is linear, so $\operatorname{tr}\rho(e) = \frac{1}{|G|}\sum_g \operatorname{tr}\rho(g)$. In characteristic $0$ the integer $\dim V^G$ is determined by its image in $k$.
:::

::: lean prop:msk-invariants-dim
:::

In characteristic $p \nmid |G|$ the same proof gives the formula as an equation in $k$, so it gives $\dim V^G$ only mod $p$. The function $g \mapsto \operatorname{tr}\rho(g)$ is the character of $\rho$, and this is its first appearance in the book. Chapter 3 shows that it decides $V$ up to equivalence over $\mathbb{C}$.

For a permutation representation, $\operatorname{tr}\rho(g)$ is the number $|X^g|$ of points that $g$ fixes, and $\dim V^G$ is the number of orbits by @ex:msk-permutation-average. So @eq:msk-invariants-dim becomes
$$ |X/G| = \frac{1}{|G|}\sum_{g \in G} |X^g| , $$
which is Burnside's lemma, A3, @thm:act-burnside.

::: example ex:msk-count-invariants (Invariants of the triangle)
The plane $V$ of the triangle has the traces $2, -1, -1, 0, 0, 0$ at $1, r, r^2, s_1, s_2, s_3$. The trace of a Kronecker product is the product of the traces, so $V \otimes V$ has the traces $4, 1, 1, 0, 0, 0$, and $V \otimes V \otimes V$ has $8, -1, -1, 0, 0, 0$. By @eq:msk-invariants-dim,
$$ \dim V^G = \frac{2 - 1 - 1}{6} = 0, \qquad \dim(V \otimes V)^G = \frac{4 + 1 + 1}{6} = 1, \qquad \dim(V^{\otimes 3})^G = \frac{8 - 1 - 1}{6} = 1 . $$
The invariant in $V \otimes V$ comes from the inner product of the plane, which every symmetry keeps.
:::

The same count works for intertwining maps. By @thm:rgal-hom-invariants, $\operatorname{Hom}_G(V, W) = \operatorname{Hom}(V, W)^G$, and by @exr:rgal-dual-tensor-hom the trace of $g$ on $\operatorname{Hom}(V, W)$ is $\operatorname{tr}\sigma(g) \operatorname{tr}\rho(g^{-1})$. So in characteristic $0$,
$$ \dim\operatorname{Hom}_G(V, W) = \frac{1}{|G|}\sum_{g \in G} \operatorname{tr}\sigma(g)\operatorname{tr}\rho(g^{-1}) . $$ {#eq:msk-hom-dim}
For the plane of the triangle, $\dim\operatorname{End}_G(V) = (4 + 1 + 1)/6 = 1$, as Schur's lemma predicts for an irreducible representation over $\mathbb{C}$.

## Computing the invariants

::: algorithm alg:msk-average (The averaging operator)
Input: the matrices $\rho(g)$ for all $g \in G$, over $\mathbb{Q}$ or over $\mathbb{F}_p$ with $p \nmid |G|$. Output: the matrix of $\rho(e)$.

1. Add up the matrices $\rho(g)$.
2. Multiply the sum by $1/|G|$.
3. Return the result. Its columns span $V^G$, and `Rank` then gives $\dim V^G$ by row reduction.
:::

The output is correct by the three properties of $e$. The cost is $|G|n^2$ additions and one row reduction.

```go file=examples/A8/maschke/maschke.go region=average
e := zeros(n, n)
for _, M := range mats {
    for i := 0; i < n; i++ {
        for j := 0; j < n; j++ {
            e[i][j].Add(e[i][j], big.NewRat(int64(M[i][j]), 1))
        }
    }
}
for i := range e {
    for j := range e[i] {
        e[i][j] = norm(e[i][j].Mul(e[i][j], c), p)
    }
}
```

The tests build the matrices of $V$, $V \otimes V$ and $V^{\otimes 3}$ for the plane of the triangle with Kronecker products and find the ranks $0, 1, 1$. Over $\mathbb{F}_5$ and $\mathbb{F}_7$ the averaging matrix of the plane has rank $0$ too. For the $6$ edges of the tetrahedron the rank is $1$. The tests also average the matrices $g \mapsto \rho(g) \otimes \rho(g^{-1})^{\mathsf{T}}$ on $\operatorname{Hom}(V, V)$ for the edges, and find $\dim\operatorname{End}_G(V) = 3$, which @sec:msk-isotypic explains.

::: check chk:msk-averaging
1. Find $\rho(e)$ for the sign representation of $S_3$, with $\operatorname{char} k = 0$.
2. Let $S_4$ act on the $12$ pairs $(i, P)$, where $i \in \{1, 2, 3, 4\}$ and $P$ is one of the $3$ ways to split $\{1, 2, 3, 4\}$ into two pairs. At $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$ and $(1\ 2\ 3\ 4)$ the numbers of fixed pairs are $12$, $2$, $0$, $0$ and $0$. How many orbits are there?
3. Why is $\rho(e) = 0$ for every nontrivial irreducible representation over $\mathbb{C}$?
:::
