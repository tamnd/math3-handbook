---
title: Products
---

The product of two affine varieties lies in $\mathbb{A}^n \times \mathbb{A}^m = \mathbb{A}^{n + m}$. For projective spaces there is no such formula: $\mathbb{P}^1 \times \mathbb{P}^1$ is not $\mathbb{P}^2$ (@exr:mrat-quadric-plane). So we need another way to place $\mathbb{P}^n \times \mathbb{P}^m$ in a projective space.

## The Segre embedding

A column vector $a \ne 0$ of length $n + 1$ and a row vector $b \ne 0$ of length $m + 1$ have a product, the matrix $(a_ib_j)$ of rank $1$. Its entries use both points, and nothing is lost.

::: proposition prop:mrat-segre (Segre embedding) {lean="none: Mathlib has no Segre map of projective spaces, and its image with the equations z_ij z_kl = z_il z_kj needs a computation that Mathlib does not give"}
Let $N = (n + 1)(m + 1) - 1$, and let $z_{ij}$ with $0 \le i \le n$ and $0 \le j \le m$ be the coordinates of $\mathbb{P}^N$. The map
$$ \sigma : \mathbb{P}^n \times \mathbb{P}^m \to \mathbb{P}^N , \qquad \sigma([a], [b]) = [a_ib_j]_{i, j} $$ {#eq:mrat-segre}
is injective. Its image is the projective variety $\Sigma_{n, m}$ with the equations $z_{ij}z_{kl} = z_{il}z_{kj}$.
:::

::: proof
The map is well defined, since factors $\lambda$ of $a$ and $\mu$ of $b$ give the factor $\lambda\mu$ of the matrix. The equations say that all $2 \times 2$ minors of the matrix $(z_{ij})$ are $0$, that is, that its rank is at most $1$. A nonzero matrix of rank $1$ is a product of a column $a$ and a row $b$. Here $a$ spans the column space and $b$ spans the row space. So the matrix, even up to a factor, determines $[a]$ and $[b]$.
:::

The map $\sigma$ is the **Segre embedding**. We use it to make $\mathbb{P}^n \times \mathbb{P}^m$ a projective variety: its closed sets and its regular functions are those of $\Sigma_{n, m}$. The next proposition says what this means in the coordinates of the two factors. Call a polynomial $F$ in $x_0, \dots, x_n, y_0, \dots, y_m$ *bihomogeneous* of degree $(d, e)$ if each of its monomials has degree $d$ in the $x_i$ and degree $e$ in the $y_j$. The equation $F = 0$ then has a meaning at the points of $\mathbb{P}^n \times \mathbb{P}^m$.

::: proposition prop:mrat-product (Products of projective spaces) {lean="none: Mathlib has no product of projective varieties with its Zariski topology and its bihomogeneous equations"}
1. The closed subsets of $\mathbb{P}^n \times \mathbb{P}^m$ are the common zero sets of bihomogeneous polynomials.
2. The open set $U_i \times U_j$ is isomorphic to $\mathbb{A}^n \times \mathbb{A}^m = \mathbb{A}^{n + m}$.
3. The two projections are morphisms. A map $\varphi$ from a quasi-projective variety $Z$ to $\mathbb{P}^n \times \mathbb{P}^m$ is a morphism if and only if both of its components $Z \to \mathbb{P}^n$ and $Z \to \mathbb{P}^m$ are morphisms.
4. Let $Y \subseteq \mathbb{A}^m$ be closed. The closed subsets of $\mathbb{P}^n \times Y$ are the common zero sets of polynomials that are homogeneous in $x_0, \dots, x_n$ and have coefficients in $k[Y]$.
:::

::: proof
1. If we put $z_{ij} = x_iy_j$ in a form of degree $d$, we get a bihomogeneous polynomial of degree $(d, d)$. Every polynomial of this degree arises, because each of its monomials is a product of $d$ factors $x_iy_j$. If $F$ has degree $(d, e)$ with $d < e$, then $F$ has the same zeros as the polynomials $x_0^{e - d}F, \dots, x_n^{e - d}F$ together. They have degree $(e, e)$. The case $d > e$ is similar.
2. Take $i = j = 0$. The set $\sigma(U_0 \times U_0)$ is the part of $\Sigma_{n, m}$ with $z_{00} \ne 0$. With $z_{00} = 1$ the equations give $z_{ij} = z_{i0}z_{0j}$. So this part is the graph of a polynomial map on the space $\mathbb{A}^{n + m}$ with the coordinates $z_{10}, \dots, z_{n0}, z_{01}, \dots, z_{0m}$, and it is isomorphic to that space. The values are $z_{i0} = x_i/x_0$ and $z_{0j} = y_j/y_0$.
3. All statements are local, so it is enough to look at the sets $U_i \times U_j$ and their preimages. There a map is a morphism exactly when its coordinates are regular (@prop:mrat-to-affine). The coordinates of a pair of points are the coordinates of the two points together.
4. Regard $\mathbb{A}^m$ as the piece $y_0 \ne 0$ of $\mathbb{P}^m$. A closed subset of $\mathbb{P}^n \times Y$ is the intersection of $\mathbb{P}^n \times Y$ with a closed subset of $\mathbb{P}^n \times \mathbb{P}^m$, so part 1 with $y_0 = 1$ gives such polynomials. Conversely let $F$ be homogeneous of degree $d$ in $x$ with coefficients in $k[Y]$. Lift the coefficients to polynomials in $y_1, \dots, y_m$. This does not change the values of $F$ at the points of $\mathbb{P}^n \times Y$. Let $e$ be at least as large as the degrees of the lifts. Then $y_0^e\,F(x, y_1/y_0, \dots, y_m/y_0)$ is bihomogeneous of degree $(d, e)$, and it has the same zeros as $F$ where $y_0 \ne 0$. So by part 1 the zeros of $F$ form a closed subset of $\mathbb{P}^n \times Y$. It is closed in $\mathbb{P}^n \times \mathbb{A}^m$ too, since $Y$ is closed.
:::

For quasi-projective varieties $X \subseteq \mathbb{P}^n$ and $Y \subseteq \mathbb{P}^m$ the set $X \times Y$ is the intersection of an open and a closed subset of $\mathbb{P}^n \times \mathbb{P}^m$. So it is a quasi-projective variety, and part 3 holds for it as well. If $X$ and $Y$ are projective, then $X \times Y$ is projective. For affine $X$ and $Y$ we get the product of @def:avar-product back, by part 2. As in Chapter 1 the topology is not the product topology.

::: example ex:mrat-quadric (The quadric xw = yz)
For $n = m = 1$ the variety $\Sigma_{1, 1}$ is the quadric $xw = yz$ in $\mathbb{P}^3$, where the matrix has the rows $(x, y)$ and $(z, w)$. The sets $\{ p \} \times \mathbb{P}^1$ and $\mathbb{P}^1 \times \{ q \}$ become lines, since $\sigma$ is linear in each factor. So two families of lines cover the quadric (@fig:mrat-segre). Two lines of one family are disjoint, and two lines of different families meet in one point $\sigma(p, q)$. If $\operatorname{char} k \ne 2$, this quadric has rank $4$, and all quadrics of rank $4$ in $\mathbb{P}^3$ are projectively equivalent (@thm:pvar-quadrics). So each of them has two such families of lines.

The same map works over a finite field $\mathbb{F}_q$. It shows that the quadric has $(q + 1)^2$ points there. We can also count matrices. There are $q^4 - 1$ nonzero matrices, and $(q^2 - 1)(q^2 - q)$ of them are invertible. The others have rank $1$. The difference is $(q^2 - 1)(q + 1)$, and division by the $q - 1$ scalars gives $(q + 1)^2$ again.
:::

::: figure fig:mrat-segre {fig=g7-mrat-segre width=0.62}
A quadric of rank $4$, drawn as $x^2 + y^2 = z^2 + 1$ in the real space $\mathbb{A}^3$. Through each point pass two lines that lie on the surface, one from each family.
:::

## Diagonal and graph

In topology a space is Hausdorff exactly when its diagonal is closed in the product. The Zariski topology is almost never Hausdorff. But the topology of $X \times X$ is finer than the product topology, and the diagonal is closed after all.

::: proposition prop:mrat-graph (Diagonal and graph) {lean="none: Mathlib has no product of quasi-projective varieties with its Zariski topology, which is not the product topology, so the diagonal and the graph have no statement there"}
Let $X$ and $Y$ be quasi-projective varieties and $\varphi, \psi : X \to Y$ morphisms.

1. The diagonal $\Delta_Y = \{ (q, q) : q \in Y \}$ is closed in $Y \times Y$.
2. The graph $\Gamma_\varphi = \{ (p, \varphi(p)) : p \in X \}$ is closed in $X \times Y$ and isomorphic to $X$.
3. The set where $\varphi = \psi$ is closed in $X$. If $\varphi = \psi$ on a dense subset of $X$, then $\varphi = \psi$.
:::

The proof is @exr:mrat-graph. In $\mathbb{P}^m \times \mathbb{P}^m$ the diagonal is the zero set of the polynomials $x_iy_j - x_jy_i$, because $[a] = [b]$ means that the matrix with the rows $a$ and $b$ has rank $1$. Part 3 will be the reason that a rational map has one well-defined domain.

::: check chk:mrat-products
1. In which projective space does $\Sigma_{2, 1}$ lie, and how many of the equations $z_{ij}z_{kl} = z_{il}z_{kj}$ are different and not trivial?
2. Find the two lines on the quadric $xw = yz$ through the point $[1 : 1 : 1 : 1]$.
3. Is the subset of $\mathbb{P}^1 \times \mathbb{P}^1$ with the equation $x_0y_0^2 = x_1y_1^2$ closed? Which points of it have $y_1 = 0$?
:::
