---
title: Solutions
---

## Check yourself

::: answer chk:pdh-inversion
1. $1/(2 - 2i) = (1 + i)/4$.
2. The triple $(1, -2, 3)$ goes to $(3, -2, 1)$, which is $|z - 2/3|^2 = 1/9$: the circle with the centre $2/3$ and the radius $1/3$. The points $1$ and $3$ go to $1$ and $1/3$.
3. Yes: the squared distance of the centres is $4 = 1 + 3$.
:::

::: answer chk:pdh-inversive-group
1. The triple is $(1, -1, 0)$, so $M$ has the rows $(1, 0)$ and $(1, -1)$, and the inversion is $z \mapsto \overline{z}/(\overline{z} - 1)$.
2. $T(z) = (iz + 1)/(-iz + 1)$. It sends $0$ to $1$, $\infty$ to $i/(-i) = -1$, and $1$ to $(1 + i)/(1 - i) = i$.
3. No. The cross ratio $(2i, 1; i, -1) = 2i/(3 + i) = (1 + 3i)/5$ is not real. Also, the only circle through $1$, $i$ and $-1$ is the unit circle.
:::

::: answer chk:pdh-disc
1. $\ln(1.9/0.1) = \ln 19 \approx 2.944$ and $\ln 199 \approx 5.293$.
2. $\langle n, n \rangle = 2 - 1 = 1$. The triple is $(-1, \sqrt{2}, -1)$, which is $|z - \sqrt{2}|^2 = 1$: the centre $\sqrt{2}$ and the radius $1$. It meets the unit circle at right angles, since $2 = 1 + 1$.
3. $z \mapsto (z - 1/2)/(1 - z/2) = (2z - 1)/(2 - z)$, with $\theta = 0$ since $1$ must go to $1$.
:::

::: answer chk:pdh-half-plane
1. $\cosh d = 1 + 1/2 = 3/2$, so $d = \ln((3 + \sqrt{5})/2) \approx 0.962$.
2. The half-circle $|z| = \sqrt{2}$, with the ends $\pm \sqrt{2}$.
3. The matrix has the rows $(0, -1)$ and $(1, 0)$, real with the determinant $1$. The fixed points solve $z^2 = -1$, and the one in $\mathbb{U}$ is $i$.
:::

::: answer chk:pdh-metric
1. The length is $\int_0^1 dt = 1$, while $d(i, 1 + i) \approx 0.962$ by the previous check. The horizontal segment is not a line.
2. $\pi - \pi/2 - \pi/4 - \pi/8 = \pi/8$.
3. The centre $i \cosh(\ln 2) = 5i/4$ and the radius $\sinh(\ln 2) = 3/4$.
:::

::: answer chk:pdh-tilings
1. The circle $|z - i/2| = 1/2$ without the point $0$.
2. $\{3, 7\}$ and $\{5, 4\}$ are hyperbolic, with the tile areas $\pi - 6\pi/7 = \pi/7$ and $3\pi - 10\pi/4 = \pi/2$. $\{4, 4\}$ and $\{3, 6\}$ have $1/p + 1/q = 1/2$ and tile the Euclidean plane.
3. $s_3 s_2 (z) = 1/\overline{(1 - \overline{z})} = 1/(1 - z)$. Applying it three times gives $z \mapsto 1/(1 - z) \mapsto (z - 1)/z \mapsto z$. It is the rotation about $\omega$ by $2\pi/3$.
:::

::: answer chk:pdh-compute
1. $\lambda(0) = (1, 0, 0)$ and $\lambda(1/2) = (5/4, 1, 0)$, with the cross product $(0, 0, 1)$. The triple $(0, i, 0)$ is the line $2 \operatorname{Im} z = 0$, the real diameter.
2. $\lambda(1/2) = (5/4, 1, 0)$ and $\lambda(i/2) = (5/4, 0, 1)$, with the cross product $(1, -5/4, -5/4)$. The triple $(1, -5(1 + i)/4, 1)$ has the centre $5(1 + i)/4$ and the radius $\sqrt{50/16 - 1} = \sqrt{34}/4 \approx 1.458$.
:::

## Exercises

::: solution exr:pdh-invert-line
The line $z + \overline{z} - 2 = 0$ has the triple $(0, 1, -2)$, and its image is $(-2, 1, 0)$, which is $|z|^2 = \operatorname{Re} z$, or $|z - 1/2| = 1/2$. It is the circle with the centre $1/2$ and the radius $1/2$, and it passes through $0$, the image of $\infty$.
:::

::: solution exr:pdh-distance-disc
$d(0, 1/2) = \ln((1 + 1/2)/(1 - 1/2)) = \ln 3$. For the second, $\cosh d = 1 + 2 \cdot 1 / (9/16) = 41/9$, and $\cosh(2 \ln 3) = (9 + 1/9)/2 = 41/9$, so $d = 2 \ln 3$. The point $0$ lies on the segment from $-1/2$ to $1/2$, and the rotation by $\pi$ shows that it is the midpoint.
:::

::: solution exr:pdh-distance-half
$d(i, 2i) = \ln 2$. For the second, $\cosh d = 1 + 4/2 = 3$, so $d = \ln(3 + 2\sqrt{2}) \approx 1.763$.
:::

::: solution exr:pdh-cross-ratio-conjugate
Write $\iota(z) = M(\overline{z})$ with a Möbius map $M$. The cross ratio is a quotient of products of differences, so the conjugation $z \mapsto \overline{z}$ changes it into its conjugate, and $M$ keeps it (@thm:pmap-cross-ratio-invariant). If one point is $\infty$, use the formula of @lem:pmap-cross-ratio-coordinates with the factors of $\infty$ left out, and the same argument holds.
:::

::: solution exr:pdh-half-turn
$h = e^{i\pi} \varphi_a$, so $h$ is an isometry of the first kind by @thm:pdh-disc-isometries, and $h(0) = a$, $h(a) = 0$. Next,
$$h(h(z)) = \frac{a - (a - z)/(1 - \overline{a} z)}{1 - \overline{a}(a - z)/(1 - \overline{a} z)} = \frac{(1 - |a|^2) z}{1 - |a|^2} = z.$$
The map $h$ keeps the line through $0$ and $a$ and swaps the two points, so it fixes the midpoint $m$ of the segment. It is the rotation about $m$ by $\pi$, the half-turn.
:::

::: solution exr:pdh-orthogonal-through-two
If the circle $K$ through $z$ is orthogonal to the unit circle, the inversion $\iota_{0,1}$ maps $K$ onto itself (@thm:pdh-orthogonal-fixed), so $1/\overline{z}$ lies on $K$. Conversely, if $K$ passes through $z$ and $1/\overline{z} \ne z$, part 2 of @thm:pdh-orthogonal-fixed shows that $K$ is orthogonal to the unit circle. For $1/2$ and $(1 + i)/2$ the circle passes through $2$ too. Its centre lies on $\operatorname{Re} z = 5/4$, and equal distances to $1/2$ and $(1 + i)/2$ give the centre $5/4 + i/4$ and the radius $\sqrt{10}/4$. Its triple $(1, -(5 + i)/4, 1)$ has $A = C$, as it should.
:::

::: solution exr:pdh-circumference-half
$|z'(t)| = \sinh r$ and $\operatorname{Im} z = \cosh r + \sinh r \sin t$, so
$$L = \int_0^{2\pi} \frac{\sinh r \, dt}{\cosh r + \sinh r \sin t} = \frac{2 \pi \sinh r}{\sqrt{\cosh^2 r - \sinh^2 r}} = 2\pi \sinh r.$$
:::

::: solution exr:pdh-triangle-area
The area is $\pi - \pi/2 - \pi/4 - \pi/6 = \pi/12$. The longest side is the hypotenuse $c$, since $\cosh c = \cosh a \cosh b$. By @thm:hyb-dual-law-cosines with the right angle as $\gamma$, $\cosh c = \cot(\pi/4) \cot(\pi/6) = \sqrt{3}$, so $c \approx 1.146$.
:::

::: solution exr:pdh-classify-half
All three matrices have the determinant $1$. The map $(2z + 1)/(z + 1)$ has the fixed points $z^2 - z - 1 = 0$, so $(1 \pm \sqrt{5})/2$ on the boundary. It is the translation along the half-circle between them, and its trace $3$ exceeds $2$. The map $(z - 1)/z$ has $z^2 - z + 1 = 0$, so $\omega = (1 + i\sqrt{3})/2$ in $\mathbb{U}$. It is elliptic, the rotation about $\omega$ of order $3$ from @ex:pdh-two-inversions. The map $z/(z + 1)$ has $z^2 = 0$, so only the ideal point $0$. It is parabolic, with the trace $2$.
:::

::: solution exr:pdh-horocycle-length
On the arc $\operatorname{Im} z = 1$, so the length is $\int |dx| = |t|$. By @thm:pdh-distance-half-plane, $\cosh d = 1 + t^2/2$, so $2 \sinh^2(d/2) = t^2/2$ and $\sinh(d/2) = |t|/2$. For large $t$, $d \approx 2 \ln |t|$, which is much less than $|t|$.
:::

::: solution exr:pdh-inversion-circles-proof
Let $C$ have the centre $O$ and the radius $r$, and let $k \ne 0$ be the power of $O$ with respect to $K$. For $P$ on $K$ let $P^*$ be the second point where the line $OP$ meets $K$ ($P^* = P$ for a tangent). By @prop:cir-power, $\overrightarrow{OP^*} = (k / OP^2) \, \overrightarrow{OP}$ with the sign of $k$. The inversion gives $\overrightarrow{O \iota(P)} = (r^2/OP^2) \, \overrightarrow{OP} = (r^2/k) \, \overrightarrow{OP^*}$. As $P$ runs over $K$ so does $P^*$, so $\iota(K)$ is the image of $K$ under the dilation about $O$ by $r^2/k$, which is a circle.
:::

::: solution exr:pdh-disc-isometric-proof
With $x = \sigma^{-1}(z)$, $k = 2 \operatorname{Re}(\overline{B} z) - n_3 (1 + |z|^2)$. Multiply the coordinates of $r_n x = x - 2 \langle x, n \rangle n$ by $1 - |z|^2$: the first two give $2z - 2kB$ in complex form, and $1 + x_3$ gives $2 - 2k n_3$. So $\sigma(r_n x) = (z - kB)/(1 - k n_3)$. The inversion in $C_n = (-n_3, B, -n_3)$ is $(n_3 - B \overline{z})/(\overline{B} - n_3 \overline{z})$. Cross multiply:
$$(z - kB)(\overline{B} - n_3 \overline{z}) - (n_3 - B \overline{z})(1 - k n_3) = 2 \operatorname{Re}(\overline{B} z) - n_3(1 + |z|^2) - k(|B|^2 - n_3^2) = k - k = 0.$$
:::

::: solution exr:pdh-area-gauss
The segments from $P$ to the three vertices cut the ideal triangle into three triangles with two ideal vertices each. Their angles at $P$ add up to $2\pi$, so with $\pi - \theta_i$ for these angles, $\theta_1 + \theta_2 + \theta_3 = \pi$, and the areas add up to $\pi$ (@prop:pdh-ideal-area). Each such triple arises, by moving $P$. Let $\theta_3 \to 0$: then $f(\theta) + f(\pi - \theta) = \pi$. Put this back: $f(\theta_1) + f(\theta_2) = \pi - f(\pi - \theta_1 - \theta_2) = f(\theta_1 + \theta_2)$. A continuous additive function is $c\theta$, and $f(\theta) + f(\pi - \theta) = \pi$ gives $c = 1$.
:::

::: solution exr:pdh-tiling-angles
The vertex angle $\alpha(s)$ is a Euclidean angle in $\mathbb{D}$ and depends continuously on $s$. For small $s$ the circles of the sides have radii that tend to $\infty$, so the polygon tends to a Euclidean regular $p$-gon, with the angle $(p - 2)\pi/p$. As $s \to 1$ the vertices tend to ideal points, and two lines with a common end meet at the angle $0$ there, so $\alpha(s) \to 0$. If $1/p + 1/q < 1/2$, then $0 < 2\pi/q < (p - 2)\pi/p$, and the intermediate value theorem gives an $s$ with $\alpha(s) = 2\pi/q$.
:::

::: solution exr:pdh-tiling-count
For $\{7, 3\}$ the counts to the depths $0$ to $5$ are $1, 8, 29, 85, 232, 617$. For $\{5, 4\}$ they are $1, 6, 21, 61, 166, 441$, and for $\{4, 5\}$ they are $1, 5, 17, 45, 109, 257$. The layers grow by a factor near $2.6$ for $\{7, 3\}$ and $\{5, 4\}$ and near $2.3$ for $\{4, 5\}$. The depth grows like the distance from $0$, so the counts grow exponentially, as the area $4\pi \sinh^2(r/2) \approx \pi e^r$ does. In the Euclidean plane the count to the depth $k$ grows like $k^2$.
:::

::: solution exr:pdh-fuchsian
Move the common vertex to $0$ in $\mathbb{D}$. The two sides are diameters at the angle $\pi/l$, the reflections in them are Euclidean reflections, and their product is the rotation by $2\pi/l$ (@prop:ipl-two-reflections), of order $l$. The $(2, 3, 7)$ triangle has the area $\pi - \pi/2 - \pi/3 - \pi/7 = \pi/42$. A tile of $\{7, 3\}$ has the area $\pi/3 = 14 \cdot \pi/42$, and it is made of the $14$ triangles $O M V$ of the proof of @thm:pdh-tilings, with the angles $\pi/7$, $\pi/2$ and $\pi/3$.
:::

::: solution exr:pdh-beltrami
The line $L_n$ lies in the plane $n^{\perp}$ through $0$, and the projection from $0$ maps it into the line where $n^{\perp}$ meets the plane $x_3 = 1$. Since $x_1^2 + x_2^2 < x_3^2$, the image lies inside the unit disc, and the ends of $L_n$ go to two points of the unit circle. So the image is a chord. In $\mathbb{D}$, with $x = \sigma^{-1}(z)$, $(x_1 + i x_2)/x_3 = 2z/(1 + |z|^2)$. This is the Klein model of Chapter 12.
:::

::: solution exr:pdh-circle-limit
Move the line to the imaginary axis of $\mathbb{U}$. The equidistant curves are the rays $\arg z = \varphi$, which meet the real axis at the angle $\varphi$, and $\cosh h = 1/\sin \varphi$. Möbius maps keep angles, so the same holds in $\mathbb{D}$. Here $\cos \omega \approx 0.1742$, so $\omega \approx 79.97^\circ$, and $\cosh h = 1/\sin \omega \approx 1.0155$, so $h \approx 0.176$.
:::
