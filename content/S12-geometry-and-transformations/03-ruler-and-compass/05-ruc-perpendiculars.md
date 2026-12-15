---
title: Perpendiculars, special angles and parallels
---

In S7 you drew perpendiculars and parallels with a set square, and angles with a protractor. Now you draw them with ruler and compasses, with the perpendicular bisector and the equilateral triangle.

## A perpendicular at a point of a line

You have a line and a point $P$ on it. You want the line through $P$ that is perpendicular to the first line. @fig:ruc-perpendiculars (a) shows the construction.

::: figure fig:ruc-perpendiculars {fig=s12-ruc-perpendiculars width=0.95}
(a) A circle about the point P of the line cuts it at A and B. Arcs about A and B cross at C, and the line PC is perpendicular to the line. (b) An arc about the point P off the line cuts it at A and B. Arcs about A and B cross at D on the other side, and the line PD meets the line at a right angle at F.
:::

::: example ex:ruc-perp-at-point (A perpendicular at a point of the line)
Step 1. Draw a circle with the centre $P$ that cuts the line twice. Call the crossings $A$ and $B$.

Step 2. Open the compasses wider than $PA$. Draw arcs of this radius about $A$ and about $B$ that cross at a point $C$ above the line.

Step 3. Draw the line $PC$.
:::

Why it works: $PA = PB$, because both are radii of the circle of Step 1. So $P$ is the midpoint of $AB$. Also $CA = CB$, because the arcs of Step 2 have one radius. By @prop:ruc-equidistant, both $P$ and $C$ are on the perpendicular bisector of $AB$. So the line $PC$ is this perpendicular bisector, and it is perpendicular to the line $AB$ at $P$.

## A perpendicular from a point off the line

Now the point $P$ is not on the line. You want the line through $P$ that is perpendicular to the first line. Its foot $F$ is the point of the line nearest to $P$, and the length $PF$ is the distance from $P$ to the line.

::: example ex:ruc-perp-from-point (A perpendicular from a point off the line)
Step 1. Draw an arc with the centre $P$ that cuts the line twice. Call the crossings $A$ and $B$.

Step 2. Draw arcs of one radius about $A$ and about $B$ that cross at a point $D$ on the other side of the line.

Step 3. Draw the line $PD$. It meets the first line at a right angle, at the foot $F$.
:::

The reason is the same as before. $PA = PB$, as radii of the arc of Step 1, and $DA = DB$, by Step 2. So $P$ and $D$ are both on the perpendicular bisector of $AB$, and the line $PD$ is this bisector. @fig:ruc-perpendiculars (b) shows the result.

Chapter 1 shows that there is only one perpendicular to a line at a point of it. Chapter 2 shows that there is only one perpendicular from a point to a line. So each construction gives the only perpendicular.

## Special angles

With the constructions of this chapter you can make some angles exactly, with no protractor. @fig:ruc-special-angles shows three of them.

::: figure fig:ruc-special-angles {fig=s12-ruc-special-angles width=0.95}
(a) The corner of the equilateral triangle ABC gives 60 degrees. (b) The bisector AD of this angle gives 30 degrees. (c) The bisector AD of a right angle gives 45 degrees.
:::

- $90^\circ$: construct a perpendicular at a point of a line, as in @ex:ruc-perp-at-point.
- $60^\circ$: construct the equilateral triangle on a segment $AB$, as in @prop:ruc-equilateral. Each of its angles is $60^\circ$ by Chapter 2. In practice you draw only an arc about $A$ through $B$ and a short arc about $B$ with the same radius, and you join $A$ to the crossing $C$.
- $30^\circ$: bisect an angle of $60^\circ$.
- $45^\circ$: bisect an angle of $90^\circ$.

From these you get more angles by adding, taking away and halving. Two angles of $60^\circ$ side by side make $120^\circ$. An angle of $60^\circ$ next to $90^\circ$ makes $150^\circ$. Halving $30^\circ$ gives $15^\circ$, and $60^\circ + 15^\circ = 75^\circ$.

::: example ex:ruc-75-triangle (A triangle with angles of 75 degrees, 60 degrees and 45 degrees)
Build a triangle with a side $AB$ of 6 cm, an angle of $60^\circ$ at $A$ and an angle of $45^\circ$ at $B$, with no protractor.

Step 1. Draw $AB = 6$ cm on a line.

Step 2. At $A$, construct $60^\circ$ with the arcs of the equilateral triangle on $AB$.

Step 3. At $B$, construct the perpendicular to $AB$, on the same side as the angle at $A$. Then bisect the right angle between the perpendicular and $BA$. This gives $45^\circ$ at $B$.

Step 4. The two new arms cross at $C$. The angle at $C$ is $180^\circ - 60^\circ - 45^\circ = 75^\circ$.
:::

Not every angle can be made in this way. An angle of $20^\circ$, a third of $60^\circ$, cannot be constructed with ruler and compasses. The proof needs algebra far beyond this book, and the notes of this chapter tell its story.

## A parallel through a point

You have a line $l$ and a point $P$ that is not on it. You want the line through $P$ that is [[parallel]] to $l$. @fig:ruc-parallel shows a construction with a copied angle.

::: figure fig:ruc-parallel {fig=s12-ruc-parallel width=0.6}
A line through P cuts l at Q. The angle between l and QP at Q is copied at P, on the far side of P. The new line m makes equal corresponding angles with the line QP, so m is parallel to l.
:::

::: example ex:ruc-parallel (A parallel through a point)
Step 1. Draw any line through $P$ that cuts $l$. Call the crossing $Q$.

Step 2. At $P$, copy the angle between $l$ and $QP$ that lies at $Q$, as in @ex:ruc-copy-angle. Put the copy beyond $P$ on the line $QP$, on the same side of $QP$ as the angle at $Q$.

Step 3. The new arm through $P$ is part of a line $m$. It is parallel to $l$.
:::

Why it works: the line $QP$ crosses the lines $l$ and $m$. The angle at $Q$ and its copy at $P$ are in the same position at the two crossings. Chapter 1 calls them corresponding angles. It also proves that when corresponding angles are equal, the two lines are parallel. Chapter 1 shows too that there is only one parallel to $l$ through $P$, so $m$ is that parallel.

::: check chk:ruc-perpendiculars
1. In @ex:ruc-perp-at-point, why is $P$ the midpoint of $AB$?
2. How do you construct an angle of $120^\circ$? And one of $135^\circ$?
3. In @ex:ruc-parallel, what kind of angles are the angle at $Q$ and its copy at $P$?
:::
