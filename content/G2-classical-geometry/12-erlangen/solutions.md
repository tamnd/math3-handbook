---
title: Solutions
---

## Check yourself

::: answer chk:erl-program
1. No: the similarity $u \mapsto 2u$ doubles each length. Yes: affine maps keep ratios on a line (@prop:afg-ratio-kept), so they map the midpoint of $AB$ to the midpoint of the image.
2. In affine geometry yes: the map $(x, y) \mapsto (a x, b y)$ maps the unit circle to an ellipse with the half axes $a$ and $b$, and a translation and a rotation place it. In Euclidean geometry no, unless the ellipse is a circle of the same radius, since an isometry maps a circle to a circle of the same radius.
3. The angle sum, here $3\pi/2$. Isometries of $S^2$ keep angles (@thm:sph-isometries), so they keep the angle sum.
:::

::: answer chk:erl-hierarchy
1. No. The map $[x : y : z] \mapsto [x : y : x + z]$ is $(u, v) \mapsto (u, v) / (u + 1)$ on the chart near $0$. It maps $0$, $(1, 0)$ and $(2, 0)$ to $0$, $(\tfrac12, 0)$ and $(\tfrac23, 0)$. The point $(1, 0)$ is the midpoint of the first pair, but $(\tfrac12, 0)$ is not the midpoint of the images.
2. $\mathrm{AGL}_2(\mathbb{R})$. Affine maps keep parallel lines, but a projective map can move the line $z = 0$, and then two parallel lines go to lines that meet in the chart.
3. Affine maps do not keep angle bisectors, so the property is not affine. The similarities keep it, but their orbits on triangles are the classes of triangles with given angles, and the equilateral triangle fills only one orbit.
:::

::: answer chk:erl-homogeneous
1. The maps $u \mapsto Q(u - p) + p$ with $Q$ in $\mathrm{O}(2)$ and $p = (1, 2)$. With the translation $g(u) = u + p$ this is $g\,\mathrm{O}(2)\,g^{-1}$.
2. Yes, by @cor:ipl-triangles. No, since isometries keep distances.
3. The proof writes $C = [a + b]$ with the vectors $a$ and $b$ of $A$ and $B$. A point $[\lambda a + \mu b]$ equals $A$ when $\mu = 0$ and $B$ when $\lambda = 0$, so both coefficients can be made $1$ only when $C$ differs from $A$ and from $B$.
:::

::: answer chk:erl-cayley-klein
1. The chord is the first axis, with $a = -1$ and $b = 1$. The cross ratio is $(1)(0.4) / ((1)(1.6)) = \tfrac14$, so $d_K = \tfrac12 \log 4 = \log 2 \approx 0.693$, which is $\operatorname{artanh} 0.6$.
2. Yes. It comes from $\operatorname{diag}(-1, -1, 1) = R_\pi$, since $[-x_1 : -x_2 : x_3]$ has the chart point $-u$.
3. The unit vectors $(1, 0, 0)$ and $(1, 1, 0) / \sqrt{2}$ have the dot product $1/\sqrt{2}$, so $\theta = \pi/4$. The cross ratio is $e^{\mp i\pi/2} = \mp i$.
:::

::: answer chk:erl-three-reflections
1. $|v|^2 = 2$, so $r_v = I - v v^{\mathsf T}$, with the rows $(0, -1, 0)$, $(-1, 0, 0)$ and $(0, 0, 1)$. It exchanges the first two coordinates.
2. No. $\langle v, v \rangle = 1 - 1 = 0$, so $v$ is isotropic and the formula divides by $0$.
3. In $\mathrm{E}^2$ the line is $u_1 - \tfrac12 = 0$. In $\mathbf{H}^2$ the plane $m_1 \cdot x = 0$ is $\sinh 1 \, x_1 = (\cosh 1 - 1) x_3$, which meets the chart in $u_1 = (\cosh 1 - 1) / \sinh 1 = \tanh \tfrac12$.
:::

::: answer chk:erl-beyond
1. Five, by the sharpness argument. The identity needs none: it is the empty product.
2. $B(v, v) = 1$, so $r_v(x) = x - 2 x_1 (1, 0) = (-x_1, x_2)$. Then $B(r_v x, r_v y) = (-x_1)(-y_1) - x_2 y_2 = B(x, y)$.
3. $S^3$, $\mathrm{E}^3$ and $\mathbf{H}^3$.
:::

::: answer chk:erl-compute
1. The matrix has the rows $(1, 0, 0)$, $(0, 1, 2)$ and $(0, 0, 1)$, so $w = (0, 2, 1)$ and $m_1 = (0, 2, -2)$, the line $u_2 = 1$. Then $r_{m_1} A$ is the reflection $u \mapsto (u_1, -u_2)$, and step 4 adds $(0, 1, 0)$, the line $u_2 = 0$. Two reflections, in parallel lines at the distance $1$.
2. The first step moves $f(e_n)$ back to $e_n$. If $e_n$ is timelike, @thm:hyb-reverse-cauchy-schwarz makes $f(e_n) - e_n$ anisotropic, and after it the form on $e_n^{\perp}$ is definite. If a spacelike $e_n$ came first in an indefinite space, $f(e_n) - e_n$ could be a nonzero isotropic vector, which has no reflection.
3. Here $d = (\tfrac12, 0)$, so $\tfrac14 s^2 - 1 = 0$ and $a = -2$, $b = 2$. The cross ratio is $(0 + 2)(1 - 2) / ((0 - 2)(1 + 2)) = \tfrac13$, and the distance is $\tfrac12 \log 3$.
:::

## Exercises

::: solution exr:erl-stabilizer-euclidean
The map $u \mapsto Q u + t$ fixes $p$ when $t = p - Q p$, so the stabilizer is the set of the maps $u \mapsto Q(u - p) + p$ with $Q$ in $\mathrm{O}(2)$. An isometry that maps the set $\{(1, 0), (-1, 0)\}$ onto itself maps the midpoint $0$ of the two points to the midpoint of the images, which is $0$ again. So $t = 0$, and $Q e_1 = \pm e_1$. Then $Q e_2 = \pm e_2$, and there are four maps: $I$, $-I$, $\operatorname{diag}(1, -1)$ and $\operatorname{diag}(-1, 1)$.
:::

::: solution exr:erl-affine-triangles
The map is $u \mapsto M u + t$ with $t = (1, 1)$ and the columns $(2, 1)$ and $(1, 3)$ of $M$. The right angle at $(0, 0)$ between $(1, 0)$ and $(0, 1)$ goes to the angle at $(1, 1)$ between $(2, 1)$ and $(1, 3)$. Their dot product is $5$, so the cosine is $5 / (\sqrt 5 \sqrt{10}) = 1/\sqrt 2$, and the angle is $\pi/4$.
:::

::: solution exr:erl-klein-half
For $P = 0$ and $Q = (\tfrac12, 0)$, the cross ratio is $(1)(\tfrac12) / ((1)(\tfrac32)) = \tfrac13$, and $d_K = \tfrac12 \log 3 \approx 0.549$. For $(-\tfrac12, 0)$ and $(\tfrac12, 0)$ it is $(\tfrac12)(\tfrac12) / ((\tfrac32)(\tfrac32)) = \tfrac19$, and $d_K = \log 3 \approx 1.099$. The second value is twice the first: the point $0$ lies between the two points at the distance $\tfrac12 \log 3$ from each, and distances add along a line.
:::

::: solution exr:erl-klein-to-poincare
Let $s = \sqrt{1 - |u|^2}$. Then $\kappa^{-1}(u) = (u_1, u_2, 1) / s$, and
$$\sigma(\kappa^{-1}(u)) = \frac{u / s}{1 + 1/s} = \frac{u}{s + 1}.$$
For $u = (\tfrac12, 0)$, $s = \sqrt{3}/2$, and the image is $(1 / (2 + \sqrt 3), 0) = (2 - \sqrt 3, 0) \approx (0.268, 0)$. Since $s + 1 > 1$ for $|u| < 1$, the image of $u \ne 0$ lies on the same ray, nearer to $0$, and $0$ goes to $0$. As $|u| \to 1$, $s \to 0$ and the image tends to $u$, so the two discs have the same ends.
:::

::: solution exr:erl-elliptic-distance
The unit vectors $(1, 0, 1) / \sqrt 2$ and $(0, 1, 1) / \sqrt 2$ have the dot product $\tfrac12$, so $\theta = \pi/3$. The points of the line are $[x + \mu y] = [1 : \mu : 1 + \mu]$ with $x = (1, 0, 1)$ and $y = (0, 1, 1)$, and $[y]$ for $\mu = \infty$. Such a point lies on the conic when $1 + \mu^2 + (1 + \mu)^2 = 2(\mu^2 + \mu + 1) = 0$, that is $\mu = \omega = e^{2\pi i/3}$ or $\mu = \bar\omega$. So $A = [1 : \omega : 1 + \omega]$ and $B = [1 : \bar\omega : 1 + \bar\omega]$. With $p = 0$ and $q = \infty$ the factors with $q$ drop out, and $(A, B; P, Q) = (0 - \omega) / (0 - \bar\omega) = \omega^2 = e^{-2\pi i/3}$. Half the size of its argument is $\pi/3 = \theta$.
:::

::: solution exr:erl-affine-from-euclidean
Affine maps keep lines, parallelism and midpoints, and they multiply all areas by the same factor $|\det M|$, so ratios of areas are affine invariants. A parallelogram $ABCD$ has $C = B + D - A$, and an affine map keeps this relation. By @thm:afg-maps-basis an affine map sends $A$, $B$, $D$ to $(0, 0)$, $(1, 0)$, $(0, 1)$, and so the parallelogram to the unit square. Its diagonals meet at $(\tfrac12, \tfrac12)$, the midpoint of each, so by @prop:erl-transfer this holds for all parallelograms. For the second fact, take the triangle $(0, 0)$, $(1, 0)$, $(0, 1)$ of the area $\tfrac12$. The midpoints $(\tfrac12, 0)$, $(\tfrac12, \tfrac12)$ and $(0, \tfrac12)$ span a triangle of the area $\tfrac18$, and the ratio is $\tfrac14$.
:::

::: solution exr:erl-sphere-quotient
Let $w$ lie in $S^2$. Choose a unit vector $u$ orthogonal to $w$, and let $v = w \times u$. The matrix with the columns $u$, $v$, $w$ is orthogonal with the determinant $1$, and it maps $e_3$ to $w$. A matrix of $\mathrm{SO}(3)$ that fixes $e_3$ is $\operatorname{diag}(Q, 1)$ as in @ex:erl-three-quotients, and $\det Q = 1$, so $Q = R_\theta$. By @thm:erl-homogeneous, $S^2 = \mathrm{SO}(3) / \mathrm{SO}(2)$. The rotation $g$ about $e_2$ by $\pi/2$, with the rows $(0, 0, 1)$, $(0, 1, 0)$ and $(-1, 0, 0)$, maps $e_3$ to $e_1$. Then $g \operatorname{diag}(R_\theta, 1) g^{-1}$ fixes $e_1$, and it has the rows $(1, 0, 0)$, $(0, \cos \theta, -\sin \theta)$ and $(0, \sin \theta, \cos \theta)$: the rotations about the first axis.
:::

::: solution exr:erl-form-reflection-example
The form has $G = \operatorname{diag}(1, -1)$, so $w = G v = (2, -1)$ and $q = 3$. Then $r_v = I - \tfrac23 v w^{\mathsf T}$ has the rows $(-\tfrac53, \tfrac43)$ and $(-\tfrac43, \tfrac53)$. It maps $(1, 2)$ to $(-\tfrac53 + \tfrac83, -\tfrac43 + \tfrac{10}{3}) = (1, 2)$, and $v$ to $(-2, -1)$. It keeps the hyperbola, since it keeps $B$, but it maps $(1, 0)$ to $(-\tfrac53, -\tfrac43)$, a point of the other branch. So $r_v$ exchanges the two branches.
:::

::: solution exr:erl-compute-decompose
The glide has the matrix with the rows $(1, 0, 2)$, $(0, -1, 0)$, $(0, 0, 1)$. Decompose gives $m_1 = (2, 0, -2)$, the line $u_1 = 1$, which bisects $0$ and $(2, 0)$. Then $r_{m_1} A$ is $u \mapsto -u$, the rotation by $\pi$, and step 5 adds $(-1, 0, 0)$ and $(0, 1, 0)$, the lines $u_1 = 0$ and $u_2 = 0$. A glide reflection reverses orientation and fixes no point, so it needs three. For $B_1 R_{\pi/2}$, $w = (\sinh 1, 0, \cosh 1)$ and $m_1 = (1.1752, 0, -0.5431)$, the chord $u_1 = \tanh \tfrac12$. Then $r_{m_1} B_1$ is the reflection in the line $x_1 = 0$, so $r_{m_1} A$ has the block with the rows $(0, 1)$ and $(1, 0)$, the reflection in the line at the angle $\pi/4$. Step 4 adds $(-0.7071, 0.7071, 0)$. Two reflections: $A$ is a rotation about a point, with the trace $\cosh 1 < 3$. In both cases the product of the reflections agrees with $A$ to $10^{-15}$.
:::

::: solution exr:erl-three-reflections-axis
Let $\delta = \det A = \pm 1$. Since $A A^{\mathsf T} = I$ and $\delta^2 = 1$,
$$A - \delta I = A (I - \delta A^{\mathsf T}) = -\delta A (A^{\mathsf T} - \delta I).$$
Take determinants: $\det(A - \delta I) = (-\delta)^3 \delta \det(A - \delta I) = -\det(A - \delta I)$, so it is $0$. Let $u$ be a unit vector with $A u = \delta u$. If $\delta = 1$, $A$ fixes $u$ and keeps the plane $u^{\perp}$, where it is a rotation. A rotation of a plane is a product of two reflections in lines of the plane, and the reflections $r_x$ with $x$ in $u^{\perp}$ fix $u$, so $A$ is a product of two reflections. If $\delta = -1$, then $r_u A$ fixes $u$ and has the determinant $1$, so it is a product of two reflections, and $A$ of three.
:::

::: solution exr:erl-cd-sharp
The rotation $R_\theta$ of $\mathbb{R}^2$ fixes only $0$ when $\theta$ is not a multiple of $2\pi$, so $\operatorname{diag}(R_\theta, R_\varphi)$ fixes only $0$. A product of $k$ reflections fixes the intersection of $k$ hyperplanes, of dimension at least $4 - k$. So $k \ge 4$. Conversely $R_\theta = S_{\theta/2} S_0$ in the first plane and $R_\varphi = S_{\varphi/2} S_0$ in the second, and the four reflections of $\mathbb{R}^4$ in the vectors $(-\sin \tfrac{\theta}{2}, \cos \tfrac{\theta}{2}, 0, 0)$, $(0, 1, 0, 0)$, $(0, 0, -\sin \tfrac{\varphi}{2}, \cos \tfrac{\varphi}{2})$ and $(0, 0, 0, 1)$ give the rotation.
:::

::: solution exr:erl-klein-perpendicular
Take unit normals $m$ and $n$. Since the lines meet, $|\langle m, n \rangle| < 1$, and by @prop:hyb-two-reflections the angle $\theta$ has $\cos \theta = |\langle m, n \rangle|$. So the angle is right exactly when $\langle m, n \rangle = 0$. The line of $\mathbb{RP}^2$ that holds $\kappa(L_n)$ is the set of the $[x]$ with $\langle x, n \rangle = 0$ (proof of @thm:erl-klein-isometric), so it passes through $[m]$ exactly when $\langle m, n \rangle = 0$. The conic $C$ has the matrix $J$, and the polar of $[m]$ is the set of the $[x]$ with $m^{\mathsf T} J x = \langle x, m \rangle = 0$, the line of $\kappa(L_m)$. So $[m]$ is its pole. The chord $u_1 = \tfrac12$ is the line $x_1 - \tfrac12 x_3 = 0$, so $m = (1, 0, \tfrac12)$, and the pole is the chart point $(2, 0)$. The ends of the chord are $(\tfrac12, \pm \tfrac{\sqrt 3}{2})$, and the tangent to the unit circle at $(\tfrac12, \tfrac{\sqrt 3}{2})$ is $\tfrac12 u_1 + \tfrac{\sqrt 3}{2} u_2 = 1$, which passes through $(2, 0)$. By symmetry so does the other tangent.
:::

::: solution exr:erl-degenerate
A vector $v$ is anisotropic when $v' = (v_1, v_2) \ne 0$. Since $B(e_3, v) = 0$, $r_v(e_3) = e_3$. For $x = (x', x_3)$,
$$r_v(x) = x - \frac{2\, x' \cdot v'}{|v'|^2} v,$$
whose first two coordinates are $H x'$, with $H$ the reflection of $\mathbb{R}^2$ in $v'$, and whose last coordinate is $x_3 + c \cdot x'$ with $c = -2 v_3 v' / |v'|^2$. So each product of reflections fixes $e_3$. The map $(x', x_3) \mapsto (x', 2 x_3)$ keeps $B$ and maps $e_3$ to $2 e_3$, so it is not a product of reflections.
:::

::: solution exr:erl-principal-group
A motion followed by a dilation $u \mapsto k u$ is a similarity, and each similarity has this form (@prop:ipl-similarity-form). The reflections lie in $\mathrm{E}(2)$, so the group generated by the three kinds of maps is $\mathrm{Sim}(2)$. A similarity $u \mapsto k Q u + b$ fixes $0$ exactly when $b = 0$. Similarities keep angles, so "the triangle has a right angle" is geometric. The map $u \mapsto 2u$ doubles the length of $AB$, so "the length is $1$" is not geometric: for Klein, a length becomes geometric only after a unit is chosen.
:::

::: solution exr:erl-laguerre
On the line $z = 0$ use the coordinate $t$ of the point $[1 : t : 0]$. Then $I$, $\bar I$, $L_\alpha$, $L_\beta$ have $t = i$, $-i$, $\tan \alpha$, $\tan \beta$ (if $\cos \alpha = 0$, rotate both lines first, which changes nothing). Since $\tan \alpha - i = -i e^{i\alpha} / \cos \alpha$ and $\tan \alpha + i = i e^{-i\alpha} / \cos \alpha$, @lem:pmap-cross-ratio-coordinates gives
$$(I, \bar I; L_\alpha, L_\beta) = \frac{(\tan \alpha - i)(\tan \beta + i)}{(\tan \alpha + i)(\tan \beta - i)} = \frac{(-i e^{i\alpha})(i e^{-i\beta})}{(i e^{-i\alpha})(-i e^{i\beta})} = e^{2i(\alpha - \beta)}.$$
So $\beta - \alpha = \pm \tfrac{1}{2i} \log (I, \bar I; L_\alpha, L_\beta)$ up to multiples of $\pi$. Similarities map the pair $\{I, \bar I\}$ onto itself, which is why they keep angles.
:::

::: solution exr:erl-transfer-conic
A point $[x : y : z]$ of the conic with $x \ne 0$ is $[1 : t : t^2]$ with $t = y / x$. If $x = 0$, then $y = 0$ and the point is $[0 : 0 : 1]$. So $\nu$ is onto, and it is injective since $t$ is read off from the point. For $t \ne -d/c$,
$$\nu(g(t)) = [(c t + d)^2 : (a t + b)(c t + d) : (a t + b)^2].$$
Expand: the matrix $M$ with the rows $(d^2, 2cd, c^2)$, $(bd, ad + bc, ac)$ and $(b^2, 2ab, a^2)$ gives $\nu(g(t)) = [M (1, t, t^2)^{\mathsf T}]$, and the formula holds also at $t = -d/c$ and $t = \infty$. Its determinant is $(ad - bc)^3 \ne 0$. So $f_M$ maps the conic onto itself and acts on it as $g$ acts on $\mathbb{RP}^1$, and $\nu$ carries cross ratios on $\mathbb{RP}^1$ to an invariant of four points of the conic. With the conic as the absolute this is the hyperbolic plane of @sec:erl-cayley-klein, and its ends form a copy of the projective line.
:::

::: solution exr:erl-product-geometry
$\mathrm{O}(3)$ acts transitively on $S^2$, and the translations act transitively on $\mathbb{R}$, so $G$ acts transitively on $X$. The pair $(A, h)$ fixes $(e_3, 0)$ exactly when $A e_3 = e_3$ and $h(0) = 0$. So $H = \mathrm{O}(2) \times \{s \mapsto \pm s\}$, and $X = G / H$ by @thm:erl-homogeneous. At $(e_3, 0)$ an element $(\operatorname{diag}(Q, 1), \pm 1)$ of $H$ acts on a direction $(\xi, \tau)$, with $\xi$ tangent to $S^2$ and $\tau$ along $\mathbb{R}$, as $(Q \xi, \pm \tau)$. So $(0, \tau)$ goes to $(0, \pm \tau)$, which is again along $\mathbb{R}$. In $S^3$, $\mathrm{E}^3$ and $\mathbf{H}^3$ the stabilizer acts transitively on the directions at a point, and in $S^2 \times \mathbb{R}$ it does not.
:::
