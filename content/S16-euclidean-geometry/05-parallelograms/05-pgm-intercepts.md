---
title: Equal intercepts and the midpoint parallelogram
---

A sheet of lined paper has equally spaced parallel lines. Lay a ruler across the lines at a slant, and the lines cut the edge of the ruler into equal pieces. Tilt the ruler more, and the pieces get longer, but they stay equal to each other. The pieces that the lines cut from a transversal are called intercepts. This section proves that equal intercepts on one transversal give equal intercepts on every transversal.

::: theorem thm:pgm-equal-intercepts (Equal intercepts)
Let $\ell_1$, $\ell_2$ and $\ell_3$ be three parallel lines. Let a transversal $t$ meet them at $A_1$, $A_2$ and $A_3$, with $A_1 A_2 = A_2 A_3$, and let another transversal $s$ meet them at $B_1$, $B_2$ and $B_3$. Then $B_1 B_2 = B_2 B_3$.
:::

@fig:pgm-intercepts shows the lines and the extra segment that the proof uses.

::: figure fig:pgm-intercepts {fig=s16-pgm-intercepts width=0.6}
Three parallel lines cut equal pieces from $t$, and so they cut equal pieces from $s$. The segment $A_1 B_3$ crosses $\ell_2$ at its midpoint $X$.
:::

::: proof
If $B_3 = A_3$, then $A_2$ is the midpoint of the side $A_1 A_3$ of the triangle $A_1 B_1 A_3$, and $\ell_2$ is the line through $A_2$ parallel to $A_1 B_1$. By @thm:pgm-midpoint-converse, $\ell_2$ meets $B_1 B_3$ at its midpoint, which is $B_2$. The case $B_1 = A_1$ is the same. If $s$ is parallel to $t$, the quadrilaterals $A_1 A_2 B_2 B_1$ and $A_2 A_3 B_3 B_2$ are parallelograms, and @thm:pgm-properties gives $B_1 B_2 = A_1 A_2 = A_2 A_3 = B_2 B_3$.

In the other cases, join $A_1$ to $B_3$. First, the segment $A_1 B_3$ crosses $\ell_2$. Indeed, $A_1$ and $A_3$ are on opposite sides of $\ell_2$, because $A_2$ is between them. And $A_3$ and $B_3$ are on the same side of $\ell_2$, because the segment $A_3 B_3$ lies on $\ell_3$, which does not meet $\ell_2$. So $A_1$ and $B_3$ are on opposite sides of $\ell_2$, and by Axiom 3 (b) the segment $A_1 B_3$ meets $\ell_2$ at a point $X$.

In the triangle $A_1 A_3 B_3$, the point $A_2$ is the midpoint of $A_1 A_3$, and $\ell_2$ is the line through $A_2$ parallel to $A_3 B_3$. By @thm:pgm-midpoint-converse, $\ell_2$ meets $A_1 B_3$ at its midpoint, so $X$ is the midpoint of $A_1 B_3$. Now in the triangle $B_3 B_1 A_1$, the point $X$ is the midpoint of $B_3 A_1$, and $\ell_2$ is the line through $X$ parallel to $A_1 B_1$. By @thm:pgm-midpoint-converse again, $\ell_2$ meets $B_3 B_1$ at its midpoint. This point is on $\ell_2$ and on $s$, so it is $B_2$. So $B_1 B_2 = B_2 B_3$.
:::

The theorem extends to any number of parallel lines. If the lines $\ell_1, \ell_2, \dots, \ell_n$ are parallel and cut equal pieces $A_1 A_2 = A_2 A_3 = \dots = A_{n-1} A_n$ from one transversal, apply the theorem to each three lines in a row. Each piece on the other transversal equals its neighbour, so all the pieces are equal. Chapter 6 uses this form to prove that parallel lines divide transversals in the same ratio.

::: example ex:pgm-divide
We divide a segment $AB$ into three equal parts with ruler and compasses. Look at @fig:pgm-divide.

1. Draw any ray from $A$ that is not on the line $AB$.
2. With the compasses, mark points $P_1$, $P_2$ and $P_3$ on the ray with $AP_1 = P_1 P_2 = P_2 P_3$.
3. Join $P_3$ to $B$.
4. Through $P_1$ and $P_2$, draw the lines parallel to $P_3 B$. To draw a parallel, copy the angle at $P_3$ to $P_2$ and to $P_1$, as in S12, Chapter 1. Equal corresponding angles give parallel lines by @cor:pll-corresponding-parallel.
5. The two lines meet $AB$ at $Q_1$ and $Q_2$. Then $AQ_1 = Q_1 Q_2 = Q_2 B$.

Why: draw also the line through $A$ parallel to $P_3 B$. The four parallel lines cut equal pieces from the ray, so by @thm:pgm-equal-intercepts they cut equal pieces from $AB$. The same method divides a segment into any number of equal parts.
:::

::: figure fig:pgm-divide {fig=s16-pgm-divide width=0.57}
Dividing $AB$ into three equal parts. The lines through $P_1$ and $P_2$ are parallel to $P_3 B$.
:::

## The midpoint parallelogram

Now we can answer the question of @fig:pgm-opening. Pierre Varignon gave the theorem in a book that was printed in 1731, after his death [@oconnor2007v].

::: theorem thm:pgm-varignon (Varignon's theorem)
Let $ABCD$ be a convex quadrilateral, and let $P$, $Q$, $R$ and $S$ be the midpoints of the sides $AB$, $BC$, $CD$ and $DA$. Then $PQRS$ is a parallelogram. Its sides are parallel to the diagonals of $ABCD$ and half as long: $PQ = SR = \tfrac{1}{2} AC$ and $QR = PS = \tfrac{1}{2} BD$.
:::

@fig:pgm-varignon shows the idea of the proof: cut $ABCD$ along a diagonal.

::: figure fig:pgm-varignon {fig=s16-pgm-varignon width=0.53}
The proof of Varignon's theorem. The diagonal $AC$ cuts $ABCD$ into the triangles $ABC$ and $ACD$. The midsegments $PQ$ and $SR$ of the two triangles are both parallel to $AC$.
:::

::: proof
In the triangle $ABC$, $PQ$ is a midsegment, so $PQ \parallel AC$ and $PQ = \tfrac{1}{2} AC$ by @thm:pgm-midpoint. In the triangle $ADC$, $SR$ is a midsegment, so $SR \parallel AC$ and $SR = \tfrac{1}{2} AC$. In the same way the diagonal $BD$ gives $QR \parallel BD$, $PS \parallel BD$ and $QR = PS = \tfrac{1}{2} BD$.

The lines $PQ$ and $SR$ are different lines. Indeed, by @lem:pgm-diagonals, $B$ and $D$ are on opposite sides of the line $AC$. The point $P$ is on the ray $AB$, so it is on the side of $B$, by @lem:prf-ray-one-side, and $S$ is on the side of $D$. The line $PQ$ does not meet the line $AC$, so all its points are on the side of $P$, and the line $SR$ is on the side of $S$. So the two lines have no common point. Both are parallel to $AC$, so by @cor:pll-transitive they are parallel to each other. In the same way $QR \parallel PS$. So $PQRS$ is a parallelogram.
:::

The theorem holds also for a quadrilateral with a dent, as in @fig:pgm-opening (b). There one of the diagonals is outside, and in the proof we must choose which diagonal to use for the sides of the lines; @exr:pgm-varignon-dent asks for the details. The parallelogram $PQRS$ also has a simple perimeter: $PQ + QR + RS + SP = AC + BD$, the sum of the diagonals of $ABCD$.

::: remark rem:pgm-varignon-family
The shape of $PQRS$ depends only on the diagonals of $ABCD$, by the theorem. So $PQRS$ is a rhombus when $AC = BD$, and a rectangle when $AC \perp BD$, by the results of @sec:pgm-special. For example, the midpoints of the sides of a rectangle form a rhombus, and the midpoints of the sides of a kite form a rectangle.
:::

::: check chk:pgm-intercepts
1. Four parallel lines cut a transversal into three pieces of 2 cm each. They cut a second transversal at $B_1$, $B_2$, $B_3$ and $B_4$, with $B_1 B_4 = 12$ cm. Find $B_1 B_2$.
2. The diagonals of a convex quadrilateral are 10 and 16. Find the perimeter of its midpoint parallelogram.
3. The midpoints of the sides of a square are joined. What shape do they form?
:::
