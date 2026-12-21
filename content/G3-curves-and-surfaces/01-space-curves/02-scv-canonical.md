---
title: The local canonical form
---

How does a curve look near one of its points? The Frenet frame at the point is the natural set of axes for this question, and the Taylor expansion of the curve in these axes answers it. The answer has three parts, one for each coordinate plane of the frame, and the twisted cubic of @fig:scv-twisted-cubic already showed all three.

## The three planes

::: definition def:scv-osculating-plane (The planes of the frame)
Let $\boldsymbol{\beta}$ be a unit speed curve with $\kappa(s) > 0$, and let $\mathbf{T}, \mathbf{N}, \mathbf{B}$ be its frame at $s$. The plane through $\boldsymbol{\beta}(s)$ spanned by $\mathbf{T}$ and $\mathbf{N}$ is the **osculating plane** of the curve at $s$. The plane through $\boldsymbol{\beta}(s)$ spanned by $\mathbf{N}$ and $\mathbf{B}$ is its **normal plane**, and the plane through $\boldsymbol{\beta}(s)$ spanned by $\mathbf{T}$ and $\mathbf{B}$ is its **rectifying plane**.
:::

::: lean def:scv-osculating-plane
:::

So the osculating plane is the set of points $\mathbf{x}$ with $(\mathbf{x} - \boldsymbol{\beta}(s)) \cdot \mathbf{B} = 0$, the normal plane has the normal vector $\mathbf{T}$ and the rectifying plane has the normal vector $\mathbf{N}$. The osculating circle of N2 (@def:osculating-circle) lies in the osculating plane. For a curve in any parameter, @eq:scv-frame-any shows that the osculating plane at $t$ is the plane through $\boldsymbol{\gamma}(t)$ spanned by $\boldsymbol{\gamma}'(t)$ and $\boldsymbol{\gamma}''(t)$, with the normal vector $\boldsymbol{\gamma}' \times \boldsymbol{\gamma}''$.

## The expansion

::: proposition prop:scv-canonical-form (The local canonical form)
Let $\boldsymbol{\beta}$ be a unit speed curve of class $C^3$ with $\kappa(0) > 0$, and write $\kappa, \kappa', \tau$ and $\mathbf{T}, \mathbf{N}, \mathbf{B}$ for their values at $s = 0$. Then
$$ \boldsymbol{\beta}(s) - \boldsymbol{\beta}(0) = \Big(s - \frac{\kappa^2 s^3}{6}\Big)\mathbf{T} + \Big(\frac{\kappa s^2}{2} + \frac{\kappa' s^3}{6}\Big)\mathbf{N} + \frac{\kappa\tau s^3}{6}\,\mathbf{B} + \mathbf{R}(s) , $$ {#eq:scv-canonical}
with $\lVert \mathbf{R}(s) \rVert / |s|^3 \to 0$ as $s \to 0$.
:::

::: proof
Since $\boldsymbol{\beta}$ is of class $C^3$, Taylor's theorem in each coordinate gives $\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0) = s\boldsymbol{\beta}'(0) + \frac{s^2}{2}\boldsymbol{\beta}''(0) + \frac{s^3}{6}\boldsymbol{\beta}'''(0) + \mathbf{R}(s)$ with $\lVert \mathbf{R}(s) \rVert/|s|^3 \to 0$. Here $\boldsymbol{\beta}' = \mathbf{T}$ and $\boldsymbol{\beta}'' = \mathbf{T}' = \kappa\mathbf{N}$. Near $0$ the curvature $\kappa = \lVert \mathbf{T}' \rVert$ is positive and of class $C^1$, so $\mathbf{N} = \mathbf{T}'/\kappa$ is of class $C^1$, and the Frenet equations give
$$ \boldsymbol{\beta}''' = (\kappa\mathbf{N})' = \kappa'\mathbf{N} + \kappa(-\kappa\mathbf{T} + \tau\mathbf{B}) = -\kappa^2\mathbf{T} + \kappa'\mathbf{N} + \kappa\tau\mathbf{B} . $$
We put these three derivatives at $s = 0$ into the expansion and collect the terms along $\mathbf{T}$, $\mathbf{N}$ and $\mathbf{B}$.
:::

Let $x, y, z$ be the coordinates of $\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0)$ in the basis $\mathbf{T}, \mathbf{N}, \mathbf{B}$. Up to terms of higher order, @eq:scv-canonical says
$$ x \approx s , \qquad y \approx \frac{\kappa}{2}s^2 , \qquad z \approx \frac{\kappa\tau}{6}s^3 . $$
These three functions describe the projections of the curve on the three planes of the frame, as in @fig:scv-canonical.

- On the osculating plane, the projection is close to the parabola $y = \kappa x^2/2$. The curve bends toward $\mathbf{N}$, and the osculating circle, with $y = \kappa x^2/2 + O(x^4)$, follows it best.
- On the rectifying plane, the projection is close to the cubic $z = \kappa\tau x^3/6$. If $\tau \ne 0$, it has an inflection at the origin.
- On the normal plane, $y \approx \kappa s^2/2$ and $z \approx \kappa\tau s^3/6$, so $z^2 \approx \frac{2\tau^2}{9\kappa}y^3$. The projection has a cusp, a sharp point, with its tip at the origin and its two branches along $\mathbf{N}$.

::: figure fig:scv-canonical {fig=g3-scv-canonical width=1.0}
The helix $(\cos(s/\sqrt2), \sin(s/\sqrt2), s/\sqrt2)$, with $\kappa = \tau = 1/2$, near $s = 0$ in its Frenet frame there: the projections on the osculating, rectifying and normal planes (solid) and the curves of the canonical form (dashed). The vertical axis of the middle panel and both axes of the right panel are stretched.
:::

In the twisted cubic at $t = 0$ these approximations are exact. There the frame is the standard basis, $s'(0) = 1$, $\kappa = 2$ and $\tau = 3$, and the shadows of @fig:scv-twisted-cubic are $y = x^2 = \frac{\kappa}{2}x^2$, $z = x^3 = \frac{\kappa\tau}{6}x^3$ and $z^2 = y^3 = \frac{2\tau^2}{9\kappa}y^3$.

## Crossing the osculating plane

The coordinate $z$ is the signed distance from $\boldsymbol{\beta}(s)$ to the osculating plane at $\boldsymbol{\beta}(0)$. The expansion compares this plane with all other planes through the point.

::: proposition prop:scv-osculating-contact (The osculating plane has the closest contact)
Let $\boldsymbol{\beta}$ be a unit speed curve of class $C^3$ with $\kappa(0) > 0$, and let $P$ be a plane through $\boldsymbol{\beta}(0)$ with unit normal $\mathbf{u}$. The distance $d(s) = |(\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0)) \cdot \mathbf{u}|$ satisfies $d(s)/s^2 \to 0$ as $s \to 0$ if and only if $P$ is the osculating plane. In that case
$$ (\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0)) \cdot \mathbf{B} = \frac{\kappa\tau}{6}s^3 + o(s^3) , $$
so if $\tau(0) \ne 0$, the curve crosses its osculating plane at $\boldsymbol{\beta}(0)$: it lies on the side of $\tau(0)\mathbf{B}$ for small $s > 0$ and on the other side for small $s < 0$.
:::

::: proof
By @eq:scv-canonical, $(\boldsymbol{\beta}(s) - \boldsymbol{\beta}(0)) \cdot \mathbf{u} = s(\mathbf{T} \cdot \mathbf{u}) + \frac{\kappa}{2}s^2(\mathbf{N} \cdot \mathbf{u}) + O(s^3)$. Divided by $s^2$, this tends to $0$ if and only if $\mathbf{T} \cdot \mathbf{u} = 0$ and $\kappa\,\mathbf{N} \cdot \mathbf{u} = 0$. Since $\kappa > 0$, that means $\mathbf{u} = \pm\mathbf{B}$, so $P$ is the osculating plane. For $\mathbf{u} = \mathbf{B}$ the expansion gives the formula, and its main term $\kappa\tau s^3/6$ has the sign of $\tau s$.
:::

So a tangent line touches the curve to first order. Every plane through the tangent line touches it to second order on one side, and only the osculating plane touches it to second order and cuts through it. @fig:scv-osculating-cross shows a helix passing through its osculating plane. A curve with $\tau = 0$ near a point stays in its osculating plane there, by @prop:cur-torsion-zero-planar.

::: figure fig:scv-osculating-cross {fig=g3-scv-osculating-cross width=0.6}
The helix $(\cos t, \sin t, t/2)$ and its osculating plane at $(1, 0, 0)$. The curve comes from the side of $-\mathbf{B}$ (dashed, behind the plane), touches the plane along $\mathbf{T}$ and leaves on the side of $\mathbf{B}$, since $\tau > 0$.
:::

The sign of the torsion now has a picture. If $\tau > 0$, the curve passes through its osculating plane in the direction of $\mathbf{B}$, so it climbs like a common screw. If $\tau < 0$ it passes the other way.

::: check chk:scv-canonical
1. Find the equation of the normal plane and of the osculating plane of the helix $(\cos t, \sin t, t)$ at $t = 0$.
2. A curve has $\tau(0) < 0$. On which side of its osculating plane at $\boldsymbol{\beta}(0)$ does $\boldsymbol{\beta}(s)$ lie for small $s > 0$?
3. Use @eq:scv-canonical to show that the distance from $\boldsymbol{\beta}(s)$ to the tangent line at $\boldsymbol{\beta}(0)$ is $\frac{\kappa}{2}s^2 + O(s^3)$.
:::
