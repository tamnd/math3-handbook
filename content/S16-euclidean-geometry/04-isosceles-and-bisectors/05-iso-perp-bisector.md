---
title: The perpendicular bisector as a locus
---

The opening question of this chapter asks for the points that are equally far from two towns. Questions of this kind ask for a set of points that is described by a condition. Such a set has a name.

::: definition def:iso-locus (Locus)
A **locus** is the set of all points that satisfy a given condition. The plural is *loci*.
:::

To find a locus, we must prove two things: every point that satisfies the condition is in the set we name, and every point of that set satisfies the condition. A proof of only one direction is not enough. For example, the midpoint of $AB$ is equally far from $A$ and $B$, but it is not the whole locus.

Recall from S12 that the *perpendicular bisector* of a segment $AB$ is the line through the midpoint of $AB$ that is perpendicular to $AB$. By @prop:prf-midpoint and @thm:prf-perpendicular-unique, each segment has exactly one perpendicular bisector. In @fig:iso-perp-bisector it is the line $m$.

::: figure fig:iso-perp-bisector {fig=s16-iso-perp-bisector width=0.6}
The line $m$ is the perpendicular bisector of $AB$, with $M$ the midpoint. A point $P$ of $m$ gives two triangles $PMA$ and $PMB$ that are congruent by SAS, so $PA = PB$.
:::

::: theorem thm:iso-perp-bisector (Perpendicular bisector theorem)
Let $A \ne B$ be points. A point $P$ satisfies $PA = PB$ exactly when $P$ lies on the perpendicular bisector of $AB$. So the perpendicular bisector of $AB$ is the locus of the points equally far from $A$ and $B$.
:::

::: proof
Let $m$ be the perpendicular bisector and $M$ the midpoint of $AB$, as in @fig:iso-perp-bisector.

*Points of $m$ are equally far from $A$ and $B$.* Let $P$ be on $m$. If $P = M$, then $PA = PB$ by the definition of the midpoint. If $P \ne M$, this is @exr:cgr-perp-midpoint:

| Statement | Reason |
| --- | --- |
| 1. $MA = MB$ | $M$ is the midpoint |
| 2. $\angle PMA = \angle PMB = 90^\circ$ | $m \perp AB$ at $M$ |
| 3. $PM = PM$ | the same segment |
| 4. $\triangle PMA \cong \triangle PMB$ | 1, 2, 3 and SAS (@def:cgr-axiom-sas) |
| 5. $PA = PB$ | 4 |

*Points equally far from $A$ and $B$ lie on $m$.* Let $PA = PB$. If $P$ is on the line $AB$, then $P$ is between $A$ and $B$. Otherwise one end, say $A$, is equal to $P$ or between $P$ and $B$, and then $PB = PA + AB > PA$ (@prop:prf-between-numbers). So $P$ is the midpoint $M$, by @prop:prf-midpoint, and lies on $m$. If $P$ is not on the line $AB$:

| Statement | Reason |
| --- | --- |
| 1. $PA = PB$, $MA = MB$, $PM = PM$ | Given, the midpoint, the same segment |
| 2. $\triangle PMA \cong \triangle PMB$ | 1 and SSS (@thm:cgr-sss) |
| 3. $\angle PMA = \angle PMB$ | 2 |
| 4. $\angle PMA + \angle PMB = 180^\circ$ | a linear pair (@def:prf-linear-pair) |
| 5. $\angle PMA = 90^\circ$ | 3 and 4 |
| 6. The line $PM$ is $m$ | 5, and @thm:prf-perpendicular-unique at $M$ |
:::

The second half of the proof is the same argument as in @prop:iso-apex-line: in the isosceles triangle $PAB$, the line from the apex to the midpoint of the base is perpendicular to the base.

The theorem has a useful consequence. A line is fixed by two of its points (Axiom 1), so two points that are each equally far from $A$ and $B$ fix the perpendicular bisector.

::: corollary cor:iso-two-points (Two points fix the perpendicular bisector)
Let $P \ne Q$ be points with $PA = PB$ and $QA = QB$. Then the line $PQ$ is the perpendicular bisector of $AB$.
:::

::: proof
By @thm:iso-perp-bisector, $P$ and $Q$ both lie on the perpendicular bisector of $AB$. By Axiom 1 only one line passes through $P$ and $Q$, so it is the perpendicular bisector.
:::

This is the reason why the ruler and compass construction of S12 works. Draw two circles of the same radius about $A$ and $B$. Where they cross, at $P$ and $Q$, we have $PA = PB$ and $QA = QB$. The line $PQ$ is the perpendicular bisector. (That the circles cross at all needs the circle axiom of Chapter 11.)

::: example ex:iso-kite (The diagonals of a kite)
A kite $ABCD$ has $AB = AD$ and $CB = CD$, with $A \ne C$. By @cor:iso-two-points, the line $AC$ is the perpendicular bisector of the other diagonal $BD$. So the diagonals of a kite are perpendicular, and the line $AC$ passes through the midpoint of $BD$.
:::

::: example ex:iso-station (The station between two towns)
Two towns $A$ and $B$ lie on the same side of a straight railway $r$. Where should the station $S$ be built on $r$ so that $SA = SB$? By @thm:iso-perp-bisector, $S$ must lie on the perpendicular bisector $m$ of $AB$, and also on $r$. So $S$ is the point where $m$ meets $r$. If $m$ is not parallel to $r$, there is exactly one such point (@thm:prf-lines-meet-once). If $m$ is parallel to $r$, which happens when $AB$ is perpendicular to $r$, there is no such station. This answers the opening question.
:::

::: example ex:iso-two-loci (A point that satisfies two conditions)
Find the points $P$ that are equally far from $A$ and $B$, and also equally far from $B$ and $C$, where $A$, $B$, $C$ are not collinear. By @thm:iso-perp-bisector, the first condition puts $P$ on the perpendicular bisector $m_1$ of $AB$, and the second puts $P$ on the perpendicular bisector $m_2$ of $BC$. So the answer is the set of common points of $m_1$ and $m_2$: one point if they cross, and no point if they are parallel. Two loci together often give a single point in this way.
:::

::: pitfall pit:iso-one-direction (Proving only one direction)
A student writes: "Every point on the perpendicular bisector is equally far from $A$ and $B$, so the perpendicular bisector is the locus." This proves only that the bisector is part of the locus. Some other point off the line might also be equally far from $A$ and $B$. To name a locus, prove both directions, as in @thm:iso-perp-bisector.
:::

Chapter 9 uses this theorem for three points $A$, $B$, $C$ that are not collinear. A point on the perpendicular bisectors of $AB$ and $BC$ is equally far from $A$, $B$ and $C$, so it is also on the perpendicular bisector of $AC$. The three bisectors meet at one point, the centre of the circle through $A$, $B$ and $C$.

::: check chk:iso-perp-bisector
1. $PA = PB = 7$ cm and $AB = 10$ cm. How far is the midpoint $M$ of $AB$ from $A$, and what is $\angle PMA$?
2. Describe the locus of the points of a plane that are 3 cm from a fixed point $O$.
3. $P$ and $Q$ are both 5 cm from $A$ and from $B$, and $P \ne Q$. What is the angle between the lines $PQ$ and $AB$?
:::
