---
title: A point and a direction
---

At 12:00 the ship of @fig:line-opening is at the point $A$ with components 1 and 1. In each 10 minutes it moves by the vector $\mathbf{d}$ with components 2 and 1. After two steps it is at $A$ plus $2\mathbf{d}$, and after two and a half steps, at 12:25, it is at $A$ plus $2.5\,\mathbf{d}$. Before noon it was at $A$ plus a negative multiple of $\mathbf{d}$. All these places, for all real numbers of steps, make up one line. In this section we describe a line in this way: by one point and one direction.

## The vector equation of a line

As in Chapter 2, we fix a point $O$, the origin, and a point $P$ has the [[position-vector]] $\mathbf{p} = \overrightarrow{OP}$. We name position vectors by the small bold letter of the point: $\mathbf{a}$ for $A$, $\mathbf{b}$ for $B$. In the text we write the vector with components 2 and 1 as $(2, 1)$, as in Chapter 2.

::: definition def:line-vector-equation (Vector equation of a line)
Let $A$ be a point with position vector $\mathbf{a}$, and let $\mathbf{d}$ be a nonzero vector. The line through $A$ along $\mathbf{d}$ is the set of the points whose position vectors are
$$ \mathbf{r} = \mathbf{a} + t\mathbf{d}, \qquad t \text{ a real number}. $$ {#eq:line-vector}
This is a vector equation of the line. The vector $\mathbf{d}$ is a **direction vector** of the line, and the number $t$ is the [parameter]{.idx sub="of a line"}.
:::

::: lean def:line-vector-equation
:::

This set is a [[line>]] in the sense of geometry. Let $B$ be the point with $\overrightarrow{AB} = \mathbf{d}$. By @prop:collinear-points, a point $P$ lies on the line $AB$ exactly when $\overrightarrow{AP} = t\mathbf{d}$ for some number $t$. By @eq:difference, $\overrightarrow{AP} = \mathbf{p} - \mathbf{a}$. So $P$ is on the line $AB$ exactly when $\mathbf{p} = \mathbf{a} + t\mathbf{d}$. Each point of the line comes from exactly one value of $t$, because the number in @prop:collinear-points is unique.

@fig:line-vector-form builds the line in three steps. A point and a direction come first. Each value of $t$ then gives one point, and all values together give the whole [line]{.idx sub="vector equation of"}.

::: figure fig:line-vector-form {fig=s23-line-vector-form width=0.95}
The line through $A$ along $\mathbf{d}$. (a) A point $A$ and a direction vector $\mathbf{d}$. (b) The value $t = 2$ gives the point with position vector $\mathbf{a} + 2\mathbf{d}$. (c) All real values of $t$ give all the points of the line.
:::

Write $\mathbf{a} = (a_1, a_2)$, $\mathbf{d} = (d_1, d_2)$ and $\mathbf{r} = (x, y)$ in components. Then @eq:line-vector says $(x, y) = (a_1 + t d_1, \; a_2 + t d_2)$, which is two equations of numbers:
$$ x = a_1 + t d_1, \qquad y = a_2 + t d_2. $$ {#eq:line-parametric}
These are the **parametric equations** of the line. Each value of $t$ gives one point $(x, y)$ of the line.

::: example ex:line-ship
Measure $t$ in steps of 10 minutes after 12:00. The ship is then at $\mathbf{r} = (1, 1) + t(2, 1)$, so its parametric equations are $x = 1 + 2t$ and $y = 1 + t$. At 12:25 we have $t = 2.5$, and the ship is at $(6, 3.5)$.

Does the ship pass through the point $(13, 6)$? From $x = 13$ we get $1 + 2t = 13$, so $t = 6$. Then $y = 1 + 6 = 7$, not $6$. So the point $(13, 6)$ is not on the path of the ship.

To find the usual equation of the path, remove $t$. The second equation gives $t = y - 1$, and the first then gives $x = 1 + 2(y - 1)$, so $x - 2y = -1$, or $y = \tfrac{1}{2}x + \tfrac{1}{2}$. The slope $\tfrac{1}{2}$ is $d_2 / d_1$.
:::

The last step of @ex:line-ship works for every line with $d_1 \ne 0$: its slope is $d_2 / d_1$. Conversely, the line $y = mx + k$ passes through $(0, k)$ along $(1, m)$, so it has the vector equation $\mathbf{r} = (0, k) + t(1, m)$. A vertical line, such as $x = 3$, has no equation $y = mx + k$. It has the vector equation $\mathbf{r} = (3, 0) + t(0, 1)$ with no difficulty. This is one reason for the vector form.

## A line through two points

Two different points fix a line. The vector from one to the other is a direction vector.

::: proposition prop:line-two-points (Line through two points)
Let $A$ and $B$ be different points with position vectors $\mathbf{a}$ and $\mathbf{b}$. The line $AB$ has the vector equation
$$ \mathbf{r} = \mathbf{a} + t(\mathbf{b} - \mathbf{a}). $$ {#eq:line-two-points}
The value $t = 0$ gives $A$, the value $t = 1$ gives $B$, and the values $0 \le t \le 1$ give the points of the segment $AB$. The value $t = \tfrac{1}{2}$ gives the midpoint of $AB$.
:::

::: proof
By @eq:difference, $\mathbf{b} - \mathbf{a} = \overrightarrow{AB}$, which is not $\mathbf{0}$ since $A \ne B$. So @eq:line-two-points is the line through $A$ along $\overrightarrow{AB}$, which is the line $AB$. For $t = 0$ we get $\mathbf{a}$, and for $t = 1$ we get $\mathbf{a} + \mathbf{b} - \mathbf{a} = \mathbf{b}$. For a point $P$ of the line, $\overrightarrow{AP} = t\overrightarrow{AB}$. When $0 \le t \le 1$, this arrow points from $A$ toward $B$ and has length $t \cdot AB \le AB$, so $P$ lies on the segment $AB$. Conversely, each point of the segment is at a distance $t \cdot AB$ from $A$ toward $B$, for some $t$ from 0 to 1. For $t = \tfrac{1}{2}$ we get $\mathbf{a} + \tfrac{1}{2}(\mathbf{b} - \mathbf{a}) = \tfrac{1}{2}(\mathbf{a} + \mathbf{b})$, which is the midpoint by @prop:midpoint-vector.
:::

::: lean prop:line-two-points
:::

@fig:line-two-points marks some values of the parameter. Values of $t$ greater than 1 give points beyond $B$, and negative values give points on the other side of $A$. Since $\mathbf{a} + t(\mathbf{b} - \mathbf{a}) = (1 - t)\mathbf{a} + t\mathbf{b}$, you can also write the line as $\mathbf{r} = (1 - t)\mathbf{a} + t\mathbf{b}$.

::: figure fig:line-two-points {fig=s23-line-two-points width=0.6}
The line through $A = (2, 1.5)$ and $B = (5, 3.5)$ as $\mathbf{r} = \mathbf{a} + t(\mathbf{b} - \mathbf{a})$. The segment $AB$, drawn thick, has $0 \le t \le 1$, and its midpoint $M$ has $t = \tfrac{1}{2}$.
:::

## One line, many equations

A line has many points and many direction vectors, so it has many vector equations. The next proposition tells when two vector equations describe the same line.

::: proposition prop:line-same-line (Two equations of one line)
The equations $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ and $\mathbf{r} = \mathbf{b} + s\mathbf{e}$ describe the same line if and only if $\mathbf{e}$ is parallel to $\mathbf{d}$ and the point $B$ lies on the first line.
:::

::: proof
Suppose the two lines are the same. Then $B$ lies on the first line, and so does the point with position vector $\mathbf{b} + \mathbf{e}$. So $\mathbf{b} = \mathbf{a} + t_0\mathbf{d}$ and $\mathbf{b} + \mathbf{e} = \mathbf{a} + t_1\mathbf{d}$ for two numbers $t_0$ and $t_1$. Subtract: $\mathbf{e} = (t_1 - t_0)\mathbf{d}$. Since $\mathbf{e} \ne \mathbf{0}$, the vectors are parallel.

Conversely, suppose $\mathbf{e} = k\mathbf{d}$ with $k \ne 0$, and $\mathbf{b} = \mathbf{a} + t_0\mathbf{d}$. Each point of the second line has $\mathbf{b} + s\mathbf{e} = \mathbf{a} + (t_0 + sk)\mathbf{d}$, so it is on the first line. Each point $\mathbf{a} + t\mathbf{d}$ of the first line is $\mathbf{b} + s\mathbf{e}$ with $s = (t - t_0)/k$, so it is on the second line.
:::

::: lean prop:line-same-line
:::

::: pitfall pit:line-many-equations (One line has many vector equations)
The equations $\mathbf{r} = (0, 1) + t(2, 1)$ and $\mathbf{r} = (4, 3) + s(-4, -2)$ look different, but they describe the same line (@fig:line-same-line). Here $(-4, -2) = -2(2, 1)$, and $(4, 3) = (0, 1) + 2(2, 1)$. Do not decide by comparing the numbers in the two equations; use @prop:line-same-line. The parameters differ too: $s = 1$ gives the point $(0, 1)$, which has $t = 0$ in the first equation.
:::

::: figure fig:line-same-line {fig=s23-line-same-line width=0.95}
One line with two vector equations. (a) Through $A$ along $\mathbf{d}$, with $t = -1, 0, 1, 2, 3$ marked. (b) Through $B$ along $\mathbf{e} = -2\mathbf{d}$, with $s = -\tfrac{1}{2}, 0, \tfrac{1}{2}, 1$ marked. The point with $s = 1$ is $A$.
:::

::: pitfall pit:line-parameter-not-distance (The parameter is not a distance)
The parameter $t$ counts steps of $\mathbf{d}$, not units of length. The point $\mathbf{a} + t\mathbf{d}$ is at the distance $|t| \, \lVert \mathbf{d} \rVert$ from $A$. In @ex:line-ship, $\lVert \mathbf{d} \rVert = \sqrt{2^2 + 1^2} = \sqrt{5}$. So from 12:00 to 12:30 the ship goes $3\sqrt{5} \approx 6.7$ km, not 3 km. If you want $t$ to measure length, use a direction vector of length 1, a [[unit-vector>]].
:::

::: check chk:vector-equation
1. Write a vector equation of the line through $(1, -2)$ along $(3, 5)$. Which point has $t = -1$?
2. Write parametric equations of the line through $(0, 4)$ and $(2, 0)$. Which value of $t$ gives the point $(1, 2)$?
3. Do $\mathbf{r} = (1, 1) + t(1, -1)$ and $\mathbf{r} = (3, -1) + s(-2, 2)$ describe the same line?
4. How far does the ship of @ex:line-ship go from 12:00 to 12:20?
:::
