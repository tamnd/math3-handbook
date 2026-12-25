---
title: The classification
---

By @thm:ipl-three-reflections each isometry is a product of at most three reflections. We first find all products of two.

::: proposition prop:ipl-two-reflections (Two reflections) {lean="none: the proof is long and is left to a later pass"}
Let $\ell$ and $m$ be lines.

1. If $\ell$ and $m$ are parallel, let $\mathbf{w}$ be the vector from a point of $\ell$ to the nearest point of $m$. Then $\sigma_m \sigma_\ell = \tau_{2\mathbf{w}}$, the translation by twice the vector from $\ell$ to $m$.
2. If $\ell$ and $m$ meet at $P$, and $\theta$ is the angle that turns $\ell$ onto $m$ about $P$, then $\sigma_m \sigma_\ell = \rho_{P, 2\theta}$.
:::

@fig:ipl-two-reflections shows the two cases.

::: proof
(1) Let $\mathbf{n}$ be a unit normal of both lines, $p$ a point of $\ell$ and $q = p + \mathbf{w}$ the nearest point of $m$, so $\mathbf{w} = ((q - p) \cdot \mathbf{n}) \mathbf{n}$. For $y = \sigma_\ell(x)$ we have $y \cdot \mathbf{n} = -x \cdot \mathbf{n} + 2 p \cdot \mathbf{n}$. Then
$$\sigma_m(y) = y - 2 (y \cdot \mathbf{n} - q \cdot \mathbf{n}) \mathbf{n} = x + 2 \big( (q - p) \cdot \mathbf{n} \big) \mathbf{n} = x + 2\mathbf{w}.$$

(2) Let $\ell_0$ and $m_0$ be the lines through $O$ parallel to $\ell$ and $m$. The formula of @def:ipl-reflection with the point $P$ gives $\sigma_\ell(x) = P + \sigma_{\ell_0}(x - P)$, and the same for $m$. So $\sigma_m \sigma_\ell(x) = P + \sigma_{m_0} \sigma_{\ell_0}(x - P)$, and it is enough to treat the case $P = O$. Let $\ell$ and $m$ have the directions $\varphi$ and $\varphi + \theta$. By @prop:ipl-o2 the product is $S_{\varphi + \theta} S_\varphi$. Multiply out and use the addition formulas: $S_\beta S_\alpha = R_{2(\beta - \alpha)}$. So the product is $R_{2\theta}$.
:::

::: figure fig:ipl-two-reflections {fig=g2-ipl-two-reflections width=1}
Two reflections. The dashed outline is the image of the grey triangle in $\ell$, and the coloured triangle is the image of that in $m$. (a) In the parallel lines $\ell$ and $m$, at distance $d$, the triangle moves by $2d$. (b) In the lines $\ell$ and $m$ that meet at $P$ at the angle $\theta$, the triangle turns about $P$ by $2\theta$.
:::

Only the angle between the lines and the distance between them matter. So a rotation $\rho_{P, \alpha}$ is $\sigma_m \sigma_\ell$ for each pair of lines through $P$ at the angle $\alpha/2$, and we may choose one of the two lines freely. In the same way a translation $\tau_{\mathbf{v}}$ is $\sigma_m \sigma_\ell$ for each pair of lines perpendicular to $\mathbf{v}$ at the distance $\lVert \mathbf{v} \rVert / 2$. We use this freedom in @sec:ipl-composition.

Products of three reflections give one new type.

::: definition def:ipl-glide (Glide reflection)
A **glide reflection** is a map $\tau_{\mathbf{v}} \sigma_\ell$, where $\ell$ is a line and $\mathbf{v} \ne 0$ is a vector parallel to $\ell$. The line $\ell$ is its [axis]{.idx sub="of a glide reflection"}.
:::

::: lean def:ipl-glide
:::

The reflection and the translation commute, since $\sigma_\ell(x + \mathbf{v}) = \sigma_\ell(x) + \mathbf{v}$ when $\mathbf{v}$ is parallel to $\ell$. A glide reflection has no fixed point, because it moves each point of $\ell$ by $\mathbf{v}$ and each other point across $\ell$. Its square is the translation $\tau_{2\mathbf{v}}$. A trail of footprints in the sand is the pattern of a glide reflection, as in @fig:ipl-glide.

::: figure fig:ipl-glide {fig=g2-ipl-glide width=0.85}
Footprints along the axis $\ell$ of a glide reflection $g$. The map $g$ moves each left foot to the next right foot and each right foot to the next left foot. The map $g^2$ is the translation that moves each foot to the next foot of the same side.
:::

::: theorem thm:ipl-chasles (Classification of plane isometries) {lean="none: the proof is long and is left to a later pass"}
Each isometry of the plane is exactly one of the following:

1. the identity;
2. a translation $\tau_{\mathbf{v}}$ with $\mathbf{v} \ne 0$;
3. a rotation $\rho_{P, \theta}$ with $\theta$ not a multiple of $2\pi$;
4. a reflection $\sigma_\ell$;
5. a glide reflection.
:::

::: proof
Write the isometry as $f(x) = Ax + b$ by @thm:ipl-affine.

Let $f$ be direct. By @prop:ipl-o2, $A = R_\theta$. If $R_\theta = I$, then $f$ is the identity or a translation. Otherwise $\det(I - R_\theta) = 2 - 2\cos\theta > 0$, so the equation $x = R_\theta x + b$ has exactly one solution $c$. Then $b = c - R_\theta c$ and $f(x) = c + R_\theta(x - c) = \rho_{c, \theta}(x)$.

Let $f$ be opposite. By @prop:ipl-o2, $A = S_\varphi$, which fixes the unit vector $\mathbf{u}$ of the direction $\varphi$ and reverses the unit normal $\mathbf{n}$. Write $b = s\mathbf{u} + t\mathbf{n}$. Let $\ell$ be the line of the points $a\mathbf{u} + (t/2)\mathbf{n}$, for $a$ in $\mathbb{R}$. The point $(t/2)\mathbf{n}$ is on $\ell$, and $\mathbf{n}$ is a unit normal of $\ell$. So by @def:ipl-reflection
$$\sigma_\ell(x) = x - 2 (x \cdot \mathbf{n}) \mathbf{n} + t\mathbf{n} = Ax + t\mathbf{n},$$
since $x \mapsto x - 2(x \cdot \mathbf{n})\mathbf{n}$ is the reflection in the line through $O$ with the direction $\mathbf{u}$. Then $f = \tau_{s\mathbf{u}} \sigma_\ell$. This is a reflection if $s = 0$ and a glide reflection with axis $\ell$ if $s \ne 0$.

The five types differ in their fixed points and in the sign of $\det A$. The identity fixes each point, a translation none, a rotation one, a reflection a line, and a glide reflection none. Of the two types without fixed points, a translation is direct and a glide reflection is opposite.
:::

The theorem has the name of Michel Chasles, who classified the displacements of a rigid body in space in 1830 [@chasles1830]. The table counts the reflections that each type needs. A direct isometry needs an even number, and an opposite one an odd number, by @cor:ipl-orientation. A glide reflection has no fixed point, so it is not one reflection, and it needs three.

| Type | Fixed points | $\det A$ | Fewest reflections |
| --- | --- | --- | --- |
| identity | all | $1$ | $0$ |
| translation | none | $1$ | $2$ |
| rotation | one | $1$ | $2$ |
| reflection | a line | $-1$ | $1$ |
| glide reflection | none | $-1$ | $3$ |

::: check chk:ipl-classification
1. The lines $x = 1$ and $x = 4$ are $\ell$ and $m$. Find $\sigma_m \sigma_\ell$ and $\sigma_\ell \sigma_m$.
2. Find the type of $(x, y) \mapsto (-x + 2, y + 3)$, and its axis.
3. Can a product of four reflections be a glide reflection? Can it be a rotation?
:::
