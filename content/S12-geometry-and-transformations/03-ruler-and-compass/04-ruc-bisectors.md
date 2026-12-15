---
title: Bisectors
---

To bisect something is to cut it into two equal parts. In @sec:ruc-tools you could double a length with compasses, but you could not halve it. In this section you halve a segment and halve an angle. Both constructions use two arcs of the same radius.

## Midpoint and perpendicular bisector

::: definition def:ruc-midpoint (Midpoint)
The **midpoint** of a segment $AB$ is the point $M$ of the segment with $AM = MB$.
:::

::: definition def:ruc-perpendicular-bisector (Perpendicular bisector)
The **perpendicular bisector** of a segment $AB$ is the line through the midpoint of $AB$ that is [[perpendicular]] to $AB$.
:::

You could find the midpoint with the marks of a ruler: measure $AB$, halve the number, and mark the point. With ruler and compasses you find it exactly, and you get the perpendicular bisector at the same time. @fig:ruc-perp-bisector shows the construction.

::: figure fig:ruc-perp-bisector {fig=s12-ruc-perp-bisector width=0.6}
Arcs of the same radius about A and about B cross at P and Q. The line PQ cuts AB at its midpoint M at a right angle. The point R of the line PQ is as far from A as from B.
:::

::: example ex:ruc-perp-bisector (Construct the perpendicular bisector and the midpoint)
Step 1. Open the compasses to more than half of $AB$. A good choice is about two thirds of $AB$.

Step 2. Put the point on $A$, and draw an arc above $AB$ and an arc below it.

Step 3. Keep the opening. Put the point on $B$, and draw arcs that cut the arcs of Step 2. Call the crossings $P$ above and $Q$ below.

Step 4. Draw the line $PQ$. It is the perpendicular bisector of $AB$. It cuts $AB$ at the midpoint $M$.
:::

The opening must be more than half of $AB$. If it is less, the two circles do not reach each other, as in @fig:ruc-no-triangle (a). If it is exactly half, they touch at the midpoint, and you get no line.

Why does the line $PQ$ halve $AB$ at a right angle? Both arcs have the same radius, so $PA = PB$ and $QA = QB$. Each of $P$ and $Q$ is as far from $A$ as from $B$. The next proposition says that the points with this property are exactly the points of the perpendicular bisector.

::: proposition prop:ruc-equidistant (Points as far from A as from B)
Let $AB$ be a segment. A point $P$ is on the perpendicular bisector of $AB$ if and only if $PA = PB$.
:::

The words "if and only if" make two statements. If $P$ is on the perpendicular bisector, then $PA = PB$. And if $PA = PB$, then $P$ is on the perpendicular bisector. Chapter 5 proves both statements with congruent triangles (@thm:cng-equidistant). In this chapter we use the proposition, and you can test it in @fig:ruc-perp-bisector. Measure $RA$ and $RB$ for the point $R$, or for any other point of the line $PQ$.

With @prop:ruc-equidistant the construction is explained. The points $P$ and $Q$ are both on the perpendicular bisector. Two different points fix a line, so the line $PQ$ is the perpendicular bisector.

There is a second way to see the perpendicular bisector. Draw $AB$ on thin paper, and fold the paper so that $A$ falls on $B$. The fold is a line, and it is the perpendicular bisector of $AB$. Chapter 4 studies such folds as flips in a line.

## The bisector of an angle

::: definition def:ruc-angle-bisector (Angle bisector)
The **angle bisector** of an angle is the ray from its vertex that cuts it into two equal angles.
:::

@fig:ruc-angle-bisector shows how to construct it.

::: figure fig:ruc-angle-bisector {fig=s12-ruc-angle-bisector width=0.55}
An arc about the vertex O cuts the arms at A and B. Arcs of the same radius about A and about B cross at C. The ray OC cuts the angle into two equal angles.
:::

::: example ex:ruc-angle-bisector (Construct the bisector of an angle)
Step 1. Draw an arc with the centre $O$ that cuts both arms. Call the crossings $A$ and $B$.

Step 2. Choose an opening, put the point on $A$, and draw an arc inside the angle.

Step 3. Keep the opening. Put the point on $B$, and cut the arc of Step 2. Call the crossing $C$.

Step 4. Draw the ray from $O$ through $C$. It is the angle bisector.
:::

Why does it work? Look at the triangles $OAC$ and $OBC$. They have $OA = OB$, from the arc of Step 1. They have $AC = BC$, from the arcs of Steps 2 and 3. And they share the side $OC$. So the two triangles have the same three sides. Chapter 5 proves that such triangles have equal angles. So the angle $AOC$ is equal to the angle $COB$, and the ray $OC$ halves the angle.

The bisector also has a property of distances. You can see it with @prop:ruc-equidistant. The points $O$ and $C$ are both as far from $A$ as from $B$. So the line $OC$ is the perpendicular bisector of the segment $AB$. The angle bisector and the perpendicular bisector of $AB$ lie on one line.

::: pitfall pit:ruc-bisect-arms (The arms must have the same length)
A learner draws an angle with one arm of 3 cm and one arm of 5 cm. The learner joins the two ends and joins the vertex to the midpoint of that segment. This ray does not halve the angle. It works only when the two drawn arms have the same length. That is why Step 1 cuts both arms with one arc, at the same distance from $O$.
:::

With the angle bisector you can halve any angle that you can construct. You can then halve again, so from $60^\circ$ you get $30^\circ$ and then $15^\circ$. @sec:ruc-perpendiculars uses this.

::: check chk:ruc-bisectors
1. A segment $AB$ is 8 cm long. Is a radius of 3 cm right for Step 1 of @ex:ruc-perp-bisector? Is 5 cm right?
2. The point $P$ has $PA = 7$ cm and $PB = 7$ cm. Where does $P$ lie?
3. An angle is $84^\circ$. What angles do you get when you bisect it once, and then bisect one half?
:::
