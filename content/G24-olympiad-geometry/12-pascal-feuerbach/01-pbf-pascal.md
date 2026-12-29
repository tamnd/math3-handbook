---
title: Pascal's theorem
---

Pascal's theorem is about six points of a circle and the three points where opposite sides meet. We prove it with the cross ratio of Chapter 11. The same proof works when two of the six points come together, and when the circle is replaced by two lines.

## Six points of a circle

Let $A$, $B$, $C$, $D$, $E$, $F$ be six different points of a circle $\Gamma$, in any order. The six lines $AB$, $BC$, $CD$, $DE$, $EF$, $FA$ are the *sides* of the hexagon $ABCDEF$, and the hexagon may cross itself. The pairs of *opposite sides* are $AB$ and $DE$, $BC$ and $EF$, $CD$ and $FA$. The proof below uses two facts.

(P1) Each side meets $\Gamma$ only at its two ends. So two sides with a common end are different lines, and they meet only at this end.

(P2) The four lines $DA$, $DB$, $DC$, $DE$ are different, the four lines $FA$, $FB$, $FC$, $FE$ are different, and $D(A, B; C, E) = F(A, B; C, E)$.

Fact (P1) holds because a line meets a circle at most twice. Fact (P2) is @prop:plh-circle (a), as $D$ and $F$ are not among $A$, $B$, $C$, $E$.

::: theorem thm:pbf-pascal (Pascal's theorem) {lean="none: G24 writes no Lean; Mathlib has no theorem of Pascal"}
Let $ABCDEF$ be a hexagon whose vertices are six different points of a circle $\Gamma$. Let $X$, $Y$, $Z$ be the meeting points of the opposite sides $AB$ and $DE$, $BC$ and $EF$, $CD$ and $FA$, when they exist.

(a) If no two opposite sides are parallel, then $X$, $Y$, $Z$ are three different points of one line.

(b) If exactly one pair of opposite sides is parallel, then the two other points are different, and the line through them is parallel to this pair.

(c) If two pairs of opposite sides are parallel, then the third pair is parallel too.
:::

The line of (a) is the *Pascal line* of the hexagon. A regular hexagon is the case (c). In the proof, two lines cut four lines through $Z$, as in @fig:pbf-pascal.

::: figure fig:pbf-pascal {fig=g24-pbf-pascal width=0.62}
The proof of Pascal's theorem. The lines through $D$ meet $AB$ at $A$, $B$, $U$, $X$. The lines through $Z$ meet $AB$ at the same points and $BC$ at $V$, $B$, $C$, $Y$.
:::

::: proof
*Points that are different.* The point $X$ is not on $\Gamma$. Otherwise, by (P1), it would be an end of $AB$ and an end of $DE$, but these two sides have no common end. In the same way $Y$ and $Z$ are not on $\Gamma$. If $X = Y$, this point would lie on $AB$ and on $BC$, so it would be $B$ by (P1). So $X \ne Y$. In the same way $Y \ne Z$, with the end $C$, and $Z \ne X$, with the end $A$.

*The main step.* Assume that $CD$ and $FA$ meet at $Z$. Let $U$ be the meeting point of $AB$ and $CD$, and $V$ the meeting point of $BC$ and $FA$. Each of $U$, $V$, $X$, $Y$ is $\infty$ when its two lines are parallel. Put $k = D(A, B; C, E)$. The point $D$ is not on $AB$ by (P1), and the lines $DA$, $DB$, $DC$, $DE$ meet $AB$ at $A$, $B$, $U$, $X$. The point $F$ is not on $BC$, and the lines $FA$, $FB$, $FC$, $FE$ meet $BC$ at $V$, $B$, $C$, $Y$. So by @thm:plh-perspectivity and (P2),
$$ (A, B; U, X) = k , \qquad (V, B; C, Y) = k . $$

Now take four lines through $Z$: $z_1 = FA$, $z_2 = ZB$, $z_3 = CD$, and $z_4 = ZX$, or the parallel to $AB$ through $Z$ if $X = \infty$. The point $Z$ is not on $AB$, since $AB$ meets $FA$ only at $A$, and $Z \ne A$. The lines $z_1$, $z_2$, $z_3$, $z_4$ meet $AB$ at $A$, $B$, $U$, $X$. These are four different points or $\infty$. Indeed, $U$ and $X$ are not $A$ or $B$ by (P1). A common point $U = X$ would lie on $CD$ and $DE$, so it would be $D$, which is not on $AB$. And $U = X = \infty$ would make $CD$ and $DE$ parallel. So the four lines are different, and @thm:plh-perspectivity gives $(z_1, z_2; z_3, z_4) = k$.

The point $Z$ is not on $BC$, since $BC$ meets $CD$ only at $C$. The lines $z_1$, $z_2$, $z_3$ meet $BC$ at $V$, $B$, $C$. Let $z_4$ meet $BC$ at $X^*$, with $X^* = \infty$ if $z_4 \parallel BC$. By @thm:plh-perspectivity again, $(V, B; C, X^*) = k = (V, B; C, Y)$. If $V$ is a point, @lem:plh-fourth-point (a) gives $X^* = Y$. This includes the case $X^* = Y = \infty$, because no point $W$ has $(V, B; C, W) = (V, B; C, \infty)$. If $V = \infty$, then $FA \parallel BC$, so neither $z_4$ nor $EF$ is parallel to $BC$. Both $X^*$ and $Y$ are points, and the value $\overline{BX^*}/\overline{BC} = \overline{BY}/\overline{BC}$ gives $X^* = Y$.

So $z_4$ meets $BC$ at $Y$, or $z_4 \parallel BC$ when $Y = \infty$. This gives three facts.

(i) If $X$ and $Y$ are points, then $Y$ lies on the line $ZX$.

(ii) If $X$ is a point and $BC \parallel EF$, then $ZX \parallel BC$.

(iii) If $AB \parallel DE$, then $z_4 \parallel AB$, so $z_4$ meets $BC$. Hence $Y$ is a point, and $ZY \parallel AB$.

*The three cases.* The hexagon $BCDEFA$ has the same sides and the same pairs of opposite sides as $ABCDEF$. Its pair "$CD$ and $FA$" is the pair $DE$ and $AB$. So a change of the names puts any chosen pair of opposite sides in the place of $CD$ and $FA$.

(a) Here $Z$ exists, and (i) gives the line. The points are different by the first step.

(b) Put a pair that is not parallel in the place of $CD$ and $FA$. If the parallel pair is $AB$ and $DE$, then (iii) gives the line $ZY \parallel AB$. If it is $BC$ and $EF$, then (ii) gives $ZX \parallel BC$.

(c) Assume that the third pair is not parallel, and put it in the place of $CD$ and $FA$. Then $AB \parallel DE$ and $BC \parallel EF$. By (iii), $Y$ is a point, but $BC \parallel EF$ says that $Y = \infty$. So the third pair is parallel.
:::

The proof uses $\Gamma$ only through (P1) and (P2). This remark gives the next two results.

## Two points come together

Let $D$ move along $\Gamma$ towards $C$. The side $CD$ turns into the tangent at $C$. Facts (P1) and (P2) stay true for this tangent, and so does the proof.

::: corollary cor:pbf-pascal-tangent (Pascal's theorem with tangents) {lean="none: G24 writes no Lean; Mathlib has no theorem of Pascal"}
Let $A$, $B$, $C$, $D$, $E$, $F$ be points of a circle $\Gamma$. Let one or two of the pairs of neighbours $A, B$; $B, C$; $\ldots$; $F, A$ be equal points, and let any other two letters name different points. In each pair of equal neighbours, read the side between them as the tangent to $\Gamma$ at this point. Then (a) of @thm:pbf-pascal holds. If only one side is a tangent, then (b) and (c) hold too.
:::

::: proof
Two tangent sides have no common end. For example, $A = B$ and $B = C$ would give $A = C$, but $A$ and $C$ are not neighbours. A change of the names as in the proof of @thm:pbf-pascal puts the tangent sides among $CD$, $DE$, $EF$, $FA$. One tangent side can go to any place. Two opposite tangent sides go to $CD$ and $FA$, and two tangent sides with one side between them go to $CD$ and $EF$. Then the only equal letters are $D = C$ or $D = E$, and $F = A$ or $F = E$. The points $A$, $B$, $C$, $E$ are different.

(P1) holds: a tangent meets $\Gamma$ only at its point, and another side through this point is a different line. (P2) holds by @prop:plh-circle (a), because there the line $p_X$ from $P = X$ is the tangent at $X$. For $D = C$, the line $DC$ is the tangent at $C$, and the pencil at $D$ is $p_A$, $p_B$, $p_C$, $p_E$ at $C$. The other cases are the same. So the first step and the main step of the proof of @thm:pbf-pascal hold word for word, and so does (a).

For (b) and (c) with one tangent side, the proof turns the names once more. A chosen pair of opposite sides must reach the place of $CD$ and $FA$. Among the turns by $0, 1, \ldots, 5$ places, four in a row put the tangent side among $CD$, $DE$, $EF$, $FA$. A pair comes back to its place after three turns, so in four turns in a row each pair reaches the place of $CD$ and $FA$ at least once.
:::

With three tangent sides, as in the hexagon $AABBCC$, the corollary says nothing. @exr:pbf-three-tangents treats this case with Menelaus's theorem.

::: example ex:pbf-tangents (Two tangents and a quadrilateral)
Let $A$, $B$, $C$, $D$ be four different points of a circle $\Gamma$. Assume that $AB \nparallel CD$, $BC \nparallel DA$, and that the tangents $t_A$ and $t_C$ at $A$ and $C$ are not parallel. Show that $t_A$ and $t_C$ meet on the line through the points $AB \cap CD$ and $BC \cap DA$.
:::

::: proof
Take the hexagon $AABCCD$. Its sides are $t_A$, $AB$, $BC$, $t_C$, $CD$, $DA$, with two opposite tangent sides. The opposite pairs are $t_A$ and $t_C$, $AB$ and $CD$, $BC$ and $DA$, and no pair is parallel. By @cor:pbf-pascal-tangent (a), the three meeting points are different and lie on one line.
:::

## Two lines in place of the circle

::: theorem thm:pbf-pappus (Pappus's theorem) {lean="none: G24 writes no Lean; Mathlib has no theorem of Pappus"}
Let $\ell_0$ and $m_0$ be two different lines, which meet at a point $O$ or are parallel. Let $A$, $C$, $E$ be three different points of $\ell_0$ and $B$, $D$, $F$ three different points of $m_0$, none of them $O$. Then (a), (b) and (c) of @thm:pbf-pascal hold for the hexagon $ABCDEF$.
:::

::: proof
We check (P1) and (P2) with the pair of lines $\ell_0$, $m_0$ in place of $\Gamma$. Each side joins a point of $\ell_0$ to a point of $m_0$. For example, $AB$ is not $\ell_0$, since $B$ is not on $\ell_0$. So $AB$ meets $\ell_0$ only at $A$ and $m_0$ only at $B$. This is (P1), and the other sides are the same.

For (P2), the line $DB$ is $m_0$, and $D$ is not on $\ell_0$. The lines $DA$, $DB$, $DC$, $DE$ meet $\ell_0$ at $A$, $O$, $C$, $E$, with $O = \infty$ when $\ell_0 \parallel m_0$. These four are different, so the four lines are different, and @thm:plh-perspectivity gives $D(A, B; C, E) = (A, O; C, E)$. The same holds at $F$, so $D(A, B; C, E) = F(A, B; C, E)$. Now the proof of @thm:pbf-pascal holds word for word.
:::

@exr:pbf-pappus-ratios proves (c) again with ratios of lengths, for two lines that meet.

::: check chk:pbf-pascal
1. Six points of a circle are joined in two different orders. Must the two Pascal lines be equal?
2. Where does the proof of @thm:pbf-pascal use that $D$ is not on the line $AB$?
3. Which hexagon gives the fact of @ex:pbf-tangents for the tangents at $B$ and $D$?
4. In the proof of @thm:pbf-pappus, which point of $\ell_0$ belongs to the line $DB$?
:::
