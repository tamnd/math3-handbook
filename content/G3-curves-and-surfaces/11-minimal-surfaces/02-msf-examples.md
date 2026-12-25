---
title: Examples
---

This section collects the classical minimal surfaces: the plane, the catenoid, the helicoid, Scherk's surface and Enneper's surface. It proves that the catenoid is the only minimal surface of revolution besides the plane, and it states Catalan's theorem on ruled minimal surfaces.

## The plane

A plane has $N$ constant, so $dN_p = 0$ and $H = 0$ at each point. A connected surface with $k_1 = k_2 = 0$ everywhere is a piece of a plane by @thm:gmap-umbilical. So connected open pieces of planes are the only connected minimal surfaces whose points are all [[planar-point|planar points]].

## The catenoid

The **catenoid** is the surface of revolution of the catenary $r = a\cosh(z/a)$ with $a > 0$ about the $z$-axis. In @ex:ffm-catenoid it has $a = 1$ and the isothermal chart $\mathbf{c}(u, v) = (\cosh v\cos u, \cosh v\sin u, v)$. To see that it is minimal, and that nothing else of this kind is, we compute $H$ for a surface of revolution whose profile is a graph $r = \rho(z)$:
$$ \mathbf{x}(u, z) = \big( \rho(z)\cos u, \ \rho(z)\sin u, \ z \big) , \qquad \rho > 0 . $$ {#eq:msf-revolution}

::: lemma lem:msf-revolution-mean (The mean curvature of a surface of revolution)
The chart @eq:msf-revolution has
$$ H = \frac{\rho\rho'' - 1 - \rho'^2}{2\rho \, (1 + \rho'^2)^{3/2}} $$
for the unit normal $N = (\cos u, \sin u, -\rho')/\sqrt{1 + \rho'^2}$.
:::

::: proof
We have $\mathbf{x}_u = (-\rho\sin u, \rho\cos u, 0)$ and $\mathbf{x}_z = (\rho'\cos u, \rho'\sin u, 1)$. So $E = \rho^2$, $F = 0$, $G = 1 + \rho'^2$, and $\mathbf{x}_u \times \mathbf{x}_z = \rho \, (\cos u, \sin u, -\rho')$ gives $N$. With $w = \sqrt{1 + \rho'^2}$, the second derivatives $\mathbf{x}_{uu} = (-\rho\cos u, -\rho\sin u, 0)$, $\mathbf{x}_{uz} = (-\rho'\sin u, \rho'\cos u, 0)$ and $\mathbf{x}_{zz} = (\rho''\cos u, \rho''\sin u, 0)$ give $e = -\rho/w$, $f = 0$ and $g = \rho''/w$. By @eq:msf-mean,
$$ H = \frac{eG + gE}{2EG} = \frac{-\rho w^2 + \rho''\rho^2}{2 w \rho^2 w^2} = \frac{\rho\rho'' - 1 - \rho'^2}{2\rho w^3} . $$
:::

::: lean lem:msf-revolution-mean
:::

So the graph of revolution is minimal exactly when $\rho\rho'' = 1 + \rho'^2$. The catenary $\rho = a\cosh((z - b)/a)$ solves this equation, since
$$ \rho\rho'' = a\cosh\frac{z - b}{a} \cdot \frac1a \cosh\frac{z - b}{a} = \cosh^2\frac{z - b}{a} = 1 + \sinh^2\frac{z - b}{a} = 1 + \rho'^2 . $$
So the catenoid is minimal. A piece of it is in @fig:msf-catenoid.

::: figure fig:msf-catenoid {fig=g3-msf-catenoid width=1.0}
Left: the catenoid $r = \cosh z$ for $\lvert z \rvert \le 1.2$, with its meridians and parallels. Right: the catenoids $r = a\cosh(z/a)$ through two rings of radius $1$ at the heights $\pm c$, for three values of $c$. For $c$ below the critical value $c^* \approx 0.6627$ there are two catenoids, a wide one and a narrow one; for $c = c^*$ they meet, and for larger $c$ there is none.
:::

::: theorem thm:msf-catenoid (The catenoid) {lean="none: this library has only that the catenoid is minimal, not that a minimal surface of revolution is a plane or a catenoid"}
A connected minimal surface of revolution is a piece of a plane perpendicular to the axis or a piece of a catenoid.
:::

::: proof
Let the profile be a curve $(r(s), z(s))$ of unit speed with $r > 0$, for $s$ in an open interval $I$. Let $J$ be the open set of $s \in I$ with $z'(s) \ne 0$.

**Step 1: the pieces where $z' \ne 0$.** Let $(\alpha, \beta)$ be an interval of $J$. There $z$ is strictly monotone, and the profile is a graph $r = \rho(z)$. By @lem:msf-revolution-mean, $\rho'' = (1 + \rho'^2)/\rho$. At a point $z_0$, put $\rho_0 = \rho(z_0)$, $\rho_1 = \rho'(z_0)$, $a = \rho_0 / \sqrt{1 + \rho_1^2}$ and $b = z_0 - a\operatorname{arsinh}\rho_1$. Then $a\cosh((z - b)/a)$ has the value $\rho_0$ and the slope $\rho_1$ at $z_0$, and it solves the same equation of second order. By @thm:scv-picard-lindelof the two solutions agree on the interval. So the profile is a catenary there, and $\lvert z' \rvert = 1/\cosh((z - b)/a) = a/r$.

**Step 2: $J$ is closed in $I$.** Suppose that $\beta \in I$ is an end of an interval of $J$. On the interval $\lvert z' \rvert = a/r$ by Step 1, and $r$ is bounded near $\beta$. So $\lvert z'(\beta) \rvert = a/r(\beta) > 0$ by continuity, and $\beta \in J$. This is impossible for an end of an interval of the open set $J$.

**Step 3.** The interval $I$ is connected, so $J = I$ or $J = \emptyset$. If $J = \emptyset$, then $z$ is constant, and the surface is a piece of a plane perpendicular to the axis. If $J = I$, then $z$ is monotone on $I$, the profile is one graph over an interval, and Step 1 at one point $z_0$ shows that it is one catenary.
:::

## The helicoid

The **helicoid** is the surface swept by a horizontal line that turns about the $z$-axis at a constant speed while it rises at a constant speed. In @ex:rsf-ruled it is the ruled surface $(v\cos u, v\sin u, cu)$ with $c \ne 0$, and @eq:ffm-family uses the case $c = 1$ in the isothermal chart $\mathbf{h}(u, v) = (\sinh v\sin u, -\sinh v\cos u, u)$. The helicoid is minimal: @exr:msf-helicoid computes $H = 0$ in the ruled chart, and @sec:msf-isothermal gives a second proof. Two turns of it are in @fig:msf-helicoid.

::: figure fig:msf-helicoid {fig=g3-msf-helicoid width=0.55}
The helicoid $(v\cos u, v\sin u, u/4)$ for $0 \le u \le 4\pi$ and $\lvert v \rvert \le 1.2$, with its rulings and two of its helices. Each ruling meets the axis at a right angle.
:::

The helicoid is a [[ruled-surface|ruled surface]], and it is the only ruled minimal surface besides the plane.

::: theorem thm:msf-catalan (Catalan's theorem)
A ruled minimal surface is a piece of a plane or a piece of a helicoid.
:::

We do not prove the theorem. Catalan proved it in 1842 [@catalan1842]; the proof writes $H = 0$ for the chart @eq:rsf-ruled with a unit vector $\mathbf{w}(t)$ and finds that $\mathbf{w}$ turns at a constant speed in a fixed plane.

## Scherk's surface

Scherk looked in 1835 for solutions of @eq:msf-minimal-equation of the form $h(x, y) = f(x) + g(y)$ [@scherk1835]. Then $h_{xy} = 0$, and the equation $(1 + g'^2) f'' + (1 + f'^2) g'' = 0$ separates: $f''/(1 + f'^2) = -g''/(1 + g'^2)$ is constant. The constant $1$ gives $\arctan f' = x$, so $f = -\log\cos x$ and $g = \log\cos y$.

::: definition def:msf-scherk (Scherk's surface)
**Scherk's surface** is the graph of
$$ h(x, y) = \log\frac{\cos y}{\cos x} , \qquad \lvert x \rvert < \frac{\pi}{2} , \quad \lvert y \rvert < \frac{\pi}{2} . $$ {#eq:msf-scherk}
:::

::: lean def:msf-scherk
:::

Here $h_x = \tan x$, $h_y = -\tan y$, $h_{xx} = 1/\cos^2 x$, $h_{yy} = -1/\cos^2 y$ and $h_{xy} = 0$. So the left side of @eq:msf-minimal-equation is
$$ \frac{1 + \tan^2 y}{\cos^2 x} - \frac{1 + \tan^2 x}{\cos^2 y} = \frac{1}{\cos^2 y\cos^2 x} - \frac{1}{\cos^2 x\cos^2 y} = 0 , $$
and the surface is minimal. The height tends to $+\infty$ on the sides $x = \pm\pi/2$ and to $-\infty$ on the sides $y = \pm\pi/2$. The same formula defines a graph over each square of a chessboard where $\cos x\cos y > 0$. These graphs, with the vertical lines over the corners of the squares, form one regular minimal surface that repeats in two directions, as in @fig:msf-scherk.

::: figure fig:msf-scherk {fig=g3-msf-scherk width=1.0}
Left: Scherk's surface @eq:msf-scherk over the square, cut at the heights $\pm 2$. The two diagonals at height $0$ lie on it. Right: the graphs over four squares of the chessboard, which join along vertical lines over the corners.
:::

## Enneper's surface

::: definition def:msf-enneper (Enneper's surface)
**Enneper's surface** is the image of the map
$$ \mathbf{x}(u, v) = \Big( u - \frac{u^3}{3} + uv^2, \ v - \frac{v^3}{3} + vu^2, \ u^2 - v^2 \Big) , \qquad (u, v) \in \mathbb{R}^2 , $$
of @eq:rsf-enneper.
:::

::: lean def:msf-enneper
:::

Its derivatives are $\mathbf{x}_u = (1 - u^2 + v^2, \ 2uv, \ 2u)$ and $\mathbf{x}_v = (2uv, \ 1 - v^2 + u^2, \ -2v)$. A short computation gives $E = G = (1 + u^2 + v^2)^2$ and $F = 0$, so the chart is isothermal. The second derivatives are
$$ \mathbf{x}_{uu} = (-2u, \ 2v, \ 2) , \qquad \mathbf{x}_{vv} = (2u, \ -2v, \ -2) = -\mathbf{x}_{uu} . $$
So $g = -e$, and @eq:msf-mean gives $H = (e + g)/(2E) = 0$. Enneper's surface is minimal, but it is not a regular surface in the sense of @def:rsf-regular-surface. The map is one to one on the disc $u^2 + v^2 < 3$, and outside this disc it meets itself. A part that is one to one and a larger part are in @fig:msf-enneper.

::: figure fig:msf-enneper {fig=g3-msf-enneper width=1.0}
Left: Enneper's surface for $u^2 + v^2 \le 1.5^2$, which is one to one. Right: the part with $u^2 + v^2 \le 2.4^2$, where the surface passes through itself along the two black curves.
:::

::: check chk:msf-examples
1. Why is the cylinder $x^2 + y^2 = 1$ not minimal? Find its $H$.
2. For which $a$ does the catenoid $r = a\cosh(z/a)$ pass through the circle $r = 2$, $z = 0$? Through $r = 2$, $z = 1$?
3. Find $h(x, y) + h(y, x)$ for Scherk's function @eq:msf-scherk.
:::
