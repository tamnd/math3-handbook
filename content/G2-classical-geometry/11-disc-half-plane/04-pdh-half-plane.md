---
title: The half-plane
---

A Möbius map that sends the unit circle to a line sends the disc to a half-plane. This gives a second picture of the hyperbolic plane, in which the isometries are the real matrices.

::: definition def:pdh-half-plane (Half-plane model)
Let $\mathbb{U} = \{ z \in \mathbb{C} : \operatorname{Im} z > 0 \}$ and let $\psi(z) = i (1 + z)/(1 - z)$. The **half-plane model** is $\mathbb{U}$ with the distance $d(\psi z, \psi w) = d(z, w)$ of $\mathbb{D}$ and with the images of the lines of $\mathbb{D}$ as its lines.
:::

::: lean def:pdh-half-plane
:::

We call $\psi$ the Cayley map. The ideal points of $\mathbb{U}$ are the real numbers and the point $\infty$.

::: proposition prop:pdh-cayley-map (The Cayley map) {lean="none: this library has not stated it yet"}
The map $\psi$ is a Möbius map, and for $z$ and $w$ in $\mathbb{C} \setminus \{ 1 \}$
$$\operatorname{Im} \psi(z) = \frac{1 - |z|^2}{|1 - z|^2}, \qquad \psi(z) - \psi(w) = \frac{2 i (z - w)}{(1 - z)(1 - w)}.$$
So $\psi$ maps $\mathbb{D}$ onto $\mathbb{U}$ and the unit circle onto the real line with $\infty$. It sends $0$, $1$, $-1$ to $i$, $\infty$, $0$.
:::

::: proof
Multiply $\psi(z) = i(1 + z)/(1 - z)$ by $(1 - \overline{z})/(1 - \overline{z})$. The numerator becomes $i(1 + z - \overline{z} - |z|^2)$, whose imaginary part is $1 - |z|^2$, and the denominator becomes $|1 - z|^2$. For the second formula, $(1 + z)(1 - w) - (1 + w)(1 - z) = 2(z - w)$. So $\operatorname{Im} \psi(z) > 0$ exactly when $|z| < 1$, and $\psi$ maps $\mathbb{D}$ into $\mathbb{U}$. Its inverse $w \mapsto (w - i)/(w + i)$ maps $\mathbb{U}$ into $\mathbb{D}$, since $|w - i| < |w + i|$ when $\operatorname{Im} w > 0$.
:::

## Distance and lines

::: theorem thm:pdh-distance-half-plane (Distance in the half-plane)
For $z$ and $w$ in $\mathbb{U}$,
$$\cosh d(z, w) = 1 + \frac{|z - w|^2}{2 \operatorname{Im} z \operatorname{Im} w}.$$
:::

::: proof
Let $z = \psi(\zeta)$ and $w = \psi(\omega)$. By @prop:pdh-cayley-map,
$$\frac{|z - w|^2}{2 \operatorname{Im} z \operatorname{Im} w} = \frac{4 |\zeta - \omega|^2}{|1 - \zeta|^2 |1 - \omega|^2} \cdot \frac{|1 - \zeta|^2 |1 - \omega|^2}{2 (1 - |\zeta|^2)(1 - |\omega|^2)} = \frac{2 |\zeta - \omega|^2}{(1 - |\zeta|^2)(1 - |\omega|^2)},$$
which is $\cosh d(\zeta, \omega) - 1$ by @prop:pdh-distance-disc.
:::

::: lean thm:pdh-distance-half-plane
:::

For two points $i a$ and $i b$ on the imaginary axis, with $0 < a < b$, the formula gives $\cosh d = (a^2 + b^2)/(2ab) = \cosh \ln(b/a)$, so
$$d(i a, i b) = \ln \frac{b}{a}.$$
In particular $d(i, 2i) = \ln 2$, and the real axis is infinitely far from each point. The map $\psi$ is a Möbius map, so it keeps angles and sends generalized circles to generalized circles. The lines of $\mathbb{D}$ meet the unit circle at right angles, so the lines of $\mathbb{U}$ are the parts in $\mathbb{U}$ of the generalized circles that meet the real line at right angles. These are the vertical half-lines and the half-circles with their centres on the real line, as in @fig:pdh-half-plane.

::: figure fig:pdh-half-plane {fig=g2-pdh-half-plane width=0.9}
Left: lines of $\mathbb{D}$, with the diameter from $-1$ to $1$ (accent). Right: their images under the Cayley map $\psi$. The accent diameter becomes the imaginary axis, and lines with the end $1$ become vertical half-lines.
:::

## The isometries

::: theorem thm:pdh-half-plane-isometries (The isometries of the half-plane) {lean="none: the proof is long and is left to a later pass"}
The isometries of $\mathbb{U}$ are the maps
$$z \mapsto \frac{a z + b}{c z + d} \quad (ad - bc > 0) \qquad \text{and} \qquad z \mapsto \frac{a \overline{z} + b}{c \overline{z} + d} \quad (ad - bc < 0),$$
with $a$, $b$, $c$, $d$ real. The first kind keep the orientation, and they form a group isomorphic to $\mathrm{PSL}_2(\mathbb{R}) = \mathrm{SL}_2(\mathbb{R}) / \{ \pm I \}$.
:::

::: proof
For real $a$, $b$, $c$, $d$ and $T(z) = (az + b)/(cz + d)$,
$$\operatorname{Im} T(z) = \frac{(ad - bc) \operatorname{Im} z}{|cz + d|^2}, \qquad T(z) - T(w) = \frac{(ad - bc)(z - w)}{(cz + d)(cw + d)}.$$
If $ad - bc > 0$, the first formula shows that $T$ maps $\mathbb{U}$ to itself, and then the factors cancel in @thm:pdh-distance-half-plane, so $T$ is an isometry. The reflection $z \mapsto -\overline{z}$ is an isometry, and a map of the second kind is a map of the first kind after it, since $(a \overline{z} + b)/(c \overline{z} + d) = (-a(-\overline{z}) + b)/(-c(-\overline{z}) + d)$.

Conversely, each isometry is a product of at most three reflections (@thm:hyb-three-reflections), so it is enough to show that each reflection of $\mathbb{U}$ has the second form. A reflection of $\mathbb{D}$ is the inversion $\iota$ in a line $K$ of $\mathbb{D}$ (@thm:pdh-disc-isometric). The map $\psi \iota \psi^{-1}$ is anti-Möbius, fixes each point of the generalized circle $\psi(K)$, and is not the identity. The inversion in $\psi(K)$ has the same properties. The product of the two is a Möbius map that fixes three points of $\psi(K)$, so it is the identity by @prop:pdh-three-points, and the reflection is the inversion in $\psi(K)$. For the half-circle with the centre $x_0$ and the radius $r$ this is
$$z \mapsto x_0 + \frac{r^2}{\overline{z} - x_0} = \frac{x_0 \overline{z} + r^2 - x_0^2}{\overline{z} - x_0},$$
with the determinant $-r^2 < 0$. For the vertical line $\operatorname{Re} z = x_0$ it is $z \mapsto 2x_0 - \overline{z}$, with the determinant $-1$.

The real matrices act as in @thm:pdh-inversive-mobius, and a product of real matrices is real, with the product of the determinants. So the isometries are the maps of the list. A real matrix of positive determinant is a positive multiple of a matrix in $\mathrm{SL}_2(\mathbb{R})$, and two matrices of $\mathrm{SL}_2(\mathbb{R})$ give the same map only if they differ by the factor $\pm 1$ (@prop:pmap-pgl-kernel).
:::

The three types of @thm:hyb-classification are easy to see in $\mathbb{U}$. The map $z \mapsto z + 1$ fixes only $\infty$, so it is parabolic. The map $z \mapsto 2z$ fixes the ideal points $0$ and $\infty$, so it is a translation along the imaginary axis, by $\ln 2$. The map $z \mapsto (z \cos \theta + \sin \theta)/(-z \sin \theta + \cos \theta)$ fixes $i$, so it is elliptic. Its derivative at $i$ is $e^{2i\theta}$, so it is the rotation about $i$ by the angle $2\theta$.

## Distance from the cross ratio

::: proposition prop:pdh-distance-cross-ratio (Distance and the cross ratio) {lean="none: this library has not stated it yet"}
Let $z \ne w$ lie in $\mathbb{U}$, and let $p$ and $q$ be the ends of the line through them. Then
$$d(z, w) = \big| \ln (z, w; p, q) \big|,$$
with the cross ratio of @def:pmap-cross-ratio for complex numbers.
:::

::: proof
An isometry $T$ of the first kind maps $p$ and $q$ to $0$ and $\infty$. For real $p$ and $q$ take $T(z) = \pm (z - p)/(z - q)$, with the sign that makes the determinant positive; take $T(z) = z - p$ when $q = \infty$, and $T(z) = -1/(z - q)$ when $p = \infty$. It keeps the distance and the cross ratio (@thm:pmap-cross-ratio-invariant). The line through $T z$ and $T w$ has the ends $0$ and $\infty$, so it is the imaginary axis, and $T z = i a$ and $T w = i b$. By @lem:pmap-cross-ratio-coordinates,
$$(ia, ib; 0, \infty) = \frac{0 - ia}{0 - ib} = \frac{a}{b},$$
and $d(ia, ib) = |\ln(b/a)|$.
:::

::: check chk:pdh-half-plane
1. Find $d(i, 1 + i)$ in $\mathbb{U}$.
2. Find the line of $\mathbb{U}$ through $-1 + i$ and $1 + i$, and its ends.
3. Show that $z \mapsto -1/z$ is an isometry of $\mathbb{U}$ and find its fixed point.
:::
