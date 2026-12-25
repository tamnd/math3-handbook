---
title: Two fixed centers
---

A point in a plane is attracted by two fixed centers. Its angular momentum is not constant, but the problem is solved by integrals all the same. The right coordinates are ellipses and hyperbolas with the centers as their foci [@arnold1989, §47], [@jacobi1866, Lecture 29].

## Elliptic coordinates

::: definition def:hjac-elliptic-coordinates (Elliptic coordinates)
Let $c > 0$. The **elliptic coordinates** $(\xi, \eta)$ of a point in the plane, with $\xi > 0$ and $\eta$ modulo $2\pi$, are given by
$$ x = c\cosh\xi\cos\eta , \qquad y = c\sinh\xi\sin\eta . $$ {#eq:hjac-elliptic}
:::

::: lean def:hjac-elliptic-coordinates
:::

The curves $\xi = \text{const}$ are the ellipses with the foci $(\pm c, 0)$, and the curves $\eta = \text{const}$ are arcs of hyperbolas with the same foci. Let $r_1$ and $r_2$ be the distances from $(-c, 0)$ and from $(c, 0)$. Then
$$ r_1 = c(\cosh\xi + \cos\eta) , \qquad r_2 = c(\cosh\xi - \cos\eta) , $$ {#eq:hjac-elliptic-distances}
as one checks by squaring. The formulas @eq:hjac-elliptic map $\xi > 0$ one to one onto the plane without the segment between the centers. At $\xi = 0$ they fail: $\eta$ and $-\eta$ give the same point of the segment.

## The separation

Let the mass be $1$, and let $k_1, k_2 > 0$ be the strengths of the centers $(-c, 0)$ and $(c, 0)$.

::: proposition prop:hjac-two-centers (Two fixed centers)
Let $H = \frac12(p_x^2 + p_y^2) - k_1/r_1 - k_2/r_2$.

1. In elliptic coordinates, away from the segment between the centers,
$$ H = \frac{p_\xi^2 + p_\eta^2 - 2c(k_1 + k_2)\cosh\xi + 2c(k_1 - k_2)\cos\eta}{2c^2(\cosh^2\xi - \cos^2\eta)} . $$ {#eq:hjac-two-centers-h}
2. The Hamilton-Jacobi equation separates. With the parameters $E$ and $F$ the momenta are
$$ \tfrac12p_\xi^2 = Ec^2\cosh^2\xi + c(k_1 + k_2)\cosh\xi - F , \qquad \tfrac12p_\eta^2 = F - c(k_1 - k_2)\cos\eta - Ec^2\cos^2\eta . $$ {#eq:hjac-two-centers-momenta}
3. The parameter $F$ is the value of the function
$$ F = \tfrac12\bigl( (xp_y - yp_x)^2 + c^2p_x^2 \bigr) + cx\Bigl( \frac{k_1}{r_1} - \frac{k_2}{r_2} \Bigr) , $$ {#eq:hjac-two-centers-f}
which is constant along every motion that does not hit a center.
:::

::: lean prop:hjac-two-centers
:::

You prove this in @exr:hjac-two-centers with case 2 of @prop:hjac-separation. Formula @eq:hjac-two-centers-f is smooth on the segment too, away from its ends. So $F$ stays constant when the point crosses the segment.

## The regions of the motion

Both right sides in @eq:hjac-two-centers-momenta must be at least $0$. So confocal ellipses and hyperbolas bound the region of the motion. Let $E < 0$. The first right side is a quadratic polynomial in $\cosh\xi$ with the leading coefficient $Ec^2 < 0$. So $\cosh\xi$ stays bounded, and no motion goes to infinity.

::: example ex:hjac-two-centers (Two orbits)
Let $c = 1$, $k_1 = 0.2$ and $k_2 = 1$. @fig:hjac-two-centers shows two motions.

(a) Start at $(2, 0)$ with the velocity $(0.4, 0.8)$. Then $E = -2/3$ and $F = -0.506667$. By @eq:hjac-two-centers-momenta, $\cosh\xi \le 2.152996$ and $\cos\eta \ge 0.458301$. So the body stays inside an ellipse and on one side of a branch of a hyperbola.

(b) Start at $(2.2, 0)$ with the velocity $(0, 1.1)$. Then $E = -0.290833$ and $F = 1.232367$. The right side for $\eta$ is always positive, and $1.926074 \le \cosh\xi \le 2.2$. The body goes round both centers between two confocal ellipses.

Along the Runge-Kutta solutions, up to $t = 20$ and $t = 40$, the computed values of $E$ and $F$ stay constant up to $10^{-8}$.
:::

::: figure fig:hjac-two-centers {fig=c8-hjac-two-centers width=1.0}
Two motions around the centers $(\pm1, 0)$ with the strengths $0.2$ and $1$. (a) The motion stays inside the ellipse and to the right of the hyperbola (both dashed). (b) The motion stays between two confocal ellipses (dashed).
:::

## Parabolic coordinates

If one focus goes to infinity, the ellipses and hyperbolas become parabolas. The coordinates are
$$ x = \tfrac12(\sigma^2 - \tau^2) , \qquad y = \sigma\tau , \qquad r = \tfrac12(\sigma^2 + \tau^2) . $$ {#eq:hjac-parabolic}
In them the Kepler problem in a uniform field, $U = -k/r + bx$, separates (@exr:hjac-parabolic). @fig:hjac-parabolic shows an orbit. The field changes the ellipse from turn to turn, but the body stays inside two parabolas with the focus $0$.

::: figure fig:hjac-parabolic {fig=c8-hjac-parabolic width=0.6}
A unit mass with $k = 1$ and $b = 0.03$, from $(1, 0)$ with the velocity $(0.2, 1.05)$, up to $t = 25$. The thin curves are parabolas $\sigma = \text{const}$ and $\tau = \text{const}$. The dashed ones, $\sigma = 1.444627$ and $\tau = 1.770447$, bound the region of the motion.
:::

::: check chk:hjac-two-centers
1. Find $F$ for a point at rest at $(0, y)$ with $k_1 = k_2$, and for a point that moves along the $x$-axis with $x > c$.
2. What are @eq:hjac-two-centers-h and @eq:hjac-two-centers-f for $k_1 = k_2 = 0$?
3. In @ex:hjac-two-centers (b), why can the body not cross the segment between the centers?
:::
