---
title: Projective varieties are complete
---

## A substitute for compactness

In the Zariski topology every variety is compact in the sense of open covers, even $\mathbb{A}^1$. So this notion does not separate $\mathbb{A}^1$ from $\mathbb{P}^1$. Topology has another description of compact spaces: $K$ is compact if and only if for every space $Y$ the projection $K \times Y \to Y$ sends closed sets to closed sets. This one works for varieties.

::: definition def:mrat-complete (Complete variety) {lean="none: Mathlib has no product of quasi-projective varieties with its Zariski topology, which the definition of a complete variety needs"}
A quasi-projective variety $X$ is a **complete variety** if for every quasi-projective variety $Y$ the projection $X \times Y \to Y$ sends closed sets to closed sets.
:::

The line $\mathbb{A}^1$ is not complete. The hyperbola $xy = 1$ is closed in $\mathbb{A}^1 \times \mathbb{A}^1$, and its image under $(x, y) \mapsto y$ is $\mathbb{A}^1 \setminus \{ 0 \}$, which is not closed. The point of the hyperbola over $y = 0$ is missing because it has gone to infinity. In $\mathbb{P}^1 \times \mathbb{A}^1$ it is there (@fig:mrat-elimination). The equation becomes $xy = x_0$, and over $y = 0$ it has the solution $[x_0 : x] = [0 : 1]$.

::: figure fig:mrat-elimination {fig=g7-mrat-elimination width=0.95}
Two closed sets over the line with the coordinate $y$, and their images on it. Left, the parabola $y = x^2 - 1$ over $\mathbb{C}$, drawn for real $x$, reaches every point of the line. Right, the hyperbola $xy = 1$ in $\mathbb{A}^1 \times \mathbb{A}^1$ does not reach the point $0$. The arrows show where the missing point is: at infinity.
:::

## The theorem

::: theorem thm:mrat-complete (Projective varieties are complete) {lean="none: Mathlib has no product of quasi-projective varieties and no elimination theory, which the main theorem of elimination needs"}
Let $X$ be a projective variety and $Y$ a quasi-projective variety. If $Z \subseteq X \times Y$ is closed, then its image under the projection $X \times Y \to Y$ is closed in $Y$.
:::

::: proof
*Reductions.* Let $X \subseteq \mathbb{P}^n$. Then $X \times Y$ is closed in $\mathbb{P}^n \times Y$, so we may assume $X = \mathbb{P}^n$. A subset of $Y$ is closed if its intersection with each set of an open cover is closed there. So by @prop:mrat-affine-basis we may assume that $Y$ is a closed subset of some $\mathbb{A}^m$. Then $Z$ is the common zero set in $\mathbb{P}^n \times Y$ of polynomials
$$ F_1(x, y), \dots, F_r(x, y) , \qquad F_j \text{ homogeneous of degree } d_j \text{ in } x = (x_0, \dots, x_n) , $$
with coefficients in $k[Y]$. This is part 4 of @prop:mrat-product, and finitely many equations are enough by Hilbert's basis theorem.

*A point outside the image.* Fix $q \in Y$. The forms $F_1(x, q), \dots, F_r(x, q)$ in $S = k[x_0, \dots, x_n]$ have a common zero in $\mathbb{P}^n$ exactly when $q$ is in the image. By the projective Nullstellensatz (@thm:pvar-nullstellensatz), $q$ is *not* in the image if and only if for some $d$
$$ S_d \subseteq \bigl( F_1(x, q), \dots, F_r(x, q) \bigr) . $$ {#eq:mrat-all-forms}
For $d \ge 0$ let $W_d \subseteq Y$ be the set of the points $q$ with @eq:mrat-all-forms. The complement of the image is the union of all $W_d$. So it is enough to show that each $W_d$ is open.

*The rank of a matrix.* The part of degree $d$ of the ideal in @eq:mrat-all-forms is spanned by the products $x^\alpha F_j(x, q)$, where $x^\alpha$ is a monomial of degree $d - d_j$. Write the coefficients of these products as the rows of a matrix $A_d(q)$, with one column for each monomial of degree $d$. Its entries are functions in $k[Y]$. The point $q$ is in $W_d$ exactly when the rows span $S_d$, that is, when $A_d(q)$ has the rank $N = \dim S_d$. This means that some $N \times N$ minor of $A_d(q)$ is not $0$. Each minor is an element of $k[Y]$, so $W_d$ is a union of principal open sets.
:::

::: example ex:mrat-rank-matrix (The matrix of two linear forms)
Let $X = \mathbb{P}^1$ and $Y = \mathbb{A}^1$ with the coordinate $y$, and let $Z$ be given by $F_1 = yx_0 - x_1$ and $F_2 = x_0 - yx_1$. For $d = 1$ the rows of the matrix are the coefficients of $F_1$ and $F_2$ at $x_0$ and $x_1$:
$$ A_1(y) = \begin{pmatrix} y & -1 \\ 1 & -y \end{pmatrix} , \qquad \det A_1(y) = 1 - y^2 . $$
So $W_1$ is the open set $y^2 \ne 1$. For $y = \pm 1$ the forms have the common zero $[1 : y]$. Hence the image of $Z$ is $\{ 1, -1 \}$, the zero set of the determinant.
:::

The proof is a method of elimination. The image is the common zero set of all $N \times N$ minors of all matrices $A_d$. For $n = 1$ and two forms $F$ and $G$ one matrix is enough. It is the Sylvester matrix, whose determinant is the resultant (@exr:mrat-resultant).

## Consequences

::: corollary cor:mrat-image (The image of a projective variety) {lean="none: Mathlib has no completeness of projective varieties, so the closed image of a projective variety has no statement there"}
Let $X$ be a projective variety and $\varphi : X \to Y$ a morphism to a quasi-projective variety. Then $\varphi(X)$ is closed in $Y$.
:::

::: proof
The graph of $\varphi$ is closed in $X \times Y$ by @prop:mrat-graph, and $\varphi(X)$ is its image in $Y$.
:::

::: corollary cor:mrat-constant (Regular functions on a projective variety) {lean="none: Mathlib has no regular functions on projective varieties and no completeness theorem, so their constancy has no statement there"}
Let $X$ be a projective variety and $f \in \mathcal{O}_X(X)$. If $X$ is irreducible, or only connected, then $f$ is constant. In general $f$ is constant on each connected component of $X$.
:::

::: proof
Regard $f$ as a morphism $X \to \mathbb{A}^1 \subseteq \mathbb{P}^1$. By @cor:mrat-image the image is closed in $\mathbb{P}^1$, and it does not contain the point at infinity. The closed subsets of $\mathbb{P}^1$ other than $\mathbb{P}^1$ are finite, so the image is finite. If $X$ is connected, then the image is connected, so it is one point. An irreducible space is connected. For the last statement, apply this to the connected components. Each of them is a union of some of the finitely many irreducible components, so it is closed in $X$ and projective.
:::

::: corollary cor:mrat-affine-projective (Affine and projective) {lean="none: Mathlib has no completeness of projective varieties and no morphisms to affine varieties as sets of points, so this corollary has no statement there"}
A morphism from an irreducible projective variety to an affine variety is constant. A quasi-projective variety that is both projective and affine is a finite set.
:::

::: proof
The coordinates of the morphism are regular functions, so they are constant by @cor:mrat-constant. For the second statement apply the first to the inclusion of each irreducible component in the affine variety.
:::

::: check chk:mrat-complete
1. The set $\{ ([x_0 : x_1], y) : x_1y = x_0 \} \subseteq \mathbb{P}^1 \times \mathbb{A}^1$ is closed. What is its image in $\mathbb{A}^1$?
2. For which $(a, b, c, e) \in \mathbb{A}^4$ do the linear forms $as + bt$ and $cs + et$ have a common zero in $\mathbb{P}^1$? What is the matrix $A_1$ of the proof?
3. Give a regular function that is not constant on the projective variety $\{ [1 : 0], [0 : 1] \} \subseteq \mathbb{P}^1$.
:::
