---
title: Smooth projective plane curves
---

An affine curve is never compact, because it runs off to infinity. The projective plane adds a line at infinity to $\mathbb{C}^2$, and the closure of a curve in it adds finitely many points. This section shows that the result is compact when it has no singular point, and that its components are compact Riemann surfaces. Chapter 2 shows that it is connected. We find two of the running surfaces this way, and close up $y^2 = x^5 - 1$ by a second chart.

## The projective plane

The projective plane $\mathbb{P}^2$ is the [[complex-projective-space]] $\mathbb{C}P^2$ of G5, the space of complex lines through $0$ in $\mathbb{C}^3$. The line through $(x, y, z) \neq 0$ is written $(x : y : z)$, so that $(x : y : z) = (\lambda x : \lambda y : \lambda z)$ for $\lambda \neq 0$. These are the [[homogeneous-coordinates]] of the point. It is a compact Hausdorff space with a countable base, a quotient of the unit sphere $S^5$. It is covered by the three open sets $U_x$, $U_y$ and $U_z$ where one coordinate is not $0$. On $U_z$ the map $(x : y : z) \mapsto (x/z, y/z)$ is a homeomorphism onto $\mathbb{C}^2$, the affine part, and the line $z = 0$ is the line at infinity. In the same way $\mathbb{P}^1$ is the space of lines in $\mathbb{C}^2$. Its point $(t : 1)$ is the number $t$ of @ex:rsurf-sphere, and $(1 : 0)$ is $\infty$.

A homogeneous polynomial $F(x, y, z)$ of degree $d$ satisfies $F(\lambda x, \lambda y, \lambda z) = \lambda^d F(x, y, z)$. So the zero set $C = \{ F = 0 \}$ in $\mathbb{P}^2$ is well defined. Differentiating this identity in $\lambda$ at $\lambda = 1$ gives Euler's identity [@euler1755],
$$ x F_x + y F_y + z F_z = d \, F . $$ {#eq:rsurf-euler}

::: definition def:rsurf-projective-curve (Smooth projective plane curve)
Let $F(x, y, z)$ be a homogeneous polynomial of degree $d \ge 1$, and let $C$ be its zero set in $\mathbb{P}^2$. The set $C$ is a **smooth projective plane curve** if $F_x$, $F_y$ and $F_z$ have no common zero in $\mathbb{C}^3 \setminus \{ 0 \}$.
:::

::: lean def:rsurf-projective-curve
:::

By @eq:rsurf-euler, a common zero of the three partial derivatives is a zero of $F$. So the condition says that $C$ has no singular point.

::: theorem thm:rsurf-projective-curve (Components of smooth projective curves are compact Riemann surfaces) {lean="none: Mathlib has no complex manifold structure on projective space or on a smooth curve in it"}
Let $C$ be a smooth projective plane curve given by $F$ of degree $d$.

1. In the affine coordinates $(x, y)$ of $U_z$, the set $C \cap U_z$ is the zero set of $f(x, y) = F(x, y, 1)$. It is a smooth affine plane curve, or empty if $f$ is constant. The same holds for $U_x$ and $U_y$.
2. The charts of these three affine curves form a holomorphic atlas on $C$, and $C$ is compact. With it each connected component of $C$ is a compact Riemann surface.
:::

::: proof
Part 1. We have $f_x(a, b) = F_x(a, b, 1)$ and $f_y(a, b) = F_y(a, b, 1)$. If $(a, b)$ were a common zero of $f$, $f_x$ and $f_y$, then @eq:rsurf-euler at $(a, b, 1)$ would give $F_z(a, b, 1) = d F(a, b, 1) - a F_x - b F_y = 0$. So $(a : b : 1)$ would be a common zero of the three partial derivatives, which is excluded. So $f$ defines a smooth affine plane curve, unless it is constant.

Part 2. By @thm:rsurf-affine-curve, each chart of the atlas is the restriction of one of the six ratios $x/z$, $y/z$, $y/x$, $z/x$, $x/y$ and $z/y$ to an open set of $C$. Each ratio $u/v$ is holomorphic on $C \cap \{ v \neq 0 \}$. For example, in a chart of $C \cap U_z$ the ratio $y/x$ is the quotient of the holomorphic functions $y/z$ and $x/z$, the second one not $0$. The same holds in the charts of the other two affine parts. So the transition maps, each of which expresses one ratio in terms of another, are holomorphic. The set $C$ is closed in $\mathbb{P}^2$, since its preimage in $\mathbb{C}^3 \setminus \{ 0 \}$ is closed. So it is compact, Hausdorff and has a countable base, and its components are compact Riemann surfaces.
:::

A smooth projective plane curve is in fact connected, so it is a compact Riemann surface. The proof needs more than we have. @exr:rsurf-irreducible shows that $F$ is irreducible, and Chapter 2 builds the surface of an irreducible polynomial and shows that it is connected. For the Fermat curves @exr:rsurf-fermat gives a direct proof.

## The Fermat curves and the Klein quartic

The **Fermat curve** of degree $d \ge 1$ is $x^d + y^d = z^d$, and the **Klein quartic** is $x^3 y + y^3 z + z^3 x = 0$, which Klein studied in 1879 for its large group of symmetries [@klein1879].

::: proposition prop:rsurf-fermat-klein-smooth (The Fermat curves and the Klein quartic are smooth)
The Fermat curves and the Klein quartic are smooth projective plane curves.
:::

::: proof
For the Fermat curve the partial derivatives are $d x^{d-1}$, $d y^{d-1}$ and $-d z^{d-1}$, whose only common zero is $0$. For the Klein quartic $F$ they are
$$ F_x = 3 x^2 y + z^3 , \qquad F_y = x^3 + 3 y^2 z , \qquad F_z = y^3 + 3 z^2 x . $$
Let $(x, y, z)$ be a common zero. If $x = 0$, then $F_x = z^3$ gives $z = 0$, and then $F_z = y^3$ gives $y = 0$. The equations are invariant under the cyclic shift $x \mapsto y \mapsto z \mapsto x$, so $y = 0$ or $z = 0$ leads to $0$ in the same way. If $xyz \neq 0$, then $z^3 = -3 x^2 y$, $x^3 = -3 y^2 z$ and $y^3 = -3 z^2 x$. Multiplying gives $(xyz)^3 = -27 (xyz)^3$, so $28 (xyz)^3 = 0$, a contradiction.
:::

::: lean prop:rsurf-fermat-klein-smooth
:::

Over the field $\mathbb{F}_p$ with $p$ elements the same proof works when $28 \neq 0$, that is, for $p \neq 2, 7$. For $p = 7$ it fails, and the Klein quartic has the singular point $(1 : 2 : 4)$ over $\mathbb{F}_7$: there $F = 98$, $F_x = 70$, $F_y = 49$ and $F_z = 56$, all divisible by $7$. Since $\mathbb{P}^2(\mathbb{F}_p)$ has $p^2 + p + 1$ points, a computer finds such points by search.

::: algorithm alg:rsurf-singular (Points and singular points over a finite field)
1. input: a homogeneous polynomial $F(x, y, z)$ with integer coefficients and a prime $p$.
2. List the points of $\mathbb{P}^2(\mathbb{F}_p)$ once each, as $(a : b : 1)$, $(a : 1 : 0)$ and $(1 : 0 : 0)$ with $a, b \in \mathbb{F}_p$.
3. For each point compute $F$, $F_x$, $F_y$ and $F_z$ modulo $p$.
4. Keep the points with $F = 0$, and among them those where the three partial derivatives vanish.
5. return the number of points of $C$ over $\mathbb{F}_p$ and the list of singular points.
:::

::: lean alg:rsurf-singular
:::

The Go package `continuation` carries out @alg:rsurf-singular. For the Klein quartic it finds $3$, $4$, $6$ and $8$ points over $\mathbb{F}_2$, $\mathbb{F}_3$, $\mathbb{F}_5$ and $\mathbb{F}_7$. It finds no singular point over $\mathbb{F}_2$, $\mathbb{F}_3$ and $\mathbb{F}_5$, and the one singular point $(1 : 2 : 4)$ over $\mathbb{F}_7$. @fig:rsurf-fermat and @fig:rsurf-klein show the real points of the curves in the chart $z = 1$.

::: figure fig:rsurf-fermat {fig=g6-rsurf-fermat width=0.95}
The real points of the Fermat curves in the chart $z = 1$. (a) The cubic $x^3 + y^3 = 1$, which approaches the line $x + y = 0$ at both ends, the direction of its one real point $(1 : -1 : 0)$ at infinity. (b) The quartic $x^4 + y^4 = 1$, a closed oval with no real point at infinity.
:::

::: figure fig:rsurf-klein {fig=g6-rsurf-klein width=0.6}
The real points of the Klein quartic in the chart $z = 1$, the curve $x^3 y + y^3 + x = 0$. It has two branches, one of them through $(0, 0)$. The ends with $y \to 0$ go to its point $(1 : 0 : 0)$ at infinity, and the ends with $|y| \to \infty$ go to $(0 : 1 : 0)$.
:::

## Closing up y² = x⁵ − 1

The closure of $y^2 = x^5 - 1$ in $\mathbb{P}^2$ is $y^2 z^3 = x^5 - z^5$, with the one point $(0 : 1 : 0)$ at infinity. In the chart $y = 1$ near that point the equation is $z^3 = x^5 - z^5$, whose partial derivatives all vanish at $(0, 0)$. So the closure is singular there, and Chapter 8 measures how singular it is. A second chart avoids the problem. Put
$$ u = \frac{1}{x} , \qquad v = \frac{y}{x^3} , \qquad v^2 = \frac{x^5 - 1}{x^6} = u - u^6 . $$ {#eq:rsurf-second-chart}
The curve $v^2 = u - u^6$ is again of the form of @prop:rsurf-hyperelliptic-chart, since $u - u^6$ has the six distinct roots $0$ and the fifth roots of unity. Glue $y^2 = x^5 - 1$ minus the points with $x = 0$ to $v^2 = u - u^6$ minus the points with $u = 0$, by the biholomorphic map $(x, y) \mapsto (1/x, y/x^3)$. Its inverse is $(u, v) \mapsto (1/u, v/u^3)$. The result is $y^2 = x^5 - 1$ with the one point $(u, v) = (0, 0)$ added over $x = \infty$, which matches the swap of the two values of $y$ along a large loop in Section 1.6. It is compact, as the union of the parts $|x| \le 1$ and $|u| \le 1$, which are closed and bounded. It is Hausdorff by @exr:rsurf-infinity. Both curves are connected by @prop:rsurf-hyperelliptic-chart, and a connected surface stays connected without finitely many points. The two pieces overlap, so the result is connected. It has a countable base, as the union of two open sets that have one. So it is a compact Riemann surface, which we keep calling $y^2 = x^5 - 1$.

::: check chk:rsurf-projective-curves
1. Find the points at infinity of the Fermat curve of degree $d$, and of the Klein quartic.
2. Show that the conic $xy = z^2$ is smooth, and that $t \mapsto (t^2 : 1 : t)$, with $\infty \mapsto (1 : 0 : 0)$, is a bijection from $\mathbb{P}^1$ onto it.
3. Count the points of the Fermat cubic $x^3 + y^3 = z^3$ over $\mathbb{F}_2$.
:::
