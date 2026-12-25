---
title: Geodesics from symmetry
---

The geodesic equation is nonlinear, and most metrics have no formula for its solutions. A symmetry helps in two ways: it gives a quantity that stays constant along each geodesic, or it gives the geodesics themselves.

::: proposition prop:rgeo-killing-clairaut (Conserved quantities)
Let $X$ be a Killing field on $M$ and $\gamma$ a geodesic. Then $\langle X, \gamma' \rangle$ is constant along $\gamma$.
:::

::: proof
By @prop:lcc-killing, $v \mapsto \nabla_v X$ is skew. So
$$ \frac{d}{dt} \langle X, \gamma' \rangle = \langle \nabla_{\gamma'} X, \gamma' \rangle + \langle X, D_t \gamma' \rangle = 0 + 0 . $$
:::

::: example ex:rgeo-revolution (Rotational metrics)
The metric $dr^2 + f(r)^2 d\theta^2$ with $f > 0$ has the Killing field $\partial_\theta$. So a geodesic $(r(t), \theta(t))$ has the constant
$$ c = f(r)^2 \, \theta' . $$ {#eq:rgeo-clairaut}
Let the speed be $1$, and let $\psi$ be the angle from $\partial_r$ to $\gamma'$. Then $f \theta' = \sin \psi$, so $c = f \sin \psi$. This is the relation of Clairaut (@thm:geo-clairaut). The speed gives
$$ r'^2 = 1 - \frac{c^2}{f(r)^2} . $$ {#eq:rgeo-turning}
So the geodesic stays where $f \ge |c|$. Suppose that $f(r) = |c| > 0$ at some time. Then $r' = 0$ there. The first equation of @eq:rgeo-geodesic is $r'' = f f' \theta'^2$ by @eq:lcc-warped-gamma. If $f' \ne 0$, then $r'' \ne 0$, so $r$ has a strict maximum or minimum, and the geodesic turns back. If $f' = 0$, then the circle $r = \text{const}$ is a geodesic with the same velocity, so $\gamma$ is this circle.
:::

The torus of revolution with the radii $2$ and $1$ has $f(r) = 2 + \cos r$, with values from $1$ to $3$. A geodesic of unit speed from the outer equator with the angle $\psi$ to the meridian has $c = 3 \sin \psi$. For $|c| < 1$ it passes through the hole. For $|c| = 1$ it comes closer and closer to the inner equator and never reaches it. For $1 < |c| < 3$ it stays in a band around the outer equator, as @fig:rgeo-clairaut shows. For $|c| = 3$ it is the outer equator.

::: figure fig:rgeo-clairaut {fig=g8-rgeo-clairaut width=1.0}
Geodesics of unit speed on the torus of revolution with the radii $2$ and $1$, from one point of the outer equator, for $c = 0$, $0.8$, $1.5$ and $2.5$. (a) The visible parts on the torus. (b) In the coordinates $\theta$ and $r$. The lines for $c = 0$ and $c = 0.8$ go around the tube. The other two turn back at $r = \pm\frac{2\pi}{3}$ and $r = \pm\frac{\pi}{3}$, where $2 + \cos r = c$.
:::

## Lie groups

Let $G$ be a Lie group with a bi-invariant metric. For $X$ in its Lie algebra $\mathfrak{g}$ let $\exp(tX)$ be the one-parameter subgroup of G4 (@thm:lgp-exponential).

::: proposition prop:rgeo-lie-group (Geodesics of a bi-invariant metric)
The geodesic with $\gamma(0) = g$ and $\gamma'(0) = dL_g X$ is $\gamma(t) = g \exp(tX)$, for all $t \in \mathbb{R}$. So the Riemannian exponential map at $e$ is the exponential map of the group.
:::

::: proof
The curve $\gamma(t) = g \exp(tX)$ is an integral curve of the left-invariant field $X^L$. By @prop:lcc-biinvariant, $\nabla_{X^L} X^L = \frac12 [X^L, X^L] = 0$. So $D_t \gamma' = \nabla_{X^L} X^L = 0$ along $\gamma$.
:::

@exr:rgeo-one-parameter gives a second proof. It uses only that left and right translations are isometries, and no formula for $\nabla$. For a metric that is only left-invariant the proposition is false in general (@exr:rgeo-euler).

::: example ex:rgeo-so3 (Rotations)
The group $\mathrm{SO}(3)$ has the bi-invariant metric with $\langle A, B \rangle = \frac12 \operatorname{tr}(A^\top B)$ on skew matrices. A skew matrix $A$ with $|A| = 1$ is $x \mapsto n \times x$ for a unit vector $n$, and $\exp(tA)$ is the rotation about $n$ by the angle $t$. So the geodesic from $g$ is $g \exp(tA)$: the rotation $g$ after a rotation about a fixed axis with the constant angular speed $1$. It closes after the time $2\pi$. So all geodesics of $\mathrm{SO}(3)$ are closed, and those of unit speed have the period $2\pi$.
:::

::: check chk:rgeo-symmetry
1. Which conserved quantities does a geodesic of $\mathbb{R}^n$ get from the translations and from the rotations?
2. On the torus with the radii $2$ and $1$, a geodesic starts at the outer equator with $\psi = 30^\circ$. Where does it turn back?
3. What are the geodesics of a torus $\mathbb{R}^n/\mathbb{Z}^n$ as a Lie group?
:::
