---
title: Lines and planes
---

A boat starts at the point $\mathbf{p} = (1, 3)$ and each hour it moves by $\mathbf{d} = (2, -1)$. After $t$ hours it is at $\mathbf{p} + t\mathbf{d} = (1 + 2t, 3 - t)$. With $t$ negative we see where it was before the start. @fig:line-parametric marks the places for $t = -1, 0, 1, 2, 3$; all of them lie on one line.

::: figure fig:line-parametric {fig=a1-line-parametric width=0.7}
The line through $\mathbf{p} = (1, 3)$ in the direction $\mathbf{d} = (2, -1)$. The dots are the points $\mathbf{p} + t\mathbf{d}$ for $t = -1, 0, 1, 2, 3$. The same line is the set of solutions of $x + 2y = 7$.
:::

::: definition def:line (Line)
Let $\mathbf{p}$ and $\mathbf{d}$ be vectors in $\mathbb{R}^n$ with $\mathbf{d} \neq \mathbf{0}$. The **line** through $\mathbf{p}$ in the direction $\mathbf{d}$ is the set
$$ \{\, \mathbf{p} + t\mathbf{d} : t \in \mathbb{R} \,\} . $$
The formula $\mathbf{x} = \mathbf{p} + t\mathbf{d}$ is a [parametric equation]{.idx} of the line, with the [parameter]{.idx} $t$.
:::

::: lean def:line
:::

The line through the origin in the direction $\mathbf{d}$ is $\operatorname{span}(\mathbf{d})$, as in @sec:linear-combinations. Each other line is a span moved away from the origin by $\mathbf{p}$. A line has many parametric equations: any point of it can serve as $\mathbf{p}$, and any nonzero multiple of $\mathbf{d}$ as the direction.

The school form of the boat line is one equation. The point $(x, y) = (1 + 2t, 3 - t)$ satisfies $x + 2y = 1 + 2t + 6 - 2t = 7$ for each $t$. Read the left side as a dot product: $x + 2y = (1, 2) \cdot (x, y)$. The vector $(1, 2)$ is orthogonal to the direction $(2, -1)$, since $2 - 2 = 0$. So the equation says that the line is the set of points $\mathbf{x}$ with $(1, 2) \cdot \mathbf{x} = 7$.

## The normal equation of a plane

In space one equation of this kind gives a plane. Think of a table top and a pencil that stands upright on it. Each arrow that lies in the table top is orthogonal to the pencil. So a point $\mathbf{x}$ is on the plane through $\mathbf{p}$ exactly when $\mathbf{n} \cdot (\mathbf{x} - \mathbf{p}) = 0$, where $\mathbf{n}$ is the direction of the pencil. This is the equation $\mathbf{n} \cdot \mathbf{x} = c$ with the number $c = \mathbf{n} \cdot \mathbf{p}$.

::: definition def:plane (Plane)
Let $\mathbf{n}$ be a vector in $\mathbb{R}^3$ with $\mathbf{n} \neq \mathbf{0}$ and let $c$ be a real number. The **plane** with the equation $\mathbf{n} \cdot \mathbf{x} = c$ is the set
$$ \{\, \mathbf{x} \in \mathbb{R}^3 : \mathbf{n} \cdot \mathbf{x} = c \,\} . $$
The vector $\mathbf{n}$ is a **normal vector** of the plane, and $\mathbf{n} \cdot \mathbf{x} = c$ is a [normal equation]{.idx} of the plane.
:::

::: lean def:plane
:::

In coordinates, with $\mathbf{n} = (a, b, d)$, the equation reads $ax + by + dz = c$. Two points $\mathbf{x}$ and $\mathbf{y}$ of the plane give $\mathbf{n} \cdot (\mathbf{x} - \mathbf{y}) = c - c = 0$: each arrow between two points of the plane is orthogonal to $\mathbf{n}$.

::: example ex:plane-three-points (The plane through three points)
Find the plane through $P = (3, 0, 0)$, $Q = (0, 2, 0)$ and $R = (0, 0, 1)$. The arrows $Q - P = (-3, 2, 0)$ and $R - P = (-3, 0, 1)$ lie in the plane, so a normal vector $\mathbf{n} = (a, b, d)$ must satisfy
$$ -3a + 2b = 0, \qquad -3a + d = 0 . $$
Choose $a = 2$; then $b = 3$ and $d = 6$, so $\mathbf{n} = (2, 3, 6)$. The number $c$ is $\mathbf{n} \cdot P = 6$. The plane is $2x + 3y + 6z = 6$, drawn in @fig:plane-normal. Check: $Q$ gives $6$ and $R$ gives $6$.
:::

::: figure fig:plane-normal {fig=a1-plane-normal width=0.65}
The plane $2x + 3y + 6z = 6$ through $P = (3, 0, 0)$, $Q = (0, 2, 0)$ and $R = (0, 0, 1)$, with its normal vector $\mathbf{n} = (2, 3, 6)$. The normal vector is orthogonal to the arrows from $P$ to $Q$ and from $P$ to $R$.
:::

A plane also has a parametric form. In @ex:plane-three-points each point of the plane is $P + s(Q - P) + t(R - P)$ for real numbers $s$ and $t$. In general the plane through $\mathbf{p}$ that contains the directions $\mathbf{a}$ and $\mathbf{b}$, with neither a multiple of the other, is the set of points $\mathbf{p} + s\mathbf{a} + t\mathbf{b}$. To go from the parametric form to the normal form we need a vector orthogonal to $\mathbf{a}$ and to $\mathbf{b}$; @sec:cross-product gives a formula for it.

In $\mathbb{R}^3$, one equation in $x$, $y$, $z$ describes a plane, even if a letter is missing. The equation $x + 2y = 7$ in $\mathbb{R}^3$ is the plane with normal vector $(1, 2, 0)$: it stands upright over the line of @fig:line-parametric, and $z$ can take any value.

## The distance from a point to a plane

How far is the point $\mathbf{q} = (1, 1, 1)$ from the plane $2x + 3y + 6z = 6$? The nearest point of the plane is the foot of the perpendicular from $\mathbf{q}$, so we walk from $\mathbf{q}$ along the normal vector until we reach the plane. In @fig:point-plane-distance the distance is also the length of the shadow of $\mathbf{q} - \mathbf{p}$ on the normal vector, for a point $\mathbf{p}$ of the plane.

::: proposition prop:point-plane-distance (Distance from a point to a plane)
Let $H$ be the plane $\mathbf{n} \cdot \mathbf{x} = c$ in $\mathbb{R}^3$, with $\mathbf{n} \neq \mathbf{0}$, and let $\mathbf{q}$ be a vector in $\mathbb{R}^3$. Put
$$ \mathbf{f} = \mathbf{q} - \frac{\mathbf{n} \cdot \mathbf{q} - c}{\lVert \mathbf{n} \rVert^2} \, \mathbf{n} . $$
Then $\mathbf{f}$ lies in $H$, and for each point $\mathbf{x}$ of $H$,
$$ \lVert \mathbf{q} - \mathbf{x} \rVert \geq \lVert \mathbf{q} - \mathbf{f} \rVert = \frac{|\mathbf{n} \cdot \mathbf{q} - c|}{\lVert \mathbf{n} \rVert} . $$
:::

::: proof
Put $s = (\mathbf{n} \cdot \mathbf{q} - c) / \lVert \mathbf{n} \rVert^2$, so that $\mathbf{f} = \mathbf{q} - s\mathbf{n}$. Then $\mathbf{n} \cdot \mathbf{f} = \mathbf{n} \cdot \mathbf{q} - s\, \mathbf{n} \cdot \mathbf{n} = \mathbf{n} \cdot \mathbf{q} - (\mathbf{n} \cdot \mathbf{q} - c) = c$, so $\mathbf{f}$ lies in $H$. Let $\mathbf{x}$ be in $H$. Then $\mathbf{n} \cdot (\mathbf{f} - \mathbf{x}) = c - c = 0$, so $\mathbf{q} - \mathbf{f} = s\mathbf{n}$ is orthogonal to $\mathbf{f} - \mathbf{x}$. By @prop:pythagoras,
$$ \lVert \mathbf{q} - \mathbf{x} \rVert^2 = \lVert \mathbf{q} - \mathbf{f} \rVert^2 + \lVert \mathbf{f} - \mathbf{x} \rVert^2 \geq \lVert \mathbf{q} - \mathbf{f} \rVert^2 . $$
Last, $\lVert \mathbf{q} - \mathbf{f} \rVert = |s| \, \lVert \mathbf{n} \rVert = |\mathbf{n} \cdot \mathbf{q} - c| / \lVert \mathbf{n} \rVert$ by @prop:length-rules.
:::

The number $|\mathbf{n} \cdot \mathbf{q} - c| / \lVert \mathbf{n} \rVert$ is the [distance from a point to a plane]{.idx}, and $\mathbf{f}$ is the [foot of the perpendicular]{.idx}. The proof shows that $\mathbf{f}$ is the only nearest point: the inequality is an equality only when $\mathbf{f} - \mathbf{x} = \mathbf{0}$.

::: example ex:point-plane-distance (A distance)
For $\mathbf{q} = (1, 1, 1)$ and the plane $2x + 3y + 6z = 6$: $\mathbf{n} \cdot \mathbf{q} = 11$ and $\lVert \mathbf{n} \rVert = \sqrt{4 + 9 + 36} = 7$, so the distance is $|11 - 6| / 7 = \tfrac57$. The foot is
$$ \mathbf{f} = (1, 1, 1) - \tfrac{5}{49}(2, 3, 6) = \left( \tfrac{39}{49}, \tfrac{34}{49}, \tfrac{19}{49} \right) , $$
and indeed $2 \cdot 39 + 3 \cdot 34 + 6 \cdot 19 = 294 = 6 \cdot 49$. The distance from the origin to the same plane is $|0 - 6| / 7 = \tfrac67$.
:::

::: figure fig:point-plane-distance {fig=a1-point-plane-distance width=0.65}
The distance $\tfrac57$ from $\mathbf{q} = (1, 1, 1)$ to the plane $2x + 3y + 6z = 6$. The segment from $\mathbf{q}$ to the foot of the perpendicular is parallel to $\mathbf{n}$. Its length is the length of the shadow of $\mathbf{q} - \mathbf{p}$ on $\mathbf{n}$, for the point $\mathbf{p} = P$ of the plane.
:::

::: lean prop:point-plane-distance
:::

::: pitfall
The numbers in a normal equation are not the coordinates of a point of the plane. The plane $2x + 3y + 6z = 6$ does not contain $(2, 3, 6)$: that vector gives $4 + 9 + 36 = 49$. The coefficients give a direction, the normal vector.
:::

::: pitfall
Do not forget to divide by $\lVert \mathbf{n} \rVert$. The number $|\mathbf{n} \cdot \mathbf{q} - c|$ changes when you multiply the equation by 2, but the distance does not.
:::

::: check chk:lines-and-planes
1. Give a parametric equation of the line through $(1, 0, 2)$ and $(3, 1, 0)$.
2. Is the point $(1, 1, 1)$ on the plane $x - 2y + z = 0$? Give a normal vector of this plane.
3. Find the distance from the origin to the plane $x + 2y + 2z = 9$.
:::
