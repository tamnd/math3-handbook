---
title: Length, area and circles
---

The distance of the models comes from the hyperboloid. Now we measure curves and regions in the models themselves, with a Euclidean integral and a weight that grows near the boundary.

## Length

::: definition def:pdh-length (Hyperbolic length)
Let $\gamma \colon [a, b] \to \mathbb{U}$ be a curve with a continuous derivative. Its **hyperbolic length element** is $|dz| / \operatorname{Im} z$, and its length is
$$L(\gamma) = \int_a^b \frac{|\gamma'(t)|}{\operatorname{Im} \gamma(t)} \, dt.$$
In $\mathbb{D}$ the length element is $2 |dz| / (1 - |z|^2)$.
:::

::: lean def:pdh-length
:::

The two elements agree under the Cayley map. From @prop:pdh-cayley-map, $\psi'(z) = 2i/(1 - z)^2$, so
$$\frac{|\psi'(z)|}{\operatorname{Im} \psi(z)} = \frac{2}{|1 - z|^2} \cdot \frac{|1 - z|^2}{1 - |z|^2} = \frac{2}{1 - |z|^2}.$$
An isometry $T$ of the first kind has $|T'(z)| = (ad - bc)/|cz + d|^2 = \operatorname{Im} T(z) / \operatorname{Im} z$ by the proof of @thm:pdh-half-plane-isometries, and the reflection $z \mapsto -\overline{z}$ keeps $|dz|$ and $\operatorname{Im} z$. So the isometries keep the length of each curve.

::: theorem thm:pdh-geodesics-shortest (Segments are shortest) {lean="none: the proof is long and is left to a later pass"}
Each curve from $z$ to $w$ has the length at least $d(z, w)$. The segment of the line from $z$ to $w$ has the length $d(z, w)$, and it is the only curve with this length, up to a change of the parameter.
:::

::: proof
Move the line through $z$ and $w$ to the imaginary axis by an isometry, so that $z = i y_1$ and $w = i y_2$ with $y_1 < y_2$. Write $\gamma = x + i y$. Then
$$L(\gamma) = \int_a^b \frac{\sqrt{x'^2 + y'^2}}{y} \, dt \ \ge\ \int_a^b \frac{|y'|}{y} \, dt \ \ge\ \int_a^b \frac{y'}{y} \, dt = \ln \frac{y_2}{y_1} = d(z, w).$$
Equality in the first step needs $x' = 0$, so $\gamma$ stays on the imaginary axis, and in the second it needs $y' \ge 0$, so $\gamma$ runs up the segment once.
:::

So the lines of the hyperbolic plane are its geodesics, as the great circles are on the sphere.

## Area

::: definition def:pdh-area (Hyperbolic area)
The **hyperbolic area** of a region $R$ of $\mathbb{U}$ is
$$\operatorname{area}(R) = \iint_R \frac{dx \, dy}{y^2}.$$
In $\mathbb{D}$ it is $\iint 4 \, dx \, dy / (1 - |z|^2)^2$.
:::

::: lean def:pdh-area
:::

A Möbius map $T$ multiplies small areas by $|T'(z)|^2$, since its derivative is a rotation and a dilation by $|T'(z)|$. With $|T'(z)| = \operatorname{Im} T(z) / \operatorname{Im} z$, the isometries keep the area. The Cayley map changes the weight of $\mathbb{D}$ into the weight of $\mathbb{U}$ by the same computation as for the length.

::: theorem thm:pdh-area-defect (Area and defect) {lean="none: the proof needs the hyperbolic area as an integral, and it is long"}
The area of a hyperbolic triangle with the angles $\alpha$, $\beta$, $\gamma$ is its defect $\pi - \alpha - \beta - \gamma$ (@def:hyb-defect). This holds also when some vertices are ideal points, with the angle $0$ there.
:::

::: proof
First let one vertex be the ideal point $\infty$. The two sides at $\infty$ are vertical half-lines, and the third side lies on a half-circle. After a map $z \mapsto kz + t$ with $k > 0$ and $t$ real, which is an isometry, the half-circle is the unit circle, and the finite vertices are $e^{i(\pi - \alpha)}$ and $e^{i\beta}$, where $\alpha$ and $\beta$ are their angles. Then
$$\operatorname{area} = \int_{-\cos \alpha}^{\cos \beta} \int_{\sqrt{1 - x^2}}^{\infty} \frac{dy}{y^2} \, dx = \int_{-\cos \alpha}^{\cos \beta} \frac{dx}{\sqrt{1 - x^2}} = \int_{\beta}^{\pi - \alpha} d\theta = \pi - \alpha - \beta,$$
with $x = \cos \theta$.

Now let $ABC$ be a triangle with the angles $\alpha$, $\beta$, $\gamma$. Extend the side $AC$ beyond $C$ to its end $P$. The triangle $ABP$ is the union of $ABC$ and $CBP$, which meet only along $BC$. Let $\delta$ be the angle of $CBP$ at $B$. The angle of $CBP$ at $C$ is $\pi - \gamma$. By the first case,
$$\operatorname{area}(ABC) = (\pi - \alpha - (\beta + \delta)) - (\pi - (\pi - \gamma) - \delta) = \pi - \alpha - \beta - \gamma.$$
If $C$ is ideal, use the first case at once. If $A$ is ideal and $B$ and $C$ are not, rename the vertices.
:::

In the first case the angle at $e^{i\beta}$ is $\beta$. The radius to $e^{i\beta}$ is perpendicular to the circle, and the vertical side is perpendicular to the real axis. So the angle between the side and the circle equals the angle between the radius and the real axis. The theorem answers the question of Chapter 10: the defect of a triangle is its area, as the excess of a spherical triangle is its area (@thm:sph-girard).

## Circles

::: theorem thm:pdh-circles (Hyperbolic circles) {lean="none: this library has not stated it yet"}
In $\mathbb{D}$ and in $\mathbb{U}$, each hyperbolic circle is a Euclidean circle, and each Euclidean circle inside the model is a hyperbolic circle. The circle with the centre $0$ and the radius $r$ in $\mathbb{D}$ is $|z| = \tanh(r/2)$. The circle with the centre $x_0 + i y_0$ and the radius $r$ in $\mathbb{U}$ has the Euclidean centre $x_0 + i y_0 \cosh r$ and the Euclidean radius $y_0 \sinh r$.
:::

::: proof
In $\mathbb{D}$ the circle with the centre $0$ is $|z| = \tanh(r/2)$, since $d(0, z) = 2 \operatorname{artanh} |z|$. An isometry moves each point to $0$, and it is a Möbius or an anti-Möbius map, so it sends Euclidean circles to Euclidean circles (@thm:pdh-inversion-circles). So each hyperbolic circle in $\mathbb{D}$ is a Euclidean circle, and the Cayley map gives the same in $\mathbb{U}$. In $\mathbb{U}$ the reflection $z \mapsto 2x_0 - \overline{z}$ fixes the centre, so the circle is symmetric about the line $\operatorname{Re} z = x_0$. It meets this line at $x_0 + i y_0 e^{-r}$ and $x_0 + i y_0 e^{r}$, by $d(ia, ib) = \ln(b/a)$. So its Euclidean centre is the midpoint $x_0 + i y_0 \cosh r$ and its radius is $y_0 \sinh r$. Conversely, a Euclidean circle in $\mathbb{U}$ with the centre $x_0 + iY$ and the radius $\rho < Y$ is the hyperbolic circle with $\tanh r = \rho / Y$ and $y_0 = \sqrt{Y^2 - \rho^2}$, and the Cayley map carries this to $\mathbb{D}$.
:::

So the hyperbolic centre is not the Euclidean centre: in $\mathbb{U}$ it lies below it, nearer the boundary, as @fig:pdh-circles shows.

::: figure fig:pdh-circles {fig=g2-pdh-circles width=0.62}
Hyperbolic circles of radius $1$ in $\mathbb{U}$ with the centres $i/2$, $i$ and $2i$ (dots). They are Euclidean circles, and each centre lies below the Euclidean centre. The three circles are congruent, since $z \mapsto 2z$ is an isometry.
:::

::: proposition prop:pdh-circumference (Circumference and area of a circle) {lean="none: the proof is long and is left to a later pass"}
A hyperbolic circle of radius $r$ has the circumference $2 \pi \sinh r$, and the disc it bounds has the area $4 \pi \sinh^2(r/2) = 2\pi (\cosh r - 1)$.
:::

::: proof
Put the centre at $0$ in $\mathbb{D}$, and let $s = \tanh(r/2)$. The circle $|z| = s$ has the length $2 \cdot 2 \pi s / (1 - s^2) = 2\pi \sinh r$, since $2 \tanh(r/2)/(1 - \tanh^2(r/2)) = \sinh r$. In polar coordinates the area is
$$\int_0^{2\pi} \int_0^s \frac{4 t \, dt}{(1 - t^2)^2} \, d\theta = 4 \pi \left( \frac{1}{1 - s^2} - 1 \right) = \frac{4 \pi s^2}{1 - s^2} = 4 \pi \sinh^2 (r/2).$$
:::

For small $r$ these are near $2 \pi r$ and $\pi r^2$, the Euclidean values. For large $r$ both grow like $\pi e^r$: the circumference and the area of a hyperbolic disc grow exponentially, while on the sphere they are bounded and in the plane they grow like $r$ and $r^2$.

::: check chk:pdh-metric
1. Find the hyperbolic length of the horizontal segment from $i$ to $1 + i$ in $\mathbb{U}$, and compare it with $d(i, 1 + i)$.
2. Find the area of a triangle with the angles $\pi/2$, $\pi/4$ and $\pi/8$.
3. Find the Euclidean centre and radius of the hyperbolic circle in $\mathbb{U}$ with the centre $i$ and the radius $\ln 2$.
:::
