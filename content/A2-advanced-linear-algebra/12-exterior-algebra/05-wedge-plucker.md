---
title: Subspaces as wedges and Plücker coordinates
---

A plane through 0 in $\mathbb{R}^3$ has many bases, and each basis $u, v$ gives a wedge $u \wedge v$. These wedges differ only by a factor. So the plane gives one line in $\Lambda^2 \mathbb{R}^3$, and you can compute with that line in place of the plane. This section does the same for subspaces of any dimension.

::: proposition prop:wedge-subspace (A subspace gives a wedge up to a factor) {lean="none: the proof needs the wedge of k vectors under a change of basis by the matrix C, and it is long"}
Let $U$ be a subspace of $V$ with a basis $u_1, \dots, u_k$.

1. If $u_1', \dots, u_k'$ is another basis of $U$, with $u_j' = \sum_i c_{ij} u_i$, then $u_1' \wedge \dots \wedge u_k' = \det C \; u_1 \wedge \dots \wedge u_k$, and $\det C \ne 0$.
2. If $v_1, \dots, v_k$ are vectors of $V$ with $v_1 \wedge \dots \wedge v_k = c \; u_1 \wedge \dots \wedge u_k$ for a number $c \ne 0$, then $v_1, \dots, v_k$ is a basis of $U$.
:::

::: proof
For part 1, expand $u_1' \wedge \dots \wedge u_k'$ by linearity in each place, as in the proof of @prop:wedge-top-forms. This gives $\det C \; u_1 \wedge \dots \wedge u_k$, and $C$ is invertible. For part 2, the $v_j$ are independent by @thm:wedge-independence, and by @cor:wedge-span a vector $v$ lies in their span if and only if $v \wedge u_1 \wedge \dots \wedge u_k = 0$, that is, if and only if $v \in U$.
:::

When $\det C = 1$ the two wedges are equal, as for the two bases in @fig:wedge-same-plane. The parallelograms have different shapes, but the same plane, area and sense of turning.

::: figure fig:wedge-same-plane {fig=a2-wedge-same-plane width=0.55}
The plane spanned by $u = (1.2, 0, 0.3)$ and $v = (0, 1, 0.5)$ in $\mathbb{R}^3$. The second basis is $u' = c\,(u + 0.8 v)$ and $v' = c\,(-0.5 u + 0.7 v)$ with $c = 1/\sqrt{1.1}$, so the matrix of the change of basis has the determinant 1. The parallelogram on $u$ and $v$, shaded, and the one on $u'$ and $v'$, dashed, have the same wedge.
:::

::: definition def:wedge-decomposable (Decomposable $k$-vectors and Plücker coordinates)
A $k$-vector $\omega \in \Lambda^k V$ is **decomposable** if $\omega = v_1 \wedge \dots \wedge v_k$ for some vectors $v_1, \dots, v_k \in V$. Let $U$ be a subspace of $F^n$ of dimension $k$, and let $A$ be the $n \times k$ matrix whose columns are a basis of $U$. The numbers $p_S = \det(A_S)$, for the $k$-element subsets $S$ of $\{1, \dots, n\}$, are the **Plücker coordinates** of $U$.
:::

::: lean def:wedge-decomposable
:::

By @eq:wedge-coords the Plücker coordinates are the coefficients of the wedge of the basis, and by @prop:wedge-subspace another basis multiplies all of them by one nonzero number. So the Plücker coordinates of $U$ are fixed up to a common factor, and they are not all 0. For $k = 1$ they are the coordinates of a vector that spans the line $U$.

The set of lines through 0 in a space $W$ is the projective space $\mathbb{P}(W)$. A nonzero vector of $W$ gives the line it spans, and two vectors give the same line exactly when they are proportional. Write $\mathrm{Gr}(k, V)$ for the set of the $k$-dimensional subspaces of $V$, the Grassmannian. @prop:wedge-subspace says that the map
$$ \mathrm{Gr}(k, V) \to \mathbb{P}(\Lambda^k V), \qquad U \mapsto \text{the line through } u_1 \wedge \dots \wedge u_k , $$
is well defined and one-to-one. Its image is the set of lines of the nonzero decomposable $k$-vectors. For $k = 2$ there is a test for decomposability by quadratic equations.

::: theorem thm:wedge-decomposable (Plücker relations) {lean="none: Mathlib has no Plücker relations"}
Let $V$ have the basis $e_1, \dots, e_n$, and let $\omega = \sum_{i < j} p_{ij}\, e_i \wedge e_j$ be a 2-vector. Then $\omega$ is decomposable if and only if
$$ p_{ab}\, p_{cd} - p_{ac}\, p_{bd} + p_{ad}\, p_{bc} = 0 \quad \text{for all } a < b < c < d . $$
If $1 + 1 \ne 0$ in $F$, this holds if and only if $\omega \wedge \omega = 0$.
:::

::: proof
If $\omega = u \wedge v$, then $p_{ij} = u_i v_j - u_j v_i$. Expand the three products: the twelve terms $\pm u_x v_y u_z v_w$ cancel in pairs. Conversely, let the relations hold and $\omega \ne 0$. Choose $a < b$ with $p_{ab} \ne 0$, and scale $\omega$ so that $p_{ab} = 1$. Then the relations give $\omega = u \wedge v$ for
$$ u = \sum_{j} p_{aj}\, e_j , \qquad v = \sum_{j} p_{bj}\, e_j , $$
with $p_{ji} = -p_{ij}$ and $p_{ii} = 0$. Finally, the coefficient of $e_a \wedge e_b \wedge e_c \wedge e_d$ in $\omega \wedge \omega$ is twice the left side of the relation. @exr:wedge-plucker-proof asks for the details.
:::

So the planes through 0 of $F^n$ are the points of $\mathbb{P}(\Lambda^2 F^n)$ that satisfy a set of quadratic equations. For $k > 2$ there are quadratic relations with more terms [@harris1992, Lecture 6].

::: example ex:wedge-klein (Planes in $F^4$)
For $n = 4$ there is one set $\{1, 2, 3, 4\}$ of four indices, so there is one relation:
$$ p_{12}\, p_{34} - p_{13}\, p_{24} + p_{14}\, p_{23} = 0 . $$
The planes through 0 in $F^4$ are the points of the 5-dimensional projective space $\mathbb{P}(\Lambda^2 F^4)$ on this quadric, the Klein quadric. Take $u = (1, 0, 1, 2)$ and $v = (0, 1, 3, 1)$. The $2 \times 2$ minors of $[u \; v]$ give
$$ (p_{12}, p_{13}, p_{14}, p_{23}, p_{24}, p_{34}) = (1, 3, 1, -1, -2, -5) , $$
and $1 \cdot (-5) - 3 \cdot (-2) + 1 \cdot (-1) = 0$. For $\omega = e_1 \wedge e_2 + e_3 \wedge e_4$ the left side is 1, so $\omega$ is not decomposable, as @pit:wedge-not-every and @pit:wedge-square said.
:::

The dimensions agree: a plane in $F^4$ in general position has a basis $(1, 0, a, b)$, $(0, 1, c, d)$, so it depends on four numbers, and one equation in five ratios leaves four.

In `examples/A2/exterior`, the function `Plucker` computes the $k \times k$ minors of the matrix with the given columns, and `PluckerRelation` evaluates the relation for $n = 4$.

::: check chk:wedge-plucker
1. Find the Plücker coordinates of the plane in $F^4$ spanned by $(1, 1, 0, 0)$ and $(0, 0, 1, 1)$, and check the relation.
2. Which of $e_1 \wedge e_2 + e_1 \wedge e_3 + e_1 \wedge e_4$ and $e_1 \wedge e_3 + e_2 \wedge e_4$ is decomposable? Factor it.
3. A basis of $U$ is changed by a matrix of determinant 3. What happens to the Plücker coordinates of $U$?
:::
