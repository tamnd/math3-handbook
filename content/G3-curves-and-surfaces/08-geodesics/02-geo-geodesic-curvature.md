---
title: Geodesic curvature
---

Chapter 5 took the part of the acceleration of a curve along the normal of the surface and called it the normal curvature. Here we take the other part, which lies in the tangent plane. It measures how the curve turns inside the surface, and it is the covariant derivative of the velocity.

In this section $S$ is oriented by a unit normal field $\mathbf{N}$, or we work in a part of $S$ where we have chosen one. As in Chapter 5, we write $\mathbf{n}$ for the principal normal of a curve. Let $\boldsymbol{\alpha}$ be a curve on $S$ with unit speed, and let $\mathbf{T} = \boldsymbol{\alpha}'$. At each point the three vectors $\mathbf{T}$, $\mathbf{N} \times \mathbf{T}$, $\mathbf{N}$ are an orthonormal basis of $\mathbb{R}^3$ with positive orientation. The vector $\mathbf{N} \times \mathbf{T}$ is tangent to $S$. It is $\mathbf{T}$ turned by a right angle in the tangent plane, in the sense that the orientation gives. This basis is the [Darboux frame]{.idx} of the curve.

## The two parts of the curvature

::: definition def:geo-geodesic-curvature (Geodesic curvature)
The **geodesic curvature** of the unit speed curve $\boldsymbol{\alpha}$ on the oriented surface $S$ is the function
$$ \kappa_g = \langle \boldsymbol{\alpha}'', \mathbf{N} \times \mathbf{T} \rangle . $$ {#eq:geo-kg}
For a regular curve with any parameter, $\kappa_g$ at a point is the geodesic curvature at that point of the reparametrization by arc length in the same direction.
:::

::: lean def:geo-geodesic-curvature
:::

On a plane with the normal $\mathbf{N} = (0, 0, 1)$, the vector $\mathbf{N} \times \mathbf{T}$ is $J\mathbf{T}$, and $\kappa_g$ is the signed curvature $\kappa_s$ of @def:gpc-signed-curvature. So the geodesic curvature has a sign, like $\kappa_s$. It changes sign when we change $\mathbf{N}$ or the direction of the curve.

::: theorem thm:geo-curvature-split (The curvature splits in two)
Let $\boldsymbol{\alpha}$ be a unit speed curve on the oriented surface $S$, with the curvature $\kappa$, the normal curvature $k_n$ and the geodesic curvature $\kappa_g$. Then
$$ \boldsymbol{\alpha}'' = k_n\,\mathbf{N} + \kappa_g\,\mathbf{N} \times \mathbf{T} , \qquad \frac{D\boldsymbol{\alpha}'}{ds} = \kappa_g\,\mathbf{N} \times \mathbf{T} , \qquad \kappa^2 = k_n^2 + \kappa_g^2 . $$ {#eq:geo-split}
The geodesic curvature depends only on the first fundamental form and the orientation: a local isometry that keeps the orientation keeps $\kappa_g$.
:::

::: proof
Since $\langle \mathbf{T}, \mathbf{T} \rangle = 1$, the derivative gives $\langle \boldsymbol{\alpha}'', \mathbf{T} \rangle = 0$. So $\boldsymbol{\alpha}''$ is a combination of the other two vectors of the orthonormal basis, with the coefficients $\langle \boldsymbol{\alpha}'', \mathbf{N} \rangle = k_n$ (@eq:gmap-kn) and $\langle \boldsymbol{\alpha}'', \mathbf{N} \times \mathbf{T} \rangle = \kappa_g$. The projection onto the tangent plane removes the term with $\mathbf{N}$, which gives the second formula. The third is the theorem of Pythagoras, since $\kappa = \lVert \boldsymbol{\alpha}'' \rVert$.

For the last statement, the second formula gives $\kappa_g = \langle D\boldsymbol{\alpha}'/ds, \mathbf{N} \times \mathbf{T} \rangle$. In a chart $\mathbf{x}$ with the same orientation as $\mathbf{N}$, the vector $\mathbf{N} \times \mathbf{T}$ is the unit tangent vector $\mathbf{w}$ with $\langle \mathbf{w}, \mathbf{T} \rangle = 0$ for which $(\mathbf{T}, \mathbf{w})$ has a positive determinant in the basis $\mathbf{x}_u$, $\mathbf{x}_v$. So its coefficients in this basis depend only on $E$, $F$, $G$ and the coefficients of $\mathbf{T}$. The coefficients of $D\boldsymbol{\alpha}'/ds$ depend only on $E$, $F$, $G$ by @thm:geo-covariant-intrinsic. A local isometry $\boldsymbol{\varphi}$ that keeps the orientation takes $\mathbf{x}$ to a chart $\boldsymbol{\varphi} \circ \mathbf{x}$ with the same $E$, $F$, $G$ and the orientation of the image. So it does not change the coefficients.
:::

::: lean thm:geo-curvature-split
:::

So the curvature vector $\kappa\,\mathbf{n}$ of a curve on $S$ has a part across the surface and a part along it. The first is the same for all curves with the same tangent, by @thm:gmap-meusnier. The second is the turning that a bug on the surface feels, and only the second is intrinsic.

On the unit sphere with the outer normal $\mathbf{N}(\mathbf{p}) = \mathbf{p}$, every curve has $k_n = -1$ by @eq:gmap-kn-second, since $d\mathbf{N}_{\mathbf{p}}$ is the identity. A circle of latitude $v = v_0$ has the radius $\cos v_0$ and so $\kappa = 1/\cos v_0$. By @eq:geo-split, $\kappa_g^2 = \kappa^2 - 1 = \tan^2 v_0$. The geodesic curvature is $0$ on the equator and large near the pole, where the circle is small and turns fast as seen from the sphere.

## Liouville's formula

In an orthogonal chart there is a formula for $\kappa_g$ in which the angle of the curve with the coordinate lines appears. It is the surface form of @prop:gpc-angle-derivative, which says that $\theta' = \kappa_s$ for a plane curve.

Let $\mathbf{x}$ be a chart with $F = 0$ that has the orientation of $\mathbf{N}$. The vectors
$$ \mathbf{e}_1 = \frac{\mathbf{x}_u}{\sqrt{E}} , \qquad \mathbf{e}_2 = \frac{\mathbf{x}_v}{\sqrt{G}} $$
are an orthonormal basis of the tangent plane, and $\mathbf{N} = \mathbf{e}_1 \times \mathbf{e}_2$. Let $\boldsymbol{\alpha}(s) = \mathbf{x}(u(s), v(s))$ have unit speed. The coefficients of $\mathbf{T}$ in the basis $\mathbf{e}_1$, $\mathbf{e}_2$ give a smooth map into the unit circle. By @thm:gpc-lifting it has an angle function $\theta$, so that
$$ \mathbf{T} = \cos\theta\,\mathbf{e}_1 + \sin\theta\,\mathbf{e}_2 , $$ {#eq:geo-angle}
and $\theta$ is smooth by the argument of @prop:gpc-angle-derivative. It is the angle from the $u$-line to the curve.

::: theorem thm:geo-liouville (Liouville's formula)
In this situation,
$$ \kappa_g = \theta' + \frac{G_u\,v' - E_v\,u'}{2\sqrt{EG}} . $$ {#eq:geo-liouville}
:::

::: proof
Since $\mathbf{N} \times \mathbf{e}_1 = \mathbf{e}_2$ and $\mathbf{N} \times \mathbf{e}_2 = -\mathbf{e}_1$, we have $\mathbf{N} \times \mathbf{T} = -\sin\theta\,\mathbf{e}_1 + \cos\theta\,\mathbf{e}_2$. The derivative of @eq:geo-angle is
$$ \mathbf{T}' = \theta'\,(-\sin\theta\,\mathbf{e}_1 + \cos\theta\,\mathbf{e}_2) + \cos\theta\,\mathbf{e}_1' + \sin\theta\,\mathbf{e}_2' , $$
where $\mathbf{e}_i'$ is the derivative of $\mathbf{e}_i \circ \boldsymbol{\alpha}$. The fields $\mathbf{e}_1$ and $\mathbf{e}_2$ have length $1$ and are orthogonal, so $\langle \mathbf{e}_1', \mathbf{e}_1 \rangle = \langle \mathbf{e}_2', \mathbf{e}_2 \rangle = 0$ and $\langle \mathbf{e}_2', \mathbf{e}_1 \rangle = -\langle \mathbf{e}_1', \mathbf{e}_2 \rangle$. So
$$ \kappa_g = \langle \mathbf{T}', \mathbf{N} \times \mathbf{T} \rangle = \theta' + \cos^2\theta\,\langle \mathbf{e}_1', \mathbf{e}_2 \rangle + \sin^2\theta\,\langle \mathbf{e}_1', \mathbf{e}_2 \rangle = \theta' + \langle \mathbf{e}_1', \mathbf{e}_2 \rangle . $$
The derivative of $\mathbf{e}_1 = \mathbf{x}_u/\sqrt{E}$ is a multiple of $\mathbf{x}_u$ plus $(u'\,\mathbf{x}_{uu} + v'\,\mathbf{x}_{uv})/\sqrt{E}$, and $\mathbf{x}_u$ is orthogonal to $\mathbf{e}_2$. With $F = 0$, the derivatives of $E$ and $F$ give $\langle \mathbf{x}_{uu}, \mathbf{x}_v \rangle = F_u - \tfrac{1}{2}E_v = -\tfrac{1}{2}E_v$, and the derivative of $G$ gives $\langle \mathbf{x}_{uv}, \mathbf{x}_v \rangle = \tfrac{1}{2}G_u$. So
$$ \langle \mathbf{e}_1', \mathbf{e}_2 \rangle = \frac{-E_v\,u' + G_u\,v'}{2\sqrt{EG}} . $$
:::

Chapter 9 proves the same formula in every positive chart, also with $F \ne 0$. There the frame lemma (@lem:lgb-frame) gives @eq:lgb-kappa-g, with $\mathbf{e}_2 = \mathbf{N} \times \mathbf{e}_1$ in place of $\mathbf{x}_v/\sqrt{G}$. For $F = 0$ the two frames are the same, and the term $a\,u' + b\,v'$ of Chapter 9 is the fraction in @eq:geo-liouville.

The formula shows again that $\kappa_g$ is intrinsic. On the lines of the chart it is short. A $u$-line, with $v$ constant and the speed $u' = 1/\sqrt{E}$, has $\theta = 0$, and a $v$-line has $\theta = \pi/2$ and $v' = 1/\sqrt{G}$. So
$$ \kappa_g(u\text{-line}) = -\frac{E_v}{2E\sqrt{G}} , \qquad \kappa_g(v\text{-line}) = \frac{G_u}{2G\sqrt{E}} . $$ {#eq:geo-kg-lines}
On a [[surface-of-revolution|surface of revolution]] $\mathbf{x}(u, v) = (\varphi(v)\cos u, \varphi(v)\sin u, \psi(v))$ with $\varphi > 0$, we have $E = \varphi^2$, $F = 0$ and $G = \varphi'^2 + \psi'^2$. The meridians, the $v$-lines, have $\kappa_g = 0$ because $G_u = 0$. The parallels, the $u$-lines, have $\kappa_g = -\varphi'/(\varphi\sqrt{G})$. On the sphere of @ex:geo-transport-latitude, $\varphi = \cos v$ and $G = 1$, so $\kappa_g = \tan v$ with the chart normal, which is the outer normal here. A parallel has $\kappa_g = 0$ exactly where $\varphi' = 0$, at a widest or a narrowest place of the surface.

::: check chk:geo-geodesic-curvature
1. Find $k_n$ and $\kappa_g$ for a circle of radius $r$ in the plane $z = 0$, with the normal $(0, 0, 1)$.
2. A curve on the unit sphere has $\kappa = 2$ at a point. What can $\lvert \kappa_g \rvert$ be there?
3. Use @eq:geo-kg-lines to find $\kappa_g$ of the rays $\theta = \text{const}$ and the circles $r = \text{const}$ in the polar chart of @ex:egr-polar, with the normal $(0, 0, 1)$.
:::
