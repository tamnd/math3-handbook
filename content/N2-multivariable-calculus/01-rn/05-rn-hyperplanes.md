---
title: Lines, planes and hyperplanes
---

In N1 the tangent line to the graph of $f(x) = x^2$ at $(1, 1)$ is $y = 1 + 2(x - 1)$. Read in the plane, this line has two descriptions. It is the set of the points $(1, 1) + t(1, 2)$ for real $t$: a point and a direction. It is also the set of the solutions of $2x - y = 1$: one linear equation. The vector $(2, -1)$ of its coefficients is orthogonal to the direction $(1, 2)$. Later chapters meet tangent lines to curves, tangent planes to surfaces and level sets of functions of many variables, and each one is a flat object of this kind. This section collects them.

## Lines and planes with a direction

A1 defines the line through $\mathbf{p}$ in the direction $\mathbf{d} \ne \mathbf{0}$ as the set of the points $\mathbf{p} + t\mathbf{d}$ (@def:line). The map $t \mapsto \mathbf{p} + t\mathbf{d}$ is the first example of a curve in the sense of Chapter 3: it moves along the line with the constant velocity $\mathbf{d}$. In the same way, for two vectors $\mathbf{u}$ and $\mathbf{v}$ that are not multiples of each other, the points
$$ \mathbf{p} + s\mathbf{u} + t\mathbf{v} , \qquad s, t \in \mathbb{R} , $$
form a plane through $\mathbf{p}$ in each $\mathbb{R}^n$ with $n \ge 2$. Chapter 14 writes a surface in this way, with $s$ and $t$ as parameters. A set $\mathbf{p} + V$ with a subspace $V$ of dimension $k$ is an [affine subspace]{.idx} of dimension $k$: a point for $k = 0$, a line for $k = 1$, a plane for $k = 2$.

## Hyperplanes

In $\mathbb{R}^3$ one linear equation $ax + by + cz = d$ gives a plane (@def:plane). In $\mathbb{R}^n$ one equation gives a set of dimension $n - 1$.

::: definition def:hyperplane (Hyperplane)
Let $\mathbf{a}$ be a nonzero vector of $\mathbb{R}^n$ and let $b$ be a number. The set
$$ H = \{ \mathbf{x} \in \mathbb{R}^n : \mathbf{a} \cdot \mathbf{x} = b \} $$
is a **hyperplane** of $\mathbb{R}^n$, with the normal vector $\mathbf{a}$.
:::

::: lean def:hyperplane
:::

A hyperplane of $\mathbb{R}^2$ is a line, and a hyperplane of $\mathbb{R}^3$ is a plane. If $\mathbf{p}$ is a point of $H$, then $\mathbf{a} \cdot \mathbf{p} = b$, and the equation of $H$ becomes
$$ \mathbf{a} \cdot (\mathbf{x} - \mathbf{p}) = 0 . $$ {#eq:rn-hyperplane-point}
So $H$ is the set of the points $\mathbf{x}$ for which the vector $\mathbf{x} - \mathbf{p}$ is orthogonal to $\mathbf{a}$, as in @fig:rn-hyperplane-normal. These vectors form the null space of the $1 \times n$ matrix $\mathbf{a}^{\mathsf T}$, a subspace of dimension $n - 1$ by the rank-nullity theorem of A1 (@thm:rank-nullity-maps). A1 calls such a subspace a hyperplane too (@exr:hyperplanes); in this volume a hyperplane need not pass through the origin. It does when $b = 0$.

::: figure fig:rn-hyperplane-normal {fig=n2-hyperplane-normal width=0.65}
The plane $x + 2y + 2z = 6$ in $\mathbb{R}^3$, a hyperplane with the normal vector $\mathbf{a} = (1, 2, 2)$, drawn at its point $\mathbf{p} = (2, 1, 1)$. For each point $\mathbf{x}$ of the plane the vector $\mathbf{x} - \mathbf{p}$ lies in the plane and is orthogonal to $\mathbf{a}$.
:::

The two sets $\{\mathbf{a} \cdot \mathbf{x} < b\}$ and $\{\mathbf{a} \cdot \mathbf{x} > b\}$ are the open [half-spaces]{.idx} on the two sides of $H$. The normal vector points into the second one: for $\mathbf{x} = \mathbf{p} + t\mathbf{a}$ we get $\mathbf{a} \cdot \mathbf{x} = b + t \lVert \mathbf{a} \rVert^2$, which is larger than $b$ for $t > 0$. The sign of $\mathbf{a} \cdot \mathbf{q} - b$ tells on which side of $H$ the point $\mathbf{q}$ lies.

::: example ex:rn-graph-hyperplane (The graph of an affine function)
Let $\ell(\mathbf{x}) = c + \mathbf{m} \cdot \mathbf{x}$ be an [affine function]{.idx} on $\mathbb{R}^n$, with a vector $\mathbf{m}$ and a number $c$. Its graph is the set of the points $(\mathbf{x}, z)$ of $\mathbb{R}^{n + 1}$ with $z = c + \mathbf{m} \cdot \mathbf{x}$, that is
$$ m_1 x_1 + \dots + m_n x_n - z = -c . $$
This is a hyperplane of $\mathbb{R}^{n + 1}$ with the normal vector $(m_1, \dots, m_n, -1)$. For $n = 1$ it is a line of slope $m_1$ in the plane, with the normal vector $(m_1, -1)$, as for the tangent line above. For $n = 2$ it is a plane in space. Chapter 4 defines the tangent plane of the graph of $f(x, y)$ as the graph of the affine function that best approximates $f$ near a point.
:::

## The distance from a point to a hyperplane

A1 found the distance from a point to a plane in $\mathbb{R}^3$ with a projection (@prop:point-plane-distance). In $\mathbb{R}^n$ the Cauchy-Schwarz inequality gives the same formula in one line.

::: proposition prop:rn-distance-hyperplane (Distance from a point to a hyperplane)
Let $H$ be the hyperplane $\mathbf{a} \cdot \mathbf{x} = b$ of $\mathbb{R}^n$ and let $\mathbf{q}$ be a point of $\mathbb{R}^n$. Put
$$ \mathbf{f} = \mathbf{q} - \frac{\mathbf{a} \cdot \mathbf{q} - b}{\lVert \mathbf{a} \rVert^2} \, \mathbf{a} . $$
Then $\mathbf{f}$ lies in $H$, and for each point $\mathbf{x}$ of $H$
$$ \lVert \mathbf{q} - \mathbf{x} \rVert \ge \frac{|\mathbf{a} \cdot \mathbf{q} - b|}{\lVert \mathbf{a} \rVert} = \lVert \mathbf{q} - \mathbf{f} \rVert . $$ {#eq:rn-distance-hyperplane}
Equality holds only for $\mathbf{x} = \mathbf{f}$.
:::

::: proof
Put $s = (\mathbf{a} \cdot \mathbf{q} - b) / \lVert \mathbf{a} \rVert^2$. Then $\mathbf{a} \cdot \mathbf{f} = \mathbf{a} \cdot \mathbf{q} - s \lVert \mathbf{a} \rVert^2 = b$, so $\mathbf{f}$ lies in $H$, and $\lVert \mathbf{q} - \mathbf{f} \rVert = |s| \, \lVert \mathbf{a} \rVert$, which is the middle term of @eq:rn-distance-hyperplane. Let $\mathbf{x}$ be in $H$. Then $\mathbf{a} \cdot \mathbf{q} - b = \mathbf{a} \cdot (\mathbf{q} - \mathbf{x})$, and the Cauchy-Schwarz inequality gives
$$ |\mathbf{a} \cdot \mathbf{q} - b| = |\mathbf{a} \cdot (\mathbf{q} - \mathbf{x})| \le \lVert \mathbf{a} \rVert \, \lVert \mathbf{q} - \mathbf{x} \rVert . $$
Dividing by $\lVert \mathbf{a} \rVert$ gives the inequality. If it is an equality and $\mathbf{q} \notin H$, then $\mathbf{q} - \mathbf{x}$ is a multiple $t\mathbf{a}$ by the case of equality, and $\mathbf{a} \cdot (\mathbf{q} - t\mathbf{a}) = b$ forces $t = s$, so $\mathbf{x} = \mathbf{f}$. If $\mathbf{q} \in H$, then both sides are 0 only for $\mathbf{x} = \mathbf{q} = \mathbf{f}$.
:::

::: lean prop:rn-distance-hyperplane
:::

The point $\mathbf{f}$ is the [foot]{.idx} of the perpendicular from $\mathbf{q}$ to $H$, and the number $|\mathbf{a} \cdot \mathbf{q} - b| / \lVert \mathbf{a} \rVert$ is the distance from $\mathbf{q}$ to $H$. @fig:rn-distance-point-plane shows the picture in the plane. If $\mathbf{a}$ is a unit vector, the distance is $|\mathbf{a} \cdot \mathbf{q} - b|$ itself.

::: figure fig:rn-distance-point-plane {fig=n2-distance-point-plane width=0.7}
The line $H \colon 3x + 4y = 12$ with the normal vector $\mathbf{a} = (3, 4)$, and the point $\mathbf{q} = (4, 3)$. The foot of the perpendicular is $\mathbf{f} = (2.56, 1.08)$, and the distance is $|12 + 12 - 12| / 5 = 2.4$. Each other point $\mathbf{x}$ of $H$ is farther from $\mathbf{q}$.
:::

::: example ex:rn-distance-r4 (A distance in $\mathbb{R}^4$)
Let $H$ be the hyperplane $x_1 + x_2 + x_3 + x_4 = 2$ of $\mathbb{R}^4$, with $\mathbf{a} = (1, 1, 1, 1)$ and $\lVert \mathbf{a} \rVert = 2$. For the origin, the distance to $H$ is $|0 - 2| / 2 = 1$, and the foot is $\mathbf{0} + \tfrac24 \mathbf{a} = (\tfrac12, \tfrac12, \tfrac12, \tfrac12)$. For $\mathbf{q} = (1, 2, 3, 4)$, $\mathbf{a} \cdot \mathbf{q} - 2 = 8$, so the distance is $8/2 = 4$ and the foot is $\mathbf{q} - 2\mathbf{a} = (-1, 0, 1, 2)$. The two points lie on opposite sides of $H$, since $-2 < 0 < 8$.
:::

::: check chk:rn-hyperplanes
1. Give a normal vector and a point of the hyperplane $2x_1 - x_3 + x_4 = 4$ of $\mathbb{R}^4$.
2. Write the plane through $(1, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$ with a normal equation and with two directions.
3. Find the distance from $(1, 1, 1)$ to the plane $x + 2y + 2z = 6$, and the foot of the perpendicular.
:::
