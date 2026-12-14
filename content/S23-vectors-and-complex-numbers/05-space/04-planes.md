---
title: Planes
---

A builder checks that a table top is level with a plumb line. The top is level when the string of the plumb line is perpendicular to it. This is the idea of Section 2 of Chapter 4, one dimension higher. There, a point and a normal vector fixed a line in the plane. Here, a point and a normal vector fix a plane in space.

## The equation of a plane

From geometry we take one fact. Let $A$ be a point and $\mathbf{n}$ a nonzero vector. The points $P$ with $\overrightarrow{AP}$ perpendicular to $\mathbf{n}$, together with $A$, form a [[plane>]]: the plane through $A$ perpendicular to $\mathbf{n}$. We call $\mathbf{n}$ a [[normal-vector>]] of the plane. A plumb line along $\mathbf{n}$ through $A$ is perpendicular to every line of the plane through $A$.

::: proposition prop:space-plane-equation (Equation of a plane)
Let $A$ be a point and $\mathbf{n} = (n_1, n_2, n_3)$ a nonzero vector. A point $P$ lies on the plane through $A$ with the normal vector $\mathbf{n}$ if and only if
$$ \mathbf{n} \cdot (\mathbf{p} - \mathbf{a}) = 0. $$ {#eq:space-plane}
With $\mathbf{p} = (x, y, z)$ and $c = \mathbf{n} \cdot \mathbf{a}$, this is the equation $n_1 x + n_2 y + n_3 z = c$. Conversely, for each nonzero $\mathbf{n}$ and each number $c$, the points with $n_1 x + n_2 y + n_3 z = c$ form a plane with the normal vector $\mathbf{n}$.
:::

::: proof
The first part is the fact from geometry: $\overrightarrow{AP} = \mathbf{p} - \mathbf{a}$ is perpendicular to $\mathbf{n}$ exactly when the dot product is $0$, by @prop:space-angle, and for $P = A$ the dot product is $0$ too. In components, $\mathbf{n} \cdot \mathbf{p} = n_1 x + n_2 y + n_3 z$, so @eq:space-plane reads $n_1 x + n_2 y + n_3 z = \mathbf{n} \cdot \mathbf{a} = c$.

For the converse, find one point $A$ with $\mathbf{n} \cdot \mathbf{a} = c$. One component of $\mathbf{n}$ is not $0$, say $n_1$; then $A = (c / n_1, 0, 0)$ works, and the other cases are the same. The equation $\mathbf{n} \cdot \mathbf{p} = c$ is then $\mathbf{n} \cdot \mathbf{p} = \mathbf{n} \cdot \mathbf{a}$, which is @eq:space-plane. By the first part, its points form the plane through $A$ with the normal $\mathbf{n}$.
:::

::: lean prop:space-plane-equation
:::

@fig:space-plane-normal shows a piece of a plane with its normal vector. As in the plane, you read a normal vector off an equation: the plane $2x - y + 3z = 6$ has the normal $(2, -1, 3)$.

::: figure fig:space-plane-normal {fig=s23-space-plane-normal width=0.55}
A plane through $A$ with the normal vector $\mathbf{n}$. For every point $P$ of the plane, $\overrightarrow{AP}$ is perpendicular to $\mathbf{n}$.
:::

::: example ex:space-plane-intercepts
The plane $2x + 3y + 6z = 12$ meets the $x$-axis where $y = z = 0$, so at $(6, 0, 0)$. In the same way it meets the $y$-axis at $(0, 4, 0)$ and the $z$-axis at $(0, 0, 2)$. These three points give a quick drawing of the plane (@fig:space-plane-intercepts). A normal vector is $(2, 3, 6)$, of length $\sqrt{4 + 9 + 36} = 7$.
:::

::: figure fig:space-plane-intercepts {fig=s23-space-plane-intercepts width=0.55}
The plane $2x + 3y + 6z = 12$ cuts the three axes at $(6, 0, 0)$, $(0, 4, 0)$ and $(0, 0, 2)$. The tinted triangle is the part of the plane in front of the three coordinate planes; the dashed parts of the axes lie behind it.
:::

::: pitfall pit:space-equation-is-plane (One equation in space is a plane)
In the plane, $x = 2$ is a line. In space, $x = 2$ is a plane: all the points $(2, y, z)$, a wall parallel to the $yz$-plane. In the same way, $y = 3x$ is not a line in space but a vertical plane, since $z$ can take any value. Before you draw an equation, ask whether you work in the plane or in space.
:::

The normal vector of a plane through three points $A$, $B$ and $C$ that are not on one line must be perpendicular to $\overrightarrow{AB}$ and to $\overrightarrow{AC}$. So it solves two equations, which you can solve by hand (@exr:space-plane-normal). In A1 Linear Algebra the cross product gives such a normal in one step.

## Where a line meets a plane

Put the parametric equations @eq:space-line of the line into the equation of the plane. This gives one equation for $t$, as in @ex:line-meet-normal of Chapter 4.

::: example ex:space-line-meets-plane
Where does the line $\mathbf{r} = (1, 1, 0) + t(1, 1, 2)$ meet the plane $x - y + 2z = 4$? Put $x = 1 + t$, $y = 1 + t$ and $z = 2t$ into the equation:
$$ (1 + t) - (1 + t) + 4t = 4, \qquad t = 1. $$
The meeting point is $(2, 2, 2)$ (@fig:space-line-plane).
:::

::: figure fig:space-line-plane {fig=s23-space-line-plane width=0.55}
The line $\mathbf{r} = (1, 1, 0) + t(1, 1, 2)$ passes through the plane $x - y + 2z = 4$ at the point $(2, 2, 2)$, where $t = 1$. The dashed part of the line lies behind the plane.
:::

The equation for $t$ always has the form $(\mathbf{n} \cdot \mathbf{d})\,t = c - \mathbf{n} \cdot \mathbf{a}$. If $\mathbf{n} \cdot \mathbf{d} \ne 0$, there is exactly one solution, and the line passes through the plane. If $\mathbf{n} \cdot \mathbf{d} = 0$, the direction lies along the plane. Then the line lies in the plane when $A$ does, and has no common point with it otherwise.

## Distance from a point to a plane

The formula of Chapter 4 for the distance from a point to a line has a twin in space. The proof is the same, with three components.

::: theorem thm:space-distance-plane (Distance from a point to a plane)
Let $\Pi$ be the plane $n_1 x + n_2 y + n_3 z = c$ with $\mathbf{n} \ne \mathbf{0}$, and let $P = (x_0, y_0, z_0)$. The distance from $P$ to $\Pi$, the smallest distance from $P$ to a point of $\Pi$, is
$$ \frac{|n_1 x_0 + n_2 y_0 + n_3 z_0 - c|}{\sqrt{n_1^2 + n_2^2 + n_3^2}} = \frac{|\mathbf{n} \cdot \mathbf{p} - c|}{\lVert \mathbf{n} \rVert}. $$ {#eq:space-distance-plane}
:::

::: proof
Put $k = (\mathbf{n} \cdot \mathbf{p} - c) / (\mathbf{n} \cdot \mathbf{n})$, and let $F$ be the point with $\mathbf{f} = \mathbf{p} - k\mathbf{n}$. Then $\mathbf{n} \cdot \mathbf{f} = \mathbf{n} \cdot \mathbf{p} - k\,\mathbf{n} \cdot \mathbf{n} = c$, so $F$ lies on $\Pi$. For each point $Q$ of $\Pi$, $\mathbf{n} \cdot \mathbf{q} = c$, and so
$$ \overrightarrow{FP} \cdot \overrightarrow{FQ} = k\mathbf{n} \cdot (\mathbf{q} - \mathbf{f}) = k(c - c) = 0. $$
The triangle $PFQ$ has a right angle at $F$, and $PQ^2 = PF^2 + FQ^2 \ge PF^2$. So the distance is $PF = |k| \, \lVert \mathbf{n} \rVert = |\mathbf{n} \cdot \mathbf{p} - c| / \lVert \mathbf{n} \rVert$.
:::

::: lean thm:space-distance-plane
:::

The box above shows the theorem as the proof assistant Lean states it.

The point $F$ of the proof is the foot of the perpendicular from $P$ to the plane. You reach it from $P$ by walking along the normal.

::: example ex:space-distance-plane
Find the distance from $P = (3, 3, 3)$ to the plane $-x + 2y + 2z = 0$. Here $\mathbf{n} = (-1, 2, 2)$ has length 3, and $\mathbf{n} \cdot \mathbf{p} = -3 + 6 + 6 = 9$. So the distance is $9 / 3 = 3$. In the proof, $k = 9 / 9 = 1$, and the foot is $F = (3, 3, 3) - (-1, 2, 2) = (4, 1, 1)$. Check: $-4 + 2 + 2 = 0$, so $F$ is on the plane (@fig:space-plane-distance).
:::

::: figure fig:space-plane-distance {fig=s23-space-plane-distance width=0.55}
The distance from $P = (3, 3, 3)$ to the plane $-x + 2y + 2z = 0$ is measured along the normal $\mathbf{n} = (-1, 2, 2)$. The foot is $F = (4, 1, 1)$, and $PF = 3$.
:::

::: check chk:planes
1. Write the equation of the plane through $(1, 2, 3)$ with the normal $(2, 0, -1)$.
2. Where does the plane $x + 2y + 4z = 8$ meet the three axes?
3. Find the distance from the origin to the plane $2x - y + 2z = 9$.
4. Does the line $\mathbf{r} = (1, 0, 0) + t(1, 1, 1)$ meet the plane $x - 2y + z = 5$?
:::
