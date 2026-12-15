---
title: Tests for a parallelogram
---

@thm:pgm-properties starts from a parallelogram and proves facts about it. Its converses start from the facts. If a quadrilateral has equal opposite sides, is it a parallelogram? Such a converse is a test: it lets us prove that two pairs of lines are parallel from facts about lengths or angles. We already know from @pit:prf-converse-used that a converse needs its own proof.

::: theorem thm:pgm-tests (Tests for a parallelogram)
A quadrilateral $ABCD$ is a parallelogram if one of the following holds:

(a) $ABCD$ is convex, and both pairs of opposite sides are equal: $AB = CD$ and $BC = DA$;

(b) $ABCD$ is convex, and both pairs of opposite angles are equal: $\angle A = \angle C$ and $\angle B = \angle D$;

(c) the diagonals bisect each other: they meet at a point $O$ with $AO = OC$ and $BO = OD$;

(d) $ABCD$ is convex, and one pair of opposite sides is equal and parallel: $AB = CD$ and $AB \parallel DC$.
:::

@fig:pgm-tests shows the triangles that the proofs of (c) and (d) use.

::: figure fig:pgm-tests {fig=s16-pgm-tests width=0.83}
(a) Test (c): the diagonals bisect each other, and the triangles $AOB$ and $COD$ are congruent. (b) Test (d): one pair of sides is equal and parallel, and the diagonal $AC$ gives two congruent triangles.
:::

::: proof
(c) Look at @fig:pgm-tests (a). The angles $\angle AOB$ and $\angle COD$ are vertically opposite angles, so they are equal by @thm:prf-vertical-angles. With $AO = CO$ and $BO = DO$, SAS (@def:cgr-axiom-sas) gives $\triangle AOB \cong \triangle COD$. So $\angle OAB = \angle OCD$, that is, $\angle CAB = \angle ACD$. The segment $BD$ meets the line $AC$ at $O$, so $B$ and $D$ are on opposite sides of the line $AC$ by Axiom 3 (a). So $\angle CAB$ and $\angle ACD$ are alternate angles of the transversal $AC$ of the lines $AB$ and $DC$, and they are equal. By @thm:pll-alternate-parallel, $AB \parallel DC$. In the same way the triangles $AOD$ and $COB$ are congruent, and $AD \parallel BC$.

(a) By @lem:pgm-diagonals, $B$ and $D$ are on opposite sides of the line $AC$. By SSS (@thm:cgr-sss), with $AB = CD$, $BC = DA$ and the common side $AC$, we get $\triangle ABC \cong \triangle CDA$. So $\angle BAC = \angle DCA$ and $\angle BCA = \angle DAC$. These are two pairs of equal alternate angles, so $AB \parallel DC$ and $BC \parallel AD$ by @thm:pll-alternate-parallel.

(b) Let $\angle A = \angle C = \alpha$ and $\angle B = \angle D = \beta$. The angles of a convex quadrilateral add up to $360^\circ$ (@thm:pll-polygon-sum), so $2\alpha + 2\beta = 360^\circ$ and $\alpha + \beta = 180^\circ$. Now $AB$ is a transversal of the lines $AD$ and $BC$, and $C$ and $D$ are on the same side of $AB$ by convexity. So $\angle A$ and $\angle B$ are co-interior angles with the sum $180^\circ$, and $AD \parallel BC$ by @cor:pll-corresponding-parallel. In the same way $\angle A + \angle D = 180^\circ$ gives $AB \parallel DC$.

(d) Look at @fig:pgm-tests (b). By @lem:pgm-diagonals, $B$ and $D$ are on opposite sides of the line $AC$, so $\angle BAC$ and $\angle DCA$ are alternate angles of the parallel lines $AB$ and $DC$. By @thm:pll-parallel-alternate they are equal. With $AB = CD$ and the common side $AC$, SAS gives $\triangle BAC \cong \triangle DCA$. So $\angle BCA = \angle DAC$, and these alternate angles give $BC \parallel AD$ by @thm:pll-alternate-parallel.
:::

Test (c) needs no assumption of convexity, because the crossing point $O$ is given. The other three tests assume that the quadrilateral is convex, and the next pitfall shows that (a) needs it.

::: pitfall pit:pgm-crossed (Four rods can cross)
Take four rods, two of length 5 and two of length 3. Join them in a loop with the two long rods opposite each other, as in @fig:pgm-crossed (a). The frame $ABCD$ has $AB = CD$ and $BC = DA$, and it is a parallelogram. But the same four rods also make the frame of @fig:pgm-crossed (b), where the long sides $AB$ and $CD$ cross. Its opposite sides are equal too, yet $AB$ and $CD$ are not parallel, since they meet. The proof of (a) breaks at its first step: here $B$ and $D$ are on the same side of the line $AC$, and the equal angles are not alternate angles. So "opposite sides equal" is a test only for a convex quadrilateral, or for one whose diagonal $AC$ has $B$ and $D$ on opposite sides.
:::

::: figure fig:pgm-crossed {fig=s16-pgm-crossed width=0.75}
The same four rods, two of length 5 and two of length 3. (a) A parallelogram. (b) A crossed frame with $AB = CD$ and $BC = DA$. The sides $AB$ and $CD$ cross, so it is not a parallelogram.
:::

The tests and the properties together say: a convex quadrilateral is a parallelogram exactly when its opposite sides are equal, and exactly when its opposite angles are equal. Any quadrilateral is a parallelogram exactly when its diagonals bisect each other. Each of these can serve as the definition of a parallelogram, and some books use one of them.

::: example ex:pgm-same-midpoint
Two segments $AC$ and $BD$, not on one line, have the same midpoint $O$. Then $ABCD$ is a parallelogram, by test (c). This gives a way to draw a parallelogram with ruler and compasses: draw two segments that cross at their midpoints, and join the ends. It also gives the fourth vertex $D$ of a parallelogram $ABCD$ from $A$, $B$ and $C$. Find the midpoint $O$ of $AC$, and extend $BO$ beyond $O$ by its own length.
:::

::: example ex:pgm-points-on-diagonal
In the parallelogram $ABCD$, the points $E$ and $F$ lie on the diagonal $AC$ with $AE = CF$. We prove that $EBFD$ is a parallelogram.

The diagonals of $ABCD$ meet at $O$, and $AO = OC$ and $BO = OD$ by @thm:pgm-properties (c). Suppose that $E$ lies between $A$ and $O$. Then $F$ lies between $O$ and $C$, and $OE = AO - AE = CO - CF = OF$. So the segments $EF$ and $BD$ have the same midpoint $O$, and test (c) shows that $EBFD$ is a parallelogram. If $E$ lies between $O$ and $C$, the same subtraction works with $E$ and $F$ swapped.
:::

::: example ex:pgm-lamp
A desk lamp holds its head level by means of a frame of four bars. Two bars of equal length are fixed to the arm, and two other bars of equal length join their ends. The joints turn, so the angles of the frame change as the arm moves. The frame stays convex, and its opposite sides stay equal, so by test (a) it is a parallelogram in every position. So the bar at the head stays parallel to the bar at the base, and the head does not tilt. Many folding mechanisms use the same idea: tool boxes with trays that slide out, some car jacks, and the pantograph for copying drawings.
:::

::: check chk:pgm-tests
1. In the quadrilateral $KLMN$, the diagonals meet at $X$ with $KX = 4$, $XM = 4$, $LX = 3$ and $XN = 5$. Is $KLMN$ a parallelogram by test (c)?
2. A convex quadrilateral has $\angle A = \angle C = 75^\circ$. Must it be a parallelogram?
3. Which test needs no assumption that the quadrilateral is convex, and why?
:::
