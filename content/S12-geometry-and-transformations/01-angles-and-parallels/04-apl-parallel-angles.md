---
title: Angles on parallel lines
---

In S7 two lines on a flat page were parallel when they never meet, however far we draw them (@fig:pla-meet-or-not). We now make this sentence exact, and then we find the eight angles of a transversal across two parallel lines.

## Parallel lines

::: definition def:apl-parallel (Parallel lines)
Two lines $l$ and $m$ are parallel if they are two different lines and they have no point in common. We write $l \parallel m$.
:::

The definition asks for two different lines. A line has all its points in common with itself, so a line is not parallel to itself. Only one line goes through two different points, so two different lines meet in exactly one point or are parallel. If $l \parallel m$, then $m \parallel l$.

In a figure, small arrowheads mark parallel lines. A second pair of parallel lines gets two arrowheads on each line.

## The basic fact

In S7 you drew parallel lines with a set square and a ruler. @fig:apl-slide shows the method again. The set square slides along the ruler and does not turn. So its edge makes the same angle with the ruler in both places, and the two lines along the edge are parallel. The ruler is a transversal of the two lines, and the two equal angles are corresponding angles.

::: figure fig:apl-slide {fig=s12-apl-slide width=0.75}
The set square slides along the ruler without a turn. Its edge makes $60^\circ$ with the ruler in both places, and the two lines along the edge are parallel.
:::

The slide suggests a fact about every pair of parallel lines. We take it without proof.

::: proposition prop:apl-corresponding (The basic fact of parallel lines)
When a transversal crosses two parallel lines, the corresponding angles are equal.
:::

Why no proof? None of our facts so far speaks about lines that never meet, so the first fact about parallel lines must come from outside. Euclid had the same problem about 2300 years ago, and he took a fact of this kind as his fifth postulate [@joyce1996c]. A postulate is a fact that we accept at the start, without proof. S16 Euclidean Geometry builds the same results again from a full list of axioms. From now on, every fact about parallel lines is proved from the basic fact.

## Alternate angles and co-interior angles

::: theorem thm:apl-alternate (Alternate angles on parallel lines)
When a transversal crosses two parallel lines, the alternate angles are equal.
:::

::: proof
Let the transversal $t$ cross the parallel lines $l$ and $m$ at $A$ and $B$, and let $x$ be an angle at $B$ between the lines, as in @fig:apl-proofs (a). The angle at $A$ in the same position is corresponding to $x$, so it is $x$ by the basic fact. The angle at $A$ that is vertically opposite to it is $x$ too, by @thm:apl-vertically-opposite. This angle lies between the lines, on the other side of $t$, so it is the alternate angle of $x$. So the alternate angles are equal. The other pair of alternate angles are the supplements of these two, so they are equal too.
:::

::: figure fig:apl-proofs {fig=s12-apl-proofs width=0.85}
(a) The angle $x$ at $B$ gives the corresponding angle $x$ at $A$, and its vertically opposite angle is $x$. (b) The angle next to $x$ at $A$ on the line $t$ is $180^\circ - x$, and it is co-interior to $x$ at $B$.
:::

::: theorem thm:apl-co-interior (Co-interior angles on parallel lines)
When a transversal crosses two parallel lines, the co-interior angles add up to $180^\circ$.
:::

::: proof
Let $x$ be the angle at $B$ in @fig:apl-proofs (b). The corresponding angle at $A$ is $x$, by the basic fact. The angle at $A$ below it shares an arm with it, and the two angles are on the line $t$, so this angle is $180^\circ - x$. It lies between the lines, on the same side of $t$ as $x$, so it is co-interior to $x$. The sum of the two co-interior angles is $(180^\circ - x) + x = 180^\circ$. The other pair of co-interior angles is the same, with $180^\circ - x$ at $B$ and $x$ at $A$.
:::

## All eight angles from one

On two parallel lines, the eight angles of a transversal have only two sizes. Four of them are $x$, and four are $180^\circ - x$.

::: example ex:apl-opening-solved (The angle at the second crossing)
In @fig:apl-opening, Lake Street and River Street are parallel, and the angle $1$ at $A$ is $65^\circ$. Find the eight angles, with a reason for each.

At $A$: the angle $3$ is vertically opposite to angle $1$, so it is $65^\circ$. The angles $2$ and $4$ are supplements of $65^\circ$, so they are $115^\circ$. At $B$: each angle corresponds to the angle at $A$ in the same position, by the basic fact. So the angles $5$ and $7$ are $65^\circ$, and the angles $6$ and $8$ are $115^\circ$. The question mark at $B$ is on the angle $6$, so it is $115^\circ$. Mai can stay at home.
:::

::: example ex:apl-parallel-equations (Equations on parallel lines)
A transversal crosses two parallel lines. Find $x$ in each case.

(a) Two corresponding angles are $(2x + 15)^\circ$ and $(3x - 20)^\circ$. They are equal by the basic fact: $2x + 15 = 3x - 20$. Take $2x$ from both sides and add $20$: $35 = x$. Both angles are $85^\circ$.

(b) Two co-interior angles are $(x + 40)^\circ$ and $(2x + 20)^\circ$. They add up to $180^\circ$ by @thm:apl-co-interior: $(x + 40) + (2x + 20) = 180$. Then $3x + 60 = 180$, $3x = 120$ and $x = 40$. The angles are $80^\circ$ and $100^\circ$.
:::

::: pitfall pit:apl-co-interior-equal (Co-interior angles are not equal)
In @ex:apl-parallel-equations (b), a learner writes $x + 40 = 2x + 20$ and gets $x = 20$. Then both angles are $60^\circ$, and their sum is $120^\circ$, not $180^\circ$. Co-interior angles are equal only when both are right angles. Name the pair first, and then choose the fact: equal for corresponding and alternate angles, a sum of $180^\circ$ for co-interior angles.
:::

::: check chk:apl-parallel-angles
1. A transversal crosses two parallel lines, and one of the eight angles is $112^\circ$. What are the sizes of the other seven?
2. Two alternate angles on parallel lines are $(5x - 12)^\circ$ and $(3x + 20)^\circ$. Find $x$ and the angle.
3. Two co-interior angles on parallel lines are $x^\circ$ and $(x + 30)^\circ$. Find both angles.
4. Ben says that the basic fact also follows from @thm:apl-alternate. Show how: prove that corresponding angles on parallel lines are equal, from @thm:apl-alternate and @thm:apl-vertically-opposite.
:::
