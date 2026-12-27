---
title: Regular surfaces
---

N2 worked with one parametrized patch at a time. A sphere is not one patch. A map of an open set of the plane onto the whole sphere is not a homeomorphism, since the sphere is compact and the open set is not. So we describe a surface by many patches, each of which covers a piece, and we ask that the pieces fit together. This section gives the definition and checks it on the sphere in three ways.

Throughout the chapter, [smooth]{.idx} means of class $C^\infty$. Most results hold for class $C^3$ with the same proofs, and the later chapters need at most third derivatives of a parametrization. We write $\mathbf{x}$ for a parametrization, as do Carmo does, and $\mathbf{x}_u$, $\mathbf{x}_v$ for its partial derivatives. The letter $\mathbf{N}$ is the unit normal of the surface. In this chapter it has nothing to do with the principal normal of a curve.

## Open sets of a surface

Let $S \subseteq \mathbb{R}^3$. A set $A \subseteq S$ is [open in $S$]{.idx} when $A = V \cap S$ for an [[open-set|open set]] $V$ of $\mathbb{R}^3$. A map $\mathbf{f} \colon A \to \mathbb{R}^k$ on a set $A \subseteq \mathbb{R}^3$ is continuous at $\mathbf{p} \in A$ when for each $\varepsilon > 0$ there is a $\delta > 0$ with $\lVert \mathbf{f}(\mathbf{q}) - \mathbf{f}(\mathbf{p}) \rVert < \varepsilon$ for all $\mathbf{q} \in A$ with $\lVert \mathbf{q} - \mathbf{p} \rVert < \delta$, as in @def:continuous-rn. Only the points of $A$ count. A bijection $\mathbf{f} \colon A \to B$ between sets of Euclidean spaces is a [homeomorphism]{.idx} when $\mathbf{f}$ and $\mathbf{f}^{-1}$ are continuous.

## The definition

::: definition def:rsf-regular-surface (Regular surface)
A set $S \subseteq \mathbb{R}^3$ is a **regular surface** when for each $\mathbf{p} \in S$ there are an open set $V$ of $\mathbb{R}^3$ with $\mathbf{p} \in V$, an open set $U$ of $\mathbb{R}^2$ and a map $\mathbf{x} \colon U \to V \cap S$ onto $V \cap S$ such that:

1. $\mathbf{x}$ is smooth as a map of $U$ into $\mathbb{R}^3$;
2. $\mathbf{x}$ is a homeomorphism of $U$ onto $V \cap S$;
3. for each $\mathbf{q} \in U$ the differential $d\mathbf{x}_{\mathbf{q}} \colon \mathbb{R}^2 \to \mathbb{R}^3$ is one to one.
:::

::: lean def:rsf-regular-surface
:::

::: definition def:rsf-parametrization (Parametrization and coordinates)
A map $\mathbf{x}$ as in @def:rsf-regular-surface is a **surface parametrization** of $S$, also called a **coordinate chart**. The open set $\mathbf{x}(U) = V \cap S$ is a [coordinate neighbourhood]{.idx}, and $(u, v) = \mathbf{x}^{-1}(\mathbf{p})$ are the coordinates of $\mathbf{p}$. For a fixed $v_0$ the curve $u \mapsto \mathbf{x}(u, v_0)$ is a [coordinate curve]{.idx}, and so is $v \mapsto \mathbf{x}(u_0, v)$.
:::

::: lean def:rsf-parametrization
:::

@fig:rsf-opening shows a coordinate neighbourhood on a torus. The matrix of $d\mathbf{x}_{\mathbf{q}}$ is the $3 \times 2$ [[jacobian-matrix|Jacobian matrix]] with the columns $\mathbf{x}_u$ and $\mathbf{x}_v$. It is one to one exactly when the columns are linearly independent, that is, when $\mathbf{x}_u \times \mathbf{x}_v \ne \mathbf{0}$. So condition 3 says that $\mathbf{x}$ is a [[regular-surface-patch|regular surface patch]] in the sense of N2, with the normal $\mathbf{x}_u \times \mathbf{x}_v$ of @def:normal-vector never $\mathbf{0}$.

Each condition has a job. Condition 1 lets us do calculus on $S$. Condition 3 gives each point a tangent plane, spanned by $\mathbf{x}_u$ and $\mathbf{x}_v$. Condition 2 is less visible. It makes $\mathbf{x}$ one to one, and it forbids a patch that comes back close to itself. The map $(\sin 2u, \sin u, v)$ on $(0, 2\pi) \times \mathbb{R}$ is smooth, one to one and regular, and its image is a cylinder over a figure eight. Its inverse is not continuous at the points $(0, 0, v)$, which have $u = \pi$, since points of the image near them have $u$ near $0$ or near $2\pi$ as well. In @sec:rsf-change-of-parameters condition 2 makes the change from one chart to another smooth.

Condition 2 needs a test. The next lemma gives the one we use most often.

::: lemma lem:rsf-continuous-inverse (A continuous inverse from a continuous map)
Let $U \subseteq \mathbb{R}^2$ be open and let $\mathbf{x} \colon U \to \mathbb{R}^3$ be continuous and one to one. Suppose that there are an open set $W$ of $\mathbb{R}^3$ with $\mathbf{x}(U) \subseteq W$ and a continuous map $\mathbf{g} \colon W \to \mathbb{R}^2$ with $\mathbf{g}(\mathbf{x}(\mathbf{q})) = \mathbf{q}$ for all $\mathbf{q} \in U$. Then $\mathbf{x}^{-1} \colon \mathbf{x}(U) \to U$ is continuous.
:::

::: proof
For $\mathbf{p} \in \mathbf{x}(U)$ we have $\mathbf{x}^{-1}(\mathbf{p}) = \mathbf{g}(\mathbf{p})$. So $\mathbf{x}^{-1}$ is the restriction of $\mathbf{g}$ to $\mathbf{x}(U)$, and the restriction of a continuous map is continuous.
:::

::: lean lem:rsf-continuous-inverse
:::

## The sphere by graphs

Let $S^2 = \{ (x, y, z) : x^2 + y^2 + z^2 = 1 \}$ be the unit sphere, and let $D = \{ (u, v) : u^2 + v^2 < 1 \}$ be the open unit disc. Consider
$$ \mathbf{x}_1(u, v) = \big( u, v, \sqrt{1 - u^2 - v^2} \big) , \qquad (u, v) \in D . $$ {#eq:rsf-hemisphere}
Its image is the open upper hemisphere $\{ z > 0 \} \cap S^2$, and $\{ z > 0 \}$ is open in $\mathbb{R}^3$. The square root is smooth where $1 - u^2 - v^2 > 0$, so condition 1 holds. The map $\mathbf{g}(x, y, z) = (x, y)$ is continuous on $W = \{ z > 0 \}$ and undoes $\mathbf{x}_1$, so condition 2 holds by @lem:rsf-continuous-inverse. The partial derivatives $\mathbf{x}_u = (1, 0, *)$ and $\mathbf{x}_v = (0, 1, *)$ are independent, so condition 3 holds.

In the same way the lower hemisphere $z < 0$ is the image of $(u, v, -\sqrt{1 - u^2 - v^2})$, and the hemispheres $x > 0$, $x < 0$, $y > 0$, $y < 0$ are graphs over the other two coordinate planes. A point of $S^2$ has a coordinate that is not $0$, so it lies in one of the six hemispheres. So $S^2$ is a regular surface, covered by six charts (@fig:rsf-sphere-charts).

::: figure fig:rsf-sphere-charts {fig=g3-rsf-sphere-charts width=1.0}
Three of the six hemispheres that cover the unit sphere, each the graph of a function over the open unit disc in a coordinate plane: $z > 0$, $x > 0$ and $y > 0$. The other three are their mirror images.
:::

## Spherical coordinates

Geographers use latitude and longitude. Let
$$ \mathbf{x}(\theta, \varphi) = (\cos\varphi\cos\theta, \ \cos\varphi\sin\theta, \ \sin\varphi) , \qquad U = \{ 0 < \theta < 2\pi, \ -\pi/2 < \varphi < \pi/2 \} , $$ {#eq:rsf-spherical}
with the longitude $\theta$ and the latitude $\varphi$. Then $\mathbf{x}_\theta \times \mathbf{x}_\varphi = \cos\varphi\,\mathbf{x}$, which has length $\cos\varphi > 0$ on $U$. The image is the sphere minus the closed half circle $C = \{ (x, 0, z) \in S^2 : x \ge 0 \}$, which runs from the north pole to the south pole. This is open in $S^2$, since $C$ is closed in $\mathbb{R}^3$.

The inverse is continuous. The latitude is $\varphi = \arcsin z$. For the longitude, a point off $C$ has $(x, y) = \rho(\cos\theta, \sin\theta)$ with $\rho > 0$, and $\theta \in (0, 2\pi)$ is the angle with the cut along the positive $x$-axis:
$$ \theta = \pi + 2\arctan\frac{y}{x - \rho} , \qquad \rho = \sqrt{x^2 + y^2} . $$
The point $-(x, y)$ has the angle $\theta - \pi \in (-\pi, \pi)$, and this is the half angle formula for it. The denominator $x - \rho$ is negative exactly off the half plane $\{ y = 0, \ x \ge 0 \}$, so the formula is continuous on the open set of $\mathbb{R}^3$ where $x - \rho < 0$. Then @lem:rsf-continuous-inverse applies. A second chart of the same form, with the cut on the other side, covers $C$ minus the poles, and a hemisphere chart covers the poles. The poles are where all the meridians meet, and no single chart of this form contains them, since $\cos\varphi = 0$ there.

## Stereographic charts

The stereographic projection from the north pole $\mathbf{n} = (0, 0, 1)$ sends a point $\mathbf{p} = (x, y, z) \ne \mathbf{n}$ of $S^2$ to the point where the line through $\mathbf{n}$ and $\mathbf{p}$ meets the plane $z = 0$ (@fig:rsf-stereographic). The line is $\mathbf{n} + t(\mathbf{p} - \mathbf{n})$, and its third coordinate is $0$ for $t = 1/(1 - z)$. So
$$ \pi_{\mathbf{n}}(x, y, z) = \Big( \frac{x}{1 - z}, \ \frac{y}{1 - z} \Big) . $$ {#eq:rsf-stereo}

::: proposition prop:rsf-stereographic (Stereographic charts) {lean="none: Lean shows only that the map is a bijection from the plane onto the sphere without the north pole, with the projection as its inverse, not that it is a parametrization, nor the formulas for x_u and x_v, nor the second chart and the cover"}
The map
$$ \mathbf{x}(u, v) = \frac{1}{u^2 + v^2 + 1} \big( 2u, \ 2v, \ u^2 + v^2 - 1 \big) , \qquad (u, v) \in \mathbb{R}^2 , $$ {#eq:rsf-stereo-inverse}
is a parametrization of $S^2$ with the image $S^2 \setminus \{ \mathbf{n} \}$, and its inverse is $\pi_{\mathbf{n}}$. With $r^2 = u^2 + v^2$ it has
$$ \mathbf{x}_u \cdot \mathbf{x}_v = 0 , \qquad \lVert \mathbf{x}_u \rVert = \lVert \mathbf{x}_v \rVert = \frac{2}{1 + r^2} . $$ {#eq:rsf-stereo-metric}
The same formula with the third coordinate changed in sign is a parametrization with the image $S^2 \setminus \{ -\mathbf{n} \}$. These two charts cover $S^2$.
:::

::: proof
The sum of the squares of the three coordinates is $\big( 4r^2 + (r^2 - 1)^2 \big)/(r^2 + 1)^2 = 1$, so $\mathbf{x}(u, v) \in S^2$. The third coordinate is less than $1$, so $\mathbf{x}(u, v) \ne \mathbf{n}$. Since $1 - z = 2/(r^2 + 1)$, we get $\pi_{\mathbf{n}}(\mathbf{x}(u, v)) = (u, v)$. Conversely, for $\mathbf{p} \in S^2 \setminus \{\mathbf{n}\}$ the point $\mathbf{x}(\pi_{\mathbf{n}}(\mathbf{p}))$ lies on the line through $\mathbf{n}$ and $\mathbf{p}$ and on $S^2$. This line meets $S^2$ in $\mathbf{n}$ and $\mathbf{p}$ only, so $\mathbf{x}(\pi_{\mathbf{n}}(\mathbf{p})) = \mathbf{p}$. So $\mathbf{x}$ is a bijection onto $S^2 \setminus \{\mathbf{n}\}$, which is open in $S^2$, with inverse $\pi_{\mathbf{n}}$. The formula @eq:rsf-stereo is continuous on the open set $z < 1$ of $\mathbb{R}^3$, so condition 2 holds by @lem:rsf-continuous-inverse.

The derivatives are
$$ \mathbf{x}_u = \frac{2}{(1 + r^2)^2} \big( 1 - u^2 + v^2, \ -2uv, \ 2u \big) , \qquad \mathbf{x}_v = \frac{2}{(1 + r^2)^2} \big( -2uv, \ 1 + u^2 - v^2, \ 2v \big) . $$
The dot product of the two vectors in brackets is $-2uv(1 - u^2 + v^2) - 2uv(1 + u^2 - v^2) + 4uv = 0$. The square of the length of the first is $(1 - u^2 + v^2)^2 + 4u^2v^2 + 4u^2 = (1 + u^2 + v^2)^2$, and the second is the same with $u$ and $v$ exchanged. This gives @eq:rsf-stereo-metric, and the two derivatives are orthogonal and not $\mathbf{0}$, so they are independent. The second chart is the mirror image of the first in the plane $z = 0$.
:::

::: figure fig:rsf-stereographic {fig=g3-rsf-stereographic width=0.7}
Stereographic projection from the north pole $\mathbf{n}$. The line from $\mathbf{n}$ through a point $\mathbf{p}$ of the sphere meets the plane $z = 0$ in $\pi_{\mathbf{n}}(\mathbf{p})$. The southern hemisphere goes to the inside of the unit circle, and the northern hemisphere to the outside.
:::

The charts of @eq:rsf-stereo-inverse are the **stereographic charts** of the sphere. The equations @eq:rsf-stereo-metric say that the projection keeps angles, a fact that Chapter 4 uses. Two charts are the fewest possible for the sphere. One chart would be a homeomorphism of an open set of the plane onto the compact set $S^2$, and an open set of $\mathbb{R}^2$ that is compact would be closed and bounded. A set of $\mathbb{R}^2$ that is open and closed is empty or all of $\mathbb{R}^2$, so it would be empty.

::: check chk:rsf-definition
1. Show that the plane $z = 0$ is a regular surface with one chart. Which open sets of $\mathbb{R}^3$ meet it in the open unit disc?
2. Find the point $\pi_{\mathbf{n}}(\mathbf{p})$ for $\mathbf{p} = (0, \frac35, -\frac45)$, and check it with @eq:rsf-stereo-inverse.
3. The map $\mathbf{x}(u, v) = (u^3, v, 0)$ on $\mathbb{R}^2$ is smooth and is a homeomorphism onto the plane $z = 0$. Which condition of @def:rsf-regular-surface fails, and is the plane still a regular surface?
:::
