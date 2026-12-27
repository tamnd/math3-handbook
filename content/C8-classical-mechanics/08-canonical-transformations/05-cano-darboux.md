---
title: Darboux's theorem
---

In a cotangent bundle the natural coordinates are canonical. A symplectic manifold such as a sphere with its area form is given without such coordinates. Do they exist?

## At one point

At a single point the question is linear algebra. By @thm:form-symplectic-basis the space $T_zN$ with the nondegenerate form $\omega_z$ has a [[symplectic-basis|symplectic basis]] $e_1, \dots, e_n, f_1, \dots, f_n$, with
$$ \omega_z(e_i, e_j) = 0 , \qquad \omega_z(f_i, f_j) = 0 , \qquad \omega_z(e_i, f_j) = \delta_{ij} . $$
@alg:form-symplectic-basis computes one. Let a vector have the coordinates $(q, p)$, so $w = \sum(q^ie_i + p_if_i)$. In them $\omega_z = \sum dq^i \wedge dp_i$. In particular a form with constant coefficients on $\mathbb{R}^{2n}$ has linear canonical coordinates. For a form with variable coefficients, a chart that is adapted at $z$ is in general not adapted at the other points near $z$.

## In the plane

::: proposition prop:cano-darboux-planar (Canonical coordinates for an area form)
Let $f$ be a smooth function without zeros on an open set $U \subseteq \mathbb{R}^2$, and let $\sigma = f\,dx \wedge dy$. Let the open rectangle $R = (x_0 - a, x_0 + a) \times (y_0 - b, y_0 + b)$ lie in $U$. Then
$$ X = x , \qquad Y(x, y) = \int_{y_0}^yf(x, s)\,ds $$ {#eq:cano-darboux-planar}
are canonical coordinates on $R$: the map $(X, Y)$ is a diffeomorphism of $R$ onto an open set, and $dX \wedge dY = \sigma$.
:::

::: lean prop:cano-darboux-planar
:::

You prove this in @exr:cano-darboux-planar. The integral stays in $R$, and this is why we take a rectangle. In a general $U$ the vertical segment from $(x, y_0)$ to $(x, y)$ can leave $U$.

::: example ex:cano-darboux-planar (Straight strips of area)
Let $f = 1 + x^2 + y^2$ on the plane and $y_0 = 0$. Then $Y = (1 + x^2)y + \frac13y^3$. In @fig:cano-darboux-planar the curves $Y = \text{const}$ are drawn in the plane of $x$ and $y$. Together with the lines $x = \text{const}$ they cut the plane into cells of the same $\sigma$-area $\frac14$. In the plane of $X$ and $Y$ these cells are equal squares.
:::

::: figure fig:cano-darboux-planar {fig=c8-cano-darboux-planar width=0.95}
Canonical coordinates for $\sigma = (1 + x^2 + y^2)\,dx \wedge dy$. (a) The lines $x = \text{const}$ and the curves $Y = \text{const}$ with the distance $\frac12$ of the values. (b) The same grid in the coordinates $X$ and $Y$. The shaded cell has the $\sigma$-area $\frac14$ in (a) and the usual area $\frac14$ in (b).
:::

::: example ex:cano-sphere (The height on the sphere)
On the unit sphere use the longitude $\varphi$ and the latitude $\beta$, with $\lvert\beta\rvert < \pi/2$. The area form for the outward normal is $\cos\beta\,d\varphi \wedge d\beta$. With $y_0 = 0$ we get $Y = \sin\beta$, the height $z$. So $\sigma = d\varphi \wedge dz$, and the longitude and the height are canonical coordinates away from the poles and from one meridian. They keep areas: the zone between two heights has the area $2\pi$ times the difference of the heights.
:::

## The general theorem

::: theorem thm:cano-darboux (Darboux's theorem) {lean="none: Mathlib does not have the theorem of Darboux, and the book gives only the idea of the proof here"}
Let $\omega$ be a closed nondegenerate $2$-form on a manifold $N$ of dimension $2n$. Then each point of $N$ has a neighborhood with canonical coordinates, that is, a chart with $\omega = \sum_i dq^i \wedge dp_i$.
:::

We state this theorem, as G4 does in @sec:dfm-symplectic, and leave the full proof to G16 (@thm:darb-darboux). Proofs are in [@arnold1989, §43] and [@lee2013, Chapter 22]. The idea of Moser is short. Choose a chart in which the point is $0$ and $\omega$ at $0$ has the standard form $\omega_0 = \sum dq^i \wedge dp_i$, extended with constant coefficients. Join the two forms by $\omega_t = \omega_0 + t(\omega - \omega_0)$. Near $0$ all $\omega_t$ with $0 \le t \le 1$ are nondegenerate. By the Poincaré lemma (@thm:drc-poincare-lemma) $\omega - \omega_0 = d\alpha$, and we can choose $\alpha = 0$ at the point $0$. Let the fields $Z_t$ be given by $i_{Z_t}\omega_t = -\alpha$. The flow of these fields carries $\omega_0$ to $\omega$ near $0$, since the change of $\omega_t$ in $t$ and the change along $Z_t$ cancel. You fill in the steps in @exr:cano-moser.

Both hypotheses on $\omega$ are necessary. If $\omega = \sum dq^i \wedge dp_i$ near each point, then $\omega$ is closed and nondegenerate.

The theorem has a surprising side. A [[riemannian-metric|Riemannian metric]] has a curvature, and in general no chart makes it equal to the flat metric near a point. A symplectic form has no such local invariant. Near a point, all symplectic manifolds of the same dimension look the same. Differences between them can appear only in the large, for example in the total volume.

::: check chk:cano-darboux
1. Find canonical coordinates $(X, Y)$ with $X = r$ for $r\,dr \wedge d\theta$ on $r > 0$, $\lvert\theta\rvert < \pi$. Find others in which $Y = \theta$.
2. Let $\sigma = (1 + y^2)\,dx \wedge dy$. Find $(X, Y)$ by @prop:cano-darboux-planar with $y_0 = 0$.
3. On $\mathbb{R}^4$ let $\sigma = (1 + (q^2)^2)\,dq^1 \wedge dp_1 + dq^2 \wedge dp_2$. Why does @thm:cano-darboux not apply?
:::
