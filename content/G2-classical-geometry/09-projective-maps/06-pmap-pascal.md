---
title: Polars and the theorems of Pascal and Brianchon
---

A conic gives a map from points to lines. With it, the tangent lines of a conic become a conic of the dual plane, and each theorem about points of a conic gives a theorem about its tangent lines. In this section $F$ is a field with $1 + 1 \ne 0$, and $C = C_S$ is a projective conic.

::: definition def:pmap-polar (Polar)
The **polar** of the point $P = [p]$ with respect to $C_S$ is the line with coordinates $[Sp]$. It is the set of points $[x]$ with $p^{\mathsf T} S x = 0$.
:::

::: lean def:pmap-polar
:::

Since $S$ is invertible, every line is the polar of exactly one point: the line $[l]$ is the polar of $[S^{-1} l]$.

::: proposition prop:pmap-polar-symmetry (Polars and tangent lines) {lean="none: this library has not stated it yet"}
1. The point $Q$ lies on the polar of $P$ if and only if $P$ lies on the polar of $Q$.
2. If $P$ lies on $C$, its polar meets $C$ only at $P$, and every other line through $P$ meets $C$ in a second point. So the polar of $P$ is the tangent line at $P$.
3. If $P$ is not on $C$ and its polar meets $C$ at $T_1$ and $T_2$, then $PT_1$ and $PT_2$ are the tangent lines at $T_1$ and $T_2$.
:::

::: proof
Part 1 holds because $S$ is symmetric: $p^{\mathsf T} S q = q^{\mathsf T} S p$.

For part 2, let $Q = [q] \ne P$. The points of the line $PQ$ other than $P$ are $[\lambda p + q]$, and
$$(\lambda p + q)^{\mathsf T} S (\lambda p + q) = 2\lambda\, p^{\mathsf T} S q + q^{\mathsf T} S q,$$
since $p^{\mathsf T} S p = 0$. If $p^{\mathsf T} S q \ne 0$, one value of $\lambda$ gives a second point of $C$. If $p^{\mathsf T} S q = 0$, the line $PQ$ is the polar of $P$. Then $q^{\mathsf T} S q \ne 0$. Otherwise the form vanishes on the plane $U$ spanned by $p$ and $q$, so $U$ lies in its own orthogonal space $U^{\perp}$, which has dimension $1$. So the polar meets $C$ only at $P$.

For part 3, $T_1$ lies on the polar of $P$, so by part 1, $P$ lies on the polar of $T_1$. This is the tangent line at $T_1$ by part 2. The same holds for $T_2$.
:::

For the unit circle, with $S = \operatorname{diag}(1, 1, -1)$, the polar of the point $(p_1, p_2)$ is the line $p_1 x + p_2 y = 1$. For a point outside the circle it is the line $T_1T_2$ of @fig:pmap-polar. For a point on the circle it is the tangent line, as part 2 says. For the centre it is the line at infinity.

::: figure fig:pmap-polar {fig=g2-pmap-polar width=0.55}
The polar of a point $P$ outside a circle. The two tangent lines from $P$ touch the circle at $T_1$ and $T_2$, and the polar of $P$ is the line $T_1T_2$.
:::

Six distinct points $A, B, C, D, E, F$ of a conic, taken in this order, form a hexagon, as in @fig:pmap-pascal, with sides $AB$, $BC$, $CD$, $DE$, $EF$ and $FA$. The sides $AB$ and $DE$ are opposite, and so are $BC$ and $EF$, and $CD$ and $FA$. Two opposite sides are distinct lines, because a line meets a conic in at most two points.

::: theorem thm:pmap-pascal (Pascal's theorem) {lean="none: the proof is long and is left to a later pass"}
Let $A, B, C, D, E, F$ be six distinct points of a projective conic. Then the points $X = AB \cap DE$, $Y = BC \cap EF$ and $Z = CD \cap FA$ lie on one line.
:::

::: proof
By @thm:pmap-conic-normal-form we can take the conic $xz = y^2$, with the points $p(s) = [1 : s : s^2]$ for $s \in F$ and $p(\infty) = [0 : 0 : 1]$ of @prop:pmap-conic-parametrization. An invertible $2 \times 2$ matrix acts on $[s:t]$, and so on $[s^2 : st : t^2]$ by a linear map of $F^3$. This map is invertible, and it maps the conic to itself. By @thm:pmap-three-points it can move any three points of the conic to any three others. So we can take $A = p(\infty)$, $B = p(0)$ and $C = p(1)$, and $D = p(d)$, $E = p(e)$, $F = p(f)$.

For finite $s \ne t$, the line through $p(s)$ and $p(t)$ is $[st : -(s + t) : 1]$, and the line through $p(s)$ and $p(\infty)$ is $[s : -1 : 0]$. You can check both by substitution. The meets of opposite sides are
$$X = [1 : 0 : -de], \quad Y = [e + f - 1 : ef : ef], \quad Z = [1 : f : f + df - d].$$
Expand the determinant of the matrix with these rows along the first row:
$$1 \cdot \big(ef(f + df - d) - ef \cdot f\big) - de\big((e + f - 1)f - ef\big) = def(f - 1) - def(f - 1) = 0.$$
So $X$, $Y$ and $Z$ lie on one line.
:::

::: figure fig:pmap-pascal {fig=g2-pmap-pascal width=0.85}
Pascal's theorem for six points on an ellipse. The hexagon $ABCDEF$ crosses itself. Its three pairs of opposite sides meet at $X$, $Y$ and $Z$, which lie on one line.
:::

We call @thm:pmap-pascal **Pascal's theorem**, and the line through $X$, $Y$ and $Z$ is the Pascal line of the hexagon. Pascal found the theorem for a circle at the age of sixteen, and from the circle he got it for all conics by projection [@pascal1640]. If the conic is replaced by a pair of lines, with $A$, $C$, $E$ on one line and $B$, $D$, $F$ on the other, the same statement is the theorem of Pappus. We proved it in @thm:rpp-pappus. Over $\mathbb{R}$ you get it again from Pascal's theorem by a limit in @exr:pmap-pappus.

A line $[l]$ is tangent to $C_S$ when $l = Sp$ for a point $[p]$ of $C_S$. Since $p = S^{-1}l$, this means $l^{\mathsf T} S^{-1} l = 0$. So the tangent lines of $C_S$ form the conic $C_{S^{-1}}$ of the dual plane. The dual of Pascal's theorem is now a theorem in its own right, drawn in @fig:pmap-brianchon.

::: theorem thm:pmap-brianchon (Brianchon's theorem) {lean="none: the proof needs the theorem of Pascal and duality for conics, which this library has not stated yet"}
Let $a_1, \dots, a_6$ be six distinct tangent lines of a projective conic, and let $V_i = a_i \cap a_{i+1}$, with $a_7 = a_1$. Then the lines $V_1V_4$, $V_2V_5$ and $V_3V_6$ pass through one point.
:::

::: proof
The lines $a_1, \dots, a_6$ are six points of the conic $C_{S^{-1}}$ of the dual plane. Apply @thm:pmap-pascal to the hexagon $a_1 a_2 \cdots a_6$ there. Its sides are the points $V_i$. The meets of opposite sides are the lines $V_1V_4$, $V_2V_5$ and $V_3V_6$, and they lie on one line of the dual plane. That is, they pass through one point.
:::

::: figure fig:pmap-brianchon {fig=g2-pmap-brianchon width=0.6}
Brianchon's theorem. Six tangent lines of an ellipse form a hexagon with vertices $V_1, \dots, V_6$. The three diagonals $V_1V_4$, $V_2V_5$ and $V_3V_6$ meet at one point.
:::

Brianchon found his theorem in 1806 by taking the polar of Pascal's figure [@brianchon1806]. This was more than 150 years after Pascal, and it was one of the first uses of duality.

::: check chk:pmap-pascal
1. Find the polar of the point $(0, 3)$ with respect to the unit circle.
2. For which points $P$ is the polar of $P$ the line at infinity of the chart $z = 1$, for the conic $xz = y^2$?
3. Over $\mathbb{F}_5$, how many hexagons of distinct points does a conic have, as ordered lists of six points?
:::
