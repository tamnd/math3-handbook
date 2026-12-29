---
title: Brianchon's theorem
---

Replace the six points of Pascal's theorem by the six tangents at these points. Their meeting points form a hexagon around the circle, and the polars of Chapter 11 turn the three points of Pascal's line into three lines through one point.

## Six tangents of a circle

Let $A$, $B$, $C$, $D$, $E$, $F$ be six different points of a circle $\omega$ with the centre $O$. Let $a$, $b$, $c$, $d$, $e$, $f$ be the tangents at these points. Assume that no two neighbours in this list are parallel, so $a \nparallel b$, $b \nparallel c$, and so on up to $f \nparallel a$. Put
$$ P_1 = a \cap b, \quad P_2 = b \cap c, \quad P_3 = c \cap d, \quad P_4 = d \cap e, \quad P_5 = e \cap f, \quad P_6 = f \cap a . $$
The hexagon $P_1 P_2 P_3 P_4 P_5 P_6$ is *circumscribed* about $\omega$, and $P_1P_4$, $P_2P_5$, $P_3P_6$ are its *diagonals*. The tangents at two points are parallel exactly when the two points are the ends of a diameter. So no side $AB$, $BC$, $\ldots$, $FA$ of the hexagon $ABCDEF$ passes through $O$. The next statement is **Brianchon's theorem**.

::: theorem thm:pbf-brianchon (Brianchon's theorem) {lean="none: G24 writes no Lean; Mathlib has no theorem of Brianchon"}
In this setting the points $P_1, \ldots, P_6$ are different, and the three diagonals $P_1P_4$, $P_2P_5$, $P_3P_6$ are three different lines. They pass through one point or are parallel.
:::

@fig:pbf-brianchon shows the six tangents and the point of the diagonals.

::: figure fig:pbf-brianchon {fig=g24-pbf-brianchon width=0.55}
Six tangents of $\omega$ form the hexagon $P_1 \ldots P_6$. Its three diagonals meet at $Q$, the pole of the Pascal line of $ABCDEF$.
:::

::: proof
*The vertices are poles.* The point $P_1$ lies on $a$, and $P_1 \ne A$, because $b$ meets $\omega$ only at $B$. So $P_1$ is outside $\omega$, and the tangents from $P_1$ touch at $A$ and $B$. By La Hire's theorem (c) (@prop:plh-la-hire), the polar of $P_1$ is the line $AB$. In the same way the polars of $P_2, \ldots, P_6$ are $BC$, $CD$, $DE$, $EF$, $FA$. These six lines are different by (P1) of @sec:pbf-pascal, and a point has only one polar. So the points $P_1, \ldots, P_6$ are different.

*The diagonals are polars.* The lines $AB$ and $DE$ are different. If they meet at $X$, then $X \ne O$, as $AB$ does not pass through $O$. The point $X$ lies on $AB$, the polar of $P_1$, so $P_1$ lies on the polar of $X$ by La Hire's theorem (b). So does $P_4$. If $P_1 = P_4$, its polar would be $AB$ and $DE$ at once. So $P_1 \ne P_4$, and $P_1P_4$ is the polar of $X$. If $AB \parallel DE$, then $OP_1 \perp AB$ and $OP_4 \perp DE$, since a polar is perpendicular to the line from $O$ to its pole. So $P_1P_4$ is the line through $O$ perpendicular to $AB$. The same holds for the two other diagonals. Recall also that no polar passes through $O$, and that a line through $O$ has no pole.

*Pascal's theorem.* Let $X$, $Y$, $Z$ be the points of @thm:pbf-pascal for the hexagon $ABCDEF$. A change of the names $A \to B \to \cdots \to F \to A$ moves the names $P_1, \ldots, P_6$ in the same way and keeps the three diagonals.

(a) If no two opposite sides are parallel, then $X$, $Y$, $Z$ are different points of a line $p$, and the diagonals are their polars. These are different lines, because different points have different polars. If $O$ is not on $p$, let $Q$ be the pole of $p$. Then $X$ lies on the polar of $Q$, so $Q$ lies on the polar of $X$ by La Hire's theorem (b). In the same way $Q$ lies on all three diagonals. If $O$ is on $p$, the polar of $X$ is perpendicular to $OX$, which is $p$. So all three diagonals are perpendicular to $p$, and they are parallel.

(b) If exactly one pair is parallel, change the names so that $AB \parallel DE$. Then $P_1P_4$ is the line $n$ through $O$ perpendicular to $AB$. The points $Y$ and $Z$ are different, $YZ \parallel AB$, and $P_2P_5$ and $P_3P_6$ are the polars of $Y$ and $Z$. These polars are different, and neither is $n$, which passes through $O$. If $O$ is not on $YZ$, the pole $Q$ of $YZ$ lies on both polars. It also lies on the perpendicular from $O$ to $YZ$, which is $n$. If $O$ is on $YZ$, both polars are perpendicular to $YZ$, so all three diagonals are parallel.

(c) If all three pairs are parallel, all three diagonals pass through $O$. They are perpendicular to $AB$, $BC$, $CD$, and these three lines have different directions. Indeed, $AB \parallel CD$ would give $DE \parallel CD$, but these two lines meet at $D$.
:::

For a regular hexagon of tangents, the case (c) holds, and the diagonals meet at $O$.

## Quadrilaterals around a circle

When two of the six points come together, two tangents become one. We do not take a limit here. For four tangents the statement has a short direct proof with lengths.

::: corollary cor:pbf-circumscribed (Circumscribed quadrilaterals) {lean="none: G24 writes no Lean; Mathlib has no theorem of Brianchon"}
Let a convex quadrilateral $P_1P_2P_3P_4$ have an incircle $\omega$, which touches $P_1P_2$ at $L$, $P_2P_3$ at $M$, $P_3P_4$ at $N$ and $P_4P_1$ at $K$. Then the lines $P_1P_3$, $P_2P_4$, $KM$ and $LN$ pass through one point.
:::

::: proof
The touch points are inner points of the sides. Let $t_i$ be the length of the tangent from $P_i$, so $\lvert P_1L \rvert = \lvert P_1K \rvert = t_1$, and so on (@thm:cir-equal-tangents). The line $LN$ cuts the quadrilateral into two parts, one with $P_2$, $P_3$ and one with $P_4$, $P_1$. So $P_1$ and $P_3$ lie on opposite sides of $LN$, and $LN$ meets the segment $P_1P_3$ at a point $Y$.

The reflection in the perpendicular bisector of $LN$ takes $\omega$ to itself and exchanges $L$ and $N$. So it exchanges the tangents at $L$ and at $N$, and the lines $P_1P_2$ and $P_3P_4$ make the same angle $\theta$ with $LN$. Hence
$$ \frac{\lvert P_1Y \rvert}{\lvert YP_3 \rvert} = \frac{\operatorname{dist}(P_1, LN)}{\operatorname{dist}(P_3, LN)} = \frac{t_1 \sin\theta}{t_3 \sin\theta} = \frac{t_1}{t_3} . $$
In the same way $KM$ separates $P_1$ from $P_3$ and meets $P_1P_3$ at the point with the same ratio $t_1/t_3$, which is $Y$. On the diagonal $P_2P_4$, both lines $LN$ and $KM$ pass through the point $Y'$ with $\lvert P_2Y' \rvert / \lvert Y'P_4 \rvert = t_2/t_4$.

The lines $LN$ and $KM$ are different, since $KM$ meets $\omega$ only at $K$ and $M$. Two different lines have at most one common point, so $Y = Y'$, and the four lines pass through $Y$.
:::

## The centre and the Newton line

Write $[PQR]$ for the signed area of a triangle (@def:cev-signed-area).

::: proposition prop:pbf-newton (The centre of the incircle) {lean="none: G24 writes no Lean; the proof is a computation with signed areas"}
Let $ABCD$ be a convex quadrilateral with an incircle with the centre $I$, and let $M$ and $N$ be the midpoints of the diagonals $AC$ and $BD$.

(a) If $ABCD$ is not a parallelogram, then $M \ne N$, and $I$ lies on the line $MN$. When no two sides are parallel, this is the Newton line of @thm:cev-newton-line.

(b) If $ABCD$ is a parallelogram, then it is a rhombus, and $I = M = N$.
:::

::: proof
With the bracket $[U, V]$ of Chapter 4, $2[PAB] = [A - P, B - P] = [A, B] + [P, A - B]$. So
$$ f(P) = [PAB] + [PCD] - [PBC] - [PDA] = c_0 + [P, w] , \qquad w = A - B + C - D , $$
with a constant $c_0$. As $M$ is the midpoint of $AC$, @lem:cev-signed-rules (b) and (e) give $[MAB] = \tfrac12 [CAB] = [MBC]$ and $[MCD] = \tfrac12 [ACD] = [MDA]$, so $f(M) = 0$. In the same way $f(N) = 0$. Let $r$ be the radius, and let $ABCD$ run counterclockwise. Then $f(I) = \tfrac12 r \bigl( \lvert AB \rvert + \lvert CD \rvert - \lvert BC \rvert - \lvert DA \rvert \bigr)$. Each side is the sum of two tangent lengths, so both sums equal $t_A + t_B + t_C + t_D$, and $f(I) = 0$. For the other orientation all signs change.

Now $w = 0$ exactly when $A + C = B + D$, that is $M = N$, and this holds exactly for a parallelogram.

(a) Here $w \ne 0$, so the points with $f(P) = 0$ form a line. It contains $M$, $N$ and $I$, and $M \ne N$.

(b) Opposite sides of a parallelogram are equal, and $\lvert AB \rvert + \lvert CD \rvert = \lvert BC \rvert + \lvert DA \rvert$ from above. So all four sides are equal. The triangles $ABC$ and $ADC$ are congruent by SSS, so $AC$ bisects the angles at $A$ and at $C$. In the same way $BD$ bisects the angles at $B$ and $D$. The centre $I$ lies on these bisectors, so $I$ is the common point $M = N$ of the diagonals.
:::

::: check chk:pbf-brianchon
1. In @thm:pbf-brianchon, why does no side $AB$ of the hexagon $ABCDEF$ pass through $O$?
2. Where do the diagonals of a regular hexagon of tangents meet, and which case of the proof is this?
3. Where does the proof of @prop:pbf-newton use the incircle?
4. A convex kite $ABCD$ with $\lvert AB \rvert = \lvert AD \rvert$ and $\lvert CB \rvert = \lvert CD \rvert$, which is not a rhombus, has an incircle. Where is $I$ on the Newton line?
:::
