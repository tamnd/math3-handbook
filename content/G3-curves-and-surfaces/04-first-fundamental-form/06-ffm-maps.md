---
title: Maps of the Earth
---

A map of a piece of a surface onto another is measured at each point by its differential, a linear map between two tangent planes. Linear algebra describes such a map by two numbers, its singular values. They show at a glance whether a map keeps angles, areas or lengths, and by how much it fails.

## The distortion at a point

Let $\boldsymbol{\varphi} \colon V \to \bar S$ be a local diffeomorphism and $\mathbf{p} \in V$. In orthonormal bases of $T_{\mathbf{p}}S$ and $T_{\boldsymbol{\varphi}(\mathbf{p})}\bar S$ the differential $d\boldsymbol{\varphi}_{\mathbf{p}}$ has an invertible $2 \times 2$ matrix $A$. Other orthonormal bases change $A$ to $QAP$ with [[orthogonal-matrix|orthogonal matrices]] $P$ and $Q$, and $A^{\mathsf T}A$ to $P^{\mathsf T}(A^{\mathsf T}A)P$, which has the same eigenvalues. So the [[singular-value|singular values]] $\sigma_1 \ge \sigma_2 > 0$ of $A$ (@def:singular-value) depend only on $\boldsymbol{\varphi}$ and $\mathbf{p}$. By @prop:ellipse, $d\boldsymbol{\varphi}_{\mathbf{p}}$ maps the unit circle of $T_{\mathbf{p}}S$ onto an ellipse with the semi-axes $\sigma_1$ and $\sigma_2$. This ellipse is the **Tissot indicatrix** of $\boldsymbol{\varphi}$ at $\mathbf{p}$.

::: proposition prop:ffm-tissot (Distortion and the singular values)
Let $\sigma_1 \ge \sigma_2$ be the singular values of $d\boldsymbol{\varphi}_{\mathbf{p}}$.

1. For each $\mathbf{w} \ne \mathbf{0}$ in $T_{\mathbf{p}}S$, $\sigma_2 \le \lVert d\boldsymbol{\varphi}_{\mathbf{p}}(\mathbf{w}) \rVert / \lVert \mathbf{w} \rVert \le \sigma_1$, and both bounds are attained.
2. With charts $\mathbf{x}$ and $\bar{\mathbf{x}} = \boldsymbol{\varphi} \circ \mathbf{x}$, the numbers $\sigma_1^2$ and $\sigma_2^2$ are the roots of $\det(\bar M - \sigma^2 M) = 0$, and $\sigma_1 \sigma_2 = \sqrt{\bar E \bar G - \bar F^2} / \sqrt{EG - F^2}$.
3. The map $\boldsymbol{\varphi}$ is conformal if and only if $\sigma_1 = \sigma_2$ at each point, and then $\lambda = \sigma_1$. It is equiareal if and only if $\sigma_1 \sigma_2 = 1$ at each point. It is a local isometry if and only if $\sigma_1 = \sigma_2 = 1$ at each point.
:::

::: proof
1. In the orthonormal coordinates, $\lVert A\mathbf{c} \rVert^2 = \mathbf{c}^{\mathsf T} A^{\mathsf T}A \mathbf{c}$ lies between $\sigma_2^2 \lVert \mathbf{c} \rVert^2$ and $\sigma_1^2 \lVert \mathbf{c} \rVert^2$, with equality at the eigenvectors of $A^{\mathsf T}A$.
2. Let $P$ be the matrix of $\mathbf{x}_u$, $\mathbf{x}_v$ in an orthonormal basis of $T_{\mathbf{p}}S$, so $M = P^{\mathsf T}P$. A vector with the coordinates $\mathbf{c}$ in the basis $\mathbf{x}_u$, $\mathbf{x}_v$ has the orthonormal coordinates $P\mathbf{c}$. By @eq:ffm-push, $\lVert AP\mathbf{c} \rVert^2 = \mathbf{c}^{\mathsf T}\bar M\mathbf{c}$ for all $\mathbf{c}$, so $P^{\mathsf T}A^{\mathsf T}AP = \bar M$. Then
$$ \det(A^{\mathsf T}A - \sigma^2 I) = \det\big( P^{-\mathsf T} (\bar M - \sigma^2 M) P^{-1} \big) = \frac{\det(\bar M - \sigma^2 M)}{\det M} . $$
The product of the roots of the left side is $\det A^{\mathsf T}A = \det \bar M / \det M$, and @eq:ffm-gram gives the second claim.
3. The map is conformal at $\mathbf{p}$ exactly when $A^{\mathsf T}A = \lambda^2 I$. A symmetric matrix is a multiple of $I$ exactly when its two eigenvalues are equal. The second claim follows from part 2 and @eq:ffm-equiareal, and the third is the case $\lambda = 1$ of the first.
:::

When $F = \bar F = 0$, the matrices $M$ and $\bar M$ are diagonal and the two roots are $\bar E / E$ and $\bar G / G$. This gives the singular values of four maps of the sphere at the latitude $\varphi$.

| map | formula | $\sigma$ along parallels | $\sigma$ along meridians | kind |
|---|---|---|---|---|
| plate carrée | $(\theta, \varphi)$ | $1/\cos\varphi$ | $1$ | neither |
| Mercator | $(\theta, \psi(\varphi))$ | $1/\cos\varphi$ | $1/\cos\varphi$ | conformal |
| Archimedes, Lambert | $(\theta, \sin\varphi)$ | $1/\cos\varphi$ | $\cos\varphi$ | equiareal |
| stereographic | @eq:rsf-stereo | $1/(1 - \sin\varphi)$ | $1/(1 - \sin\varphi)$ | conformal |

The third map is the projection of @thm:ffm-archimedes followed by the unrolling of the cylinder onto the plane, which keeps the first fundamental form. @fig:ffm-tissot draws the indicatrices of the first three maps on a grid of points, each scaled by the same small factor. On Mercator's map the ellipses are circles that grow toward the poles. On Lambert's map they are ellipses of the same area that flatten toward the poles. The plate carrée gives up both properties, and in return it keeps the lengths of the meridians.

::: figure fig:ffm-tissot {fig=g3-ffm-tissot width=1.0}
Tissot's indicatrices at the latitudes $0^\circ$, $\pm 30^\circ$ and $\pm 60^\circ$ on three maps of the sphere. Left: the plate carrée. Middle: Mercator's map. Right: Lambert's equal-area map, the projection of Archimedes unrolled. Each ellipse is the image of a small circle of the same radius on the sphere.
:::

## Isothermal coordinates

A chart is a map of an open set of the plane onto a piece of $S$. It is conformal when the coordinate curves are orthogonal and the two coordinates measure the same.

::: definition def:ffm-isothermal (Isothermal coordinates)
A parametrization $\mathbf{x} \colon U \to S$ has **isothermal coordinates** if $E = G$ and $F = 0$ on $U$.
:::

::: lean def:ffm-isothermal
:::

By @thm:ffm-conformal-criterion, with the chart $(u, v, 0)$ of the plane, the coordinates of $\mathbf{x}$ are isothermal exactly when $\mathbf{x}^{-1}$ is a conformal map of $\mathbf{x}(U)$ onto $U$. The stereographic chart, the catenoid and the helicoid of @ex:ffm-catenoid have isothermal coordinates. On the sphere, the Mercator coordinates $(\theta, \psi)$ with $\varphi = 2\arctan e^{\psi} - \pi/2$ are isothermal, with $E = G = \cos^2\varphi$. The longitude and the latitude are not.

::: theorem thm:ffm-isothermal-existence (Isothermal coordinates exist)
Each point of a regular surface lies in the image of a parametrization with isothermal coordinates.
:::

We do not prove the theorem in general. It asks for the solution of a partial differential equation, the Beltrami equation, and the proof uses analysis beyond this book. Chapter 11 proves it for minimal surfaces, where the solution is explicit. Gauss found isothermal coordinates for analytic surfaces in 1822 by complex numbers (@exr:ffm-gauss1825).

The theorem has a consequence for maps. Let $\mathbf{p} \in S$ and $\bar{\mathbf{p}} \in \bar S$, with isothermal charts $\mathbf{x}$ and $\bar{\mathbf{x}}$ on the same disc. Then $\bar{\mathbf{x}} \circ \mathbf{x}^{-1}$ is conformal, by @thm:ffm-conformal-criterion with $\mu^2 = \bar E / E$. So any two regular surfaces are locally conformal to each other. For lengths the situation is the opposite: Chapter 7 finds a number, the Gauss curvature, that a local isometry must keep.

::: check chk:ffm-maps
1. The map $(u, v) \mapsto (2u, v)$ of the plane has which singular values? Draw its Tissot indicatrix.
2. Find the singular values of the plate carrée at the latitude $60^\circ$, and the factor by which it changes areas there.
:::
