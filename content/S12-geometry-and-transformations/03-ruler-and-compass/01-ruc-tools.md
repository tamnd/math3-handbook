---
title: The tools
---

In S7 you drew with a ruler, a set square and a protractor, and you read lengths and angles from their marks. Each reading has a small error. In this chapter we use two tools in a stricter way.

## Two tools and two moves

The first tool is a straightedge: a ruler whose marks we do not use. The second tool is a pair of compasses. In S7 you called it a compass. It has two legs, one with a sharp point and one with a pencil. In this book we say "compasses", as the front of the book does.

Each tool makes one move, as in @fig:ruc-tools.

::: figure fig:ruc-tools {fig=s12-ruc-tools width=0.8}
(a) The straightedge draws the line through two points that you already have. (b) The compasses draw the circle with the centre O through the point A. Every point of this circle, such as B and C, is as far from O as A is.
:::

- With the straightedge, you draw the line through two points that you already have. You may also draw only a part of it, such as the segment between the two points.
- With the compasses, you put the sharp point on a point that you have, open the legs to a length that you have, and draw a circle or a part of a circle.

A part of a circle is an arc. On paper you often draw only a short arc near the place where you expect a crossing.

You get new points in one way only: where two of your lines or circles cross. You may not mark a point "by eye", and you may not read a length or an angle from a scale.

::: definition def:ruc-construction (Construction with ruler and compasses)
A **construction with ruler and compasses** is a list of steps. Each step draws a line through two points that we have, or a circle with a centre that we have and a radius that we have. The new points are the crossings of these lines and circles.
:::

A real drawing has errors, because the pencil has a width and the hand moves a little. A construction is exact in a different sense. If every step were drawn perfectly, the result would be exact. So when we ask why a construction works, we reason about the perfect drawing, not about your paper.

## The circle and its points

Every construction in this chapter depends on one fact from S7. A circle is the set of all points that are one [[radius]] from its [[centre-of-circle|centre]]. So the compasses carry a length. Whatever point the pencil draws, its distance from the centre is the opening of the compasses.

::: proposition prop:ruc-circle-test (On, inside or outside)
Let a circle have the centre $O$ and the radius $r$, and let $P$ be a point. Then $P$ is on the circle if $OP = r$, inside the circle if $OP < r$, and outside the circle if $OP > r$.
:::

In each construction we use the first part both ways. If a point is on the circle, its distance from the centre is $r$. If its distance from the centre is $r$, it is on the circle.

## Copying a segment

The first task is to copy a length. You have a segment $AB$, and you want a segment of the same length on another line, starting at a point $P$. @fig:ruc-copy-segment shows the two steps.

::: figure fig:ruc-copy-segment {fig=s12-ruc-copy-segment width=0.8}
(a) Put the point of the compasses on A and open them until the pencil is on B. (b) Without a change of the opening, put the point on P and draw an arc that cuts the line at Q.
:::

::: example ex:ruc-copy-segment (Copy a segment)
Copy the segment $AB$ onto a line, starting at the point $P$ of the line.

Step 1. Put the point of the compasses on $A$, and open them until the pencil touches $B$.

Step 2. Keep the opening. Put the point on $P$, and draw an arc that cuts the line. Call the crossing $Q$.

Why it works: the arc is part of the circle with the centre $P$ and the radius $AB$. The point $Q$ is on this circle, so $PQ = AB$.
:::

With copies you can add and take away lengths. To add, copy $AB$ from $P$ to $Q$, and then copy $CD$ from $Q$ on along the same line, away from $P$. The new end $R$ gives $PR = AB + CD$. To take away, copy $CD$ from $Q$ back toward $P$. Then the distance from $P$ to the new end is $AB - CD$, when $CD$ is the shorter length.

In the same way you can double a length. But you cannot yet cut a length in half. That needs the construction of the midpoint in @sec:ruc-bisectors.

::: pitfall pit:ruc-opening (Do not change the opening)
The compasses copy a length only if their opening stays the same from the first point to the second. Hold them by the top, and do not press the legs. Loose compasses can close a little when you lift them, and then every later step carries the error.
:::

Many problems in this chapter give lengths such as "5 cm". Then you may take the length from the ruler once, at the start. After that, every step uses only the two moves.

::: check chk:ruc-tools
1. A circle has the centre $O$ and the radius 4 cm. The points $P$, $Q$ and $R$ have $OP = 4$ cm, $OQ = 3.5$ cm and $OR = 5$ cm. Which point is on the circle, which is inside it and which is outside it?
2. You have a segment of 3 cm and a segment of 5 cm. How do you construct a segment of 8 cm, and one of 2 cm?
3. Why may you not put a new point where you think a line "should" end?
:::
