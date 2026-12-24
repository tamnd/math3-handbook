---
title: The Gauss map of a minimal surface
---

On a minimal surface the two principal curvatures are opposite numbers. This section shows what follows for the Gauss map: it keeps angles where $K \ne 0$, the curvature is never positive, and the total curvature of Enneper's surface is $-4\pi$.

## Conformal Gauss maps

Let $S$ be a minimal surface with the [[gauss-map|Gauss map]] $N$. At each point the shape operator $W_{\mathbf{p}} = -dN_{\mathbf{p}}$ is self-adjoint (@thm:gmap-self-adjoint). So $dN_{\mathbf{p}}$ is self-adjoint with the eigenvalues $-k_1$ and $-k_2$, and $H = 0$ says $k_2 = -k_1$.

::: proposition prop:msf-nonpositive (Minimal surfaces have $K \le 0$)
A minimal surface has $K = -k_1^2 \le 0$ at each point, and $K = 0$ exactly at its planar points.
:::

::: proof
From $k_2 = -k_1$ we get $K = k_1 k_2 = -k_1^2$. This is $0$ exactly when $k_1 = k_2 = 0$, which is the definition of a planar point.
:::

::: lean prop:msf-nonpositive
:::

::: theorem thm:msf-gauss-map-conformal (The Gauss map is conformal)
Let $S$ be a minimal surface. Then for all $\mathbf{a}, \mathbf{b} \in T_{\mathbf{p}}S$
$$ \langle dN_{\mathbf{p}}(\mathbf{a}), dN_{\mathbf{p}}(\mathbf{b}) \rangle = -K(\mathbf{p}) \, \langle \mathbf{a}, \mathbf{b} \rangle . $$ {#eq:msf-gauss-conformal}
So near each point with $K \ne 0$ the Gauss map is a conformal map of $S$ into the unit sphere, with $\mu^2 = -K$ in @def:ffm-conformal.
:::

::: proof
Let $\mathbf{e}_1$, $\mathbf{e}_2$ be an orthonormal basis of principal directions, with $dN_{\mathbf{p}}(\mathbf{e}_1) = -k_1\mathbf{e}_1$ and $dN_{\mathbf{p}}(\mathbf{e}_2) = k_1\mathbf{e}_2$. For $\mathbf{a} = a_1\mathbf{e}_1 + a_2\mathbf{e}_2$ and $\mathbf{b} = b_1\mathbf{e}_1 + b_2\mathbf{e}_2$,
$$ \langle dN_{\mathbf{p}}(\mathbf{a}), dN_{\mathbf{p}}(\mathbf{b}) \rangle = \langle -k_1 a_1\mathbf{e}_1 + k_1 a_2\mathbf{e}_2, \ -k_1 b_1\mathbf{e}_1 + k_1 b_2\mathbf{e}_2 \rangle = k_1^2 (a_1 b_1 + a_2 b_2) . $$
By @prop:msf-nonpositive, $k_1^2 = -K$. Where $K \ne 0$, the differential $dN_{\mathbf{p}}$ is invertible, so $N$ is a local diffeomorphism there by @thm:rsf-inverse-function, and @eq:msf-gauss-conformal is the condition of @def:ffm-conformal.
:::

::: lean thm:msf-gauss-map-conformal
:::

A partial converse holds. If $\lvert dN_{\mathbf{p}}(\mathbf{a}) \rvert = \mu \lvert \mathbf{a} \rvert$ with $\mu > 0$ for all $\mathbf{a}$, then $k_1^2 = k_2^2 = \mu^2$, so $k_2 = -k_1$ or $k_2 = k_1$. A surface with a conformal Gauss map is minimal or has only umbilical points, and the sphere is a surface of the second kind.

## The curvature from the data

For the surface of Weierstrass data, @eq:msf-normal says that $N = \boldsymbol{\sigma} \circ g$, where $\boldsymbol{\sigma}$ is the stereographic chart @eq:rsf-stereo-inverse. This gives $K$ in a closed form.

::: proposition prop:msf-curvature-data (The curvature of the surface of data)
At the regular points of the surface of Weierstrass data $(f, g)$,
$$ K = -\bigg( \frac{4 \, \lvert g' \rvert}{\lvert f \rvert \, (1 + \lvert g \rvert^2)^2} \bigg)^2 . $$ {#eq:msf-curvature}
:::

::: proof
Write $g = a + ib$ as a map $(u, v) \mapsto (a, b)$ of the plane. By @eq:msf-polynomial, $a_u + ib_u = g'$ and $a_v + ib_v = ig'$. So the matrix of partial derivatives of this map is $\lvert g' \rvert$ times a rotation, and it changes all lengths by the factor $\lvert g' \rvert$. By @eq:rsf-stereo-metric, $\boldsymbol{\sigma}$ changes lengths by the factor $2/(1 + \lvert g \rvert^2)$. So $(N \circ \mathbf{x})_u$ has the length $2\lvert g' \rvert/(1 + \lvert g \rvert^2)$, while $\mathbf{x}_u$ has the length $\lambda = \frac12 \lvert f \rvert (1 + \lvert g \rvert^2)$. By @eq:msf-gauss-conformal with $\mathbf{a} = \mathbf{b} = \mathbf{x}_u$,
$$ -K = \frac{\lVert dN(\mathbf{x}_u) \rVert^2}{\lVert \mathbf{x}_u \rVert^2} = \frac{4\lvert g' \rvert^2}{(1 + \lvert g \rvert^2)^2} \cdot \frac{4}{\lvert f \rvert^2 (1 + \lvert g \rvert^2)^2} . $$
This is @eq:msf-curvature.
:::

So the planar points of the surface are the zeros of $g'$. For the data $(f, z)$ there are none, and the Gauss map is one to one, since $\boldsymbol{\sigma}$ and $z \mapsto z$ are.

## The total curvature of Enneper's surface

::: proposition prop:msf-enneper-total (The total curvature of Enneper's surface)
Let $D_R$ be the disc $u^2 + v^2 \le R^2$ in the chart of @ex:msf-enneper-data. Then
$$ \iint_{D_R} K \, dA = -\frac{4\pi R^2}{1 + R^2} , $$
and this tends to $-4\pi$ as $R \to \infty$. The Gauss map maps $D_R$ one to one onto a spherical cap of area $4\pi R^2/(1 + R^2)$, and the whole surface onto the sphere without its north pole.
:::

::: proof
For $f = 1$, $g = z$ and $r^2 = u^2 + v^2$, @eq:msf-curvature gives $K = -16/(1 + r^2)^4$, and $dA = \lambda^2 \, du \, dv$ with $\lambda^2 = (1 + r^2)^2/4$. In polar coordinates
$$ \iint_{D_R} K \, dA = -\int_0^{2\pi} \!\! \int_0^R \frac{4 r}{(1 + r^2)^2} \, dr \, d\theta = -8\pi \Big[ -\frac{1}{2(1 + r^2)} \Big]_0^R = -\frac{4\pi R^2}{1 + R^2} . $$
By @eq:msf-normal, $N$ maps the circle $r = R$ to the circle of height $(R^2 - 1)/(R^2 + 1)$ on the sphere, and the disc $D_R$ to the cap below it. By @ex:ffm-cap this cap has area $2\pi \big( 1 + (R^2 - 1)/(R^2 + 1) \big) = 4\pi R^2/(1 + R^2)$.
:::

So the total curvature of the disc is minus the area of its Gauss image, as @thm:gcv-area-ratio predicts for a Gauss map that turns the orientation. A piece of the surface and its image are in @fig:msf-gauss-map. The whole of Enneper's surface has the total curvature $-4\pi$, minus the area of the sphere. Osserman proved in 1964 that a complete minimal surface with finite total curvature has the total curvature $-4\pi m$ for an integer $m \ge 0$. He also proved that its Gauss map, read in a stereographic chart, is a rational function of degree $m$ [@osserman1964].

::: figure fig:msf-gauss-map {fig=g3-msf-gauss-map width=1.0}
Left: Enneper's surface for $r \le 1.2$ in the chart of @ex:msf-enneper-data, with the circles $r = 0.4$, $0.8$, $1.2$ and six rays. Right: the image under the Gauss map, a cap of the sphere. The circles and the rays go to circles of latitude and to meridians, and they still meet at right angles.
:::

::: check chk:msf-gauss-map
1. Find $K$ at the origin of Enneper's surface in the chart of @ex:msf-enneper-data.
2. Why does the Gauss map of a helicoid fail to be one to one?
3. For which $R$ does the disc $D_R$ of Enneper's surface have the total curvature $-2\pi$?
:::
