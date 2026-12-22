---
title: The derivative of a vector field
---

A vector field on $\mathbb{R}^n$ is differentiated one component at a time. On a manifold two things go wrong. The first is visible on a surface in $\mathbb{R}^3$, and the second appears in any chart.

## The derivative leaves the tangent plane

Let $c(t) = (\sin\varphi \cos t, \sin\varphi \sin t, \cos\varphi)$ be the circle on the unit sphere at the angle $\varphi$ from the north pole. The unit field $X(t) = (-\sin t, \cos t, 0)$ points east along it. Its derivative in $\mathbb{R}^3$ is
$$ X'(t) = (-\cos t, -\sin t, 0) , $$
which points straight at the axis. A tangent vector at $c(t)$ is orthogonal to $c(t)$, but $\langle X', c \rangle = -\sin\varphi$. The part of $X'$ along $c$ is $-\sin\varphi \, c$, so the tangent part is
$$ X' + \sin\varphi \, c = \cos\varphi \, (-\cos\varphi \cos t, \, -\cos\varphi \sin t, \, \sin\varphi) . $$ {#eq:lcc-opening}
The vector in brackets is the unit vector that points north. So the tangent part has length $\cos\varphi$. At $\varphi = 60^\circ$ this is $0.5$, as in @fig:lcc-opening. On the equator it is $0$: there $X$ turns only with the sphere, and not inside it. For surfaces in $\mathbb{R}^3$, G3 took this tangent part as the derivative (@def:geo-covariant-derivative).

## The derivatives of the components are no vector

Without an outer space, you could try to differentiate the components in a chart. Take the constant field $\partial_x$ on the plane. In the chart $(x, y)$ its components are $1$ and $0$, and their derivatives vanish. In polar coordinates
$$ \partial_x = \cos\theta \, \partial_r - \frac{\sin\theta}{r} \, \partial_\theta , $$
and the components are not constant. One chart says that the field does not change, and the other says that it does.

The general computation shows the reason. Let $x$ and $y$ be two charts, and let $X = X^i \partial_i$ in the chart $x$. Here $\partial_i$ is short for $\partial/\partial x^i$. A repeated index that stands once above and once below is summed, and this holds for the rest of the book. In the chart $y$ the components are $\tilde{X}^a = \frac{\partial y^a}{\partial x^i} X^i$. Their derivatives are
$$ \frac{\partial \tilde{X}^a}{\partial x^j} = \frac{\partial y^a}{\partial x^i} \, \frac{\partial X^i}{\partial x^j} + \frac{\partial^2 y^a}{\partial x^j \, \partial x^i} \, X^i . $$ {#eq:lcc-second-derivatives}
The first term is the rule for a vector. The second term is there as soon as the charts are not related by an affine map. A derivative that does not depend on the chart needs a correction term, and the corrections in two charts must differ by exactly these second derivatives.

## Which rules should a derivative obey?

G4 has a derivative of vector fields that needs no metric, the Lie derivative $\mathcal{L}_X Y = [X, Y]$. It does not answer our question. Let $f$ be a function. Then
$$ [fX, Y] = f[X, Y] - (Yf) X . $$
So the value of $[X, Y]$ at $p$ depends on the derivatives of $X$, and not only on the vector $X_p$. It makes no sense to ask how $Y$ changes in the direction of one vector.

For the derivative $\nabla_X Y$ of $Y$ along $X$ we therefore ask for two rules:

1. at $p$ it depends on $X$ only through the vector $X_p$, and it is linear in it;
2. it is linear in $Y$ over $\mathbb{R}$, and $\nabla_X(fY) = (Xf) Y + f \, \nabla_X Y$.

The tangent part of the derivative in $\mathbb{R}^3$ has both properties. So do many other operators. On $\mathbb{R}^2$ take a constant vector $a$, and let $\nabla_X Y$ be the ordinary derivative of $Y$ along $X$ plus $\langle a, X \rangle Y$. Both rules hold for each $a$. So the rules do not choose one derivative. The next sections study all of them at once, and in Section 2.7 the metric makes the choice.

::: pitfall pit:lcc-zero-components
"The components of $Y$ are constant in my chart, so $Y$ does not change." This statement is about the chart. By @eq:lcc-second-derivatives another chart can say the opposite. On the sphere no nonzero field near a point has the derivative $0$ in all directions, whatever the chart (Section 2.5).
:::

::: check chk:lcc-opening
1. For which circles $\varphi = \text{const}$ on the unit sphere has the tangent part of $X'$ in @eq:lcc-opening the length $1/\sqrt{2}$?
2. Compute $\partial_y$ on the plane in polar coordinates, and check that its components are not constant.
3. Let $X = \partial_x$ and $Y = \partial_y$ on $\mathbb{R}^2$. Find a function $f$ with $f = 1$ at the origin and $[fX, Y] \ne f[X, Y]$ there.
:::
