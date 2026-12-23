---
title: The Poincaré disc
---

Stereographic projection carries the sphere to the plane and keeps angles (@thm:sph-stereographic-conformal). The same idea, with the hyperboloid in place of the sphere, gives a flat picture of $\mathbf{H}^2$ with true angles.

::: definition def:pdh-disc (Poincaré disc)
Let $\mathbb{D} = \{ z \in \mathbb{C} : |z| < 1 \}$. The map $\sigma \colon \mathbf{H}^2 \to \mathbb{D}$ is
$$\sigma(x) = \frac{x_1 + i x_2}{1 + x_3}.$$
The **Poincaré disc** is $\mathbb{D}$ with the distance $d(\sigma x, \sigma y) = d(x, y)$ of @def:hyb-distance, and with the images of the hyperbolic lines as its lines.
:::

::: lean def:pdh-disc
:::

The point $\sigma(x)$ is where the segment from $(0, 0, -1)$ to $x$ meets the plane $x_3 = 0$, as in @fig:pdh-projection. Since $x_3 \ge 1$ and $x_1^2 + x_2^2 = x_3^2 - 1$, we have $|\sigma(x)|^2 = (x_3 - 1)/(x_3 + 1) < 1$. The map is a bijection onto $\mathbb{D}$, with the inverse
$$\sigma^{-1}(z) = \frac{1}{1 - |z|^2} \big( 2 \operatorname{Re} z, \ 2 \operatorname{Im} z, \ 1 + |z|^2 \big).$$
To check this, note that the vector on the right has the form $\langle x, x \rangle = (4|z|^2 - (1 + |z|^2)^2)/(1 - |z|^2)^2 = -1$ and $x_3 > 0$, and that $1 + x_3 = 2/(1 - |z|^2)$.

::: figure fig:pdh-projection {fig=g2-pdh-projection width=0.62}
The section $x_2 = 0$ of the hyperboloid. The segment from $(0, 0, -1)$ to a point $x$ of $\mathbf{H}^2$ meets the plane $x_3 = 0$ at $\sigma(x)$, inside the unit disc. The points far out on the hyperboloid go near the unit circle, and the asymptotes go to its two points $\pm 1$.
:::

The origin $e_3$ goes to $0$, and the point $p(t) = (\sinh t, 0, \cosh t)$ goes to $\sinh t / (1 + \cosh t) = \tanh(t/2)$. So
$$d(0, r) = 2 \operatorname{artanh} r = \ln \frac{1 + r}{1 - r} \qquad (0 \le r < 1),$$
and the unit circle is infinitely far from $0$. As $x$ runs to infinity along the ray of a lightlike vector $\ell$, the point $\sigma(x)$ tends to $(\ell_1 + i \ell_2)/\ell_3$. So the ideal points of @def:hyb-ideal-point become the points of the unit circle, as the map $\kappa$ of Chapter 10 showed.

## Distance and lines

::: proposition prop:pdh-distance-disc (Distance in the disc) {lean="none: this library has not stated it yet"}
For $z$ and $w$ in $\mathbb{D}$,
$$\cosh d(z, w) = 1 + \frac{2 |z - w|^2}{(1 - |z|^2)(1 - |w|^2)}.$$
:::

::: proof
With $x = \sigma^{-1} z$ and $y = \sigma^{-1} w$,
$$-\langle x, y \rangle = \frac{(1 + |z|^2)(1 + |w|^2) - 4 \operatorname{Re}(z \overline{w})}{(1 - |z|^2)(1 - |w|^2)}.$$
The numerator minus $(1 - |z|^2)(1 - |w|^2)$ is $2|z|^2 + 2|w|^2 - 4 \operatorname{Re}(z \overline{w}) = 2 |z - w|^2$.
:::

Since $\cosh d - 1 = 2 \sinh^2(d/2)$, the formula is also $\sinh(d/2) = |z - w| / \sqrt{(1 - |z|^2)(1 - |w|^2)}$.

Let $n$ be a unit spacelike vector, so that $L_n = \mathbf{H}^2 \cap n^{\perp}$ is a line (@prop:hyb-line-normal). For $x = \sigma^{-1}(z)$,
$$(1 - |z|^2) \langle x, n \rangle = 2 n_1 \operatorname{Re} z + 2 n_2 \operatorname{Im} z - n_3 (1 + |z|^2).$$
With $B = n_1 + i n_2$ we have $2 n_1 \operatorname{Re} z + 2 n_2 \operatorname{Im} z = \overline{B} z + B \overline{z}$. So $\sigma(L_n)$ is the part in $\mathbb{D}$ of the generalized circle with the triple
$$C_n = (-n_3, \ n_1 + i n_2, \ -n_3), \qquad |B|^2 - AC = n_1^2 + n_2^2 - n_3^2 = 1.$$
Here $A = C$, so $C_n$ is orthogonal to the unit circle by @lem:pdh-power-of-point. Conversely, a generalized circle orthogonal to the unit circle has a triple $(A, B, A)$, which we can scale so that $|B|^2 - A^2 = 1$, and then $n = (\operatorname{Re} B, \operatorname{Im} B, -A)$ gives it back. So the lines of $\mathbb{D}$ are the diameters, for $n_3 = 0$, and the arcs of circles that meet the unit circle at right angles, as in @fig:pdh-disc-lines.

::: figure fig:pdh-disc-lines {fig=g2-pdh-disc-lines width=0.5}
Lines of $\mathbb{D}$. Through the point $P$ pass two limiting parallels to the line $\ell$ (accent), which share an end with it, and many lines that do not meet $\ell$ at all.
:::

## Reflections and isometries

::: theorem thm:pdh-disc-isometric (Reflections are inversions) {lean="none: the proof is long and is left to a later pass"}
The inversion $\iota$ in the generalized circle $C_n$ maps $\mathbb{D}$ to itself and keeps the distance of @prop:pdh-distance-disc. It corresponds to the hyperbolic reflection in $L_n$: $\sigma(r_n(x)) = \iota(\sigma(x))$ for all $x$ in $\mathbf{H}^2$.
:::

::: proof
If $C_n$ is a line through $0$, then $\iota$ is a Euclidean reflection, which keeps $|z|$ and $|z - w|$. Otherwise $C_n$ is the circle with centre $a$ and radius $\rho$, and $|a|^2 = 1 + \rho^2$ since it is orthogonal to the unit circle. By @prop:pdh-inversion-complex, $\iota(z) = a + \rho^2 u / |u|^2$ with $u = z - a$. Expand $|z|^2 = |a|^2 + 2 \operatorname{Re}(\overline{a} u) + |u|^2$ and $|\iota z|^2$ in the same way, and use $1 - |a|^2 = -\rho^2$. This gives
$$1 - |\iota z|^2 = \frac{\rho^2 (1 - |z|^2)}{|z - a|^2}, \qquad |\iota z - \iota w| = \frac{\rho^2 |z - w|}{|z - a| \, |w - a|}.$$
The second identity holds since $\iota z - \iota w = \rho^2 (\overline{w} - \overline{z}) / ((\overline{z} - \overline{a})(\overline{w} - \overline{a}))$. The first shows that $\iota$ maps $\mathbb{D}$ to itself. Put both into @prop:pdh-distance-disc: the factors $\rho^2$, $|z - a|$ and $|w - a|$ cancel, so $\iota$ keeps the distance.

So $f = \sigma^{-1} \iota \sigma$ is a hyperbolic isometry, and by @thm:hyb-isometries it is a matrix $A$ in $\mathrm{O}^+(2,1)$. It fixes each point of $L_n$, since $\iota$ fixes each point of $C_n$. The line $L_n$ spans the plane $n^{\perp}$, so $A$ fixes $n^{\perp}$ pointwise and maps $n$ to a unit vector orthogonal to $n^{\perp}$, which is $n$ or $-n$. In the first case $A = I$, but $\iota$ is not the identity on $\mathbb{D}$. So $A n = -n$, and $A = r_n$.
:::

By @thm:hyb-three-reflections each isometry of $\mathbb{D}$ is a product of at most three inversions in circles orthogonal to the unit circle, and so it is a Möbius or an anti-Möbius map (@thm:pdh-inversive-mobius). These maps keep Euclidean angles, and they give the hyperbolic angles of @def:hyb-angle too. At $e_3$ the segment with the direction $u$ is $\cosh t \, e_3 + \sinh t \, u$, and $\sigma$ sends it to the radius $\tanh(t/2) (u_1 + i u_2)$. So at $0$ the hyperbolic angle between two segments is their Euclidean angle. An isometry moves each point to $0$ (@lem:hyb-transitive) and keeps both kinds of angle, so the hyperbolic angle equals the Euclidean angle at every point of $\mathbb{D}$.

::: theorem thm:pdh-disc-isometries (The isometries of the disc) {lean="none: the proof is long and is left to a later pass"}
The isometries of $\mathbb{D}$ are the maps
$$z \mapsto e^{i\theta} \frac{z - a}{1 - \overline{a} z} \qquad \text{and} \qquad z \mapsto e^{i\theta} \frac{\overline{z} - a}{1 - \overline{a} \, \overline{z}},$$
with $\theta$ real and $|a| < 1$. The first kind keep the orientation.
:::

::: proof
Let $\varphi_a(z) = (z - a)/(1 - \overline{a} z)$. A short computation gives
$$|1 - \overline{a} z|^2 - |z - a|^2 = (1 - |a|^2)(1 - |z|^2), \qquad \varphi_a(z) - \varphi_a(w) = \frac{(1 - |a|^2)(z - w)}{(1 - \overline{a} z)(1 - \overline{a} w)}.$$
The first identity gives $1 - |\varphi_a(z)|^2 = (1 - |a|^2)(1 - |z|^2)/|1 - \overline{a} z|^2$, so $\varphi_a$ maps $\mathbb{D}$ to itself. With the second, the factors cancel in @prop:pdh-distance-disc as in the proof of @thm:pdh-disc-isometric, so $\varphi_a$ is an isometry. The rotations $z \mapsto e^{i\theta} z$ and the reflection $z \mapsto \overline{z}$ keep $|z|$ and $|z - w|$, so all the maps of the list are isometries.

Conversely, let $f$ be an isometry and $b = f(0)$. Then $g = \varphi_b \circ f$ fixes $0$. Under $\sigma$ it is a matrix that fixes $e_3$, so $g = \operatorname{diag}(Q, 1)$ with $Q$ in $\mathrm{O}(2)$ (@lem:hyb-transitive). Since $\sigma$ commutes with $\operatorname{diag}(Q, 1)$, $g$ is $z \mapsto e^{i\theta} z$ or $z \mapsto e^{i\theta} \overline{z}$. Now $\varphi_b^{-1} = \varphi_{-b}$, and with $a = -e^{-i\theta} b$,
$$\varphi_{-b}(e^{i\theta} z) = \frac{e^{i\theta} z + b}{1 + \overline{b} e^{i\theta} z} = e^{i\theta} \frac{z - a}{1 - \overline{a} z}.$$
The case $g(z) = e^{i\theta} \overline{z}$ gives the second form. The maps of the first kind are Möbius maps, and those of the second kind are anti-Möbius maps.
:::

::: example ex:pdh-disc-distance (A distance in the disc)
For $z = 1/2$ and $w = i/2$, $|z - w|^2 = 1/2$ and $1 - |z|^2 = 1 - |w|^2 = 3/4$. So $\cosh d = 1 + 1/(9/16) = 25/9$, and $d \approx 1.681$. We can check this with Chapter 10. Each of the two points is at the distance $\ln 3$ from $0$, and the angle at $0$ is $\pi/2$, since the hyperbolic angle at $0$ is the Euclidean angle. So the hyperbolic Pythagoras theorem (@thm:hyb-pythagoras) gives $\cosh d = \cosh^2(\ln 3) = (5/3)^2 = 25/9$ too.
:::

::: check chk:pdh-disc
1. Find the distance in $\mathbb{D}$ from $0$ to $0.9$ and from $0$ to $0.99$.
2. Find the triple of the line of $\mathbb{D}$ with the normal $n = (\sqrt{2}, 0, 1)$, and its centre and radius.
3. Give the isometry of $\mathbb{D}$ that keeps the orientation, maps $1/2$ to $0$ and fixes the point $1$ of the unit circle.
:::
