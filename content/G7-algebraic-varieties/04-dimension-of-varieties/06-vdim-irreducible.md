---
title: A test of irreducibility
---

## Points on hyperplanes

It can be hard to see from its equations that a variety is irreducible. Often there is an easier way: map the variety to an irreducible one, and look at the fibres.

::: example ex:vdim-incidence (A point on a hyperplane)
A hyperplane $a_0x_0 + \dots + a_nx_n = 0$ in $\mathbb{P}^n$ is given by a point $a = [a_0 : \dots : a_n]$ of another $\mathbb{P}^n$. The pairs of a point and a hyperplane through it form the closed set
$$ I = \{ (x, a) \in \mathbb{P}^n \times \mathbb{P}^n : a_0x_0 + \dots + a_nx_n = 0 \} . $$
The fibre of the second projection over $a$ is the hyperplane itself, a $\mathbb{P}^{n - 1}$. So we expect that $I$ is irreducible of dimension $n + (n - 1) = 2n - 1$. For $n = 1$ this is true: $I$ is the graph of $[a_0 : a_1] \mapsto [-a_1 : a_0]$, a curve isomorphic to $\mathbb{P}^1$.
:::

::: theorem thm:vdim-irreducible (Irreducible by its fibres) {lean="none: Mathlib has no theorem on the dimension of fibres of morphisms of varieties, so this criterion for irreducibility has no statement there"}
Let $\varphi : X \to Y$ be a surjective morphism of quasi-projective varieties that maps closed sets to closed sets, for example with $X$ projective (@cor:mrat-image). Suppose that $Y$ is irreducible and that all fibres of $\varphi$ are irreducible and have the same dimension $e$. Then $X$ is irreducible, and $\dim X = \dim Y + e$.
:::

::: proof
Let $X_1, \dots, X_l$ be the components of $X$. The sets $\varphi(X_i)$ are closed, and their union is the irreducible set $Y$. So some of them are equal to $Y$, say those with $i \le t$. For $i \le t$ let $e_i = \dim X_i - \dim Y$, and let $\varphi_i : X_i \to Y$ be the restriction of $\varphi$.

By @thm:vdim-fibres there is a nonempty open subset of $Y$ over which each fibre $\varphi_i^{-1}(q)$ with $i \le t$ has the dimension $e_i$. We make it smaller, such that it does not meet the closed sets $\varphi(X_i)$ with $i > t$. Choose a point $q$ in it. The fibre $\varphi^{-1}(q)$ is irreducible, and it is the union of the closed sets $\varphi_1^{-1}(q), \dots, \varphi_t^{-1}(q)$. So it is equal to one of them, say to the first. Hence $e_1 = e$.

Now let $q$ be any point of $Y$. The set $\varphi_1^{-1}(q)$ is not empty, since $\varphi(X_1) = Y$. By part 1 of @thm:vdim-fibres its dimension is at least $e_1 = e$. It is a closed subset of the irreducible set $\varphi^{-1}(q)$ of dimension $e$, so the two sets are equal. This holds for every $q$, so $X_1 = X$.
:::

In @ex:vdim-incidence the variety $I$ is projective, and all fibres over $\mathbb{P}^n$ are irreducible of dimension $n - 1$. So $I$ is irreducible of dimension $2n - 1$, for every $n \ge 1$.

::: pitfall pit:vdim-closed-map (The map must be closed)
Let $X = V(xy - 1) \cup \{ (0, 0) \}$ and let $\varphi : X \to \mathbb{A}^1$ be the projection to $x$. All fibres are single points, so they are irreducible of dimension $0$, and $\mathbb{A}^1$ is irreducible. But $X$ has two components. The image of the closed set $V(xy - 1)$ is not closed.
:::

## Matrices of small rank

Identify the $m \times n$ matrices over $k$ with the points of $\mathbb{A}^{mn}$. The matrices of rank at most $r$ form a closed subset $M_r$, since they are the common zeros of all [[minor|minors]] of size $r + 1$.

::: definition def:vdim-determinantal (Determinantal variety)
For $0 \le r \le \min(m, n)$ the **determinantal variety** $M_r = M_r(m, n) \subseteq \mathbb{A}^{mn}$ is the set of the $m \times n$ matrices of rank at most $r$.
:::

::: lean def:vdim-determinantal
:::

How many parameters has a matrix of rank $1$ and size $2 \times 3$? It is a product $BC$ of a column $B \in k^2$ and a row $C \in k^3$. These are $5$ parameters. But $(gB)(g^{-1}C)$ is the same matrix for every $g \ne 0$. So one parameter is lost, and we expect dimension $4$ (@fig:vdim-ranks). The general proof is the same.

::: figure fig:vdim-ranks {fig=g7-vdim-ranks width=0.72}
The $2 \times 3$ matrices by rank, as a sketch. The zero matrix is a point, the matrices of rank at most $1$ form a variety of dimension $4$, and all matrices form $\mathbb{A}^6$.
:::

::: proposition prop:vdim-determinantal (Dimension of determinantal varieties) {lean="none: Mathlib has the variety of matrices of rank at most r only as a set, without its irreducibility and the dimension r(m + n - r)"}
Let $0 \le r \le \min(m, n)$. The variety $M_r \subseteq \mathbb{A}^{mn}$ is irreducible, and
$$ \dim M_r = r(m + n - r) , \qquad mn - \dim M_r = (m - r)(n - r) . $$ {#eq:vdim-determinantal}
:::

::: proof
For $r = 0$ the set is one point. Let $r \ge 1$. A matrix has rank at most $r$ exactly when it is a product of an $m \times r$ matrix and an $r \times n$ matrix. So the morphism
$$ \mu : \mathbb{A}^{m \times r} \times \mathbb{A}^{r \times n} \to M_r , \qquad (B, C) \mapsto BC $$
is surjective. Its source is an affine space of dimension $mr + rn$. The image of an irreducible set is irreducible, so $M_r$ is irreducible.

Let $A = B_0C_0$ have rank exactly $r$. Then $B_0$ and $C_0$ have rank $r$. We show that
$$ \mathrm{GL}_r(k) \to \mu^{-1}(A) , \qquad g \mapsto (B_0g, \, g^{-1}C_0) $$ {#eq:vdim-rank-fibre}
is an isomorphism of varieties. Let $BC = A$. The columns of $B$ span the column space of $A$, and so do the columns of $B_0$. So $B = B_0g$ for exactly one $g \in \mathrm{GL}_r(k)$. Then $B_0(gC) = B_0C_0$. Since $B_0$ is injective as a linear map, $C = g^{-1}C_0$. So the map is bijective. For its inverse choose $r$ rows of $B_0$ that form an invertible matrix $B_0'$, and let $B'$ be the same rows of $B$. Then $g = (B_0')^{-1}B'$ is given by polynomials in the entries of $B$.

The matrices of rank exactly $r$ form a nonempty open subset of $M_r$. Over its points the fibres of $\mu$ have dimension $\dim \mathrm{GL}_r(k) = r^2$. By part 2 of @thm:vdim-fibres this is $mr + rn - \dim M_r$. So $\dim M_r = r(m + n - r)$, and $mn - r(m + n - r) = (m - r)(n - r)$.
:::

The number of the $(r + 1) \times (r + 1)$ minors is usually much larger than the codimension. For $2 \times 3$ matrices of rank at most $1$ there are three minors, and the codimension is $2$. The projective variety with the cone $M_1(2, 3)$ is the Segre variety $\mathbb{P}^1 \times \mathbb{P}^2 \subseteq \mathbb{P}^5$ (@prop:mrat-segre). Its dimension is $3 = 4 - 1$, in agreement with @lem:vdim-cone.

::: check chk:vdim-irreducible
1. Find the dimension of the variety of all $n \times n$ matrices with determinant $0$, first with one equation, then with @eq:vdim-determinantal.
2. Is the variety of all pairs $(p, q) \in \mathbb{P}^n \times \mathbb{P}^n$ with $p = q$ irreducible? What are the fibres of its first projection?
3. Let $\varphi : X \to Y$ be as in @thm:vdim-irreducible, but suppose only that the fibres are irreducible, not that their dimensions are equal. Find a reducible $X$. *Hint:* take $X \subseteq \mathbb{P}^1 \times \mathbb{P}^1$.
:::
