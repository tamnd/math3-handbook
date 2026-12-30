---
title: Facets
---

A description of a polytope can have rows that do no work. The triangle with the rows $x_1 \ge 0$, $x_2 \ge 0$ and $x_1 + x_2 \le 2$ does not change if we add $x_1 \le 2$, or $x_1 + 2x_2 \le 5$. Which rows must be there? The answer is the faces that are as large as possible.

## Dimension

The *dimension* of a nonempty polyhedron $P$ is the dimension of its [[affine-hull-rn|affine hull]]. It is the number $k$ if $P$ contains $k + 1$ affinely independent points and no more. The empty set has the dimension $-1$. A point has the dimension 0, and $P \subseteq \mathbb{R}^n$ has *full dimension* if its dimension is $n$. The dimension can be read off from the rows that are always tight.

::: lemma lem:pldy-dimension (Dimension of a polyhedron) {lean="none: not stated in this form in Mathlib"}
Let $P = \{x \in \mathbb{R}^n : Ax \le b\}$ be nonempty, and let $I$ be the set of the rows that are tight at each point of $P$.

1. There is a point $x_0 \in P$ with $a_i x_0 < b_i$ for each row $i \notin I$.
2. The affine hull of $P$ is $\{x : A_I x = b_I\}$, and $\dim P = n - \operatorname{rank} A_I$.
:::

::: proof
1. For each $i \notin I$ there is a point $x^i \in P$ with $a_i x^i < b_i$. Let $x_0$ be the mean of these points. It is in $P$, and row $i$ is strict at $x_0$, since it is strict at $x^i$ and holds at the other points. If all rows are in $I$, take any $x_0 \in P$.
2. The affine hull is contained in $\{x : A_I x = b_I\}$, since this set is affine and contains $P$. Conversely, let $A_I z = b_I$ and $z \ne x_0$. For a small $\varepsilon > 0$ the point $p = x_0 + \varepsilon (z - x_0)$ satisfies the rows of $I$ with equality and the other rows with $<$. So $p \in P$, and $z$ is on the line through the points $x_0$ and $p$ of $P$.
:::

For the perfect matchings of four towns (@ex:pldy-k4), the four equations have the rank 4 in $\mathbb{R}^6$, and no inequality $x_e \ge 0$ is always tight. So the dimension is $6 - 4 = 2$, as the triangle in @fig:pldy-hull shows.

## Facets and the smallest system

::: definition def:pldy-facet (Facet)
A **facet** of a polyhedron $P$ is a nonempty face $F$ of $P$ with $\dim F = \dim P - 1$.
:::

::: lean def:pldy-facet
:::

The facets of a polygon are its sides, and the facets of the pyramid are its five two-dimensional sides. Call a row of a system $Ax \le b$ *superfluous* if the system without this row has the same set of solutions.

::: theorem thm:pldy-facets (Facets and the smallest description) {lean="none: not in Mathlib"}
Let $P = \{x \in \mathbb{R}^n : Ax \le b\}$ have full dimension $n$, and let no row $a_i$ be zero.

1. For each facet $F$ of $P$ there is a row $i$ with $F = \{x \in P : a_i x = b_i\}$.
2. If no row is superfluous, then each row defines a facet, and different rows define different facets.
3. If no row is superfluous, then the system is unique: each other system for $P$ without superfluous rows has the same rows, up to their order and positive factors.
:::

::: proof
No row is tight at all points of $P$, because $a_i \ne 0$ and $P$ has full dimension. So by @lem:pldy-dimension there is a point $x_0$ with $a_i x_0 < b_i$ for all $i$.

1. Let $F = \{x \in P : cx = \delta\}$ be a facet. By @thm:pldy-faces also $F = \{x \in P : A_I x = b_I\}$, with $I \ne \emptyset$ since $F \ne P$. Take $i \in I$. The affine hull of $F$ has the dimension $n - 1$. It is contained in the hyperplane $\{x : a_i x = b_i\}$ and in the hyperplane $\{x : cx = \delta\}$, where $c \ne 0$ since $\emptyset \ne F \ne P$. So all three are equal, and $F = P \cap \{x : cx = \delta\} = P \cap \{x : a_i x = b_i\}$.
2. Row $i$ is not superfluous. So there is a point $z$ with $a_i z > b_i$ and $a_j z \le b_j$ for all $j \ne i$. On the segment from $x_0$ to $z$ there is a point $w$ with $a_i w = b_i$, and $w \ne z$. For $j \ne i$ the row $j$ is strict at $x_0$ and holds at $z$, so it is strict at $w$. All points of the hyperplane $a_i x = b_i$ near $w$ are then in $P$. So the face that row $i$ defines has the dimension $n - 1$. The point $w$ is on this face and on no other face $\{x \in P : a_j x = b_j\}$. So the facets are different.
3. A row $0x \le \beta$ of a system for the nonempty set $P$ is always superfluous, so such a system has no zero row. By parts 1 and 2 its rows correspond to the facets of $P$, one row for each facet. The affine hull of a facet is the hyperplane $\{x : a_i x = b_i\}$. It determines the pair $(a_i, b_i)$ up to a factor that is not 0. Since $a_i x_0 < b_i$, the sign of the factor is determined too.
:::

If a system has superfluous rows, delete one, and look again. After finitely many steps no row is superfluous. By part 1, *every* system for $P$ has at least one row for each facet. So the facets are the inequalities that no description can do without, and together they are enough. Two rows can be superfluous one at a time and not together: in $x_1 \le 1$, $2x_1 \le 2$ each one can go, but not both. This is why we delete one after the other. @fig:pldy-facets shows two superfluous rows.

::: figure fig:pldy-facets {fig=c7-pldy-facets width=0.7}
The triangle with the facets $x_1 = 0$, $x_2 = 0$ and $x_1 + x_2 = 2$. The dashed line $x_1 = 2$ belongs to a superfluous row. It touches the triangle in the corner $(2, 0)$, a face with the dimension 0. The dotted line $x_1 + 2x_2 = 5$ belongs to a superfluous row that defines the empty face.
:::

## How to prove that an inequality is a facet

Let $P \subseteq \mathbb{R}^n$ have full dimension, and let $cx \le \delta$ be valid with $c \ne 0$. To show that it defines a facet, find $n$ affinely independent points of $P$ with $cx = \delta$. To show that it does not define a facet, write it as a sum of two valid inequalities that are not multiples of it. Both summands are then tight on the whole face. If the face were a facet, its affine hull would be the hyperplane $cx = \delta$, and each summand would be a multiple of $cx \le \delta$.

::: example ex:pldy-edge-facet (An inequality that stops being a facet)
In the polytope $Q$ of Section 2.1, the row $x_1 + x_2 \le 1$ is tight at $(1, 0, 0)$, $(0, 1, 0)$ and $(1/2, 1/2, 1/2)$. These three points are affinely independent, so the row defines a facet of $Q$. In the repaired polytope the third point is gone. There the row is the sum of $x_1 + x_2 + x_3 \le 1$ and $-x_3 \le 0$, and the face that it defines is the edge between $(1, 0, 0)$ and $(0, 1, 0)$. A better inequality made it superfluous.
:::

::: example ex:pldy-clique (Independent sets and cliques)
Let $G$ be a graph with the vertices $1, \dots, n$, and let $P$ be the polytope of its independent sets, that is, of the vertex sets without an edge. $P$ has full dimension, since it contains 0 and the $n$ unit vectors $e_v$. Let $K$ be a set of vertices that are pairwise joined. An independent set contains at most one of them, so $x(K) \le 1$ is valid.

*If no vertex outside $K$ is joined to all vertices of $K$, then $x(K) \le 1$ defines a facet.* To prove this we need $n$ affinely independent points of $P$ on it. For $u \in K$ take $e_u$. For $v \notin K$ there is a vertex $u(v) \in K$ that is not joined to $v$. So $\{v, u(v)\}$ is independent, and we take $e_v + e_{u(v)}$. All $n$ points satisfy $x(K) = 1$. They are linearly independent: order the vertices with $K$ first, and the matrix of the points is triangular with 1 on the diagonal. So they are affinely independent.

If some $v \notin K$ is joined to all of $K$, then $x(K) + x_v \le 1$ is valid, and $x(K) \le 1$ is the sum of it and $-x_v \le 0$. Then it defines no facet. For the triangle graph, $K = \{1, 2, 3\}$ gives the repair of Section 2.1.
:::

## When the dimension is not full

Without full dimension the uniqueness fails. The triangle of the perfect matchings of four towns has the dimension 2 in $\mathbb{R}^6$. Its facets are its three sides. The side $\alpha = 0$ is defined by $x_{12} \ge 0$. But it is also defined by $x_{34} \ge 0$, since $x_{12} = x_{34}$ on the polytope, and by $x_{13} + x_{14} \le 1$. No two of these are multiples of each other. They differ by equations that hold on the whole polytope.

For this case, take equations for the affine hull, and use $\dim P$ of the coordinates to express the others. In these $\dim P$ coordinates the polyhedron has full dimension, and @thm:pldy-facets applies. So one inequality for each facet and $n - \dim P$ independent equations are enough. Each facet inequality is unique up to a positive factor and up to adding multiples of the equations.

::: check chk:pldy-facets
1. Let $P = \{x \in \mathbb{R}^2 : x \ge 0, \ x_1 + x_2 \le 2, \ x_1 \le 1, \ x_1 + 2x_2 \le 4\}$. Which rows define facets, and which row is superfluous?
2. What is the dimension of the polytope of all subsets of $\{1, \dots, n\}$ with exactly $k$ elements, for $0 < k < n$? And for $k = 0$?
3. In @ex:pldy-clique, why does $-x_v \le 0$ define a facet for each vertex $v$?
:::
