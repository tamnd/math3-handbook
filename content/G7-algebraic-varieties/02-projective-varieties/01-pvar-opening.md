---
title: One conic
---

## Three planes and one cone

Take real numbers first, so that we can draw. The cone $K$ with the equation $x^2 + y^2 = z^2$ is a union of straight lines through $0$: if $(x, y, z)$ satisfies the equation, so does $(\lambda x, \lambda y, \lambda z)$ for every $\lambda$. Cut it with three planes.

- The plane $z = 1$ gives the circle $x^2 + y^2 = 1$.
- The plane $y = 1$ gives the hyperbola $z^2 - x^2 = 1$.
- The plane $z = y + 1$ is parallel to the line of $K$ through $(0, 1, 1)$. There $x^2 = z^2 - y^2 = (z - y)(z + y) = 2y + 1$, which is a parabola in the coordinates $x$ and $y$.

Now join each point of a curve to $0$. We get a line of the cone.

::: proposition prop:pvar-three-views (Three views of one cone) {lean="none: the bijections from the circle, the parabola and the hyperbola onto the lines of the real cone are a computation in R^3 that Mathlib does not state"}
Let $\mathcal{L}$ be the set of the lines through $0$ on the real cone $x^2 + y^2 = z^2$.

1. Joining a point to $0$ is a bijection from the circle to $\mathcal{L}$.
2. It is a bijection from the parabola to $\mathcal{L}$ without one line, the line through $(0, 1, 1)$.
3. It is a bijection from the hyperbola to $\mathcal{L}$ without two lines, those through $(1, 0, 1)$ and $(-1, 0, 1)$.
:::

::: proof
Let $E$ be one of the three planes, with the equation $\ell(x, y, z) = 1$, where $\ell$ is the linear form $z$, $z - y$ or $y$. A line through $0$ and $v \ne 0$ meets $E$ in the points $\lambda v$ with $\lambda\ell(v) = 1$. This is one point when $\ell(v) \ne 0$, and there is none when $\ell(v) = 0$. So we must find the lines of $K$ with $\ell = 0$. If $z = 0$, then $x^2 + y^2 = 0$, so $x = y = 0$ and there is no such line. If $z = y$, then $x^2 = 0$, and the line is the one through $(0, 1, 1)$. If $y = 0$, then $x^2 = z^2$, which gives the lines through $(1, 0, 1)$ and $(-1, 0, 1)$.
:::

We can even write the map from the parabola to the circle. The point of the parabola with first coordinate $x$ has $y = (x^2 - 1)/2$ and $z = y + 1 = (x^2 + 1)/2$. Divide by $z$ to reach the plane $z = 1$:
$$ x \longmapsto \left( \frac{2x}{x^2 + 1}, \, \frac{x^2 - 1}{x^2 + 1} \right) . $$ {#eq:pvar-circle}
When $x$ grows without bound in either direction, this point tends to $(0, 1)$, the missing point. The two ends of the parabola are its two sides.

## Parallel lines that meet

The same change of view helps with lines. Two different lines in a plane meet in one point, unless they are parallel. Put the plane at the height $z = 1$ in space, and join each line to $0$. A line becomes a plane through $0$, and two different planes through $0$ always meet in a line (@fig:pvar-parallel).

::: figure fig:pvar-parallel {fig=g7-pvar-parallel width=0.75}
The lines $y = 0$ and $y = 1$ in the plane $z = 1$, and the planes that join them to $0$. The two planes meet in the dashed line, which is horizontal and does not meet the plane $z = 1$. This dashed line is the common point at infinity of the two parallel lines.
:::

::: example ex:pvar-parallel (Where parallel lines meet)
The lines $y = mx + b$ and $y = mx + c$ with $b \ne c$ span the planes $y = mx + bz$ and $y = mx + cz$ through $0$. Subtract: $(b - c)z = 0$, so $z = 0$ and $y = mx$. The planes meet in the line through $(1, m, 0)$. It depends on the slope $m$ and not on $b$ and $c$. So all lines with one slope share one point at infinity, and lines with different slopes have different points at infinity.
:::

A horizontal line through $0$ is a point that the plane $z = 1$ does not show. If we add these points to the plane, two different lines always meet in exactly one point. The parabola and the hyperbola close up to the same curve as the circle.

A real picture hides points. The cone $K$ has no real line with $z = 0$, but over $\mathbb{C}$ it has two, the lines through $(1, i, 0)$ and $(1, -i, 0)$. So over $\mathbb{C}$ each of the circle and the hyperbola misses two points, and the parabola misses one. The number of missing points is the number of zeros of a quadratic equation, and the parabola is the case of a double zero.

::: check chk:pvar-opening
1. Which point of the circle does @eq:pvar-circle give for $x = 0$, and which for $x = 1$?
2. Find the point at infinity of the line $2x + 3y = 5$, as a line through $0$ in space.
3. Which plane $\ell = 1$ of @prop:pvar-three-views gives the circle, and which lines of the cone does it miss over $\mathbb{C}$?
:::
