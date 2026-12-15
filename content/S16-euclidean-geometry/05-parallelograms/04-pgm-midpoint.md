---
title: The midpoint theorem
---

Let $ABC$ be a triangle, and let $M$ and $N$ be the midpoints of the sides $AB$ and $AC$. The segment $MN$ is a **midsegment** of the triangle. Each triangle has three midsegments, one for each pair of sides. Draw a few triangles and measure: the midsegment $MN$ always looks parallel to $BC$ and half as long.

::: theorem thm:pgm-midpoint (The midpoint theorem)
Let $M$ and $N$ be the midpoints of the sides $AB$ and $AC$ of the triangle $ABC$. Then $MN \parallel BC$ and $MN = \tfrac{1}{2} BC$.
:::

The idea of the proof is to double the midsegment. Extend $MN$ beyond $N$ to a point $P$ with $NP = MN$. Then $MP$ is twice $MN$, and we show that $MBCP$ is a parallelogram, so that $MP = BC$. @fig:pgm-midpoint (b) shows the construction. The proof needs care with the sides of lines, so we write it in two columns, and we explain rows 7 and 8 after it.

::: figure fig:pgm-midpoint {fig=s16-pgm-midpoint width=0.83}
(a) The midsegment $MN$ is parallel to $BC$ and half as long. (b) The proof: $P$ is on the ray $MN$ with $NP = MN$. The triangles $AMN$ and $CPN$ are congruent, and so are $MBC$ and $CPM$.
:::

::: proof
| Statement | Reason |
| --- | --- |
| 1. There is a point $P$ with $N$ between $M$ and $P$ and $NP = NM$ | the ruler axiom, @def:prf-axiom-ruler |
| 2. $AN = CN$ and $\angle ANM = \angle CNP$ | $N$ is the midpoint of $AC$; vertically opposite angles, @thm:prf-vertical-angles |
| 3. $\triangle ANM \cong \triangle CNP$ | SAS, @def:cgr-axiom-sas, with 2 and $NM = NP$ |
| 4. $CP = AM = MB$ and $\angle NAM = \angle NCP$ | corresponding parts of 3; $M$ is the midpoint of $AB$ |
| 5. $M$ and $P$ are on opposite sides of the line $AC$ | the segment $MP$ meets the line $AC$ at $N$, Axiom 3 (a), @def:prf-axiom-plane |
| 6. $AB \parallel CP$ | by 4 and 5, $\angle MAC$ and $\angle PCA$ are equal alternate angles, @thm:pll-alternate-parallel |
| 7. $B$ and $P$ are on opposite sides of the line $MC$ | see below |
| 8. $\angle BMC = \angle PCM$ | alternate angles of the transversal $MC$ of the parallel lines $AB$ and $CP$, with 7, @thm:pll-parallel-alternate |
| 9. $\triangle MBC \cong \triangle CPM$ | SAS, with $MB = CP$ from 4, 8, and the common side $MC$ |
| 10. $BC = PM$ and $\angle BCM = \angle PMC$ | corresponding parts of 9 |
| 11. $MP \parallel BC$ | by 7 and 10, $\angle PMC$ and $\angle BCM$ are equal alternate angles, @thm:pll-alternate-parallel |
| 12. $MN \parallel BC$ and $MN = \tfrac{1}{2} MP = \tfrac{1}{2} BC$ | $N$ is on the line $MP$ and is its midpoint; 10 and 11 |
:::

Row 7 uses @lem:prf-ray-one-side three times. The point $M$ is on the line $MC$, and $B$ is on the ray opposite to the ray $MA$, so $B$ is on the other side of the line $MC$ from $A$. The point $C$ is on the line $MC$, and $N$ is on the ray $CA$, so $N$ is on the side of $A$. Last, $M$ is on the line $MC$, and $P$ is on the ray $MN$, so $P$ is on the side of $N$, which is the side of $A$. So $P$ and $B$ are on opposite sides. A figure shows this at a glance. The proof must not take it from the figure, because the figure of a false proof also looks right, as in @pit:cgr-all-isosceles.

Row 8 is the only row that uses Axiom 6. So the midpoint theorem is a theorem of Euclidean geometry, and it needs the parallel axiom. In @exr:pgm-midpoint-parallelogram you give a proof with @thm:pgm-tests (d). That proof assumes that $MBCP$ is convex, and the assumption carries the work of rows 7 and 8.

::: example ex:pgm-pond
A pond lies between two posts $B$ and $C$, so we cannot measure $BC$ with a tape. Choose a point $A$ from which both posts can be reached on dry ground. Measure $AB$ and $AC$, and mark their midpoints $M$ and $N$. Measure $MN$. If $MN = 23$ m, then $BC = 46$ m by @thm:pgm-midpoint.
:::

The converse of the midpoint theorem starts from a parallel line instead of a second midpoint.

::: theorem thm:pgm-midpoint-converse (Converse of the midpoint theorem)
Let $M$ be the midpoint of the side $AB$ of the triangle $ABC$. The line through $M$ parallel to $BC$ meets the side $AC$ at its midpoint.
:::

::: proof
Let $N$ be the midpoint of $AC$. By @thm:pgm-midpoint, the line $MN$ is parallel to $BC$. The given line is also parallel to $BC$ and passes through $M$. The point $M$ is not on the line $BC$, so by Axiom 6 (@def:pll-axiom-parallel) there is only one line through $M$ parallel to $BC$. So the given line is the line $MN$, and it meets $AC$ at $N$.
:::

This proof follows the pattern of @thm:pll-parallel-alternate: build the object that has the property, then show by a uniqueness axiom that it is the object we started with.

The three midsegments of a triangle cut it into four triangles. By the midpoint theorem each midsegment is half of a side, so the four small triangles have the same three sides, and by SSS they are congruent (@exr:pgm-medial). The middle one is the medial triangle, and its perimeter is half the perimeter of $ABC$.

::: check chk:pgm-midpoint
1. The sides of a triangle are 6, 8 and 11. How long are its three midsegments?
2. In the triangle $ABC$, $M$ is the midpoint of $AB$, and the line through $M$ parallel to $BC$ meets $AC$ at $X$. If $AC = 9$, find $AX$.
3. In the proof of @thm:pgm-midpoint, why can row 6 use @thm:pll-alternate-parallel, which does not need Axiom 6, while row 8 needs @thm:pll-parallel-alternate?
:::
