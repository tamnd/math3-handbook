---
title: Quadrants
---

On the town map, the school $(3, 2)$ is north-east of the town hall, and the pond $(-2, -3)$ is south-west. The two roads cut the town into four districts. To know the district of a place, we do not need its exact address. We need only the signs of its two numbers: east or west, north or south.

::: definition def:quad-quadrant (Quadrant) {lean="none: the school name for the four open parts of the plane by the signs of the coordinates; in Mathlib each is a set of pairs given by the signs of p.1 and p.2"}
The two axes cut the coordinate plane into four parts. Each part, without the points on the axes, is a **quadrant**. The quadrants have the numbers I, II, III and IV. Quadrant I is at the top right. The numbers go round the origin against the turn of the hands of a clock: II is at the top left, III at the bottom left and IV at the bottom right.
:::

@fig:quad-quadrants shows the four quadrants. The Roman numerals are the usual names. In speech we also say "the first quadrant", "the second quadrant", and so on.

::: figure fig:quad-quadrants {fig=s10-quad-quadrants width=0.62}
The four quadrants and the signs of the coordinates in each: I $(+, +)$, II $(-, +)$, III $(-, -)$, IV $(+, -)$. The points $A(-3, 2)$ and $B(2, -1)$ are in quadrants II and IV. The point $C(3, 0)$ is on the $x$-axis and in no quadrant.
:::

::: proposition prop:quad-signs (The signs tell the quadrant)
Let $(a, b)$ be a point that is not on an axis. Then the point is in quadrant I when $a > 0$ and $b > 0$, in quadrant II when $a < 0$ and $b > 0$, in quadrant III when $a < 0$ and $b < 0$, and in quadrant IV when $a > 0$ and $b < 0$. A point with $a = 0$ or $b = 0$ is on an axis and in no quadrant.
:::

::: proof
The $y$-axis is the vertical line of the points with the first coordinate 0. The points to its right have a positive first coordinate, and the points to its left have a negative first coordinate. The $x$-axis is the horizontal line of the points with the second coordinate 0. The points above it have a positive second coordinate, and the points below it have a negative second coordinate. Quadrant I is the part to the right of the $y$-axis and above the $x$-axis, so its points have $a > 0$ and $b > 0$. The other three quadrants follow in the same way from their places. A point with $a = 0$ is on the $y$-axis, and a point with $b = 0$ is on the $x$-axis. The quadrants do not contain the axes, so such a point is in no quadrant.
:::

Every point of the plane is in exactly one of six places: one of the four quadrants, the positive or negative part of an axis, or the origin. In the proof, each of $a$ and $b$ is positive, negative or 0, so there are $3 \times 3 = 9$ cases of signs. Four cases give the quadrants, four give the halves of the axes, and the case $a = 0$, $b = 0$ gives the origin.

::: example ex:quad-quadrant (Finding the quadrant)
1. $A(-3, 2)$: the first coordinate is negative and the second is positive, so $A$ is in quadrant II.
2. $B(2, -1)$: positive, then negative, so $B$ is in quadrant IV.
3. $(-0.5, -7)$: both negative, so the point is in quadrant III.
4. $(\tfrac{1}{3}, 100)$: both positive, so the point is in quadrant I. It is close to the $y$-axis but not on it.
:::

::: example ex:quad-quadrant-non (A non-example)
Tom says that the point $C(3, 0)$ is in quadrant I, because 3 is positive and 0 is "not negative". But 0 is neither positive nor negative. The point $C$ is on the $x$-axis, on the line between quadrant I and quadrant IV. It is in no quadrant.
:::

## A method for the quadrant

::: example ex:quad-method-quadrant (Deciding the quadrant step by step)
In which quadrant is the point $P(-1.2, -0.4)$?

Step 1. Check for a 0. Neither coordinate is 0, so $P$ is not on an axis.

Step 2. Write the sign of the first coordinate: $-1.2 < 0$, so the sign is $-$. The point is to the left of the $y$-axis.

Step 3. Write the sign of the second coordinate: $-0.4 < 0$, so the sign is $-$. The point is below the $x$-axis.

Step 4. Match the pair of signs $(-, -)$ with the list: I $(+, +)$, II $(-, +)$, III $(-, -)$, IV $(+, -)$. So $P$ is in quadrant III.
:::

The method also works backwards. If a point is in quadrant IV and its first coordinate is 5, then its second coordinate is negative. It can be $-1$, $-\tfrac{1}{2}$ or $-100$, but not 0 or 2.

::: pitfall pit:quad-turn (The order of the quadrants)
The quadrants are numbered round the origin against the turn of a clock, starting at the top right. They are not numbered like the lines of a book, from left to right and then down. In that wrong order, the bottom left part would be quadrant III by luck, but the top left part would be quadrant I. Remember that quadrant I is the one where both coordinates are positive.
:::

::: check chk:quad-quadrants
1. Name the quadrant of $(5, -2)$, $(-5, -2)$ and $(-5, 2)$.
2. In which quadrants is the first coordinate negative?
3. Where is the point $(0, -4)$?
4. A point is in quadrant II and its second coordinate is 6. Give two possible first coordinates.
:::
