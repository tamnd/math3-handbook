---
title: Normal curvature
---

A curve on a surface bends for two reasons. It may bend inside the surface, as a circle of latitude bends on the sphere, and it bends because the surface itself bends in space. The second reason gives the normal curvature, and it depends on the tangent direction of the curve and on nothing else.

## The normal curvature of a curve

In this chapter $\mathbf{N}$ is the normal of the surface, so we write $\mathbf{n}$ for the principal normal of a curve, the vector called $\mathbf{N}$ in the Frenet frame of Chapter 1. Let $\boldsymbol{\alpha}$ be a curve on $S$, parametrized by arc length, with $\boldsymbol{\alpha}(0) = \mathbf{p}$ and the unit tangent $\mathbf{T} = \boldsymbol{\alpha}'(0)$. Where its [[curvature|curvature]] $\kappa$ is not zero, $\boldsymbol{\alpha}'' = \kappa\,\mathbf{n}$.

::: definition def:gmap-normal-curvature (Normal curvature)
The **normal curvature** of $\boldsymbol{\alpha}$ at $\mathbf{p}$ is the component of its acceleration along the normal of the surface,
$$ k_n = \langle \boldsymbol{\alpha}''(0), \mathbf{N}(\mathbf{p}) \rangle = \kappa \cos\theta , $$ {#eq:gmap-kn}
where $\theta$ is the angle between $\mathbf{n}$ and $\mathbf{N}(\mathbf{p})$. When $\kappa = 0$ we have $k_n = 0$.
:::

::: lean def:gmap-normal-curvature
:::

The normal curvature is the curvature of the curve seen from the side, in the direction of $\mathbf{T}$: its acceleration is projected onto the line of $\mathbf{N}$. The remaining part of $\boldsymbol{\alpha}''$ lies in the tangent plane, and Chapter 8 studies it as the geodesic curvature. Like $\mathbf{N}$, the number $k_n$ changes sign with the orientation.

## Meusnier's theorem

The tangent $\boldsymbol{\alpha}'(s)$ is orthogonal to $\mathbf{N}(\boldsymbol{\alpha}(s))$ for each $s$. The derivative of $\langle \boldsymbol{\alpha}', \mathbf{N} \circ \boldsymbol{\alpha} \rangle = 0$ at $s = 0$ is $\langle \boldsymbol{\alpha}'', \mathbf{N} \rangle + \langle \mathbf{T}, d\mathbf{N}_{\mathbf{p}}(\mathbf{T}) \rangle = 0$, so
$$ k_n = -\langle d\mathbf{N}_{\mathbf{p}}(\mathbf{T}), \mathbf{T} \rangle = II_{\mathbf{p}}(\mathbf{T}) . $$ {#eq:gmap-kn-second}
The right side depends only on $\mathbf{T}$. This is the first half of the next theorem, which @fig:gmap-meusnier shows.

::: theorem thm:gmap-meusnier (Meusnier)
All curves on $S$ through $\mathbf{p}$ with the same unit tangent $\mathbf{T}$ have the same normal curvature $II_{\mathbf{p}}(\mathbf{T})$. If $k_n = II_{\mathbf{p}}(\mathbf{T}) \ne 0$, the osculating circles at $\mathbf{p}$ of all these curves with $\kappa \ne 0$ lie on the sphere with the centre $\mathbf{p} + \mathbf{N}(\mathbf{p})/k_n$ and the radius $1/\lvert k_n \rvert$.
:::

::: proof
The first statement is @eq:gmap-kn-second. For the second, let $\boldsymbol{\alpha}$ be such a curve with $\kappa \ne 0$, and let $\mathbf{c} = \mathbf{p} + \mathbf{n}/\kappa$ be the centre of its [[osculating-circle|osculating circle]]. The circle has the radius $\rho = 1/\kappa$ and lies in the plane through $\mathbf{p}$ spanned by $\mathbf{T}$ and $\mathbf{n}$. Let $\mathbf{o} = \mathbf{p} + \mathbf{N}/k_n$ and $R = 1/\lvert k_n \rvert$. The vector $\mathbf{o} - \mathbf{c} = \mathbf{N}/k_n - \mathbf{n}/\kappa$ is orthogonal to $\mathbf{T}$, and by @eq:gmap-kn,
$$ \langle \mathbf{o} - \mathbf{c}, \mathbf{n} \rangle = \frac{\cos\theta}{k_n} - \frac{1}{\kappa} = 0 . $$
So $\mathbf{o} - \mathbf{c}$ is orthogonal to the plane of the circle. Each point $\mathbf{q}$ of the circle has $\lVert \mathbf{q} - \mathbf{o} \rVert^2 = \rho^2 + \lVert \mathbf{c} - \mathbf{o} \rVert^2$, and
$$ \lVert \mathbf{c} - \mathbf{o} \rVert^2 = \frac{1}{\kappa^2} - \frac{2\cos\theta}{\kappa k_n} + \frac{1}{k_n^2} = \frac{1}{k_n^2} - \frac{1}{\kappa^2} , $$
again by $\cos\theta = k_n/\kappa$. So $\lVert \mathbf{q} - \mathbf{o} \rVert^2 = R^2$.
:::

::: lean thm:gmap-meusnier
:::

The sphere of the theorem is the Meusnier sphere at $\mathbf{p}$ in the direction $\mathbf{T}$. Both parts of the statement are often called **Meusnier's theorem**. The radius of curvature $1/\kappa = \cos\theta / k_n$ of a curve is largest when $\theta = 0$, that is when its osculating plane contains $\mathbf{N}$. A plane that tilts away from $\mathbf{N}$ by the angle $\theta$ cuts the surface in a curve that is more curved, by the factor $1/\cos\theta$.

::: figure fig:gmap-meusnier {fig=g3-gmap-meusnier width=1.0}
Meusnier's theorem on the paraboloid $z = x^2/2 + y^2/5$ at its lowest point $\mathbf{p}$, in the direction $\mathbf{T} = (1, 0, 0)$, where $k_n = 1$. Left: the sections by the planes through the tangent line at the angles $0^\circ$, $35^\circ$ and $60^\circ$ from $\mathbf{N}$, and their osculating circles (dashed), on the sphere of radius $1$ about $\mathbf{p} + \mathbf{N}$. Right: the view along $\mathbf{T}$, where the circles are chords of a great circle of the sphere.
:::

## Normal sections

The curve with $\theta = 0$ is the one cut out by the plane that contains $\mathbf{N}$. For each unit $\mathbf{T} \in T_{\mathbf{p}}S$, the plane through $\mathbf{p}$ spanned by $\mathbf{T}$ and $\mathbf{N}(\mathbf{p})$ is the [normal plane]{.idx} in the direction $\mathbf{T}$, and its curve on $S$ is the [normal section]{.idx}.

::: proposition prop:gmap-normal-sections (Normal sections)
Near $\mathbf{p}$, the normal plane in the direction $\mathbf{T}$ meets $S$ in a regular curve through $\mathbf{p}$ with the tangent $\mathbf{T}$. Its curvature at $\mathbf{p}$ is $\lvert II_{\mathbf{p}}(\mathbf{T}) \rvert$, and when $II_{\mathbf{p}}(\mathbf{T}) \ne 0$ the curve bends toward $\mathbf{N}$ if $II_{\mathbf{p}}(\mathbf{T}) > 0$ and away from $\mathbf{N}$ if $II_{\mathbf{p}}(\mathbf{T}) < 0$.
:::

::: proof
Use the coordinates of @prop:gmap-height, with $S$ the graph of $h$ near $\mathbf{p} = \mathbf{0}$, and write $\mathbf{T} = (\cos\phi, \sin\phi, 0)$. The normal plane is the set of points $(t\cos\phi, t\sin\phi, z)$. A point of the graph lies in it exactly when it is
$$ \boldsymbol{\beta}(t) = \big( t\cos\phi, \ t\sin\phi, \ h(t\cos\phi, t\sin\phi) \big) , $$
for $t$ near $0$, and $\boldsymbol{\beta}$ is a regular curve. At $t = 0$ it has $\boldsymbol{\beta}'(0) = \mathbf{T}$, a unit vector, and $\boldsymbol{\beta}''(0) = (0, 0, II_{\mathbf{p}}(\mathbf{T}))$ by @eq:gmap-height. So $\boldsymbol{\beta}''(0) \times \boldsymbol{\beta}'(0)$ has the length $\lvert II_{\mathbf{p}}(\mathbf{T}) \rvert$, which is the curvature at $t = 0$ (@thm:scv-any-parameter). The acceleration points along $+\mathbf{N}$ or $-\mathbf{N}$ according to the sign of $II_{\mathbf{p}}(\mathbf{T})$.
:::

@fig:gmap-normal-sections shows the normal sections of the saddle $z = (x^2 - y^2)/2$ at the origin. There $II(\cos\phi, \sin\phi, 0) = \cos^2\phi - \sin^2\phi = \cos 2\phi$, so the sections bend up for $\lvert\phi\rvert < 45^\circ$, are straight to second order at $45^\circ$, and bend down beyond.

::: figure fig:gmap-normal-sections {fig=g3-gmap-normal-sections width=1.0}
Left: the normal sections of the saddle $z = (x^2 - y^2)/2$ at the origin, in the directions at $0^\circ$, $30^\circ$, $45^\circ$, $60^\circ$ and $90^\circ$ from the $x$-axis. Right: each section drawn in its own plane, the parabola $z = \cos(2\phi)\,t^2/2$ with the curvature $\lvert\cos 2\phi\rvert$ at the vertex.
:::

So the second fundamental form at $\mathbf{p}$ is known once we know the curvatures of the normal sections, with their signs. The next section asks for which directions they are largest and smallest.

::: check chk:gmap-normal-curvature
1. On the cylinder $x^2 + y^2 = r^2$ with the outward normal, find the normal curvature of the helix $t \mapsto (r\cos t, r\sin t, ct)$.
2. A curve on the unit sphere has $\kappa = 2$ at a point. At which angle does its osculating plane meet the normal of the sphere?
:::
