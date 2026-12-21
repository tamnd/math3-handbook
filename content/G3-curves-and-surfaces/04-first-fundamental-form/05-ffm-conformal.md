---
title: Conformal and equiareal maps
---

A map of the Earth on a flat sheet cannot keep all lengths, as Chapter 7 proves. It can keep angles, and then the shapes of small figures are right. It can keep areas instead, and then the sizes of countries are right. This section studies both kinds of maps and shows that a map with both properties keeps lengths.

## Conformal maps

::: definition def:ffm-conformal (Conformal map)
Let $V \subseteq S$ be open. A local diffeomorphism $\boldsymbol{\varphi} \colon V \to \bar S$ is **conformal** if there is a smooth function $\lambda > 0$ on $V$ such that
$$ \langle d\boldsymbol{\varphi}_{\mathbf{p}}(\mathbf{w}_1), \, d\boldsymbol{\varphi}_{\mathbf{p}}(\mathbf{w}_2) \rangle = \lambda(\mathbf{p})^2 \, \langle \mathbf{w}_1, \mathbf{w}_2 \rangle $$ {#eq:ffm-conformal}
for all $\mathbf{p} \in V$ and $\mathbf{w}_1, \mathbf{w}_2 \in T_{\mathbf{p}}S$. The number $\lambda(\mathbf{p})$ is the [scale factor]{.idx} at $\mathbf{p}$.
:::

::: lean def:ffm-conformal
:::

At each point a conformal map stretches all tangent vectors by the same factor $\lambda$. The factor $\lambda^2$ cancels in @eq:ffm-angle, so a conformal map keeps the angles of curves. Conversely, a linear map of planes that keeps all angles is a multiple of a linear isometry (@exr:ffm-angle-linear). So the conformal maps are the local diffeomorphisms that keep angles. A local isometry is conformal with $\lambda = 1$.

::: theorem thm:ffm-conformal-criterion (Conformal maps in charts)
Let $\mathbf{x} \colon U \to S$ and $\bar{\mathbf{x}} \colon U \to \bar S$ be parametrizations, and let $\mu > 0$ be a smooth function on $U$ with
$$ \bar E = \mu^2 E , \qquad \bar F = \mu^2 F , \qquad \bar G = \mu^2 G . $$
Then $\boldsymbol{\varphi} = \bar{\mathbf{x}} \circ \mathbf{x}^{-1}$ is conformal with $\lambda = \mu \circ \mathbf{x}^{-1}$.
:::

::: proof
The proof of @thm:ffm-isometry-criterion gives $\lVert d\boldsymbol{\varphi}(\mathbf{w}) \rVert^2 = \bar E a^2 + 2\bar F ab + \bar G b^2 = \mu^2 \lVert \mathbf{w} \rVert^2$ for $\mathbf{w} = a\,\mathbf{x}_u + b\,\mathbf{x}_v$. Polarization turns this into @eq:ffm-conformal.
:::

## Stereographic and Mercator projections

::: proposition prop:ffm-stereographic-conformal (Stereographic projection is conformal)
The stereographic projection $\pi_{\mathbf{n}}$ of @eq:rsf-stereo is a conformal map of $S^2 \setminus \{ \mathbf{n} \}$ onto the plane $z = 0$, with the scale factor $\lambda(x, y, z) = 1/(1 - z)$.
:::

::: proof
Take the stereographic chart $\mathbf{x}$ of @eq:rsf-stereo-inverse and the chart $\bar{\mathbf{x}}(u, v) = (u, v, 0)$ of the plane, both on $U = \mathbb{R}^2$. Then $\bar{\mathbf{x}} \circ \mathbf{x}^{-1} = \pi_{\mathbf{n}}$. With $r^2 = u^2 + v^2$, @eq:rsf-stereo-metric gives $E = G = 4/(1 + r^2)^2$ and $F = 0$, and $\bar E = \bar G = 1$, $\bar F = 0$. So @thm:ffm-conformal-criterion applies with $\mu = (1 + r^2)/2$. At the point $\mathbf{x}(u, v)$ we have $1 - z = 2/(1 + r^2)$, so $\mu = 1/(1 - z)$.
:::

The scale factor is $\frac12$ at the south pole and grows without bound near $\mathbf{n}$. Stereographic projection also maps circles on the sphere to circles or lines (@exr:ffm-stereo-circles). @fig:ffm-stereographic-circles shows some of them.

::: figure fig:ffm-stereographic-circles {fig=g3-ffm-stereographic-circles width=1.0}
Left: three circles on the unit sphere, one through the north pole $\mathbf{n}$. Right: their images under $\pi_{\mathbf{n}}$, two circles and a line, with the equator as the dashed unit circle.
:::

The height $\psi(\varphi) = \ln\tan(\pi/4 + \varphi/2)$ of @prop:ffm-loxodrome is an increasing diffeomorphism of $(-\pi/2, \pi/2)$ onto $\mathbb{R}$, with $\psi' = 1/\cos\varphi$. The **Mercator projection** is the map
$$ \mathbf{x}(\theta, \varphi) \mapsto (\theta, \ \psi(\varphi)) $$ {#eq:ffm-mercator}
of the sphere minus the half meridian $C$ of @eq:rsf-spherical onto the strip $0 < \theta < 2\pi$ of the plane. The meridians go to vertical lines and the parallels to horizontal lines. @fig:ffm-opening shows the grid of meridians and parallels in both pictures.

::: proposition prop:ffm-mercator (Mercator's projection is conformal)
The Mercator projection is conformal with the scale factor $\lambda = 1/\cos\varphi$, and it maps each loxodrome to a straight line.
:::

::: proof
The chart $\bar{\mathbf{x}}(\theta, \varphi) = (\theta, \psi(\varphi), 0)$ of the strip has $\bar{\mathbf{x}}_\theta = \mathbf{e}_1$ and $\bar{\mathbf{x}}_\varphi = \mathbf{e}_2/\cos\varphi$. So $\bar E = 1$, $\bar F = 0$ and $\bar G = 1/\cos^2\varphi$. By @eq:ffm-sphere these are $\mu^2 E$, $\mu^2 F$ and $\mu^2 G$ with $\mu = 1/\cos\varphi$, and @thm:ffm-conformal-criterion applies. By @eq:ffm-loxodrome a loxodrome satisfies $\theta = \theta_0 \pm \tan\beta\,\psi(\varphi)$, so its image is a piece of the line $X = \theta_0 \pm Y\tan\beta$ in the coordinates $(X, Y)$ of the plane.
:::

A navigator who draws a straight line on Mercator's chart from the port to the target and reads its angle with the vertical has the compass course to steer. This is why the chart of 1569 became the chart of the sea. The price is the scale factor $1/\cos\varphi$: at the latitude $60^\circ$ lengths are doubled and areas are multiplied by $4$. @exr:ffm-mercator-formulas computes more of these numbers.

## Equiareal maps

::: definition def:ffm-equiareal (Equiareal map)
Let $V \subseteq S$ be open. A local diffeomorphism $\boldsymbol{\varphi} \colon V \to \bar S$ is **equiareal** if $A(\boldsymbol{\varphi}(R)) = A(R)$ for each region $R$ as in @def:ffm-area that lies in an open set on which $\boldsymbol{\varphi}$ is one to one.
:::

::: lean def:ffm-equiareal
:::

With charts $\mathbf{x}$ and $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$, the map is equiareal exactly when
$$ \bar E \bar G - \bar F^2 = EG - F^2 \quad \text{on } U . $$ {#eq:ffm-equiareal}
If this holds, @eq:ffm-area gives the same area for $R = \mathbf{x}(Q)$ and $\boldsymbol{\varphi}(R) = \bar{\mathbf{x}}(Q)$. If it fails at a point, the two continuous integrands differ on a small square $Q$ around it, and so do the areas.

::: theorem thm:ffm-archimedes (Archimedes's projection keeps area)
Let $Z = \{ x^2 + y^2 = 1, \ \lvert z \rvert < 1 \}$ be the open cylinder around the unit sphere. The map
$$ \boldsymbol{\varphi}(x, y, z) = \Big( \frac{x}{\sqrt{x^2 + y^2}}, \ \frac{y}{\sqrt{x^2 + y^2}}, \ z \Big) $$
of the sphere minus the two poles onto $Z$ is equiareal. It is not conformal.
:::

::: proof
The map moves each point horizontally away from the $z$-axis onto $Z$. With the chart @eq:rsf-spherical, $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$ is $\bar{\mathbf{x}}(\theta, \varphi) = (\cos\theta, \sin\theta, \sin\varphi)$. Its derivatives are $(-\sin\theta, \cos\theta, 0)$ and $(0, 0, \cos\varphi)$, so $\bar E = 1$, $\bar F = 0$ and $\bar G = \cos^2\varphi$. By @eq:ffm-sphere both charts have $EG - F^2 = \cos^2\varphi$, and @eq:ffm-equiareal holds. A second chart of the same kind covers the half meridian $C$. The map is not conformal, since $\bar E / E = 1/\cos^2\varphi$ and $\bar G / G = \cos^2\varphi$ differ off the equator.
:::

The parallels get longer by the factor $1/\cos\varphi$ and the meridians shorter by the factor $\cos\varphi$, and the two effects cancel. @fig:ffm-archimedes shows a zone of the sphere and its image. The zone between the heights $z_0 < z_1$ goes to a band of the cylinder of the height $z_1 - z_0$ and the area $2\pi (z_1 - z_0)$. This proves the rule of @ex:ffm-cap, and with $z_0 = -1$ and $z_1 = 1$ it gives $4\pi$ for the whole sphere. Archimedes proved both facts in *On the Sphere and Cylinder*. Unrolled onto the plane by @sec:ffm-isometries, the map becomes Lambert's equal-area map of the world (@exr:ffm-lambert).

::: figure fig:ffm-archimedes {fig=g3-ffm-archimedes width=0.7}
The unit sphere inside the cylinder $Z$. Each point moves horizontally away from the axis onto the cylinder. The shaded zone of the sphere and the band of the same height on the cylinder have the same area.
:::

## Both at once

::: theorem thm:ffm-conformal-equiareal (Conformal and equiareal maps)
A map that is conformal and equiareal is a local isometry.
:::

::: proof
Take charts $\mathbf{x}$ and $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$. By @eq:ffm-push and @eq:ffm-conformal, $\bar E = \mu^2 E$, $\bar F = \mu^2 F$ and $\bar G = \mu^2 G$ with $\mu = \lambda \circ \mathbf{x}$. So $\bar E \bar G - \bar F^2 = \mu^4 (EG - F^2)$. By @eq:ffm-equiareal this is $EG - F^2$, which is positive. So $\mu^4 = 1$ and $\mu = 1$, and @thm:ffm-isometry-criterion applies.
:::

So no map of a piece of the sphere onto the plane is both conformal and equiareal, because the sphere is not locally isometric to the plane. Each map of the Earth chooses what to give up.

::: check chk:ffm-conformal
1. Show that the map $(u, v) \mapsto (2u, 2v)$ of the plane is conformal but not equiareal.
2. Find the scale factor of Mercator's projection at the latitude $45^\circ$, and the factor by which it changes areas there.
:::
