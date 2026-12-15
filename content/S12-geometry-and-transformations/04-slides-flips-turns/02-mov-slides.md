---
title: Slides
---

A slide moves the whole page along a straight line, with no turn. Every point moves the same distance in the same direction. In @fig:mov-slide-arrows the corners $A$, $B$, $C$ of a flag and a point $P$ outside the flag move along four arrows. The four arrows are copies of one arrow: they have the same length, and they are parallel and point the same way.

::: figure fig:mov-slide-arrows {fig=s12-mov-slide-arrows width=0.7}
A slide by the arrow $(3, 1)$. The arrows from $A$, $B$, $C$ and $P$ to their images are equal and parallel. The flag does not turn.
:::

## The rule of a slide

On the coordinate plane we describe the arrow by two numbers: how far it goes to the right and how far it goes up.

::: definition def:mov-slide (Slide, or translation)
Let $a$ and $b$ be numbers. The **slide** by $(a, b)$ is the move
$$
(x, y) \mapsto (x + a, \; y + b).
$$
Every point moves $a$ units to the right and $b$ units up. A slide is also called a **translation**.
:::

A negative number moves the other way: $a = -2$ moves 2 units to the left, and $b = -3$ moves 3 units down. The slide by $(0, 0)$ moves no point. It is the move that leaves every point where it is.

::: example ex:mov-slide-triangle (A triangle on the grid)
Slide the triangle with corners $A(1, 2)$, $B(4, 2)$ and $C(1, 4)$ by $(4, -3)$.

Step 1. Add 4 to each first coordinate and $-3$ to each second coordinate.

Step 2. $A' = (1 + 4, \; 2 - 3) = (5, -1)$.

Step 3. $B' = (4 + 4, \; 2 - 3) = (8, -1)$ and $C' = (1 + 4, \; 4 - 3) = (5, 1)$.

@fig:mov-slide-grid shows the triangle and its image. The arrow from $A$ to $A'$ goes 4 to the right and 3 down.
:::

::: figure fig:mov-slide-grid {fig=s12-mov-slide-grid width=0.75}
The slide by $(4, -3)$ takes the triangle $A(1, 2)$, $B(4, 2)$, $C(1, 4)$ to $A'(5, -1)$, $B'(8, -1)$, $C'(5, 1)$. The image has the same shape and size, and it points the same way.
:::

The rule also works backwards. If you know a point and its image, you can find the slide. The point $(2, 7)$ goes to $(-1, 9)$ under the slide by $(-1 - 2, \; 9 - 7) = (-3, 2)$. Subtract the coordinates of the point from the coordinates of its image.

## A slide keeps lengths

A slide is rigid by the basic fact. With coordinates we can also see why. Take two points $P(x_1, y_1)$ and $Q(x_2, y_2)$. To go from $P$ to $Q$ you go $x_2 - x_1$ to the right and $y_2 - y_1$ up. After the slide by $(a, b)$, to go from $P'$ to $Q'$ you go
$$
(x_2 + a) - (x_1 + a) = x_2 - x_1 \quad \text{to the right, and} \quad (y_2 + b) - (y_1 + b) = y_2 - y_1 \quad \text{up}.
$$
The walk from $P'$ to $Q'$ is the same walk as the walk from $P$ to $Q$. Only its starting point is new. So the segment $P'Q'$ has the same length and the same direction as $PQ$. In particular, a slide takes each line to a parallel line, or to the same line.

## Two slides

What happens if you slide by $(4, 0)$ and then by $(-1, 3)$? The first slide takes $(x, y)$ to $(x + 4, y)$. The second takes that point to $(x + 4 - 1, \; y + 0 + 3) = (x + 3, y + 3)$. @fig:mov-two-slides shows the arrows end to end.

::: figure fig:mov-two-slides {fig=s12-mov-two-slides width=0.65}
A slide by $(4, 0)$ and then a slide by $(-1, 3)$ take the flag to the same place as one slide by $(3, 3)$.
:::

::: proposition prop:mov-two-slides (Two slides make one slide)
The slide by $(a, b)$ and then the slide by $(c, d)$ give the slide by $(a + c, \; b + d)$. In particular, the slide by $(-a, -b)$ undoes the slide by $(a, b)$.
:::

::: proof
The first slide takes $(x, y)$ to $(x + a, y + b)$. The second slide takes this point to $\bigl((x + a) + c, \; (y + b) + d\bigr) = \bigl(x + (a + c), \; y + (b + d)\bigr)$. That is the rule of the slide by $(a + c, b + d)$. For $c = -a$ and $d = -b$ we get the slide by $(0, 0)$, which leaves every point where it is.
:::

::: pitfall pit:mov-slide-order (Right first, then up)
A learner slides $(2, 5)$ by $(3, -2)$ and writes $(0, 8)$. The learner added $3$ to the second coordinate and $-2$ to the first. The first number of the slide goes with $x$, across, and the second number goes with $y$, up and down. The image is $(2 + 3, \; 5 - 2) = (5, 3)$.
:::

::: check chk:mov-slides
1. Slide the point $(-3, 4)$ by $(5, -6)$.
2. A slide takes $(1, 1)$ to $(-2, 5)$. Which slide is it? Where does it take $(0, 0)$?
3. Which slide undoes the slide by $(7, -2)$?
4. A slide by $(2, 1)$ is followed by a slide by $(-5, 3)$. Which single slide does the same?
:::
