---
title: Perpendicular lines
---

A builder lays a square tile on a floor plan with a grid. One edge of the tile runs along the line $y = 2x$, which rises 2 for each step to the right. The next edge must leave the corner at a right angle. Which slope does it have? Many learners guess $-2$, because the edge must "go the other way". A drawing shows that $-2$ is wrong: the lines $y = 2x$ and $y = -2x$ meet at an angle much wider than a right angle. In this section we find the right slope by turning a slope triangle.

## Turning about a point

Recall from S12 that a turn about a point $P$ keeps lengths and angles. A quarter turn is a turn through a right angle. We always turn counterclockwise, the way opposite to the hands of a clock. A quarter turn changes the four directions of the grid: to the right becomes up, up becomes to the left, to the left becomes down, and down becomes to the right.

::: proposition prop:ppl-turn (A quarter turn on the grid)
Let $P = (p, q)$ be a point, and let $u$ and $v$ be numbers. The quarter turn about $P$ moves the point $A = (p + u, q + v)$ to the point $A' = (p - v, q + u)$.
:::

::: proof
Let $E = (p + u, q)$. To go from $P$ to $A$ we can go across from $P$ to $E$, a horizontal walk of $u$, and then from $E$ to $A$, a vertical walk of $v$. The turn moves the path $P, E, A$ to a path $P, E', A'$ with the same lengths and the same angle at the corner.

The horizontal walk from $P$ to $E$ is $u$ to the right when $u > 0$, and $-u$ to the left when $u < 0$. The turn changes "to the right" into "up" and "to the left" into "down". So $P E'$ is a vertical walk of $u$: in both cases $E' = (p, q + u)$.

The vertical walk from $E$ to $A$ is $v$ up when $v > 0$, and $-v$ down when $v < 0$. The turn changes "up" into "to the left" and "down" into "to the right". So $E' A'$ is a horizontal walk of $-v$: in both cases $A' = (p - v, q + u)$. When $u$ or $v$ is 0, one walk is empty, and the same formula holds.
:::

@fig:ppl-turn shows the proposition for $P = (2, 1)$, $u = 2$ and $v = 4$. The slope triangle $PEA$ turns into the congruent triangle $PE'A'$, and $A = (4, 5)$ moves to $A' = (-2, 3)$.

::: figure fig:ppl-turn {fig=s14-ppl-turn width=0.6}
A quarter turn about $P = (2, 1)$. The slope triangle with the run 2 and the rise 4 turns into a congruent triangle with a vertical side of 2 and a horizontal side of 4 to the left. The point $(4, 5)$ moves to $(-2, 3)$, and the angle at $P$ between the two long sides is a right angle.
:::

The line $PA$ has the slope $\frac{4}{2} = 2$. The turned line $PA'$ has the slope $\frac{3 - 1}{-2 - 2} = \frac{2}{-4} = -\tfrac{1}{2}$. The new slope is not $-2$. It is $-\tfrac{1}{2}$: the fraction is turned over, and the sign is changed.

## The negative reciprocal

::: definition def:ppl-neg-recip (Negative reciprocal) {lean="none: the school name for the number minus one over a, for a number a that is not zero"}
Let $a$ be a number with $a \neq 0$. The **negative reciprocal** of $a$ is the number $-\tfrac{1}{a}$.
:::

To find it, turn the number over, as for the reciprocal, and change its sign. Some examples:

1. The negative reciprocal of 2 is $-\tfrac{1}{2}$.
2. The negative reciprocal of $-\tfrac{3}{4}$ is $\tfrac{4}{3}$.
3. The negative reciprocal of 1 is $-1$, and the negative reciprocal of $-1$ is 1.
4. The number 0 has no negative reciprocal, because $\tfrac{1}{0}$ is not a number.

A number times its negative reciprocal is always $-1$, since $a \times (-\tfrac{1}{a}) = -1$. And the negative reciprocal of $-\tfrac{1}{a}$ is $a$ again: we turn the fraction back and change the sign back.

## The theorem

::: theorem thm:ppl-perp (Perpendicular lines and slopes)
Let $L_1$ be a line with the slope $m_1$ and $L_2$ a line with the slope $m_2$. Then $L_1$ and $L_2$ are perpendicular exactly when
$$m_1 \times m_2 = -1.$$
In other words, when $m_1 \neq 0$, the lines are perpendicular exactly when $m_2$ is the negative reciprocal of $m_1$.
:::

::: proof
First we show that in both directions the two lines meet. Perpendicular lines meet, by their definition. If $m_1 \times m_2 = -1$, then $m_1 \neq m_2$, since $m_1 \times m_1$ is never negative. So the lines meet by @thm:ppl-parallel. Let $P = (p, q)$ be the point where they meet.

The point $A = (p + 1, q + m_1)$ is on $L_1$, because the slope from $P$ to $A$ is $\frac{m_1}{1} = m_1$. By @prop:ppl-turn, the quarter turn about $P$ moves $A$ to $A' = (p - m_1, q + 1)$. The turn moves the ray from $P$ through $A$ to the ray from $P$ through $A'$, so the angle $APA'$ is a right angle. Let $K$ be the line through $P$ and $A'$. Then $K$ is perpendicular to $L_1$ at $P$. Through $P$ there is exactly one line perpendicular to $L_1$, by S12. So $L_2$ is perpendicular to $L_1$ exactly when $L_2 = K$.

Case $m_1 = 0$. Then $A' = (p, q + 1)$, and $K$ is the vertical line through $P$. The line $L_2$ has a slope, so it is not vertical, and $L_2 \neq K$. So $L_2$ is not perpendicular to $L_1$. And $m_1 \times m_2 = 0 \neq -1$. Both sides of the theorem are false.

Case $m_1 \neq 0$. The slope of $K$ from $P$ to $A'$ is $\frac{(q + 1) - q}{(p - m_1) - p} = \frac{1}{-m_1} = -\tfrac{1}{m_1}$. The lines $L_2$ and $K$ both pass through $P$. By Chapter 4, they are the same line exactly when they have the same slope, that is, when $m_2 = -\tfrac{1}{m_1}$. Multiply by $m_1$: this says $m_1 \times m_2 = -1$. So $L_2$ is perpendicular to $L_1$ exactly when $m_1 \times m_2 = -1$.
:::

The theorem treats lines that have slopes. A horizontal line $y = k$ and a vertical line $x = h$ are also perpendicular, like the two axes. The theorem cannot say this, because the vertical line has no slope.

## Using the theorem

::: example ex:ppl-perp (Are the lines perpendicular?)
Decide whether $y = 2x - 1$ and $x + 2y = 8$ are perpendicular. @fig:ppl-perp shows the two lines.

Step 1. The first line has the slope 2.

Step 2. Solve the second equation for $y$: $2y = -x + 8$, so $y = -\tfrac{1}{2}x + 4$. Its slope is $-\tfrac{1}{2}$.

Step 3. Multiply the slopes: $2 \times (-\tfrac{1}{2}) = -1$.

Step 4. By @thm:ppl-perp the lines are perpendicular. They meet where $2x - 1 = -\tfrac{1}{2}x + 4$, that is, $\tfrac{5}{2}x = 5$, so $x = 2$ and $y = 3$.
:::

::: figure fig:ppl-perp {fig=s14-ppl-perp width=0.55}
The lines $y = 2x - 1$ and $y = -\tfrac{1}{2}x + 4$ meet at $(2, 3)$ at a right angle. Their slopes 2 and $-\tfrac{1}{2}$ have the product $-1$.
:::

We can also check the right angle with the converse of the theorem of Pythagoras from S12. Take the meeting point $P = (2, 3)$, the point $A = (3, 5)$ on the first line, and the point $B = (4, 2)$ on the second line. With the distance in the coordinate plane from S12, $PA^{2} = 1^{2} + 2^{2} = 5$, $PB^{2} = 2^{2} + 1^{2} = 5$ and $AB^{2} = 1^{2} + 3^{2} = 10$. Since $5 + 5 = 10$, the angle at $P$ is a right angle. Two different proofs give the same answer.

::: example ex:ppl-not-perp (A non-example)
The lines $y = 2x$ and $y = \tfrac{1}{2}x$ both pass through the origin. The slopes are reciprocals, but they have the same sign, and their product is $2 \times \tfrac{1}{2} = 1$, not $-1$. So the lines are not perpendicular. Both rise to the right, so the angle between them is smaller than a right angle. The lines $y = 2x$ and $y = -2x$ are not perpendicular either: the product of their slopes is $-4$.
:::

::: pitfall pit:ppl-half-rule (Half of the rule)
For a line perpendicular to a line with the slope 3, Mai writes the slope $-3$, and Nam writes the slope $\tfrac{1}{3}$. Each one did half of the work. Mai changed the sign but did not turn the number over, and Nam turned it over but did not change the sign. The correct slope is $-\tfrac{1}{3}$. Check with the product: $3 \times (-3) = -9$ and $3 \times \tfrac{1}{3} = 1$, but $3 \times (-\tfrac{1}{3}) = -1$.
:::

::: check chk:ppl-perp
1. Give the negative reciprocal of 5, $-\tfrac{2}{7}$, $\tfrac{1}{4}$ and $-1$.
2. Where does the quarter turn about $(1, 2)$ move the point $(4, 3)$?
3. Which of these lines are perpendicular to $y = \tfrac{2}{3}x + 1$: $y = -\tfrac{2}{3}x$, $y = -\tfrac{3}{2}x + 5$, $y = \tfrac{3}{2}x - 1$, $3x + 2y = 4$?
4. Why does the rule "the product of the slopes is $-1$" not apply to the lines $y = 4$ and $x = -1$? Are these lines perpendicular?
:::
