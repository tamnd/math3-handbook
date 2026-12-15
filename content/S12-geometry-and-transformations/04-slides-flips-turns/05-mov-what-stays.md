---
title: What a move keeps
---

A slide, a flip and a turn keep lengths and angles. That is the basic fact of @sec:mov-moves. In this section we prove more from it: a line goes to a line, and parallel lines go to parallel lines. Then we see what a flip changes, and what two flips make together.

## A line goes to a line

Take three points $A$, $B$, $C$ on a line, with $B$ between $A$ and $C$. Then the walk from $A$ to $B$ and on to $C$ is the walk from $A$ to $C$, so $AB + BC = AC$. A rigid motion keeps the three lengths, so $A'B' + B'C' = A'C'$. @fig:mov-line-to-line (a) shows a turn of three such points.

::: figure fig:mov-line-to-line {fig=s12-mov-line-to-line width=0.8}
In (a) the points $A$, $B$, $C$ are on a line, and their images under a turn about $O$ are on a line too. Picture (b) cannot happen: a bent path from $A'$ through $B'$ to $C'$ is longer than the segment $A'C'$.
:::

Could $B'$ be off the segment $A'C'$, as in @fig:mov-line-to-line (b)? Then the path from $A'$ through $B'$ to $C'$ is bent, and by the triangle inequality, @thm:ruc-triangle-inequality, it is longer than the straight segment: $A'B' + B'C' > A'C'$. That contradicts $A'B' + B'C' = A'C'$. So $B'$ is on the segment $A'C'$.

::: theorem thm:mov-line (A move takes a line to a line)
Let a move be a slide, a flip or a turn.

1. If $B$ is on the segment $AC$, then $B'$ is on the segment $A'C'$. So the move takes the segment $AC$ to the segment $A'C'$, which has the same length.
2. The move takes the line through $A$ and $C$ onto the line through $A'$ and $C'$.
:::

::: proof
Part 1 is the argument above. The images of the points of the segment $AC$ are on the segment $A'C'$. Every point $X$ of $A'C'$ is an image too: the move that undoes our move is again a slide, a flip or a turn. It takes $A'C'$ into $AC$, by the argument above, and it takes $X$ to a point $Y$ of $AC$ with $Y' = X$.

For part 2, take a point $D$ on the line $AC$ outside the segment $AC$. One of the three points $A$, $C$, $D$ is between the other two, and part 1 for these three points shows that $D'$ is on the line $A'C'$. Every point of the line $A'C'$ is an image of a point of the line $AC$, by the undo move, as in part 1.
:::

The undo moves are these. The slide by $(-a, -b)$ undoes the slide by $(a, b)$. A flip in $m$ undoes itself. The turn about $O$ through $360^\circ - \theta$ undoes the turn about $O$ through $\theta$.

::: corollary cor:mov-parallel (Parallel lines go to parallel lines)
A slide, a flip or a turn takes two parallel lines to two parallel lines, and two perpendicular lines to two perpendicular lines.
:::

::: proof
Let $k$ and $l$ be parallel, and let $k'$ and $l'$ be their images, which are lines by @thm:mov-line. Suppose $k'$ and $l'$ meet at a point $X$. The undo move takes $X$ to a point $Y$ with $Y' = X$. Since $X$ is on $k'$, the point $Y$ is on $k$, and in the same way $Y$ is on $l$. But $k$ and $l$ do not meet. So $k'$ and $l'$ do not meet, and they are different lines, because $k$ and $l$ are different. They are parallel. Perpendicular lines meet at a right angle, and the move keeps that angle by the basic fact.
:::

S14 uses this theorem for a quarter turn. A quarter turn takes a line to a line, and by the corollary it takes each line to a line perpendicular to it.

## A flip changes the sense of turning

Label the corners of a triangle $A$, $B$, $C$ so that the path from $A$ to $B$ to $C$ goes round counterclockwise. Look at the images $A'$, $B'$, $C'$ in @fig:mov-sense. After a turn, the path from $A'$ to $B'$ to $C'$ still goes round counterclockwise. After a flip it goes round clockwise.

::: figure fig:mov-sense {fig=s12-mov-sense width=0.85}
The sense of turning. In (a) a turn keeps the counterclockwise order of the corners. In (b) a flip in the dashed line changes it to clockwise.
:::

::: proposition prop:mov-sense (Flips change the sense)
A slide and a turn keep the sense of turning of every triangle: counterclockwise stays counterclockwise. A flip changes it: counterclockwise becomes clockwise, and clockwise becomes counterclockwise.
:::

We take this from the tracing, as we took the basic fact. A slide and a turn keep the tracing face up. A flip turns it face down, and on the back of the tracing every counterclockwise path looks clockwise. The proposition explains copy 3 of the border in @fig:mov-opening. Copy 3 points the other way, so its corners go round in the other sense. No slide and no turn can make it from copy 2.

## Two flips

What do you get if you flip in one line and then in a second line? @fig:mov-two-flips shows the two cases.

::: figure fig:mov-two-flips {fig=s12-mov-two-flips width=0.85}
Two flips make one move. In (a) the mirror lines $m$ and $n$ are parallel and 2 apart, and the two flips make a slide by 4. In (b) the lines meet at $O$ at an angle of $40^\circ$, and the two flips make a turn about $O$ through $80^\circ$.
:::

::: theorem thm:mov-two-flips (Two flips make a slide or a turn)
Let $m$ and $n$ be two lines. Take the flip in $m$ and then the flip in $n$.

1. If $m$ and $n$ are parallel, at a distance $d$ from each other, the two flips make a slide by $2d$, at a right angle to the lines, in the direction from $m$ to $n$.
2. If $m$ and $n$ meet at a point $O$, and the angle from $m$ to $n$ counterclockwise is $\alpha$, the two flips make the turn about $O$ through $2\alpha$.
:::

::: proof
Part 1. Put the coordinate axes so that $m$ is the line $x = h$ and $n$ is the line $x = h + d$. As for the $y$-axis, the flip in the vertical line $x = h$ is the move $(x, y) \mapsto (2h - x, \; y)$: the segment from $(x, y)$ to $(2h - x, y)$ is horizontal, and its middle $(h, y)$ is on the line. So the two flips give
$$
(x, y) \mapsto (2h - x, \; y) \mapsto \bigl(2(h + d) - (2h - x), \; y\bigr) = (x + 2d, \; y).
$$
That is the slide by $(2d, 0)$.

Part 2. The point $O$ is on both lines, so neither flip moves it. Take a point $P$ other than $O$, and measure the directions of rays from $O$ counterclockwise from the line $m$. Let the ray $OP$ have the direction $\beta$. The flip in $m$ keeps the distance from $O$ and the angle with $m$, and it puts $P_1$ on the other side of $m$. So $OP_1 = OP$, and the ray $OP_1$ has the direction $-\beta$. The line $n$ has the direction $\alpha$. The ray $OP_1$ is $\alpha + \beta$ clockwise from $n$, so its image $OP_2$ is $\alpha + \beta$ counterclockwise from $n$: it has the direction $2\alpha + \beta$. So $OP_2 = OP$, and the angle from $OP$ to $OP_2$ is $2\alpha$. By the definition of a turn, $P_2$ is the image of $P$ under the turn about $O$ through $2\alpha$.
:::

For $\alpha = 90^\circ$ we get a turn through $180^\circ$, a half turn. This is the fact of S7, Chapter 4 that two perpendicular lines of symmetry give a half turn. Each flip changes the sense of turning, so two flips keep it, as a slide and a turn do. The theorem also works backwards: every slide and every turn is made of two flips. For a turn about $O$ through $\theta$, take any line $m$ through $O$ and the line $n$ through $O$ at the angle $\tfrac{\theta}{2}$ from $m$.

## Symmetry as a move

In S7, Chapter 4 a shape had a line of symmetry when a fold put it on itself, and turn symmetry when a turn put it on itself. Now we can say both in one sentence. A symmetry of a shape is a rigid motion that takes the shape onto itself. A line of symmetry is the mirror line of a flip that is a symmetry. Turn symmetry is a turn, less than a full turn, that is a symmetry.

::: example ex:mov-square (The symmetries of a square)
Find all the symmetries of a square $ABCD$ with centre $O$.

Step 1. A symmetry takes corners to corners, because it keeps the distance from $O$, and the corners are the points of the square farthest from $O$. It also keeps the order of the corners round the square, because it takes sides to sides.

Step 2. Corner $A$ can go to any of the four corners. Then its neighbour $B$ must go to one of the two neighbours of $A'$. So there are at most $4 \times 2 = 8$ symmetries.

Step 3. The turns about $O$ through $0^\circ$, $90^\circ$, $180^\circ$ and $270^\circ$ are four symmetries. They keep the sense. The flips in the four lines of symmetry, the two diagonals and the two lines through the middles of opposite sides, are four more. They change the sense, so they are different from the turns.

So a square has exactly 8 symmetries.
:::

::: check chk:mov-what-stays
1. A turn takes the parallel lines $k$ and $l$ to $k'$ and $l'$. Can $k'$ and $l'$ meet? Why?
2. The corners of a triangle go round clockwise. After a flip and then a turn, which way do the images go round?
3. You flip in the line $x = 1$ and then in the line $x = 4$. Which slide is that? Check it with the point $(0, 0)$.
4. Two mirror lines meet at an angle of $60^\circ$. Through which angle does the pair of flips turn the plane?
:::
