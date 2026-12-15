---
title: Solutions
---

::: answer chk:mov-moves
1. The mark tells you that $A'$ is the image of $A$: the point where the move takes $A$.
2. $(3, 3) \mapsto (3 - 2, \; 3 + 1) = (1, 4)$. The point that goes to $(0, 0)$ has $x - 2 = 0$ and $y + 1 = 0$, so it is $(2, -1)$.
3. No. The points $(0, 0)$ and $(0, 1)$ are 1 apart, and their images $(0, 0)$ and $(0, 3)$ are 3 apart.
4. A fixed point has $-x = x$, so $x = 0$. The fixed points are the points $(0, y)$ of the $y$-axis.
:::

::: answer chk:mov-slides
1. $(-3 + 5, \; 4 - 6) = (2, -2)$.
2. The slide is $(-2 - 1, \; 5 - 1) = (-3, 4)$. It takes $(0, 0)$ to $(-3, 4)$.
3. The slide by $(-7, 2)$.
4. By @prop:mov-two-slides, the slide by $(2 - 5, \; 1 + 3) = (-3, 4)$.
:::

::: answer chk:mov-flips
1. In the $x$-axis $(3, 5)$, in the $y$-axis $(-3, -5)$, and in the line $y = x$ $(-5, 3)$.
2. The segment from $(2, 6)$ to $(2, -6)$ is vertical, and its middle is $(2, 0)$. The mirror line is the horizontal line through $(2, 0)$: the $x$-axis.
3. The image is the point with the coordinates swapped, so the flip is the flip in the line $y = x$. The point $(1, 1)$ is on this line. The middle of the segment, $(1.5, 1.5)$, is on it too.
4. The points of the $y$-axis, the points $(0, y)$.
:::

::: answer chk:mov-turns
1. The half turn gives $(-5, 2)$, and the quarter turn gives $(2, 5)$.
2. The point $(x, y)$ goes to $(-y, x) = (-3, 7)$. So $y = 3$ and $x = 7$: the point was $(7, 3)$.
3. The half turn: $(x, y) \mapsto (-y, x) \mapsto (-x, -y)$.
4. Here $p = 3$, $q = 3$, $u = 3$ and $v = -2$. So the image is $(3 + 2, \; 3 + 3) = (5, 6)$.
:::

::: answer chk:mov-what-stays
1. No. By @cor:mov-parallel the images of parallel lines are parallel, so $k'$ and $l'$ do not meet.
2. The flip changes clockwise to counterclockwise, and the turn keeps it. So the images go round counterclockwise.
3. The lines are 3 apart, so it is the slide by $(6, 0)$. Check: $(0, 0) \mapsto (2, 0) \mapsto (8 - 2, 0) = (6, 0)$.
4. Through $2 \times 60^\circ = 120^\circ$.
:::

::: solution exr:mov-slide-points
1. $(-1, 3)$
2. $(-3, 4)$
3. $(-8, 0)$
4. $(0, 0)$
:::

::: solution exr:mov-find-slide
1. $(4 - 1, \; -3 - 2) = (3, -5)$
2. $(0, -5)$
3. $(-5, 3)$
:::

::: solution exr:mov-flip-triangle
In the $x$-axis the image is $P'(2, -1)$, $Q'(5, -1)$, $R'(5, -3)$. In the $y$-axis the image is $P'(-2, 1)$, $Q'(-5, 1)$, $R'(-5, 3)$.
:::

::: solution exr:mov-flip-diagonal-points
1. $(2, 6)$
2. $(1, -3)$
3. $(4, 4)$. This point is on the line, so it does not move.
4. $(-5, 0)$
:::

::: solution exr:mov-half-points
$(-3, -7)$, $(2, -5)$, $(0, 4)$ and $(6, 1)$.
:::

::: solution exr:mov-quarter-points
$(0, 3)$, $(-3, 0)$, $(-5, 2)$, $(-1, -4)$ and $(3, -2)$.
:::

::: solution exr:mov-name-the-move
1. The flip in the $y$-axis.
2. The half turn about the origin.
3. The flip in the line $y = x$.
4. The quarter turn about the origin: $(1, 0) \mapsto (0, 1)$, $(3, 0) \mapsto (0, 3)$ and $(1, 2) \mapsto (-2, 1)$.
5. The slide by $(3, -1)$.
:::

::: solution exr:mov-fixed
1. None: $x + 2 = x$ has no solution.
2. The points $(t, t)$ of the line $y = x$.
3. Only the origin: $-x = x$ and $-y = y$ give $x = y = 0$.
4. Only the origin: $-y = x$ and $x = y$ give $y = -y$, so $y = 0$ and $x = 0$.
:::

::: solution exr:mov-border
1. A slide to the right, a flip in a vertical line, and a half turn.
2. A slide and a flip together change the sense of turning, by @prop:mov-sense. So the corners of copy 3 go round in the other sense from the corners of copy 1. A slide or a turn keeps the sense, so no slide and no turn can do it.
3. The mirror line is the perpendicular bisector of a point of copy 1 and its image in copy 3. It is the vertical line halfway between the two poles.
:::

::: solution exr:mov-flip-then-flip
$(x, y) \mapsto (x, -y) \mapsto (-y, x)$. This is the quarter turn about the origin. In @thm:mov-two-flips, the angle from the $x$-axis to the line $y = x$ is $45^\circ$, and $2 \times 45^\circ = 90^\circ$.
:::

::: solution exr:mov-quarter-repeat
Two quarter turns: $(x, y) \mapsto (-x, -y)$. Three: $(x, y) \mapsto (y, -x)$. Four: $(x, y) \mapsto (x, y)$, so four quarter turns move nothing. The point $(2, 1)$ goes to $(-1, 2)$, then $(-2, -1)$, then $(1, -2)$, then back to $(2, 1)$.
:::

::: solution exr:mov-turn-square
Use the rule $(p + u, q + v) \mapsto (p - v, q + u)$ with $p = 1$ and $q = 2$. The corner $A$ stays. $B$ has $u = 2$ and $v = 0$, so $B' = (1, 4)$. $C$ has $u = 2$ and $v = 2$, so $C' = (-1, 4)$. $D$ has $u = 0$ and $v = 2$, so $D' = (-1, 2)$.
:::

::: solution exr:mov-mirror-line
The mirror line is the perpendicular bisector of the segment.

1. The segment is horizontal with the middle $(3, 3)$, so the line is $x = 3$.
2. The coordinates are swapped, so the line is $y = x$. Its middle $(2, 2)$ is on this line.
3. The segment is vertical with the middle $(2, 2)$, so the line is $y = 2$.
:::

::: solution exr:mov-rigid-or-not
1. Rigid: it is the slide by $(5, -1)$.
2. Not rigid: $(0, 0)$ and $(1, 0)$ are 1 apart, and their images $(0, 0)$ and $(3, 0)$ are 3 apart.
3. Rigid: it is the flip in the line $y = x$.
4. Not rigid: $(0, 0)$ and $(0, 2)$ are 2 apart, and their images $(0, 0)$ and $(0, 4)$ are 4 apart.
:::

::: solution exr:mov-sense-test
1. $A'(0, 0)$, $B'(0, 4)$, $C'(-2, 0)$. They go round counterclockwise.
2. $A'(0, 0)$, $B'(0, 4)$, $C'(2, 0)$. They go round clockwise.
3. $A'(1, 0)$, $B'(5, 0)$, $C'(1, -2)$. They go round clockwise.

By @prop:mov-sense only move 1 can be a slide or a turn. It is the quarter turn about the origin. Move 2 is the flip in the line $y = x$. Move 3 is the flip in the $x$-axis and then the slide by $(1, 0)$.
:::

::: solution exr:mov-find-centre-grid
The middle of $AA'$ is $(1, 1)$, and its perpendicular bisector is the line $y = x$. The middle of $BB'$ is $(1, 3)$, and its perpendicular bisector goes through $(0, 0)$ and $(1, 3)$. The two bisectors meet at the origin. The ray from the origin to $A$ points along the $x$-axis, and the ray to $A'$ points up, so the turn is the quarter turn about the origin. Check: $(2, 0) \mapsto (0, 2)$ and $(4, 2) \mapsto (-2, 4)$.
:::

::: solution exr:mov-slide-as-flips
1. The flip in the $y$-axis and then the flip in the line $x = 3$.
2. The flip in the $x$-axis and then the flip in the $y$-axis, because the angle between them is $90^\circ$.
3. The flip in the $x$-axis and then the flip in the line $y = x$, because the angle between them is $45^\circ$.
:::

::: hint exr:mov-order-matters
Write the rule of each flip, and follow a point $(x, y)$ through the two flips.
:::

::: solution exr:mov-order-matters
1. $(x, y) \mapsto (x, -y) \mapsto (-x, -y)$, and in the other order $(x, y) \mapsto (-x, y) \mapsto (-x, -y)$. The order does not matter: both give the half turn.
2. $(x, y) \mapsto (x, -y) \mapsto (-y, x)$, the quarter turn. In the other order $(x, y) \mapsto (y, x) \mapsto (y, -x)$, the turn through $270^\circ$. The order matters.
3. In part 1 the angle from $m$ to $n$ is $90^\circ$ in both orders, so both orders give the turn through $180^\circ$. In part 2 the angle from the $x$-axis to the line $y = x$ is $45^\circ$, which gives $90^\circ$. The angle from the line $y = x$ to the $x$-axis, counterclockwise, is $135^\circ$, which gives $270^\circ$.
:::

::: hint exr:mov-turn-fixed
For the turn, take a point $P$ other than $O$. Compare the rays $OP$ and $OP'$.
:::

::: solution exr:mov-turn-fixed
The turn leaves $O$ where it is. Take a point $P$ other than $O$. The angle from the ray $OP$ to the ray $OP'$ is $\theta$, which is not $0^\circ$ and not $360^\circ$. So $OP'$ is a ray from $O$ other than $OP$. Two different rays from $O$ have only the point $O$ in common. The point $P'$ is not $O$, because $OP' = OP$ is not 0. So $P'$ is not on the ray $OP$, and $P' \ne P$. So $O$ is the only fixed point.

For the slide, a fixed point has $x + a = x$ and $y + b = y$. Then $a = 0$ and $b = 0$, but the slide is not by $(0, 0)$. So there is no fixed point.
:::

::: hint exr:mov-flip-antidiagonal
Follow the proof of @prop:mov-flip-diagonal. Find the middle of the segment from $P(x, y)$ to $Q(-y, -x)$, and the steps from $P$ to $Q$ across and up.
:::

::: solution exr:mov-flip-antidiagonal
Take a point $P(x, y)$ with $y \ne -x$, so $P$ is off the line, and let $Q = (-y, -x)$. The middle of $PQ$ is $M = \bigl(\tfrac{x - y}{2}, \tfrac{y - x}{2}\bigr)$. Its second coordinate is the negative of the first, so $M$ is on the line $y = -x$.

To go from $P$ to $Q$ you go $-y - x$ to the right and $-x - y$ up. These two numbers are equal, so on squared paper $PQ$ runs along the diagonals of the squares that go up to the right. The line $y = -x$ runs along the other diagonals, down to the right. The two diagonals of a square are perpendicular, so $PQ$ is perpendicular to the line, and $Q = P'$. A point with $y = -x$ is on the line, and $(-y, -x) = (x, y)$ leaves it where it is.
:::

::: hint exr:mov-triangle-symmetries
Follow @ex:mov-square. Count the corners where $A$ can go, and then where $B$ can go.
:::

::: solution exr:mov-triangle-symmetries
Let the triangle be $ABC$ with centre $O$. As in @ex:mov-square, a symmetry takes corners to corners and sides to sides. Corner $A$ can go to any of the 3 corners. Then $B$ can go to one of the 2 other corners, and $C$ must go to the last corner. So there are at most $3 \times 2 = 6$ symmetries.

The turns about $O$ through $0^\circ$, $120^\circ$ and $240^\circ$ are three symmetries, and they keep the sense. The flips in the three lines from a corner to the middle of the opposite side are three more, and they change the sense. So an equilateral triangle has exactly 6 symmetries.
:::
