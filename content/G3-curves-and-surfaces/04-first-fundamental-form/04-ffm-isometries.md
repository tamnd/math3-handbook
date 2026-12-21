---
title: Isometries
---

A sheet of paper can be rolled into a cylinder without stretching or tearing it. The lengths of curves drawn on the sheet do not change, but the sheet bends in space. Maps of this kind keep the first fundamental form, and two surfaces related by one cannot be told apart by measurements made on the surfaces.

## Isometries and local isometries

::: definition def:ffm-isometry (Isometry)
Let $S$ and $\bar S$ be regular surfaces. A diffeomorphism $\boldsymbol{\varphi} \colon S \to \bar S$ is an **isometry** if
$$ \langle d\boldsymbol{\varphi}_{\mathbf{p}}(\mathbf{w}_1), \, d\boldsymbol{\varphi}_{\mathbf{p}}(\mathbf{w}_2) \rangle = \langle \mathbf{w}_1, \mathbf{w}_2 \rangle $$ {#eq:ffm-isometry}
for all $\mathbf{p} \in S$ and $\mathbf{w}_1, \mathbf{w}_2 \in T_{\mathbf{p}}S$. Then $S$ and $\bar S$ are [isometric]{.idx}.
:::

::: lean def:ffm-isometry
:::

By the polarization identity of @sec:ffm-definition, @eq:ffm-isometry holds exactly when $\lVert d\boldsymbol{\varphi}_{\mathbf{p}}(\mathbf{w}) \rVert = \lVert \mathbf{w} \rVert$ for all $\mathbf{w}$. The restriction of a rigid motion of $\mathbb{R}^3$ to $S$ is an isometry onto its image, since its differential is the restriction of an [[orthogonal-matrix|orthogonal matrix]]. The cylinder shows that there are other isometries, and that we need a local version.

::: definition def:ffm-local-isometry (Local isometry)
A smooth map $\boldsymbol{\varphi} \colon V \to \bar S$ of an open set $V \subseteq S$ is a **local isometry** if @eq:ffm-isometry holds for all $\mathbf{p} \in V$. The surface $S$ is **locally isometric** to $\bar S$ if each point of $S$ has an open neighbourhood $V$ with a local isometry $\boldsymbol{\varphi} \colon V \to \bar S$.
:::

::: lean def:ffm-local-isometry
:::

A linear map that keeps lengths is one to one. So the differential of a local isometry is an isomorphism at each point, and by @thm:rsf-inverse-function each point has an open neighbourhood that the map takes diffeomorphically onto an open set of $\bar S$. On this neighbourhood it is an isometry. A local isometry keeps the length of each curve, since $\lVert (\boldsymbol{\varphi} \circ \boldsymbol{\alpha})' \rVert = \lVert d\boldsymbol{\varphi}(\boldsymbol{\alpha}') \rVert = \lVert \boldsymbol{\alpha}' \rVert$ in @def:ffm-length. It keeps the angles of curves as well, by @eq:ffm-angle.

## The criterion in charts

::: theorem thm:ffm-isometry-criterion (Local isometries in charts)
Let $\mathbf{x} \colon U \to S$ and $\bar{\mathbf{x}} \colon U \to \bar S$ be parametrizations with the same domain $U$.

1. If $E = \bar E$, $F = \bar F$ and $G = \bar G$ on $U$, then $\boldsymbol{\varphi} = \bar{\mathbf{x}} \circ \mathbf{x}^{-1}$ is an isometry of $\mathbf{x}(U)$ onto $\bar{\mathbf{x}}(U)$.
2. Conversely, if $\boldsymbol{\varphi} \colon \mathbf{x}(U) \to \bar S$ is a local isometry and $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$, then $E = \bar E$, $F = \bar F$ and $G = \bar G$ on $U$.
:::

::: proof
In both parts $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$, so the chain rule gives
$$ \bar{\mathbf{x}}_u = d\boldsymbol{\varphi}(\mathbf{x}_u) , \qquad \bar{\mathbf{x}}_v = d\boldsymbol{\varphi}(\mathbf{x}_v) . $$ {#eq:ffm-push}

1. The map $\boldsymbol{\varphi}$ is a bijection of $\mathbf{x}(U)$ onto $\bar{\mathbf{x}}(U)$, and it is smooth with the smooth inverse $\mathbf{x} \circ \bar{\mathbf{x}}^{-1}$, since its local representation in the two charts is the identity. Let $\mathbf{w} = a\,\mathbf{x}_u + b\,\mathbf{x}_v$. By @eq:ffm-push, $d\boldsymbol{\varphi}(\mathbf{w}) = a\,\bar{\mathbf{x}}_u + b\,\bar{\mathbf{x}}_v$, and by @eq:ffm-efg
$$ \lVert d\boldsymbol{\varphi}(\mathbf{w}) \rVert^2 = \bar E a^2 + 2\bar F ab + \bar G b^2 = E a^2 + 2F ab + G b^2 = \lVert \mathbf{w} \rVert^2 . $$
2. By @eq:ffm-push and @eq:ffm-isometry, $\bar E = \langle d\boldsymbol{\varphi}(\mathbf{x}_u), d\boldsymbol{\varphi}(\mathbf{x}_u) \rangle = \langle \mathbf{x}_u, \mathbf{x}_u \rangle = E$, and $F$ and $G$ are the same.
:::

So two surfaces are locally isometric when, near each pair of corresponding points, they have charts with the same coefficients. An isometry also keeps areas, since the integrand of @eq:ffm-area is the same in the two charts.

## The plane and the cylinder

The chart $(u, v, 0)$ of the plane and the chart $(\cos u, \sin u, v)$ of the cylinder have $E = G = 1$ and $F = 0$ (@ex:ffm-plane). So the map
$$ \boldsymbol{\varphi}(u, v, 0) = (\cos u, \ \sin u, \ v) $$
is a local isometry of the plane onto the cylinder. It is an isometry of each strip $a < u < a + 2\pi$ onto the cylinder minus a line. It is not an isometry of the whole plane, since it is not one to one. @fig:ffm-cylinder-unroll shows a triangle and a line on the plane and their images. The line becomes a helix, and the triangle keeps its side lengths, measured along the surface, and its angles.

::: figure fig:ffm-cylinder-unroll {fig=g3-ffm-cylinder-unroll width=1.0}
Left: a strip of the plane with a triangle and a line. Right: the strip rolled onto a cylinder by $(u, v) \mapsto (\cos u, \sin u, v)$. The line becomes a helix, and the sides and angles of the triangle keep their lengths and sizes.
:::

A cone without its vertex is locally isometric to the plane in the same way (@exr:ffm-cone). The sphere is not locally isometric to the plane. Chapter 7 proves this with the Gauss curvature, which depends only on $E$, $F$, $G$ and their derivatives.

## From the catenoid to the helicoid

The catenoid and the helicoid of @ex:ffm-catenoid have the same coefficients $E = G = \cosh^2 v$ and $F = 0$. They belong to a family of surfaces with these coefficients. Let $\mathbf{c}(u, v) = (\cosh v\cos u, \cosh v\sin u, v)$ be the catenoid and $\mathbf{h}(u, v) = (\sinh v\sin u, -\sinh v\cos u, u)$. The map $\mathbf{h}$ is the helicoid $\mathbf{y}$ of @ex:ffm-catenoid turned by a quarter turn about the $z$-axis and moved along it, since $\mathbf{h}(u, v) = \mathbf{y}(u - \pi/2, v) + (0, 0, \pi/2)$.

::: proposition prop:ffm-helicoid-catenoid (The helicoid and the catenoid)
For each $t \in [0, \pi/2]$ the map
$$ \mathbf{x}_t(u, v) = \cos t \, \mathbf{c}(u, v) + \sin t \, \mathbf{h}(u, v) $$ {#eq:ffm-family}
has $E = G = \cosh^2 v$ and $F = 0$. So it is regular, and on each open set where it is a parametrization it is locally isometric to the catenoid $\mathbf{x}_0$ by @thm:ffm-isometry-criterion. The surface $\mathbf{x}_{\pi/2}$ is the helicoid.
:::

::: proof
The derivatives satisfy
$$ \mathbf{h}_u = (\sinh v\cos u, \ \sinh v\sin u, \ 1) = \mathbf{c}_v , \qquad \mathbf{h}_v = (\cosh v\sin u, \ -\cosh v\cos u, \ 0) = -\mathbf{c}_u . $$
Let $a = \cos t$ and $b = \sin t$. Then $\mathbf{x}_u = a\,\mathbf{c}_u + b\,\mathbf{c}_v$ and $\mathbf{x}_v = a\,\mathbf{c}_v - b\,\mathbf{c}_u$. The catenoid has $\lVert \mathbf{c}_u \rVert^2 = \lVert \mathbf{c}_v \rVert^2 = \cosh^2 v$ and $\langle \mathbf{c}_u, \mathbf{c}_v \rangle = 0$. So
$$ E = (a^2 + b^2)\cosh^2 v , \qquad F = (ab - ab) \cosh^2 v = 0 , \qquad G = (a^2 + b^2)\cosh^2 v , $$
and $a^2 + b^2 = 1$. Then $EG - F^2 = \cosh^4 v > 0$, so $\mathbf{x}_t$ is regular by @eq:ffm-gram.
:::

::: lean prop:ffm-helicoid-catenoid
:::

@fig:ffm-helicoid-catenoid shows five surfaces of the family. The point $\mathbf{x}_t(u, v)$ moves on an ellipse from $\mathbf{c}(u, v)$ to $\mathbf{h}(u, v)$ as $t$ runs from $0$ to $\pi/2$. The parameters $0 < u < 2\pi$ give the catenoid minus a meridian and one turn of the helicoid. In between, the closed parallels of the catenoid open up, and the meridians twist into the straight lines of the helicoid. Chapter 11 shows that all the surfaces of the family are minimal surfaces.

::: figure fig:ffm-helicoid-catenoid {fig=g3-ffm-helicoid-catenoid width=1.0}
The surfaces $\mathbf{x}_t$ of @eq:ffm-family on $0 \le u \le 2\pi$, $\lvert v \rvert \le 1.2$ for $t = 0$, $\pi/8$, $\pi/4$, $3\pi/8$ and $\pi/2$ in (a) to (e), from the catenoid to the helicoid. All of them have the same first fundamental form.
:::

::: check chk:ffm-isometries
1. Is the map $(x, y, z) \mapsto (x, y, -z)$ of the unit sphere onto itself an isometry?
2. Find a segment in the plane whose image on the cylinder under $\boldsymbol{\varphi}$ is a closed curve. What is its length?
:::
