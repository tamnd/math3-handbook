---
title: "Systems in x + y and xy"
---

The system $x + y = 3$, $xy = -10$ of @ex:sys-two-unknowns had the solutions $(5, -2)$ and $(-2, 5)$. The second solution is the first with $x$ and $y$ exchanged. This is no accident: the system itself does not change when we exchange $x$ and $y$. In this section we solve such systems with the sum and the product, as in Chapter 11.

## Symmetric systems

::: definition def:sys-symmetric (Symmetric system)
A system of equations in $x$ and $y$ is a **symmetric system** when each of its equations does not change if $x$ and $y$ are exchanged.
:::

The system $x + y = 5$, $xy = 6$ is symmetric. So is $x^2 + y^2 = 13$, $x + y = 5$. The system $x - y = 1$, $xy = 6$ is not symmetric: the exchange turns $x - y$ into $y - x$. Each equation of a symmetric system has a symmetric expression on its left side (@def:vieta-symmetric).

::: proposition prop:sys-symmetric-swap (Exchanged solutions)
If $(u, v)$ is a solution of a symmetric system, then $(v, u)$ is also a solution.
:::

::: proof
Each equation does not change when $x$ and $y$ are exchanged. So the equation holds for $x = v$, $y = u$ exactly when it holds for $x = u$, $y = v$.
:::

## The method

Let $S = x + y$ and $P = xy$. By @prop:vieta-symmetric, many symmetric expressions are expressions in $S$ and $P$. For example, $x^2 + y^2 = S^2 - 2P$ and $x^3 + y^3 = S^3 - 3PS$. Also $x^2 y + x y^2 = xy(x + y) = PS$.

1. Write each equation with $S$ and $P$.
2. Solve the new system for $S$ and $P$. Often it is simpler than the old one.
3. For each pair $(S, P)$, find $x$ and $y$ as the roots of $t^2 - St + P = 0$ (@prop:vieta-converse). There are real roots exactly when $S^2 \ge 4P$.
4. If the roots $u$ and $v$ are different, the pair $(S, P)$ gives the two solutions $(u, v)$ and $(v, u)$. If $u = v$, it gives the one solution $(u, u)$.

Step 3 is correct in both directions. If $x$ and $y$ have the sum $S$ and the product $P$, then they are the roots of $t^2 - St + P = 0$ by @prop:vieta-converse. Conversely, if $u$ and $v$ are the roots, then $u + v = S$ and $uv = P$ by Vieta's formulas.

::: example ex:sys-sp
Solve the system $x + y = 5$, $xy = 6$.

Here $S = 5$ and $P = 6$ are given. The equation $t^2 - 5t + 6 = 0$ has the roots 2 and 3. So the solutions are $(2, 3)$ and $(3, 2)$.
:::

::: example ex:sys-squares
Solve the system $x^2 + y^2 = 13$, $x + y = 5$.

Write $x^2 + y^2 = S^2 - 2P$. With $S = 5$, the first equation becomes $25 - 2P = 13$, so $P = 6$. As in @ex:sys-sp, the solutions are $(2, 3)$ and $(3, 2)$.
:::

Substitution also solves this system: $y = 5 - x$ gives $x^2 + (5 - x)^2 = 13$, that is, $2x^2 - 10x + 12 = 0$. The method with $S$ and $P$ is shorter, and it shows at once that the solutions come in exchanged pairs.

::: example ex:sys-rectangle
The diagonal of a rectangle is 13 cm, and its perimeter is 34 cm. Find its sides.

Let the sides be $x$ cm and $y$ cm. Then $x + y = 17$, and by the theorem of Pythagoras $x^2 + y^2 = 169$ (@fig:sys-rectangle). So $S = 17$ and $S^2 - 2P = 169$, that is, $289 - 2P = 169$ and $P = 60$. The sides are the roots of $t^2 - 17t + 60 = 0$, that is, 5 and 12. The rectangle has the sides 5 cm and 12 cm.
:::

::: figure fig:sys-rectangle {fig=s15-sys-rectangle width=0.6}
A rectangle with the sides $x$ and $y$ and the diagonal 13. The perimeter gives $x + y = 17$, and the theorem of Pythagoras gives $x^2 + y^2 = 169$. The answer is $x = 12$, $y = 5$, or the same rectangle turned.
:::

::: example ex:sys-two-values
Solve the system $x^2 + y^2 + x + y = 18$, $xy = 6$.

With $S$ and $P$ the system is $S^2 - 2P + S = 18$, $P = 6$. So $S^2 + S - 30 = 0$, that is, $(S - 5)(S + 6) = 0$. There are two cases.

If $S = 5$ and $P = 6$: here $S^2 = 25 \ge 24 = 4P$, and $t^2 - 5t + 6 = 0$ gives 2 and 3.

If $S = -6$ and $P = 6$: here $S^2 = 36 \ge 24$, and $t^2 + 6t + 6 = 0$ gives $-3 + \sqrt3$ and $-3 - \sqrt3$.

The system has four solutions: $(2, 3)$, $(3, 2)$, $\left(-3 + \sqrt3, -3 - \sqrt3\right)$ and $\left(-3 - \sqrt3, -3 + \sqrt3\right)$.
:::

## A line and a circle

The circle $x^2 + y^2 = r^2$ with the centre $(0, 0)$ and the radius $r$ does not change when $x$ and $y$ are exchanged. With a line $x + y = S$ it gives a symmetric system.

::: example ex:sys-circle-lines
Find the common points of the circle $x^2 + y^2 = 25$ with the lines $x + y = 7$, $x + y = 1$ and $x + y = 8$ (@fig:sys-circle).

In each case $x^2 + y^2 = S^2 - 2P = 25$, so $P = \frac{S^2 - 25}{2}$.

For $S = 7$: $P = 12$, and $t^2 - 7t + 12 = 0$ gives 3 and 4. The common points are $(3, 4)$ and $(4, 3)$.

For $S = 1$: $P = -12$, and $t^2 - t - 12 = 0$ gives 4 and $-3$. The common points are $(4, -3)$ and $(-3, 4)$.

For $S = 8$: $P = \frac{39}{2}$, and $S^2 - 4P = 64 - 78 < 0$. There is no common point. The line passes outside the circle.
:::

::: figure fig:sys-circle {fig=s15-sys-circle width=0.6}
The circle $x^2 + y^2 = 25$ and three parallel lines. The line $x + y = 7$ cuts it at $(3, 4)$ and $(4, 3)$. The line $x + y = 1$ cuts it at $(4, -3)$ and $(-3, 4)$. The line $x + y = 8$ misses it.
:::

A line and a circle also meet in two points, in one point or in no point. A line with exactly one common point is the tangent of the circle; S16 studies such tangents with geometry. @exr:sys-circle-tangent finds the numbers $S$ for which the line $x + y = S$ touches the circle.

::: pitfall pit:sys-forgot-swap (The lost solution and the impossible pair)
Two errors are common with symmetric systems. First, a student solves $t^2 - 5t + 6 = 0$ and writes the one solution $x = 2$, $y = 3$. But $(3, 2)$ is also a solution. Second, a student solves $x + y = 2$, $xy = 5$ and writes "$x$ and $y$ are the roots of $t^2 - 2t + 5 = 0$" without a check. Here $S^2 = 4 < 20 = 4P$, so there are no real roots, and the system has no solution.
:::

::: check chk:sys-symmetric
1. Which systems are symmetric? (a) $x + y = 4$, $x^2 + y^2 = 10$ (b) $x - y = 4$, $xy = 5$ (c) $x^2 y + x y^2 = 6$, $x + y = 3$
2. Solve the system $x + y = 4$, $x^2 + y^2 = 10$.
3. Solve the system $x + y = 3$, $x^2 y + x y^2 = 6$.
4. Find the common points of the circle $x^2 + y^2 = 5$ and the line $x + y = 3$.
:::
