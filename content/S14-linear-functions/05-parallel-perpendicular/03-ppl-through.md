---
title: Lines through a point
---

A farmer has a straight canal and a house beside it. She wants to dig the shortest ditch from the house to the canal. S12 tells us that the shortest way from a point to a line is the perpendicular. So she needs the line through her house perpendicular to the canal, and the point where it meets the canal. In this section we write the equations of lines through a given point, parallel or perpendicular to a given line. Then we use them to find the shortest way to a line and the perpendicular bisector of a segment.

## The perpendicular through a point

Section 1 found the parallel through a point. The perpendicular is as easy to write, once we know its slope.

::: proposition prop:ppl-perp-through (The perpendicular through a point)
Let $L$ be the line $y = mx + b$, and let $P = (x_1, y_1)$ be any point.

1. If $m \neq 0$, the line through $P$ perpendicular to $L$ is $y - y_1 = -\tfrac{1}{m}(x - x_1)$.
2. If $m = 0$, so that $L$ is horizontal, the line through $P$ perpendicular to $L$ is the vertical line $x = x_1$.
:::

::: proof
1. Let $K$ be the line $y - y_1 = -\tfrac{1}{m}(x - x_1)$. It passes through $P$, and by Chapter 4 its slope is $-\tfrac{1}{m}$. Since $m \times (-\tfrac{1}{m}) = -1$, the line $K$ is perpendicular to $L$ by @thm:ppl-perp. Through $P$ there is only one perpendicular to $L$, by S12, so it is $K$.

2. The line $L$ is horizontal, and the vertical line $x = x_1$ passes through $P$. A horizontal line and a vertical line are perpendicular, as the two axes are. Again there is only one perpendicular through $P$.
:::

@fig:ppl-through shows the line $y = 2x - 1$, a point $P = (7, 3)$, and the two lines through $P$: the parallel and the perpendicular.

::: figure fig:ppl-through {fig=s14-ppl-through width=0.6}
The line $y = 2x - 1$ and the point $P = (7, 3)$. The dashed line through $P$ is parallel to it, $y = 2x - 11$. The other line through $P$ is perpendicular to it and meets it at $(3, 5)$, the point of the line nearest to $P$.
:::

::: example ex:ppl-shortest (The shortest way to a line)
The canal is the line $y = 2x - 1$, and the house is at $P = (7, 3)$, with the unit 10 m. Find the point of the canal nearest to the house, and the length of the ditch.

Step 1. The canal has the slope 2. The ditch has the negative reciprocal slope, $-\tfrac{1}{2}$.

Step 2. The ditch is on the line $y - 3 = -\tfrac{1}{2}(x - 7)$, that is, $y = -\tfrac{1}{2}x + \tfrac{13}{2}$.

Step 3. The ditch meets the canal where $2x - 1 = -\tfrac{1}{2}x + \tfrac{13}{2}$. Add $\tfrac{1}{2}x + 1$ to both sides: $\tfrac{5}{2}x = \tfrac{15}{2}$, so $x = 3$. Then $y = 2 \times 3 - 1 = 5$. The nearest point is $(3, 5)$.

Step 4. From $(7, 3)$ to $(3, 5)$ the run is $-4$ and the rise is 2. By the distance in the coordinate plane of S12, the length is $\sqrt{4^{2} + 2^{2}} = \sqrt{20}$ units. With 10 m for each unit, this is $\sqrt{20} \times 10 = \sqrt{2000}$ m. Since $44^{2} = 1936$ and $45^{2} = 2025$, this is between 44 m and 45 m.
:::

The parallel through $P$ is easier: it has the same slope 2, so it is $y - 3 = 2(x - 7)$, that is, $y = 2x - 11$.

::: example ex:ppl-vertical-case (A non-example)
Find the line through $(3, -2)$ perpendicular to the line $x = 5$. The rule "take the negative reciprocal of the slope" does not apply, because the vertical line $x = 5$ has no slope. A line perpendicular to a vertical line is horizontal. So the answer is $y = -2$. The formula of @prop:ppl-perp-through needs a line with a slope that is not 0.
:::

## The midpoint of a segment

To find the perpendicular bisector of a segment, we need its middle point.

::: proposition prop:ppl-midpoint (The midpoint)
Let $A = (x_1, y_1)$ and $B = (x_2, y_2)$ be two points. The point
$$M = \left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}\right)$$
is on the segment $AB$, and it is as far from $A$ as from $B$.
:::

::: proof
From $A$ to $M$ the walk is $\frac{x_1 + x_2}{2} - x_1 = \frac{x_2 - x_1}{2}$ across and $\frac{y_2 - y_1}{2}$ up. From $M$ to $B$ the walk is $x_2 - \frac{x_1 + x_2}{2} = \frac{x_2 - x_1}{2}$ across and $\frac{y_2 - y_1}{2}$ up, the same. So the walk from $A$ to $B$ is the walk from $A$ to $M$ done twice, and $M$ is on the segment $AB$, between $A$ and $B$.

If the walk has no part across or no part up, then $AM$ and $MB$ are two halves of a horizontal or a vertical segment, and they have the same length. Otherwise, $AM$ and $MB$ are the long sides of two right triangles with the same two legs, $\left|\frac{x_2 - x_1}{2}\right|$ and $\left|\frac{y_2 - y_1}{2}\right|$. By S12 such triangles are congruent, so $AM = MB$.
:::

The midpoint has the mean of the first coordinates and the mean of the second coordinates. For example, the midpoint of $(1, 2)$ and $(5, 4)$ is $\left(\frac{1 + 5}{2}, \frac{2 + 4}{2}\right) = (3, 3)$.

## The perpendicular bisector

Recall from S12 that the perpendicular bisector of a segment is the line through its midpoint perpendicular to it. Each point of this line is as far from one end of the segment as from the other.

::: example ex:ppl-bisector (A perpendicular bisector)
Find the perpendicular bisector of the segment from $A = (1, 2)$ to $B = (5, 4)$. @fig:ppl-bisector shows it.

Step 1. The midpoint is $M = (3, 3)$.

Step 2. The slope of $AB$ is $\frac{4 - 2}{5 - 1} = \tfrac{1}{2}$, so the perpendicular slope is $-2$.

Step 3. The line through $M$ with the slope $-2$ is $y - 3 = -2(x - 3)$, that is, $y = -2x + 9$.

Step 4. Check with a point of the line, such as $C = (4, 1)$. With the distance of S12, $CA^{2} = 3^{2} + 1^{2} = 10$ and $CB^{2} = 1^{2} + 3^{2} = 10$. So $C$ is as far from $A$ as from $B$.
:::

::: figure fig:ppl-bisector {fig=s14-ppl-bisector width=0.55}
The segment from $A = (1, 2)$ to $B = (5, 4)$, its midpoint $M = (3, 3)$, and its perpendicular bisector $y = -2x + 9$. The point $C = (4, 1)$ of the bisector is as far from $A$ as from $B$.
:::

::: pitfall pit:ppl-old-intercept (The old intercept)
Hoa wants the line through $(2, 5)$ perpendicular to $y = 2x + 3$. She writes $y = -\tfrac{1}{2}x + 3$. She found the right slope, but she kept the $y$-intercept 3 of the old line. Her line does not pass through $(2, 5)$, since $-\tfrac{1}{2} \times 2 + 3 = 2$. The new line has its own intercept. Find it from the given point with the point-slope form: $y - 5 = -\tfrac{1}{2}(x - 2)$, so $y = -\tfrac{1}{2}x + 6$.
:::

::: check chk:ppl-through
1. Write the line through $(2, -1)$ perpendicular to $y = -4x + 3$.
2. Write the line through $(-3, 4)$ parallel to $2x - y = 7$, and the line through the same point perpendicular to it.
3. Find the midpoint of $(-2, 5)$ and $(6, -1)$.
4. Find the perpendicular bisector of the segment from $(0, 0)$ to $(4, 2)$.
:::
