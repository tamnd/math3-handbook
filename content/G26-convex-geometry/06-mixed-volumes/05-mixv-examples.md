---
title: Boxes, zonotopes and equations
---

## Boxes

For an $n \times n$ matrix $a = (a_{ij})$ the permanent is $\operatorname{per}(a) = \sum_\sigma a_{1\sigma(1)} \cdots a_{n\sigma(n)}$, the sum over all permutations $\sigma$ of $\{1, \dots, n\}$. It is the determinant without the signs.

::: proposition prop:mixv-boxes (Mixed volumes of boxes) {lean="none: Mathlib has no mixed volumes"}
Let $a_{ij} \ge 0$, and let $B_i = [0, a_{i1}] \times \dots \times [0, a_{in}]$ for $i = 1, \dots, n$. Then $V(B_1, \dots, B_n) = \operatorname{per}(a)/n!$.
:::

::: proof
The sum $\sum \lambda_i B_i$ is the box with the sides $\sum_i \lambda_i a_{ij}$, $j = 1, \dots, n$. Its volume $\prod_j (\sum_i \lambda_i a_{ij})$ has the coefficient $\sum_\sigma \prod_j a_{\sigma(j) j} = \operatorname{per}(a)$ at $\lambda_1 \cdots \lambda_n$, and by @eq:mixv-polynomial this coefficient is $n! \, V(B_1, \dots, B_n)$.
:::

For the rectangles of @ex:mixv-rectangles the matrix has the rows $(1, 4)$ and $(4, 1)$, its permanent is $1 + 16 = 17$, and again $V(R, S) = 17/2$. For $n$ copies of the unit cube the permanent of the matrix of ones is $n!$, and $V = 1$.

## Zonotopes

A sum of segments is a zonotope (@def:pltp-zonotope). Its volume is a sum of determinants.

::: theorem thm:mixv-zonotope (Volume of a zonotope) {lean="none: Mathlib has no zonotopes"}
Let $v_1, \dots, v_m \in \mathbb{R}^n$ and $Z = [0, v_1] + \dots + [0, v_m]$. Then
$$ \operatorname{vol}(Z) = \sum_{1 \le i_1 < \dots < i_n \le m} |\det(v_{i_1}, \dots, v_{i_n})| . $$ {#eq:mixv-zonotope}
:::

::: proof
Let $S_i = [0, v_i]$. By @eq:mixv-polynomial at $\lambda = (1, \dots, 1)$, $\operatorname{vol}(Z) = \sum V(S_{i_1}, \dots, S_{i_n})$ over all sequences of indices. If an index occurs twice, two of the bodies are the same segment, whose segments all have the direction of $v_i$; so the term is $0$ by @prop:mixv-positive. A sequence of $n$ distinct indices gives $|\det(v_{i_1}, \dots, v_{i_n})|/n!$, as in the proof of @prop:mixv-positive, and each set of $n$ indices occurs in $n!$ orders.
:::

The zonotope of $(1, 0)$, $(0, 1)$ and $(1, 1)$ is a hexagon. Its area is $1 + 1 + 1 = 3$, and @fig:mixv-zonotope cuts it into three parallelograms, one for each pair of vectors.

::: figure fig:mixv-zonotope {fig=g26-mixv-zonotope width=0.55}
The zonotope $[0, v_1] + [0, v_2] + [0, v_3]$ with $v_1 = (1, 0)$, $v_2 = (0, 1)$ and $v_3 = (1, 1)$, a hexagon of area $3$. The label $[v_i, v_j]$ marks a translate of the parallelogram $[0, v_i] + [0, v_j]$. Each one has the area $1$.
:::

## Mixed cells of two polygons

Let $P$ and $Q$ be convex polygons in the plane. One of them may be a segment, and a segment has one edge, the segment itself. A **mixed subdivision** of $P + Q$ is a cover of $P + Q$ by one translate of $P$, one translate of $Q$ and parallelograms $e + f$, with an edge $e$ of $P$ and an edge $f$ of $Q$. Two of the pieces may meet only in boundary points. The parallelograms are the mixed cells. The boundaries are null sets, so @eq:mixv-binomial gives
$$ \operatorname{vol}(P) + 2V(P, Q) + \operatorname{vol}(Q) = \operatorname{vol}(P + Q) = \operatorname{vol}(P) + \operatorname{vol}(Q) + \sum \operatorname{vol}(e + f) , $$
and $2V(P, Q)$ is the total area of the mixed cells. Nothing in this argument needs interior points. When $P$ is a segment, its translate is a piece of area $0$, and the formula still holds.

::: example ex:mixv-two-triangles (A triangle and its reflection)
Let $T = \operatorname{conv}\{ 0, (2, 0), (0, 1) \}$, of area $1$. The sum $T + (-T)$ is the hexagon with the vertices $(2, 0)$, $(0, 1)$, $(-2, 1)$, $(-2, 0)$, $(0, -1)$ and $(2, -1)$, of area $6$. It is covered by $T$, by $-T$ and by the two mixed cells
$$ [0, (0, 1)] + [0, (-2, 0)] = [-2, 0] \times [0, 1], \qquad [0, (2, 0)] + [0, (0, -1)] = [0, 2] \times [-1, 0] , $$
as in @fig:mixv-cells. So $6 = 1 + 2 \cdot 2 + 1$, and $V(T, -T) = 2 = 2\operatorname{vol}(T)$.
:::

::: figure fig:mixv-cells {fig=g26-mixv-cells width=0.6}
The sum of the triangle $T$ and its reflection $-T$, cut into $T$, $-T$ and the two mixed cells, which are rectangles of area $2$.
:::

## Counting zeros

A Laurent polynomial in $x_1, \dots, x_n$ is a finite sum $f = \sum_\alpha c_\alpha x^\alpha$ with $\alpha \in \mathbb{Z}^n$, $c_\alpha \in \mathbb{C}$ and $x^\alpha = x_1^{\alpha_1} \cdots x_n^{\alpha_n}$. Its support is the set of $\alpha$ with $c_\alpha \ne 0$, and its Newton polytope is the convex hull of the support. Laurent polynomials are defined on the torus $(\mathbb{C} \setminus \{0\})^n$. We state the theorem of Bernstein, Khovanskii and Kushnirenko in the form of Mondal [@mondal2021, Theorem VII.5]. Intersection multiplicities are defined there; each common zero has multiplicity at least $1$.

::: theorem thm:mixv-bernstein (Bernstein's theorem) {lean="none: Mathlib has no mixed volumes"}
Let $A_1, \dots, A_n \subseteq \mathbb{Z}^n$ be finite, $P_j = \operatorname{conv} A_j$, and let $f_1, \dots, f_n$ be Laurent polynomials with complex coefficients and supports in $A_1, \dots, A_n$.

1. The isolated common zeros of $f_1, \dots, f_n$ in $(\mathbb{C} \setminus \{0\})^n$, counted with their intersection multiplicities, are at most $n! \, V(P_1, \dots, P_n)$ in number.
2. For generic coefficients the bound is exact: there is a nonempty Zariski open set of coefficient vectors for which all common zeros in the torus are isolated and their number, with multiplicities, is $n! \, V(P_1, \dots, P_n)$.
:::

Mondal writes $\operatorname{MV}$ for the mixed volume with $\operatorname{MV}(P, \dots, P) = n! \operatorname{vol}(P)$ [@mondal2021, Theorem VII.2], so $\operatorname{MV} = n! \, V$. We do not prove the theorem; its proof uses toric varieties.

::: example ex:mixv-bernstein (Two equations in the plane)
Let $f_1 = xy - 6$ and $f_2 = xy + x + y - 11$. The Newton polygons are the segment $P_1 = [0, (1, 1)]$ and the square $P_2 = [0, 1]^2$. Their sum is the hexagon with the vertices $(0, 0)$, $(1, 0)$, $(2, 1)$, $(2, 2)$, $(1, 2)$ and $(0, 1)$, of area $3$, so $2V(P_1, P_2) = 3 - 0 - 1 = 2$. In @fig:mixv-newton the two mixed cells have the area $1$ each.

Now we find all the zeros. The difference $f_2 - f_1 = x + y - 5$ gives $y = 5 - x$, and then $x(5 - x) = 6$, so $x \in \{2, 3\}$. The zeros are $(2, 3)$ and $(3, 2)$, and both lie in the torus. There are finitely many zeros, so each is isolated, and by part 1 of @thm:mixv-bernstein each has the multiplicity $1$. So the bound $2$ is exact. The function `Zeros` in `examples/G26/mixed` runs Newton's method from many starting points in $(\mathbb{C}^*)^2$, and it also finds exactly these two zeros.

Bézout's number for two curves of degree $2$ is $2 \cdot 2 = 4$. The difference comes from infinity: the homogeneous forms $xy - 6z^2$ and $xy + xz + yz - 11z^2$ also vanish at the points $(1 : 0 : 0)$ and $(0 : 1 : 0)$ of the projective plane.
:::

::: figure fig:mixv-newton {fig=g26-mixv-newton width=0.85}
(a) The Newton polygons of $f_1 = xy - 6$ (a segment) and $f_2 = xy + x + y - 11$ (a square), with the exponents as dots. (b) Their sum, cut into the square and two mixed cells of area $1$; the mixed volume gives $2$ zeros.
:::

::: check chk:mixv-examples

1. Find $V(B_1, B_2)$ for $B_1 = [0, 1] \times [0, 2]$ and $B_2 = [0, 3] \times [0, 1]$ by the permanent and by @eq:mixv-alternating.
2. Find the area of the zonotope of $(1, 0)$, $(1, 1)$ and $(1, 2)$.
3. Replace $f_2$ in @ex:mixv-bernstein by $xy + x - 7$. Find the Newton polygon, the bound of @thm:mixv-bernstein and all the zeros in the torus.
:::
