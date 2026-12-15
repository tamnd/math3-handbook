---
title: Polygonal regions and the axioms of area
---

A triangle, in this book, is three segments. Its area belongs to the part of the plane that the segments fence in. So first we name that part. A point is inside the triangle $ABC$ when three things hold. It lies on the side of the line $BC$ where $A$ is, on the side of the line $CA$ where $B$ is, and on the side of the line $AB$ where $C$ is (Axiom 3, @def:prf-axiom-plane). The triangle together with the points inside it is the *triangular region* $ABC$.

::: definition def:ara-polygonal-region (Polygonal region)
A **polygonal region** is a figure that can be cut into finitely many triangular regions, so that any two of the triangular regions meet in at most a common vertex or a piece of a common side. Two regions *do not overlap* when no point is inside both of them. They may share points of their edges.
:::

The region of a convex polygon is a polygonal region: the diagonals from one vertex cut it into triangles, as in the proof of @thm:pll-polygon-sum. @fig:ara-regions shows a region with a dent, cut into triangles in two ways. The L of @fig:ara-opening is a polygonal region, and so is a figure made of two squares that touch only at a corner. A circular disc is not, because no finite set of triangles fills it exactly.

::: figure fig:ara-regions {fig=s16-ara-regions width=0.7}
One polygonal region cut into triangles in two ways. (a) Five triangles. (b) Four triangles. The axioms of area give one number for the region, whichever cut we use.
:::

## The axioms

We write $\operatorname{area}(R)$ for the area of the region $R$, and $\operatorname{area}(ABC)$ or $\operatorname{area}(ABCD)$ for the area of the region of a triangle or a polygon.

::: definition def:ara-axiom-area (Axiom 7: area)
To each polygonal region $R$ belongs a number $\operatorname{area}(R)$, its area, with these properties.

(a) $\operatorname{area}(R) \ge 0$.

(b) If $\triangle ABC \cong \triangle DEF$, then $\operatorname{area}(ABC) = \operatorname{area}(DEF)$.

(c) If $R$ is made of two polygonal regions $R_1$ and $R_2$ that do not overlap, then $\operatorname{area}(R) = \operatorname{area}(R_1) + \operatorname{area}(R_2)$.

(d) The region of a rectangle with the sides $a$ and $b$ has the area $ab$.
:::

Part (d) with $a = b = 1$ says that the unit square has the area 1. When the ruler of Axiom 2 measures in centimetres, the unit square is a square centimetre, and areas come out in cm². Part (c) extends at once to any number of pieces: cut off one piece at a time. Part (b) speaks about triangles only. Two congruent polygons have equal areas too, because the same cut into triangles works for both, and the matching triangles are congruent.

Read the axiom with care. It does not say how to find the area of a region. It says that each region has an area, one number, and that the four rules hold. So @fig:ara-regions (a) and (b) must give the same sum. Is that a danger? Could two cuts of one region give two different sums, so that no such number exists? @rem:ara-safe in @sec:ara-polygons comes back to this question.

::: example ex:ara-l-shape (The L of the opening)
The L of @fig:ara-opening (a) is made of a rectangle with the sides 2 and 1 and a unit square, which do not overlap. By (d) and (c), its area is $2 \cdot 1 + 1 = 3$. The square in (b) has the area $\sqrt3 \cdot \sqrt3 = 3$ by (d). The axiom answers the first question of the opening: a square with the side $\sqrt3$ has the area 3 because Axiom 7 (d) says so.
:::

::: proposition prop:ara-parts (A part has no more area than the whole)
If a polygonal region $S$ is made of the polygonal regions $R$ and $T$, which do not overlap, then $\operatorname{area}(R) \le \operatorname{area}(S)$, and $\operatorname{area}(T) = \operatorname{area}(S) - \operatorname{area}(R)$.
:::

::: proof
By (c), $\operatorname{area}(S) = \operatorname{area}(R) + \operatorname{area}(T)$, and by (a), $\operatorname{area}(T) \ge 0$.
:::

## Why the rectangle is an axiom

::: remark rem:ara-rectangle-axiom (Could we prove part (d)?)
Suppose we keep (a), (b) and (c), and replace (d) by the weaker rule that the unit square has the area 1. How far do we get? Squares with the side 1 are congruent, so they have equal areas (cut each into two congruent triangles). A rectangle with the sides 3 and 2 is made of 6 unit squares, as in @fig:ara-rectangle (a), so its area is 6. The same works for all whole numbers. Next, the unit square is made of $q^2$ small squares with the side $\tfrac1q$, so each of them has the area $\tfrac1{q^2}$. A rectangle with the sides $\tfrac pq$ and $\tfrac rq$ is made of $pr$ small squares, so its area is $\tfrac{pr}{q^2} = \tfrac pq \cdot \tfrac rq$ (@fig:ara-rectangle (b)). Every two fractions can be written with a common denominator, so (d) holds when both sides are fractions.

For a side like $\sqrt2$ the counting fails. Take the rectangle $R$ with the sides $\sqrt2$ and $1$. It contains a rectangle with the sides $1.41$ and $1$, and it is part of a rectangle with the sides $1.42$ and $1$. By @prop:ara-parts, $1.41 \le \operatorname{area}(R) \le 1.42$. With more decimals of $\sqrt2$ the bounds come closer, and the only number between all of them is $\sqrt2$. So (d) holds here too, but the proof needs this squeeze, a limit, and the real numbers behind it. Euclid met the same problem with ratios, as @rem:smr-not-fractions told. We take (d) as an axiom and spend the effort on geometry instead. @exr:ara-fractions asks you to write out the steps for fractions.
:::

::: figure fig:ara-rectangle {fig=s16-ara-rectangle width=0.62}
(a) A rectangle with the sides 3 and 2 is made of 6 unit squares. (b) The unit square is made of 9 squares with the side $\tfrac13$. The shaded rectangle with the sides $\tfrac23$ and $\tfrac13$ is made of 2 of them, so its area is $\tfrac29$.
:::

::: pitfall pit:ara-perimeter (Equal perimeters, different areas)
A common mistake is to think that figures with equal perimeters have equal areas. A rectangle with the sides 9 cm and 1 cm and a square with the side 5 cm both have the perimeter 20 cm. Their areas are 9 cm² and 25 cm². Cutting and moving pieces keeps the area, but it can change the perimeter by any amount.
:::

::: check chk:ara-axioms
1. A region is made of a square with the side 4 cm and a rectangle with the sides 4 cm and 3 cm, which share a side. Which parts of Axiom 7 give its area, and what is it?
2. Is a figure made of two triangles that share only one vertex a polygonal region?
3. Why does Axiom 7 (b) speak of triangles only, and not of all polygons?
:::
