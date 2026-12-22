---
title: Chords and the centre
---

Chapter 1 gave the exact definition of a circle: the circle with centre $O$ and radius $r > 0$ is the set of all points $P$ with $OP = r$. In this chapter "the circle" means a circle with centre $O$ and radius $r$, unless we say otherwise. A segment $OP$ with $P$ on the circle is also called a radius, so the word names both the segment and its length $r$. A point $X$ is *inside* the circle if $OX < r$, and *outside* it if $OX > r$.

::: definition def:cir-chord (Chord and central angle)
A **chord** of a circle is a segment whose two ends lie on the circle. A chord through the centre is a diameter. If the chord $AB$ is not a diameter, the angle $\angle AOB$ at the centre is its **central angle**.
:::

In @fig:cir-chord (a), $AB$ is a chord and $\angle AOB$ is its central angle. A diameter $AB$ has no central angle in our sense, because $A$, $O$ and $B$ are collinear.

::: figure fig:cir-chord {fig=s16-cir-chord width=0.85}
(a) The chord $AB$, its central angle $\angle AOB$, and its midpoint $M$. The line $OM$ is perpendicular to $AB$. (b) The point $X$ between $A$ and $B$ is inside the circle. The point $Y$ beyond $B$ is outside it.
:::

## The points of a chord

A figure shows that a chord lies inside its circle. The first lemma proves it, and it also tells us where the other points of the line $AB$ are. Many facts of position in this chapter come back to it.

::: lemma lem:cir-inside (The points of a chord)
Let $A$ and $B$ be two points of a circle, and let $X$ be a point of the line $AB$ other than $A$ and $B$. If $X$ is between $A$ and $B$, then $X$ is inside the circle. If $X$ is not between $A$ and $B$, then $X$ is outside the circle.
:::

::: proof
Suppose first that $AB$ is a diameter. Then $O$ is the midpoint of $AB$. Place a ruler on the line $AB$ with $O$ at 0 (@def:prf-axiom-ruler), so that $A$ and $B$ are at $-r$ and $r$. A point $X$ at the number $x$ is between $A$ and $B$ exactly when $-r < x < r$ (@prop:prf-between-numbers), that is, when $OX = |x| < r$.

Now suppose that $AB$ is not a diameter, as in @fig:cir-chord (b). The triangle $OAB$ has $OA = OB = r$. Its base angles $\angle OAB$ and $\angle OBA$ are equal by @thm:cgr-base-angles, and they are acute by @cor:pll-one-obtuse.

Let $X$ be between $A$ and $B$. The angles $\angle OXA$ and $\angle OXB$ form a linear pair, so one of them is at least $90^\circ$. Name the points so that this is $\angle OXB$. In the triangle $OXB$ the angle at $X$ is then larger than the acute angle at $B$, so by @thm:iso-larger-side (b) the side $OB$ opposite $X$ is longer than the side $OX$ opposite $B$. So $OX < r$.

Let $X$ be on the line $AB$ but not between $A$ and $B$. Of three points of a line, one is between the other two (@prop:prf-between-numbers), so $A$ is between $X$ and $B$, or $B$ is between $A$ and $X$. Name the points so that $B$ is between $A$ and $X$. The angles $\angle OBA$ and $\angle OBX$ form a linear pair, so $\angle OBX = 180^\circ - \angle OBA$, and this is more than $90^\circ$. In the triangle $OBX$ the side $OX$ is opposite the obtuse angle, so it is the longest side, by @cor:iso-longest-side. So $OX > OB = r$.
:::

::: corollary cor:cir-line-twice (A line meets a circle at most twice)
A line and a circle have at most two points in common.
:::

::: proof
Suppose that three points of a line lie on the circle. One of them is between the other two. By @lem:cir-inside it is inside the circle, so it is not on the circle. This is a contradiction.
:::

## The perpendicular from the centre

In @fig:cir-chord (a), the line from the centre to the midpoint of the chord looks perpendicular to it. It is.

::: theorem thm:cir-chord-perp (The perpendicular from the centre bisects a chord)
Let $AB$ be a chord of a circle with centre $O$, and let $M$ be the midpoint of $AB$.

(a) The perpendicular bisector of $AB$ passes through $O$.

(b) If $AB$ is not a diameter, then the line $OM$ is perpendicular to $AB$, and $M$ is the foot of the perpendicular from $O$ to the line $AB$.
:::

::: proof
(a) We have $OA = OB = r$. So $O$ is equally far from $A$ and $B$, and by @thm:iso-perp-bisector it lies on the perpendicular bisector of $AB$.

(b) First, $O$ is not on the line $AB$. If it were, then $O$ would be a point of the line with $OA = OB$, and the only such point is the midpoint $M$. (A point of the line beyond $A$ or beyond $B$ is closer to one end than to the other.) Then $AB$ would be a diameter. So $O \ne M$. The perpendicular bisector of $AB$ passes through $M$ and, by (a), through $O$, so it is the line $OM$. So $OM \perp AB$. By @thm:pll-perpendicular-exists there is only one line through $O$ perpendicular to the line $AB$, so its foot is $M$.
:::

In words: the perpendicular from the centre to a chord meets the chord at its midpoint, and the line from the centre to the midpoint of a chord is perpendicular to the chord.

::: example ex:cir-chord-length (The length of a chord)
A circle has radius 10 cm, and a chord $AB$ is 6 cm from the centre. Let $M$ be the foot of the perpendicular from $O$ to $AB$. By @thm:cir-chord-perp, $M$ is the midpoint of $AB$. The triangle $OMB$ has a right angle at $M$, so by the theorem of Pythagoras (Chapter 7), $MB^2 = 10^2 - 6^2 = 64$. So $MB = 8$ cm and $AB = 16$ cm.
:::

## The circle through three points

A piece of a broken round plate is found in the ground. To draw the whole plate, we need its centre. Mark three points $A$, $B$ and $C$ on the edge of the piece. By @thm:cir-chord-perp (a), the centre is on the perpendicular bisector of $AB$ and on the perpendicular bisector of $BC$. The centre is the point where the two lines cross (@fig:cir-three-points). The next proposition shows that this always works.

::: proposition prop:cir-three-points (One circle through three points)
Let $A$, $B$ and $C$ be three points that are not collinear. There is exactly one circle that passes through $A$, $B$ and $C$. Its centre is the point where the perpendicular bisectors of $AB$ and $BC$ meet.
:::

::: figure fig:cir-three-points {fig=s16-cir-three-points width=0.5}
The perpendicular bisectors $m$ of $AB$ and $n$ of $BC$ meet at $O$. The circle with centre $O$ through $B$ passes through $A$ and $C$ too.
:::

::: proof
Let $m$ and $n$ be the perpendicular bisectors of $AB$ and $BC$.

The lines $m$ and $n$ meet. Suppose that they do not, so that $m \parallel n$. The line $AB$ is perpendicular to $m$, so by @cor:pll-perp-to-parallel it is perpendicular to $n$ too. The line $BC$ is also perpendicular to $n$. So the lines $AB$ and $BC$ are both perpendicular to $n$ and pass through $B$. The point $B$ is not on $n$, because $B$ is not equally far from $B$ and $C$. So by @thm:pll-perpendicular-exists the two lines are the same line, and $A$, $B$, $C$ are collinear. This is a contradiction.

Let $O$ be the point where $m$ and $n$ meet. By @thm:iso-perp-bisector, $OA = OB$ and $OB = OC$. So the circle with centre $O$ and radius $OB$ passes through all three points.

There is only one such circle. The centre of any circle through $A$, $B$ and $C$ is equally far from $A$ and $B$, and from $B$ and $C$, so it is on $m$ and on $n$. Two different lines meet at most once (@thm:prf-lines-meet-once), so the centre is $O$, and the radius is $OB$.
:::

So two different circles have at most two points in common: if they had three, they would be the same circle. Chapter 9 gives this circle a name, and shows that the third perpendicular bisector passes through $O$ too.

## Equal chords

Chords of the same length lie at the same distance from the centre, and the converse holds.

::: proposition prop:cir-equal-chords (Equal chords)
Let $AB$ and $CD$ be two chords of one circle, neither of them a diameter. The following three statements are equivalent: (i) $AB = CD$; (ii) $\angle AOB = \angle COD$; (iii) the chords are equally far from the centre.
:::

::: proof
(i) and (ii). The triangles $OAB$ and $OCD$ have $OA = OC$ and $OB = OD$, since all four are radii. If $AB = CD$, then by SSS (@thm:cgr-sss) the triangles are congruent, and $\angle AOB = \angle COD$. If $\angle AOB = \angle COD$, then by SAS they are congruent, and $AB = CD$.

(i) and (iii). Let $M$ and $N$ be the midpoints of $AB$ and $CD$. By @thm:cir-chord-perp, $OM$ and $ON$ are the distances from $O$ to the chords, and the triangles $OMB$ and $OND$ have right angles at $M$ and $N$. Their hypotenuses $OB$ and $OD$ are equal. If $AB = CD$, then $MB = ND$, and by RHS (@thm:iso-rhs) the triangles are congruent, so $OM = ON$. If $OM = ON$, then RHS gives the congruence again, so $MB = ND$ and $AB = 2MB = 2ND = CD$.
:::

::: check chk:cir-chords
1. A circle has radius 13, and a chord has length 24. How far is the chord from the centre?
2. A student says that a line can cut a circle at three points if the circle is large enough. Which result shows that this is false?
3. Two chords of a circle are both 4 cm from the centre, and one of them is 9 cm long. How long is the other?
:::
