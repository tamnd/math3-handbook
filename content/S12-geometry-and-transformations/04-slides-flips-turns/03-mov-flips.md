---
title: Flips
---

A flip turns the tracing over, face down, along a line. It is the fold of S7, Chapter 4, made into a move of the whole page: a point on one side of the fold lands on a point on the other side. In S7 you found three facts. A point $A$ and its image $A'$ are the same distance from the fold line, and the segment $AA'$ crosses the line at a right angle. The points of the line do not move. We take these three facts as the definition.

::: definition def:mov-flip (Flip, or reflection)
Let $m$ be a line. The **flip** in $m$ is the move that leaves each point of $m$ where it is, and that takes each point $P$ off $m$ to the point $P'$ with these two properties:

1. the segment $PP'$ is perpendicular to $m$;
2. the line $m$ crosses $PP'$ at its middle.

The line $m$ is the mirror line of the flip. A flip is also called a **reflection in a line**.
:::

@fig:mov-flip-def shows the definition. The segment $PP'$ crosses $m$ at the point $M$, with a right angle at $M$ and $PM = MP'$. The point $Q$ is on $m$, so $Q' = Q$.

::: figure fig:mov-flip-def {fig=s12-mov-flip-def width=0.6}
The flip in the line $m$. The segment $PP'$ is perpendicular to $m$, and $m$ crosses it at its middle $M$. The point $Q$ on $m$ does not move.
:::

The two properties say that $m$ is the perpendicular bisector of $PP'$, the line of @def:ruc-perpendicular-bisector. So if you know a point $P$ and its image $P'$, you can find the mirror line: it is the perpendicular bisector of $PP'$. @sec:ruc-bisectors shows how to draw it with ruler and compasses.

If you flip twice in the same line $m$, each point goes to the other side and comes back. So the flip in $m$ undoes itself.

## Flips in the axes

In S10, Chapter 11 you found the mirror images of a point in the axes. Now we can prove them from the definition.

::: proposition prop:mov-flip-axes (Flips in the axes)
The flip in the $x$-axis is the move $(x, y) \mapsto (x, -y)$. The flip in the $y$-axis is the move $(x, y) \mapsto (-x, y)$.
:::

::: proof
Take a point $P(x, y)$ with $y \ne 0$, so $P$ is off the $x$-axis, and let $Q = (x, -y)$. The points $P$ and $Q$ have the same first coordinate, so the segment $PQ$ is vertical. The $x$-axis is horizontal, so $PQ$ is perpendicular to it. The middle of $PQ$ is the point $(x, 0)$, because $y$ and $-y$ are the same distance from 0. This point is on the $x$-axis. So $Q$ has the two properties of the image of $P$, and $Q = P'$. If $y = 0$, then $P$ is on the axis and $(x, -0) = (x, 0) = P$, as the definition asks. The proof for the $y$-axis is the same, with the roles of $x$ and $y$ changed.
:::

@fig:mov-flip-axes shows the triangle $A(1, 1)$, $B(4, 2)$, $C(2, 4)$ and its images. In the flip in the $x$-axis the image is $A'(1, -1)$, $B'(4, -2)$, $C'(2, -4)$, upside down below the axis. In the flip in the $y$-axis the image is $A'(-1, 1)$, $B'(-4, 2)$, $C'(-2, 4)$.

::: figure fig:mov-flip-axes {fig=s12-mov-flip-axes width=0.85}
Flips in the axes. In (a) the flip in the $x$-axis changes the sign of the second coordinate. In (b) the flip in the $y$-axis changes the sign of the first coordinate.
:::

## The flip in the line $y = x$

The line $y = x$ goes through the points $(0, 0)$, $(1, 1)$, $(2, 2)$ and so on. On squared paper it crosses each square from corner to corner. In S7, Chapter 4 you completed pictures in such a line by counting squares.

::: proposition prop:mov-flip-diagonal (The flip in the line y = x)
The flip in the line $y = x$ is the move $(x, y) \mapsto (y, x)$: it swaps the two coordinates.
:::

::: proof
Take a point $P(x, y)$ with $x \ne y$, so $P$ is off the line, and let $Q = (y, x)$. The middle of $PQ$ is $M = \bigl(\tfrac{x + y}{2}, \tfrac{x + y}{2}\bigr)$. Its two coordinates are equal, so $M$ is on the line $y = x$.

To go from $P$ to $Q$ you go $y - x$ to the right and $x - y$ up. These two numbers are opposite, so the segment $PQ$ goes as far across as it goes down, or as far across as it goes up in the other direction. On squared paper it runs along the diagonals of the squares that go down to the right. The line $y = x$ runs along the other diagonals, up to the right. The two diagonals of a square are perpendicular: fold the square along one diagonal, and the other diagonal folds onto itself, so it meets the fold at a right angle. So $PQ$ is perpendicular to the line $y = x$, and $Q = P'$. A point with $x = y$ is on the line, and $(y, x) = (x, y)$ leaves it where it is.
:::

::: example ex:mov-flip-diagonal (Two points in the line y = x)
Flip $P(4, 1)$ and $Q(5, 3)$ in the line $y = x$.

Step 1. Swap the coordinates: $P' = (1, 4)$ and $Q' = (3, 5)$.

Step 2. Check $P'$ with the middle of $PP'$. It is $\bigl(\tfrac{4 + 1}{2}, \tfrac{1 + 4}{2}\bigr) = (2.5, 2.5)$, which is on the line.

@fig:mov-flip-diagonal (a) shows both points. The point $R(2, 2)$ is on the line, so $R' = R$.
:::

::: figure fig:mov-flip-diagonal {fig=s12-mov-flip-diagonal width=0.85}
The flip in the line $y = x$. In (a) $P(4, 1)$ goes to $P'(1, 4)$ and $Q(5, 3)$ goes to $Q'(3, 5)$. The segment $PP'$ is perpendicular to the line. In (b) the point $W(-2, 1)$, found by going straight across to the left, is not the image of $P$.
:::

::: pitfall pit:mov-straight-across (Not straight across)
For a slanted mirror line, a learner goes from $P(4, 1)$ straight across to the left, meets the line $y = x$ at $(1, 1)$, and goes as far again to $W(-2, 1)$. This is the error of @fig:mov-flip-diagonal (b). The segment $PW$ is horizontal, so it does not cross the mirror line at a right angle. The image must be found along the perpendicular to the mirror line, and it is $P'(1, 4)$.
:::

::: check chk:mov-flips
1. Flip the point $(3, -5)$ in the $x$-axis, in the $y$-axis, and in the line $y = x$.
2. A flip takes $(2, 6)$ to $(2, -6)$. What is its mirror line?
3. A flip takes $(-1, 4)$ to $(4, -1)$. Which point is on its mirror line: $(1, 1)$ or $(1, -1)$?
4. Which points does the flip in the $y$-axis leave where they are?
:::
