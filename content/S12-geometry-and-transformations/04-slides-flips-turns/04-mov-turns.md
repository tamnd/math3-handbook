---
title: Turns
---

A turn holds one point of the page fixed with a pin and turns the page about it. In S7, Chapter 4 you turned a tracing to test for [[turn-symmetry|turn symmetry]]. A turn has a centre and an angle, and we must also say the direction. In this book a turn always goes counterclockwise, the way opposite to the hands of a clock. S7, Chapter 1 calls this direction [[anticlockwise]].

::: definition def:mov-turn (Turn, or rotation)
Let $O$ be a point and let $\theta$ be an angle in degrees. The **turn about a point** $O$ through $\theta$ is the move that leaves $O$ where it is, and that takes each other point $P$ to the point $P'$ with these two properties:

1. $OP' = OP$;
2. the angle from the ray $OP$ to the ray $OP'$, measured counterclockwise, is $\theta$.

The point $O$ is the **centre of rotation**. A turn is also called a **rotation**.
:::

In @fig:mov-turn-def the turn through $70^\circ$ takes $P$ to $P'$. The point $P$ moves along a circle with centre $O$, because its distance from $O$ stays the same. The letter $\theta$ is the Greek letter theta. We use it for the size of an angle.

::: figure fig:mov-turn-def {fig=s12-mov-turn-def width=0.5}
The turn about $O$ through $70^\circ$. The segments $OP$ and $OP'$ have the same length, and the angle from $OP$ to $OP'$, counterclockwise, is $70^\circ$.
:::

Three turns have names. A quarter turn is a turn through a right angle, $90^\circ$. A **half turn** is a turn through $180^\circ$. A turn through $360^\circ$ is a [[full-turn|full turn]], and it brings every point back to where it started. A clockwise turn through $90^\circ$ lands each point where a counterclockwise turn through $270^\circ$ lands it. So we do not need a second direction.

## The half turn about the origin

::: proposition prop:mov-half-turn (The half turn about the origin)
The half turn about the origin $O$ is the move $(x, y) \mapsto (-x, -y)$.
:::

::: proof
Take a point $P(x, y)$ other than $O$, and let $Q = (-x, -y)$. To go from $O$ to $P$ you go $x$ to the right and $y$ up. To go from $O$ to $Q$ you make the same walk in the opposite direction: $x$ to the left and $y$ down. So $Q$ is on the line $PO$, on the other side of $O$, and $OQ = OP$. The ray $OQ$ points opposite to the ray $OP$, so the angle from $OP$ to $OQ$ is a straight angle, $180^\circ$. So $Q$ has the two properties of the image of $P$, and $Q = P'$. The origin goes to $(-0, -0) = (0, 0)$, so it does not move.
:::

The proof shows that $O$ is the middle of each segment $PP'$. @fig:mov-half-turn shows a triangle and its image. Compare the half turn with the mirror images of S10. The rule $(x, y) \mapsto (-x, -y)$ is the flip in the $x$-axis and then the flip in the $y$-axis. In S7, Chapter 4 you saw the same fact: two perpendicular lines of symmetry give a half turn.

::: figure fig:mov-half-turn {fig=s12-mov-half-turn width=0.65}
The half turn about the origin takes $A(2, 1)$, $B(5, 1)$, $C(3, 3)$ to $A'(-2, -1)$, $B'(-5, -1)$, $C'(-3, -3)$. Each dashed segment from a point to its image has the origin as its middle.
:::

## The quarter turn about the origin

A quarter turn changes the four directions of the grid. It turns "to the right" into "up", "up" into "to the left", "to the left" into "down" and "down" into "to the right". We use this to find the rule.

::: proposition prop:mov-quarter-turn (The quarter turn about the origin)
The quarter turn about the origin, counterclockwise, is the move $(x, y) \mapsto (-y, x)$.
:::

::: proof
Let $P = (x, y)$ and let $E = (x, 0)$. To go from $O$ to $P$ you walk from $O$ to $E$ along the $x$-axis, and then from $E$ to $P$ at a right angle. The turn takes this walk to a walk from $O$ to $E'$ and from $E'$ to $P'$. By the basic fact of moves, the two parts have the same lengths, and the corner $E'$ has a right angle.

Suppose first that $x > 0$ and $y > 0$, as in @fig:mov-quarter-turn. The first part goes $x$ to the right, so after the turn it goes $x$ up, and $E' = (0, x)$. At $E$ the walk turns to its left and goes $y$ up. A turn does not turn the tracing over, so a turn to the left stays a turn to the left (@prop:mov-sense). At $E'$ the walk also turns to its left. To the left of "up" is "to the left". So $P' = (0 - y, \; x) = (-y, x)$.

If $x$ or $y$ is negative, a part of the walk goes the other way, and the turn changes its direction in the same way. For example, if $x < 0$ the first part goes $-x$ to the left, so after the turn it goes $-x$ down, to $(0, x)$ again. So in every case $P' = (-y, x)$.
:::

::: figure fig:mov-quarter-turn {fig=s12-mov-quarter-turn width=0.6}
The quarter turn about the origin takes $P(4, 2)$ to $P'(-2, 4)$. The walk 4 to the right and 2 up turns into the walk 4 up and 2 to the left. The angle $POP'$ is a right angle.
:::

The quarter turn takes $(1, 0)$ to $(0, 1)$, a point on the positive $x$-axis to a point on the positive $y$-axis. This is a good test for the direction. The rule $(x, y) \mapsto (y, -x)$ takes $(1, 0)$ to $(0, -1)$: it is the clockwise quarter turn, the counterclockwise turn through $270^\circ$.

::: pitfall pit:mov-quarter-sign (The sign goes on the new first coordinate)
A learner turns $(3, 5)$ a quarter turn and writes $(5, -3)$. That is the clockwise turn. Test with $(1, 0)$: the counterclockwise quarter turn must give $(0, 1)$. The correct image is $(-5, 3)$: swap the coordinates, and then change the sign of the new first coordinate.
:::

## A turn about another point

The centre of a turn need not be the origin. Move the centre to the origin with a slide, turn there, and slide back.

::: example ex:mov-turn-about-p (A quarter turn about the point (2, 1))
Turn $A(4, 5)$ a quarter turn about $P(2, 1)$.

Step 1. Go from $P$ to $A$: $4 - 2 = 2$ to the right and $5 - 1 = 4$ up. So the walk from $P$ to $A$ is $(2, 4)$.

Step 2. Turn the walk a quarter turn: $(2, 4) \mapsto (-4, 2)$.

Step 3. Walk $(-4, 2)$ from $P$: $A' = (2 - 4, \; 1 + 2) = (-2, 3)$.

In general, the quarter turn about $P(p, q)$ takes the point $(p + u, \; q + v)$ to the point $(p - v, \; q + u)$.
:::

## Finding the centre

You see a shape and its image under a turn, but not the centre. Where is it? The centre $O$ is as far from $A$ as from $A'$, because $OA' = OA$. The points that are as far from $A$ as from $A'$ are the points of the perpendicular bisector of $AA'$, by @prop:ruc-equidistant. Chapter 5 proves this fact (@thm:cng-equidistant).

::: proposition prop:mov-find-centre (The centre is on the bisectors)
If a turn takes $A$ to $A'$ and $B$ to $B'$, with $A' \ne A$ and $B' \ne B$, then its centre is on the perpendicular bisector of $AA'$ and on the perpendicular bisector of $BB'$. If the two bisectors cross, the centre is their crossing point.
:::

::: proof
The centre $O$ has $OA = OA'$, so it is on the perpendicular bisector of $AA'$ by @prop:ruc-equidistant. In the same way it is on the perpendicular bisector of $BB'$. Two lines that cross have exactly one point in common, so $O$ is that point.
:::

@fig:mov-find-centre shows the method. Draw the segments $AA'$ and $BB'$, draw their perpendicular bisectors with ruler and compass, and mark the point where they cross.

::: figure fig:mov-find-centre {fig=s12-mov-find-centre width=0.7}
The turn that takes $ABC$ to $A'B'C'$ has its centre $O$ on the perpendicular bisector of $AA'$ and on the perpendicular bisector of $BB'$. The two dashed bisectors cross at $O$.
:::

::: check chk:mov-turns
1. Turn the point $(5, -2)$ through a half turn and through a quarter turn about the origin.
2. A quarter turn about the origin takes a point to $(-3, 7)$. Which point was it?
3. Which turn about the origin does the same as two quarter turns? Check it with the rules.
4. Turn $(6, 1)$ a quarter turn about $(3, 3)$.
:::
