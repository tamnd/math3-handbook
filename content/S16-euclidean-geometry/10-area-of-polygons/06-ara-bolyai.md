---
title: Cutting one polygon into another
---

We come back to the second question of the opening. Can the L be cut into pieces that make the square with the side $\sqrt3$?

::: definition def:ara-equidecomposable (Equidecomposable)
Two polygonal regions $P$ and $Q$ are **equidecomposable** when $P$ can be cut into triangular regions $T_1, \dots, T_n$ and $Q$ into triangular regions $T_1', \dots, T_n'$, each set without overlaps, such that $T_k \cong T_k'$ for each $k$.
:::

In words: we cut $P$ into pieces, move each piece by a rigid motion, and put the pieces together without overlap to make $Q$. The pieces may be polygons, not only triangles, because each polygonal piece can be cut further into triangles, in the same way in $P$ and in $Q$. Axiom 7 (b) and (c) give at once one direction.

::: proposition prop:ara-equal-area (Equidecomposable regions have equal areas)
If $P$ and $Q$ are equidecomposable, then $\operatorname{area}(P) = \operatorname{area}(Q)$.
:::

::: proof
With the notation of the definition, $\operatorname{area}(P) = \operatorname{area}(T_1) + \dots + \operatorname{area}(T_n)$ by Axiom 7 (c), and the same sum with $T_k'$ gives $\operatorname{area}(Q)$. The terms are equal in pairs by Axiom 7 (b).
:::

The converse is the surprise. Farkas Bolyai and Paul Gerwien proved it in the 1830s [@ciesielska2018].

::: theorem thm:ara-bolyai (Bolyai and Gerwien)
Two polygonal regions with the same area are equidecomposable.
:::

The proof has four steps. We prove the first three in full and sketch the last.

## Step 1: a triangle into a rectangle

::: lemma lem:ara-triangle-rectangle (A triangle into a rectangle)
Every triangle is equidecomposable with a rectangle that has the longest side of the triangle as one side, and half the height on that side as the other.
:::

::: proof
Let $AB$ be the longest side of the triangle $ABC$, and let $h$ be the height on it. The angles at $A$ and $B$ are acute: if the angle at $A$ were right or obtuse, the opposite side $BC$ would be longer than $AB$ by @cor:iso-longest-side. Let $M$ and $N$ be the midpoints of $CA$ and $CB$. By the midpoint theorem (@thm:pgm-midpoint), $MN \parallel AB$ and $MN = \tfrac12 AB$. Let $P$ be the foot of the perpendicular from $C$ to the line $MN$ (@fig:ara-triangle-rectangle (a)).

First, $P$ lies between $M$ and $N$. The angle $\angle CMN$ equals the acute angle $\angle A$, as corresponding angles at the parallels $MN$ and $AB$ (@thm:pll-parallel-alternate), and in the same way $\angle CNM = \angle B$ is acute. If $P = N$, the angle $\angle CNM$ is a right angle. If $N$ is between $M$ and $P$, the triangle $CNP$ has a right angle at $P$, so its angle $\angle CNP$ is acute (@cor:pll-one-obtuse), and $\angle CNM$, which makes a linear pair with it, is obtuse. Both cases contradict $\angle CNM = \angle B$, and the cases on the side of $M$ are the same. So the segment $CP$ cuts the triangle $CMN$ into the right triangles $CMP$ and $CNP$.

Now turn the triangle $CMP$ a half turn about $M$. Let $M'$ be the point on the ray opposite to $MP$ with $MM' = MP$. The triangles $CMP$ and $AMM'$ have $CM = AM$, $MP = MM'$, and equal vertically opposite angles at $M$, so they are congruent by SAS (@def:cgr-axiom-sas), and $\angle AM'M = \angle CPM = 90^\circ$. In the same way, $N'$ on the ray opposite to $NP$ with $NN' = NP$ gives $\triangle CNP \cong \triangle BNN'$ with a right angle at $N'$.

The segments $AM'$ and $BN'$ are both perpendicular to the line $MN$, so they are parallel, and $M'N'$ lies on the line $MN$, which is parallel to $AB$. So $ABN'M'$ is a parallelogram with right angles at $M'$ and $N'$, that is, a rectangle, and its side $M'N'$ equals $AB$. Its other side is $AM' = CP$. The line $CP$ is perpendicular to $AB$ as well (@cor:pll-perp-to-parallel), so it meets $AB$ at the foot $H$ of the height, and $CH = CP + PH$. Here $PH = AM'$ by @cor:pgm-parallel-segments, since both are perpendicular segments between the lines $MN$ and $AB$. So $h = 2 CP$, and the rectangle has the sides $AB$ and $\tfrac12 h$.

The triangle $ABC$ is made of the trapezoid $ABNM$ and the triangles $CMP$ and $CNP$. The rectangle $ABN'M'$ is made of the same trapezoid and the triangles $AMM'$ and $BNN'$, which are congruent to $CMP$ and $CNP$. So the two regions are equidecomposable.
:::

::: figure fig:ara-triangle-rectangle {fig=s16-ara-triangle-rectangle width=0.8}
(a) The triangle $ABC$ is cut along the midsegment $MN$ and the perpendicular $CP$ into three pieces. (b) A half turn about $M$ and a half turn about $N$ move the two small triangles, and the pieces make the rectangle $ABN'M'$.
:::

The lemma gives a third proof of @thm:ara-triangle: the area of the rectangle is $AB \cdot \tfrac12 h$, and the area of the triangle is the same by @prop:ara-equal-area.

## Step 2: a parallelogram into a rectangle

::: lemma lem:ara-shear (Parallelograms on the same base)
Two parallelograms on the same base and between the same parallel lines are equidecomposable.
:::

::: proof
Let $ABCD$ and $ABEF$ be the parallelograms, with $C$, $D$, $E$, $F$ on a line $m$ parallel to $AB$. The sides $DC$ and $FE$ on $m$ both have the length $AB$.

*Case 1: the top sides $DC$ and $FE$ share a point.* Name the parallelograms so that $F$ lies on the segment $DC$, as in @fig:ara-shear (a). Then the parallelogram $ABCD$ is made of the triangle $ADF$ and the trapezoid $ABCF$, and the parallelogram $ABEF$ is made of the same trapezoid and the triangle $BCE$. The triangles $ADF$ and $BCE$ are congruent by SSS: $AD = BC$ and $AF = BE$ are opposite sides of the two parallelograms, and $DF = DC - FC = FE - FC = CE$. So the two parallelograms are equidecomposable. If $F = C$, the trapezoid is the triangle $ABC$, and the argument is the same.

*Case 2: the top sides do not meet.* Slide the top side $DC$ along $m$ towards $FE$ in steps of the length $AB$. This gives segments $D_k C_k$ on $m$, with $D_0 C_0 = DC$, each of the length $AB$, and each sharing an end point with the next one. The parallelograms $AB C_k D_k$ all lie between the same parallels. Since $FE$ also has the length $AB$, after some number of steps the top side $D_k C_k$ shares a point with $FE$ (@fig:ara-shear (b)). Case 1 applies to each pair of neighbours in this chain and to its last member and $ABEF$. Step 4 below shows that being equidecomposable passes along a chain, so $ABCD$ and $ABEF$ are equidecomposable.
:::

::: figure fig:ara-shear {fig=s16-ara-shear width=0.95}
(a) When the top sides overlap, the shaded triangle $ADF$ moves to $BCE$. (b) When they do not, a chain of parallelograms with the same base, each one step of $AB$ further along, joins the two.
:::

A rectangle is a parallelogram, so each parallelogram is equidecomposable with the rectangle on the same base and between the same parallels.

## Step 3: a rectangle with a given side

::: lemma lem:ara-given-side (A rectangle with a given side)
Let $c > 0$. Every rectangle is equidecomposable with a rectangle that has a side $c$.
:::

::: proof
Let the rectangle have the sides $x$ and $y$. If $y > c$, cut it into two halves with the sides $x$ and $\tfrac12 y$, and put them side by side to make a rectangle with the sides $2x$ and $\tfrac12 y$ (@fig:ara-given-side (a)). The two halves are congruent rectangles, so this is a cut and a move. Repeat until the shorter side $y$ is at most $c$.

Now let $ABCD$ be the rectangle with $AB = x$ and $BC = y \le c$. Mark the point $F$ on the line $DC$ with $DF = \sqrt{c^2 - y^2}$. By the theorem of Pythagoras, $AF^2 = AD^2 + DF^2 = c^2$, so $AF = c$. Let $E$ be the point of the line $DC$ with $FE = DC$ in the direction from $D$ to $C$. Then $ABEF$ is a parallelogram with the side $AF = c$, on the same base $AB$ as the rectangle and between the same parallels, so the two are equidecomposable by @lem:ara-shear (@fig:ara-given-side (b)). Now read the parallelogram $ABEF$ with the base $AF$, between the parallel lines $AF$ and $BE$. By @lem:ara-shear again, it is equidecomposable with the rectangle on the base $AF$ between the same lines. That rectangle has the side $c$ (@fig:ara-given-side (c)). With Step 4, the first rectangle is equidecomposable with the last.
:::

::: figure fig:ara-given-side {fig=s16-ara-given-side width=0.95}
(a) A rectangle cut in half and laid out again, twice as long and half as high. (b) The rectangle $ABCD$ and the parallelogram $ABEF$ with the side $AF = c$. (c) The parallelogram $ABEF$ read with the base $AF$, and the rectangle with the side $c$ on that base.
:::

## Step 4: the rest of the proof

::: lemma lem:ara-chain (Equidecomposable is transitive)
If $P$ is equidecomposable with $Q$, and $Q$ with $R$, then $P$ is equidecomposable with $R$.
:::

::: proof
We sketch the idea. The region $Q$ carries two cuts into triangles: one from $P$ and one from $R$. Draw both cuts at once. Each triangle of the first cut meets each triangle of the second in a convex polygon or not at all, and these small convex polygons cut $Q$ into pieces that refine both cuts. Cut each small polygon into triangles. Each small triangle lies in one triangle of the first cut, which is a moved copy of a triangle of $P$. So it has a copy in $P$, and in the same way a copy in $R$. These copies cut $P$ and $R$ into matching congruent triangles.
:::

::: proof
Now the proof of @thm:ara-bolyai. Let $P$ and $Q$ have the same area $S$. Cut $P$ into triangles. By Steps 1 and 3, each triangle is equidecomposable with a rectangle that has the side 1, and the other side of that rectangle equals the area of the triangle, by @prop:ara-equal-area. Stack these rectangles on top of each other: they make a rectangle with the sides 1 and $S$. Putting the cuts of all the triangles together, and using @lem:ara-chain, we see that $P$ is equidecomposable with the rectangle with the sides 1 and $S$. The same holds for $Q$, with the same rectangle. One more use of @lem:ara-chain, read from $P$ to the rectangle and back to $Q$, ends the proof.
:::

So the answer to the opening question is yes. The L and the square with the side $\sqrt3$ have the same area, so some cut of the L into finitely many triangles gives pieces that make the square. The proof even tells us how to find the pieces, but it uses many of them. Puzzle makers have found cuts with few pieces for many pairs of shapes.

::: remark rem:ara-hilbert-third (Hilbert's third problem)
Does the same hold in space? Two solids made of flat faces, with the same volume: can one always be cut into finitely many pieces that make the other? In 1900 David Hilbert put this question third in his list of 23 problems for the new century [@hilbert1902b]. He expected the answer no. His student Max Dehn proved it in the same year [@oconnor2014d; @dehn1901]. A cube and a regular tetrahedron with the same volume are not equidecomposable. Dehn attached to each solid a second number, built from the lengths of its edges and the angles between its faces, which cutting and moving does not change. It is zero for the cube and not zero for the tetrahedron. So in space, volume cannot be built from cutting and moving only, and the volume of a pyramid needs a limit or an extra axiom.
:::

::: check chk:ara-bolyai
1. A rectangle with the sides 8 cm and 2 cm is cut into two halves that make a square. Which cut, and what is the side of the square?
2. In @lem:ara-triangle-rectangle, the triangle has the longest side 10 cm and the height 6 cm on it. What are the sides of the rectangle?
3. Why is a square with the side 2 cm not equidecomposable with a triangle of the area 5 cm²?
:::
