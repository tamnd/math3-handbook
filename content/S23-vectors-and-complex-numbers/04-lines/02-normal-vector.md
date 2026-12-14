---
title: A normal vector
---

A carpenter checks that a shelf is level with a plumb line. The shelf is level when it is perpendicular to the string of the plumb line, which hangs straight down. So the carpenter fixes the direction of the shelf by a vector across it, not along it. In the same way, a line in the plane is fixed by one of its points and a vector perpendicular to it. This gives the familiar equations $3x + 4y = 12$ a meaning with vectors.

## The equation of a line with a normal vector

A nonzero vector $\mathbf{n}$ is perpendicular to a line when it is perpendicular to a direction vector $\mathbf{d}$ of the line, that is, when $\mathbf{n} \cdot \mathbf{d} = 0$. Such a vector is a [[normal-vector>]] of the line, or a [normal]{.idx} for short. By Chapter 3, the [[dot-product>]] is $0$ exactly when two vectors are perpendicular. Every line has normal vectors: if $\mathbf{d} = (d_1, d_2)$, then $\mathbf{n} = (-d_2, d_1)$ is not $\mathbf{0}$, and
$$ \mathbf{n} \cdot \mathbf{d} = -d_2 d_1 + d_1 d_2 = 0. $$
The vector $(-d_2, d_1)$ is $\mathbf{d}$ turned by a quarter turn counterclockwise.

::: proposition prop:line-normal-equation (Normal equation of a line)
Let $\ell$ be the line through the point $A$ with a normal vector $\mathbf{n} = (n_1, n_2)$. A point $P$ lies on $\ell$ if and only if
$$ \mathbf{n} \cdot (\mathbf{p} - \mathbf{a}) = 0. $$ {#eq:line-normal}
In components, with $\mathbf{p} = (x, y)$ and $c = \mathbf{n} \cdot \mathbf{a}$, this is the equation $n_1 x + n_2 y = c$. Conversely, for each nonzero vector $\mathbf{n}$ and each number $c$, the points $(x, y)$ with $n_1 x + n_2 y = c$ form a line with the normal vector $\mathbf{n}$.
:::

::: proof
First we show a fact about vectors $\mathbf{w}$ with $\mathbf{n} \cdot \mathbf{w} = 0$: each of them is a multiple of $\mathbf{m} = (-n_2, n_1)$. If $n_1 \ne 0$, put $k = w_2 / n_1$. From $n_1 w_1 + n_2 w_2 = 0$ we get $w_1 = -n_2 w_2 / n_1 = -k n_2$, so $\mathbf{w} = k\mathbf{m}$. If $n_1 = 0$, then $n_2 \ne 0$, so $w_2 = 0$, and $\mathbf{w} = k\mathbf{m}$ with $k = -w_1 / n_2$.

Let $\mathbf{d}$ be a direction vector of $\ell$. Since $\mathbf{n} \cdot \mathbf{d} = 0$, the fact gives $\mathbf{d} = k\mathbf{m}$ with $k \ne 0$, so $\mathbf{m}$ is a direction vector of $\ell$ too. If $P$ is on $\ell$, then $\mathbf{p} - \mathbf{a} = t\mathbf{m}$ for some $t$, and $\mathbf{n} \cdot (\mathbf{p} - \mathbf{a}) = t\,\mathbf{n} \cdot \mathbf{m} = 0$. If $\mathbf{n} \cdot (\mathbf{p} - \mathbf{a}) = 0$, the fact gives $\mathbf{p} - \mathbf{a} = t\mathbf{m}$ for some $t$, so $P$ is on $\ell$. In components, $\mathbf{n} \cdot \mathbf{p} = n_1 x + n_2 y$, so @eq:line-normal is $n_1 x + n_2 y = \mathbf{n} \cdot \mathbf{a} = c$.

For the converse, find one point $A$ with $n_1 a_1 + n_2 a_2 = c$. If $n_1 \ne 0$, take $A = (c / n_1, 0)$; if $n_1 = 0$, take $A = (0, c / n_2)$. Then $n_1 x + n_2 y = c$ says $\mathbf{n} \cdot \mathbf{p} = \mathbf{n} \cdot \mathbf{a}$, which is @eq:line-normal. By the first part, these points form the line through $A$ along $\mathbf{m}$, and $\mathbf{n}$ is a normal vector of it.
:::

::: lean prop:line-normal-equation
:::

@fig:line-normal shows the meaning of @eq:line-normal. A point $P$ of the line gives an arrow $\overrightarrow{AP}$ along the line, perpendicular to $\mathbf{n}$. A point $Q$ off the line gives an arrow $\overrightarrow{AQ}$ that is not perpendicular to $\mathbf{n}$.

::: figure fig:line-normal {fig=s23-line-normal width=0.55}
A line through $A$ with a normal vector $\mathbf{n}$. For the point $P$ on the line, $\overrightarrow{AP}$ is perpendicular to $\mathbf{n}$. For the point $Q$ off the line, $\overrightarrow{AQ}$ is not.
:::

So the numbers in front of $x$ and $y$ in an equation of a line are the components of a normal vector. You can read off a normal at once, and a direction vector one step later.

::: example ex:line-normal-equation
The equation $3x + 4y = 12$ describes a line with the normal vector $\mathbf{n} = (3, 4)$. A direction vector is $\mathbf{d} = (-4, 3)$, because $\mathbf{n} \cdot \mathbf{d} = -12 + 12 = 0$. For a point, put $y = 0$: then $x = 4$. So the line has the vector equation $\mathbf{r} = (4, 0) + t(-4, 3)$. @fig:line-normal-equation shows the line with $\mathbf{n}$ and $\mathbf{d}$.

In the other direction, take the line $\mathbf{r} = (1, 1) + t(2, 1)$ of the ship. A normal vector is $(-1, 2)$, or its multiple $\mathbf{n} = (1, -2)$. Then $c = \mathbf{n} \cdot \mathbf{a} = 1 - 2 = -1$, and the line is $x - 2y = -1$, as in @ex:line-ship.
:::

::: figure fig:line-normal-equation {fig=s23-line-normal-equation width=0.5}
The line $3x + 4y = 12$ meets the axes at $(4, 0)$ and $(0, 3)$. At its point $(2, 1.5)$ we draw the normal vector $\mathbf{n} = (3, 4)$ and the direction vector $\mathbf{d} = (-4, 3)$, both shortened.
:::

::: pitfall pit:line-normal-not-direction (The numbers of an equation give a normal)
For the line $3x + 4y = 12$, the vector $(3, 4)$ is perpendicular to the line, not along it. The line goes 3 up for each 4 to the left, along $(-4, 3)$. If you take $(3, 4)$ as a direction, you get a line perpendicular to the right one. Check with the slope: the slope of $3x + 4y = 12$ is $-\tfrac{3}{4}$, and $(-4, 3)$ has this slope.
:::

## Parallel lines and perpendicular lines

Two lines are parallel when their direction vectors are parallel, and perpendicular when their direction vectors are perpendicular. With normal vectors the same tests work, because a normal is a direction vector turned by a quarter turn. For example, $3x + 4y = 12$ and $6x + 8y = 5$ are parallel, since $(6, 8) = 2(3, 4)$. The lines $3x + 4y = 12$ and $4x - 3y = 1$ are perpendicular, since $(3, 4) \cdot (4, -3) = 0$.

## The angle between two lines

Two lines that meet make four angles at the meeting point: two equal angles $\theta$ and two equal angles $180^\circ - \theta$. The angle between the lines is the one that is not more than $90^\circ$. The [[angle>]] between two vectors from Chapter 3 can be more than $90^\circ$, so we must take care.

::: proposition prop:line-angle (Angle between two lines)
Let two lines have direction vectors $\mathbf{d}$ and $\mathbf{e}$. The [angle between the lines]{.idx sub="between two lines"} is the angle $\theta$ with $0^\circ \le \theta \le 90^\circ$ and
$$ \cos\theta = \frac{|\mathbf{d} \cdot \mathbf{e}|}{\lVert \mathbf{d} \rVert \, \lVert \mathbf{e} \rVert}. $$ {#eq:line-angle}
In particular, the lines are perpendicular if and only if $\mathbf{d} \cdot \mathbf{e} = 0$.
:::

::: proof
Let $\varphi$ be the angle between the vectors $\mathbf{d}$ and $\mathbf{e}$, so that $\cos\varphi = \mathbf{d} \cdot \mathbf{e} / (\lVert \mathbf{d} \rVert \, \lVert \mathbf{e} \rVert)$ by Chapter 3. The arrows of $\mathbf{d}$ and $\mathbf{e}$ from the meeting point lie along the two lines, so $\varphi$ is one of the angles between the lines. If $\mathbf{d} \cdot \mathbf{e} \ge 0$, then $\varphi \le 90^\circ$, so $\theta = \varphi$ and $\cos\theta = |\mathbf{d} \cdot \mathbf{e}| / (\lVert \mathbf{d} \rVert \, \lVert \mathbf{e} \rVert)$. If $\mathbf{d} \cdot \mathbf{e} < 0$, then $\theta = 180^\circ - \varphi$, and $\cos\theta = -\cos\varphi$, which again is @eq:line-angle. The lines are perpendicular when $\theta = 90^\circ$, that is, when $\cos\theta = 0$, that is, when $\mathbf{d} \cdot \mathbf{e} = 0$.
:::

::: lean prop:line-angle
:::

@fig:line-angle shows the two cases. With $\mathbf{d} = (3, 1)$ and $\mathbf{e} = (-2, 3)$ we get $\mathbf{d} \cdot \mathbf{e} = -6 + 3 = -3$, so the angle between the vectors is more than $90^\circ$. Formula @eq:line-angle gives $\cos\theta = 3 / (\sqrt{10}\,\sqrt{13}) = 3 / \sqrt{130}$, so $\theta \approx 74.7^\circ$. This is also the angle between $\mathbf{d}$ and $-\mathbf{e}$, another direction vector of the second line.

::: figure fig:line-angle {fig=s23-line-angle width=0.7}
The angle between two lines. (a) The direction vectors $\mathbf{d}$ and $\mathbf{e}$ make an angle of about $105.3^\circ$. (b) With $-\mathbf{e}$ instead of $\mathbf{e}$ the angle is about $74.7^\circ$, and this is the angle between the lines.
:::

::: pitfall pit:line-angle-acute (The angle between lines is at most a right angle)
The formula for the angle between two vectors, without the absolute value, can give an angle of more than $90^\circ$. That is the angle between two chosen direction vectors, not the angle between the lines. If you get an angle $\varphi > 90^\circ$, the angle between the lines is $180^\circ - \varphi$.
:::

::: check chk:normal-vector
1. Give a normal vector and a direction vector of the line $5x - 2y = 7$.
2. Write the line $\mathbf{r} = (2, -1) + t(1, 3)$ as an equation $n_1 x + n_2 y = c$.
3. Are the lines $\mathbf{r} = (0, 0) + t(2, 3)$ and $3x - 2y = 4$ parallel, perpendicular or neither?
4. Find the angle between the lines $y = x$ and $y = 0$ with @eq:line-angle.
:::
