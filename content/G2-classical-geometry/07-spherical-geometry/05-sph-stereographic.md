---
title: Stereographic projection
---

Stereographic projection maps the sphere to the plane. It keeps angles and maps circles to circles. We identify the plane $x_3 = 0$ of $\mathbb{R}^3$ with $\mathbb{R}^2$, and we write $N = (0, 0, 1)$ for the north pole.

::: definition def:sph-stereographic (Stereographic projection)
The **stereographic projection** of the sphere from $N$ is the map $s : S^2 \setminus \{ N \} \to \mathbb{R}^2$ that sends $x$ to the point where the line through $N$ and $x$ meets the plane $x_3 = 0$:
$$s(x) = \frac{(x_1, x_2)}{1 - x_3}.$$
:::

::: lean def:sph-stereographic
:::

The point $N + t(x - N)$ of the line has the third coordinate $0$ for $t = 1/(1 - x_3)$, which gives the formula. Let $r^2 = u^2 + v^2$. The inverse map is
$$s^{-1}(u, v) = \frac{(2u, \, 2v, \, r^2 - 1)}{r^2 + 1}.$$
To check this, note that the vector on the right has length $1$, since $4r^2 + (r^2 - 1)^2 = (r^2 + 1)^2$. Its third coordinate gives $1 - x_3 = 2/(r^2 + 1)$, so $s$ maps it to $(u, v)$. So $s$ is a bijection from $S^2 \setminus \{ N \}$ onto the plane. It fixes the equator and maps the southern hemisphere into the unit disc. @fig:sph-stereographic shows the map.

::: figure fig:sph-stereographic {fig=g2-sph-stereographic width=1}
(a) A section through $N$: the line from $N$ through $x$ meets the plane $x_3 = 0$ at $s(x)$. (b) The circle $C_1$ through $N$ maps to a line, and the circle $C_2$ maps to a circle. The figure program checks both images.
:::

## Circles go to circles

A circle on the sphere is the intersection of $S^2$ with a plane $\alpha x_1 + \beta x_2 + \gamma x_3 = h$, where $\alpha^2 + \beta^2 + \gamma^2 = 1$ and $|h| < 1$. It is a great circle when $h = 0$. It passes through $N$ exactly when $\gamma = h$.

::: theorem thm:sph-stereographic-circles (Stereographic projection and circles) {lean="none: Mathlib has stereographic projection, but not its action on circles"}
Let $C$ be the circle of $S^2$ in the plane $\alpha x_1 + \beta x_2 + \gamma x_3 = h$, as above.

1. If $C$ passes through $N$, then $s$ maps $C \setminus \{ N \}$ onto the line $\alpha u + \beta v = h$.
2. If $C$ does not pass through $N$, then $s$ maps $C$ onto the circle with the centre $(\alpha, \beta)/(h - \gamma)$ and the radius $\sqrt{1 - h^2} / |\gamma - h|$.
:::

::: proof
A point $(u, v)$ of the plane is the image of a point of $C$ exactly when $s^{-1}(u, v)$ satisfies the equation of the plane. Multiply that equation by $r^2 + 1$:
$$2\alpha u + 2\beta v + \gamma (r^2 - 1) = h (r^2 + 1), \quad \text{that is,} \quad (\gamma - h) r^2 + 2\alpha u + 2\beta v - (\gamma + h) = 0.$$
(1) If $\gamma = h$, the equation is $\alpha u + \beta v = h$. It is a line, because $\alpha^2 + \beta^2 = 1 - h^2 > 0$.

(2) If $\gamma \ne h$, divide by $\gamma - h$ and complete the squares:
$$\Bigl( u + \frac{\alpha}{\gamma - h} \Bigr)^2 + \Bigl( v + \frac{\beta}{\gamma - h} \Bigr)^2 = \frac{(\gamma + h)(\gamma - h) + \alpha^2 + \beta^2}{(\gamma - h)^2} = \frac{1 - h^2}{(\gamma - h)^2}.$$
The right side is positive, so this is the stated circle.
:::

The image of a great circle is a line through $0$ or a circle that meets the unit circle at two opposite points (@exr:sph-stereo-angles). The steps of the proof can be reversed, so each line and each circle of the plane is the image of a circle of the sphere.

## Angles are kept

The angle between two curves at a common point is the angle between their tangent vectors. A map is conformal when it keeps these angles.

::: theorem thm:sph-stereographic-conformal (Stereographic projection keeps angles) {lean="none: Mathlib has stereographic projection, but not the fact that it keeps angles"}
If two curves on $S^2 \setminus \{ N \}$ meet at the angle $\theta$, their images under $s$ meet at the angle $\theta$.
:::

::: proof
It is enough to prove the same claim for $F = s^{-1}$, since it then holds for the curves $s \circ \gamma$. Let $D = r^2 + 1$. Differentiation of the formula for $F$ gives
$$\frac{\partial F}{\partial u} = \frac{2}{D^2} \bigl( 1 + v^2 - u^2, \, -2uv, \, 2u \bigr), \qquad \frac{\partial F}{\partial v} = \frac{2}{D^2} \bigl( -2uv, \, 1 + u^2 - v^2, \, 2v \bigr).$$
With $p = 1 + v^2$ and $q = u^2$, the square of the first vector without its factor is $(p - q)^2 + 4u^2 v^2 + 4u^2 = (p - q)^2 + 4pq = (p + q)^2 = D^2$. So both vectors have the length $2/D$. Their inner product is
$$\frac{4}{D^4} \bigl( -2uv(1 + v^2 - u^2) - 2uv(1 + u^2 - v^2) + 4uv \bigr) = 0.$$
So the derivative of $F$ at $(u, v)$ is $2/D$ times a linear map that keeps lengths and angles. By the chain rule, this map sends the tangent vectors of two curves at a common point to those of their images, so the angle stays the same.
:::

The factor $2/(r^2 + 1)$ is $1$ on the unit circle and tends to $0$ far away, so the projection does not keep lengths.

## The antipodal map in the plane

Write the points of the plane as complex numbers $z = u + iv$, so that $s(x) = (x_1 + i x_2)/(1 - x_3)$. Then $|s(x)|^2 = (1 - x_3^2)/(1 - x_3)^2 = (1 + x_3)/(1 - x_3)$, and a short computation gives
$$s(-x) = -\frac{x_1 + i x_2}{1 + x_3} = -\frac{1}{\overline{s(x)}}.$$
In the same way, the reflection in the equator, $(x_1, x_2, x_3) \mapsto (x_1, x_2, -x_3)$, becomes the map $z \mapsto 1/\bar{z}$, the inversion in the unit circle. Chapter 11 uses such maps as the motions of the hyperbolic plane.

::: check chk:sph-stereographic
1. Compute $s(1, 0, 0)$, $s(0, 0, -1)$ and $s(0, 3/5, 4/5)$.
2. What is the image of the equator? Of a meridian?
3. Compute $s^{-1}(1, 1)$.
:::
