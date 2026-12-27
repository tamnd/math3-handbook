---
title: Moves of the plane
---

In S7, Chapter 4 you folded a picture along a line, and you turned a tracing of a shape about a point. Each time you looked at the shape only. Now we look at the whole page. Trace a triangle $ABC$ and a point $P$ outside it on a sheet of tracing paper, and push a pin through the sheet at a point $O$. Turn the sheet about the pin, as in @fig:mov-tracing. Every point of the trace moves, not only the corners of the triangle. The point $P$ moves too, and the pin $O$ stays where it is.

::: figure fig:mov-tracing {fig=s12-mov-tracing width=0.9}
A move of the whole page. In (a) a triangle $ABC$ and a point $P$ are traced on a sheet held by a pin at $O$. In (b) the sheet is turned about the pin. Each traced point lands on a new point of the page, and $O$ does not move.
:::

## A rule for every point

A move of the tracing paper gives a rule: for each point $P$ of the page, it tells us where the trace of $P$ lands.

::: definition def:mov-transformation (Transformation, image)
A **transformation** of the plane is a rule that gives, for each point $P$ of the plane, exactly one point $P'$ of the plane. The point $P'$ is the **image of a point** $P$. We write $P \mapsto P'$ and say "$P$ goes to $P'$". The image of a shape is the shape made of the images of all its points.
:::

We also call a transformation a move. The small mark in $P'$ is read "$P$ prime". It names the image of $P$, so $A'$ is the image of $A$ and $B'$ is the image of $B$. A move can leave a point where it is. Then $P' = P$, and we say that $P$ is fixed. In @fig:mov-tracing the pin $O$ is fixed.

A move with coordinates is a rule for the coordinates. For example, the rule $(x, y) \mapsto (x + 3, y)$ takes each point 3 units to the right. The point $(1, 2)$ goes to $(4, 2)$, and the point $(-5, 0)$ goes to $(-2, 0)$.

## Rigid motions

The tracing paper does not stretch. If two points of the trace are 3 cm apart, their images are 3 cm apart too.

::: definition def:mov-rigid (Rigid motion)
A move is a **rigid motion** when it keeps the distance of every two points. That is, for all points $P$ and $Q$, the distance from $P'$ to $Q'$ is equal to the distance from $P$ to $Q$. In short, $P'Q' = PQ$.
:::

Not every move is rigid. The rule $(x, y) \mapsto (2x, y)$ pulls the plane to twice its width. In @fig:mov-not-rigid it takes a square with sides 2 to a rectangle with sides 4 and 2. The side $AB$ doubles, and the side $AD$ keeps its length. The diagonal $AC$ makes an angle of $45^\circ$ with $AB$, but its image $A'C'$ makes a smaller angle with $A'B'$. This move changes lengths and angles, so it is not rigid.

::: figure fig:mov-not-rigid {fig=s12-mov-not-rigid width=0.8}
The rule $(x, y) \mapsto (2x, y)$ is not rigid. In (a) a square $ABCD$ with sides 2. In (b) its image, a rectangle with sides 4 and 2. The side $AB$ and the diagonal $AC$ change their lengths.
:::

This chapter studies three kinds of rigid motion: slides, flips and turns. On paper you make them with a tracing. A slide moves the tracing along the page without a turn. A flip turns the tracing over, face down. A turn holds one point with a pin and turns the tracing about it. We take one fact about them as a starting point.

::: proposition prop:mov-basic (The basic fact of moves)
A slide, a flip and a turn are rigid motions. They also keep the size of every angle: if a move takes $A$, $B$, $C$ to $A'$, $B'$, $C'$, then the angle $A'B'C'$ has the same size as the angle $ABC$.
:::

We do not prove this fact. It is what a tracing shows: the trace has the same lengths and angles as the page under it, wherever we put it. In S16 you build geometry from a short list of axioms. There an axiom about triangles, the SAS test, takes the place of this fact. In this chapter we use it to prove other facts.

::: example ex:mov-fixed (Which points stay?)
Find the fixed points of the move $(x, y) \mapsto (x, -y)$.

Step 1. A point $(x, y)$ is fixed when $(x, -y) = (x, y)$, that is, when $-y = y$.

Step 2. The equation $-y = y$ gives $2y = 0$, so $y = 0$. The number $x$ can be any number.

Step 3. The fixed points are the points $(x, 0)$: all the points of the $x$-axis, and no other points.
:::

::: pitfall pit:mov-whole-plane (A move moves the whole plane)
A learner says: "The turn moves the triangle, so the point $P$ outside the triangle stays where it is." This is not correct. A move is a rule for every point of the plane, as the whole tracing moves in @fig:mov-tracing. Only the points that the rule fixes stay where they are.
:::

::: check chk:mov-moves
1. A move takes $A$ to $A'$. What does the mark in $A'$ tell you?
2. The move $(x, y) \mapsto (x - 2, y + 1)$ takes $(3, 3)$ to which point? Which point goes to $(0, 0)$?
3. Is the move $(x, y) \mapsto (x, 3y)$ a rigid motion? Test it with the points $(0, 0)$ and $(0, 1)$.
4. Find the fixed points of the move $(x, y) \mapsto (-x, y)$.
:::
