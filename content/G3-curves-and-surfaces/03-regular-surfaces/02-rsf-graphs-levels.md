---
title: Graphs and level sets
---

Checking the three conditions chart by chart is slow. Two theorems give most surfaces of this book at once: a graph is a regular surface, and so is the set where a function takes a regular value. Conversely, every regular surface is a graph near each of its points. This gives a test that shows that a cone is not a regular surface at its vertex.

## Graphs

::: theorem thm:rsf-graph (Graphs are regular surfaces)
Let $U \subseteq \mathbb{R}^2$ be open and let $f \colon U \to \mathbb{R}$ be smooth. Then the graph $\{ (x, y, f(x, y)) : (x, y) \in U \}$ is a regular surface, with the single parametrization $\mathbf{x}(u, v) = (u, v, f(u, v))$.
:::

::: proof
The graph is $V \cap S$ for the open set $V = U \times \mathbb{R}$ of $\mathbb{R}^3$, and $\mathbf{x}$ maps $U$ onto it. The map $\mathbf{x}$ is smooth. The projection $\mathbf{g}(x, y, z) = (x, y)$ is continuous on $V$ and undoes $\mathbf{x}$, so @lem:rsf-continuous-inverse gives condition 2. Finally $\mathbf{x}_u = (1, 0, f_u)$ and $\mathbf{x}_v = (0, 1, f_v)$ are independent, since their first two coordinates are.
:::

::: lean thm:rsf-graph
:::

The same holds for graphs $x = f(y, z)$ and $y = f(x, z)$ over the other coordinate planes. The paraboloid $z = x^2 + y^2$ and the saddle $z = xy$ are regular surfaces with one chart.

## Level sets

::: theorem thm:rsf-level-set (Level sets of regular values)
Let $W \subseteq \mathbb{R}^3$ be open, let $F \colon W \to \mathbb{R}$ be smooth and let $c$ be a [[regular-value|regular value]] of $F$. If the set $S = F^{-1}(c)$ is not empty, it is a regular surface.
:::

::: proof
Let $\mathbf{p} \in S$. Since $c$ is a regular value, $\nabla F(\mathbf{p}) \ne \mathbf{0}$. Suppose that $F_z(\mathbf{p}) \ne 0$; the other cases are the same after a change of the names of the coordinates. Write $\mathbf{p} = (a, b, d)$. The implicit function theorem (@thm:implicit-function) with $n = 3$ and $m = 1$ gives an open set $U \ni (a, b)$ of $\mathbb{R}^2$, an open set $V \ni \mathbf{p}$ of $\mathbb{R}^3$ and a smooth function $\varphi \colon U \to \mathbb{R}$ with
$$ V \cap S = \{ (u, v, \varphi(u, v)) : (u, v) \in U \} . $$
So $V \cap S$ is a graph, and by @thm:rsf-graph the map $(u, v, \varphi(u, v))$ satisfies the three conditions on it. Since $V \cap S$ is open in $S$, this is a chart of $S$ at $\mathbf{p}$.
:::

::: example ex:rsf-quadrics (Ellipsoids and hyperboloids)
For $a, b, c > 0$ the ellipsoid
$$ \frac{x^2}{a^2} + \frac{y^2}{b^2} + \frac{z^2}{c^2} = 1 $$
is $F^{-1}(1)$ for the polynomial $F$ on the left. Its gradient $2(x/a^2, y/b^2, z/c^2)$ is $\mathbf{0}$ only at the origin, where $F = 0$. So $1$ is a regular value, and the ellipsoid is a regular surface. The hyperboloid of one sheet $x^2 + y^2 - z^2 = 1$ and the hyperboloid of two sheets $-x^2 - y^2 + z^2 = 1$ are regular surfaces for the same reason, with the gradient $2(x, y, -z)$ or its negative. @fig:rsf-level-sets shows the three surfaces.
:::

::: figure fig:rsf-level-sets {fig=g3-rsf-level-sets width=1.0}
Three level sets of regular values: the ellipsoid $x^2/4 + y^2 + z^2/0.64 = 1$, the hyperboloid of one sheet $x^2 + y^2 - z^2 = 1$ and the hyperboloid of two sheets $-x^2 - y^2 + z^2 = 1$.
:::

::: example ex:rsf-torus-level (The torus)
Let $0 < r < a$. The [[torus|torus]] of N2 is the set of points at distance $r$ from the circle of radius $a$ about the $z$-axis in the plane $z = 0$. With $\rho = \sqrt{x^2 + y^2}$ it is the level set $F = r^2$ of
$$ F(x, y, z) = (\rho - a)^2 + z^2 , $$
on the open set $W = \{ \rho > 0 \}$, where $F$ is smooth. Its gradient is $2\big( (\rho - a)x/\rho, \ (\rho - a)y/\rho, \ z \big)$. It is $\mathbf{0}$ only where $z = 0$ and $\rho = a$, that is, on the circle itself, where $F = 0 \ne r^2$. So the torus is a regular surface. The torus lies in $W$, since its points have $\rho \ge a - r > 0$.
:::

## Every surface is locally a graph

The converse of @thm:rsf-graph holds near each point.

::: proposition prop:rsf-local-graph (Regular surfaces are locally graphs)
Let $S$ be a regular surface and $\mathbf{p} \in S$. Then there is an open set $V$ of $\mathbb{R}^3$ with $\mathbf{p} \in V$ such that $V \cap S$ is the graph of a smooth function over an open set of a coordinate plane: $z = f(x, y)$, $y = f(x, z)$ or $x = f(y, z)$.
:::

::: proof
Let $\mathbf{x} = (x, y, z) \colon U \to S$ be a chart with $\mathbf{x}(\mathbf{q}) = \mathbf{p}$. The $3 \times 2$ matrix of $d\mathbf{x}_{\mathbf{q}}$ has rank $2$, so some two of its rows form an invertible $2 \times 2$ matrix. Suppose that the rows of $x$ and $y$ do, so that the Jacobian determinant $\partial(x, y)/\partial(u, v)$ is not $0$ at $\mathbf{q}$. Let $\pi(x, y, z) = (x, y)$. By the inverse function theorem (@thm:inverse-function) the map $\pi \circ \mathbf{x}$ is a diffeomorphism of an open set $U_1 \ni \mathbf{q}$ onto an open set $D \ni \pi(\mathbf{p})$ of $\mathbb{R}^2$, with a smooth inverse $\mathbf{h} \colon D \to U_1$ (@rem:inv-ck).

By condition 2, $\mathbf{x}(U_1)$ is open in $S$, so $\mathbf{x}(U_1) = V \cap S$ for an open set $V$ of $\mathbb{R}^3$. For $(x, y) \in D$ the point $\mathbf{x}(\mathbf{h}(x, y))$ lies in $V \cap S$, and its first two coordinates are $(x, y)$. So it is $(x, y, f(x, y))$ with $f = z \circ \mathbf{h}$, which is smooth. Each point of $V \cap S$ is $\mathbf{x}(\mathbf{w})$ for some $\mathbf{w} \in U_1$, and then $\mathbf{w} = \mathbf{h}(\pi(\mathbf{x}(\mathbf{w})))$. So $V \cap S$ is the graph of $f$ over $D$. The other choices of two rows give the other two coordinate planes.
:::

## The cone

The double cone $x^2 + y^2 = z^2$ is the level set $F = 0$ of $F = x^2 + y^2 - z^2$. Its gradient $2(x, y, -z)$ is $\mathbf{0}$ at the vertex, so @thm:rsf-level-set does not apply there. The theorem does not apply, but this does not prove that the cone is not regular. The plane $z = 0$ is the level set $z^2 = 0$, and the gradient $(0, 0, 2z)$ is $\mathbf{0}$ on all of it. The test of @prop:rsf-local-graph settles the question.

::: proposition prop:rsf-cone (The cone is not regular at its vertex)
Let $C = \{ x^2 + y^2 = z^2 \}$. Then $C \setminus \{\mathbf{0}\}$ is a regular surface, but $C$ is not. The one sheet $C_+ = \{ z = \sqrt{x^2 + y^2} \}$ is not a regular surface either.
:::

::: proof
On the open set $\mathbb{R}^3 \setminus \{\mathbf{0}\}$ the gradient of $F$ is never $\mathbf{0}$, so $C \setminus \{\mathbf{0}\}$ is a regular surface by @thm:rsf-level-set.

Suppose that $C$ is a regular surface. By @prop:rsf-local-graph there is an open set $V \ni \mathbf{0}$ such that $V \cap C$ is a graph over one of the coordinate planes. Take $\varepsilon > 0$ with the ball of radius $2\varepsilon$ about $\mathbf{0}$ inside $V$. The points $(\varepsilon, 0, \pm\varepsilon)$ of $C$ lie in $V$ and have the same $x$ and $y$. So $V \cap C$ is not a graph $z = f(x, y)$. The points $(0, \pm\varepsilon, \varepsilon)$ have the same $x$ and $z$, and $(\pm\varepsilon, 0, \varepsilon)$ have the same $y$ and $z$. So $V \cap C$ is no graph at all, a contradiction.

For $C_+$ the same pairs rule out graphs over the $xz$-plane and the $yz$-plane. A graph over the $xy$-plane would be the graph of $\sqrt{x^2 + y^2}$ near $(0, 0)$, since $C_+$ is that graph. This function has no partial derivative in $x$ at $(0, 0)$, since $\lvert x \rvert$ has none at $0$. So it is not smooth, a contradiction.
:::

@fig:rsf-cone shows the two arguments. Gauss gave the vertex of a cone as his example of a point where a surface has no tangent plane [@gauss1827, Article 3].

::: figure fig:rsf-cone {fig=g3-rsf-cone width=1.0}
Left: the double cone $x^2 + y^2 = z^2$. The vertical line through $(\varepsilon, 0, 0)$ meets it twice near the vertex, so near the vertex it is not a graph over the $xy$-plane. Right: its section by the plane $y = 0$, the two lines $z = \pm x$. The points $(\varepsilon, \pm\varepsilon)$ have the same $x$, and the points $(\pm\varepsilon, \varepsilon)$ have the same $z$.
:::

::: check chk:rsf-graphs-levels
1. Is $1$ a regular value of $F = x^2 + y^2$ on $\mathbb{R}^3$? What is the level set?
2. Show that the set $z^3 = x$ is a regular surface in two ways: as a graph and as a level set.
3. For which values of $c$ is the level set $x^2 + y^2 - z^2 = c$ a regular surface by @thm:rsf-level-set?
:::
