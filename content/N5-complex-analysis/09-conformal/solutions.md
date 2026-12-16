---
title: Solutions
---

## Check yourself

::: answer chk:conf-conformal
1. Here $f'(z) = 3z^2 - 3$, so $f$ is conformal except at $\pm 1$. There $f''(\pm 1) = \pm 6 \ne 0$, so $f(z) - f(\pm 1)$ has a zero of order $2$, and angles are doubled.
2. With $u = x^3 + xy^2$ and $v = x^2 y + y^3$, the Jacobian matrix at $1$ is $\operatorname{diag}(3, 1)$. It is not the multiplication by a complex number, so $f$ is not conformal at $1$: the angle $\frac{\pi}{4}$ from $1$ to $1 + i$ goes to the angle from $3$ to $3 + i$.
3. For $0 < y < \pi$, $e^{x + iy}$ has the argument $y \in (0, \pi)$, and every point of $\mathbb{H}$ arises once by @prop:cps-exp-strip. The derivative $e^z$ has no zeros.
:::

::: answer chk:conf-mobius
1. The matrices are $A = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$ and $B = \begin{pmatrix} 2 & -1 \\ 0 & 1 \end{pmatrix}$. Then $BA = \begin{pmatrix} 1 & 2 \\ 1 & 0 \end{pmatrix}$ gives $\frac{z + 2}{z}$, and $AB = \begin{pmatrix} 2 & 0 \\ 2 & -1 \end{pmatrix}$ gives $\frac{2z}{2z - 1}$.
2. By part 2 of @thm:conf-mobius-group the inverse is $\frac{-iw - i}{-w + 2} = \frac{i(w + 1)}{w - 2}$.
3. The circle passes through $0$, so its image is a line. It contains $2$ and $1 + i$, whose images are $\frac12$ and $\frac{1 - i}{2}$, so the image is the line $\operatorname{Re} w = \frac12$.
:::

::: answer chk:conf-cross-ratio
1. The map $\frac{1 - z}{1 + z}$ sends $1, 0, -1$ to $0, 1, \infty$, and $w \mapsto iw$ sends $0, 1, \infty$ to $0, i, \infty$. So $T(z) = i \frac{1 - z}{1 + z}$.
2. $(i, 1, -1, -i) = \frac{(i - 1)(-1 + i)}{(2i)(-2)} = \frac{-2i}{-4i} = \frac12$. It is real, so the points lie on one circle, the unit circle.
3. By @eq:conf-symmetric-circle, $3^* = 1 + \frac{1}{2} = \frac32$.
:::

::: answer chk:conf-disc
1. The turn $z \mapsto -iz$ works. In general $\varphi_{-b} \circ \varphi_a$ sends $a$ to $b$.
2. The map $z \mapsto 3z + 2$, with the matrix $\begin{pmatrix} \sqrt3 & 2/\sqrt3 \\ 0 & 1/\sqrt3 \end{pmatrix}$.
3. The matrix is real with determinant $2 - 1 = 1$, so @prop:conf-half-plane-automorphisms applies.
:::

::: answer chk:conf-schwarz
1. Equality holds in the Schwarz lemma at $z_0 = \frac12$, so $f(z) = e^{i\theta} z$, and $f(\frac12) = \frac12$ gives $f(z) = z$.
2. By @thm:conf-schwarz-pick at $z = 0$, $|f'(0)| \le 1 - \frac14 = \frac34$. The map $\varphi_{-1/2}$ has $\varphi_{-1/2}(0) = \frac12$ and the derivative $\frac34$ at $0$.
3. $d(0, \frac12) = \log 3$. For the second pair $\rho = \frac{1}{5/4} = \frac45$, so $d = \log 9$.
:::

::: answer chk:conf-types
1. The map $\frac1z$ fixes $\pm 1$, and its matrix times $i$ has determinant $1$ and trace $0$, so it is elliptic with $k = -1$. The map $-\frac1z$ fixes $\pm i$ and is elliptic with $k = -1$ for the same reason.
2. The matrix $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ has trace $2$, so the map is parabolic with the fixed point $0$. Its $n$-th power is $\begin{pmatrix} 1 & 0 \\ n & 1 \end{pmatrix}$, so $T^n(z) = \frac{z}{nz + 1}$.
3. It fixes $\infty$ and $\frac{1}{1 - 2i}$, and the multiplier there is $2i$. Since $|2i| \ne 1$ and $2i$ is not positive, the map is loxodromic.
:::

::: answer chk:conf-catalogue
1. The map $z^3$ sends the sector onto $\mathbb{H}$, so $\frac{z^3 - i}{z^3 + i}$ works.
2. The first quadrant.
3. The ellipse $\frac{u^2}{(10/3)^2} + \frac{v^2}{(8/3)^2} = 1$.
:::

::: answer chk:conf-schwarz-christoffel
1. The angles at $f(0)$ and $f(1)$ are right angles, and the vertex $f(\infty)$ has the angle $0$. On $(0, 1)$ the integrand is $\frac{-i}{\sqrt{t(1 - t)}}$, so $f(1) = -i\pi$. The image is the half strip $\{ \operatorname{Re} w > 0, \ -\pi < \operatorname{Im} w < 0 \}$.
2. $\alpha_k = 1 - \frac{\text{angle}}{\pi}$ gives $\frac12, \frac34, \frac34$, with the sum $2$.
3. On $(1, \frac1k)$ the factor $\sqrt{1 - \zeta^2}$ is $-i\sqrt{\zeta^2 - 1}$, and the other factor is positive, so $f'$ is $i$ times a positive number.
:::

::: answer chk:conf-transfer
1. $z^2$ maps the quadrant onto $\mathbb{H}$, so $u = \frac{1}{\pi} \arg z^2 = \frac{2}{\pi} \arg z$.
2. $u \circ f = |z|^4 = (x^2 + y^2)^2$ has the Laplacian $16 |z|^2$, and $|f'|^2 \Delta u = |2z|^2 \cdot 4 = 16 |z|^2$.
3. $\operatorname{Im} F = y (1 - \frac{1}{x^2 + y^2})$ vanishes on the real axis. At $\pm i$, $F'(z) = 1 - \frac{1}{z^2} = 2$, so the speed is twice the speed at $\infty$.
:::

## Solutions

::: solution exr:conf-images
1. In @eq:conf-circle the line has $A = 0$, $\beta = \frac{i}{2}$ and $D = -1$. The proof of @thm:conf-circles gives $-w\bar w + \frac{i}{2} (w - \bar w) = 0$, that is, $|w|^2 + \operatorname{Im} w = 0$, the circle $|w + \frac{i}{2}| = \frac12$.
2. $T(1) = -2$, $T(-1) = 0$ and $T(i) = \frac{-1 - 3i}{5}$. These lie on the circle $|w + 1| = 1$, which is the image. Since $T(0) = -\frac12$, the disc goes onto $|w + 1| < 1$.
3. $|T(iy)| = \frac{|iy - 1|}{|iy + 1|} = 1$, so the image is the unit circle.
:::

::: solution exr:conf-zero-one-inf
Write $T(0) = \frac{b}{d}$, $T(\infty) = \frac{a}{c}$ and $T(1) = \frac{a + b}{c + d}$.

1. $T(z) = -\frac{iz + 1}{z + i}$, with the matrix $\frac{1}{\sqrt2} \begin{pmatrix} i & 1 \\ -1 & -i \end{pmatrix}$.
2. $T(z) = \frac{z - 1}{z}$, with the matrix $\begin{pmatrix} 1 & -1 \\ 1 & 0 \end{pmatrix}$.
3. $T(z) = \frac{3z + 1}{z + 1}$, with the matrix $\frac{1}{\sqrt2} \begin{pmatrix} 3 & 1 \\ 1 & 1 \end{pmatrix}$.
:::

::: solution exr:conf-fixed-types
1. Trace $2$ and determinant $1$: parabolic, with the fixed point $0$ and $\frac{1}{T(z)} = \frac1z + 2$.
2. Determinant $4$, so the normalised trace squared is $\frac{16}{4} = 4$: parabolic, with the fixed point $1$.
3. Determinant $-2$ and trace $2i$, so $\tau^2 = \frac{-4}{-2} = 2$: elliptic. The fixed points are $\pm 1$, and $T'(1) = \frac{-2}{(1 + i)^2} = i$.
4. The fixed points are $\infty$ and $-3$, and $T'(-3) = 2$: hyperbolic.
:::

::: solution exr:conf-concyclic
1. The argument of a product is the sum of the arguments modulo $2\pi$.
2. Let the points lie on a circle. Let $z$ and $z_2$ lie on the same arc between $z_1$ and $z_3$. Then the angles at $z$ and at $z_2$ over the chord $z_1 z_3$ are equal by the inscribed angle theorem, so the difference in part 1 is $0$. If they lie on different arcs, the angles add up to $\pi$, and the difference is $\pi$ modulo $2\pi$. In both cases the cross-ratio is real.
3. All the differences are real multiples of one direction $e^{i\theta}$, so each quotient is real.
:::

::: solution exr:conf-half-plane-disc
1. If $f$ is such a map, $f \circ C^{-1}$ is an automorphism of $\mathbb{D}$ that fixes $0$, so it is a turn by @thm:conf-disc-automorphisms.
2. $C'(i) = \frac{2i}{(2i)^2} = -\frac{i}{2}$, so $e^{i\theta} = i$, and $f(z) = i \frac{z - i}{z + i}$.
3. $z \mapsto iz$ sends the right half plane onto $\mathbb{H}$ and $1$ to $i$, so $C(iz) = \frac{z - 1}{z + 1}$ works.
:::

::: solution exr:conf-sector-power
1. The sector $0 < \arg w < \frac{3\pi}{4}$, and the same sector minus $\overline{\mathbb{D}}$.
2. $z^4$ sends the sector onto $\mathbb{H}$ and $e^{i\pi/8}$ to $i$, so $\frac{z^4 - i}{z^4 + i}$ works.
3. With $\arg z \in (0, 2\pi)$, the root $\sqrt z = |z|^{1/2} e^{i \arg z / 2}$ maps the region onto $\mathbb{H}$, and $\frac{\sqrt z - i}{\sqrt z + i}$ maps it onto $\mathbb{D}$.
:::

::: solution exr:conf-distance-zero-r
1. $\frac{2}{1 - t^2} = \frac{1}{1 - t} + \frac{1}{1 + t}$ has the primitive $\log \frac{1 + t}{1 - t}$, and $\rho(0, r) = r$.
2. $\rho(0, z) = |z|$. So $d(0, \frac{i}{2}) = \log 3$. For the second pair $\rho = \frac{|i - 1|/2}{|1 - i/4|} = 0.6860$ and $d = 1.6807$.
3. Here $\rho(r, s) = \frac{s - r}{1 - rs}$, and the addition rule for $\tanh$ gives $\operatorname{artanh} s - \operatorname{artanh} r = \operatorname{artanh} \frac{s - r}{1 - rs}$.
:::

::: solution exr:conf-finite-order
1. $S \circ T^n \circ S^{-1}$ is $w \mapsto e^{in\alpha} w$, which is the identity exactly when $e^{in\alpha} = 1$.
2. $T^2(z) = \frac{z - 1}{z}$ and $T^3(z) = z$. The matrix $\begin{pmatrix} 0 & 1 \\ -1 & 1 \end{pmatrix}$ has determinant $1$ and trace $1$, and the fixed points are $e^{\pm i\pi/3}$.
3. The fixed points are the roots of a real quadratic with the discriminant $\tau^2 - 4 < 0$, so they are $p$ and $\bar p$. The map is elliptic by @thm:conf-types, and $S(z) = \frac{z - p}{z - \bar p}$ conjugates it to a turn.
:::

::: solution exr:conf-sine-rectangle
1. $\sin(x + iy) = \sin x \cosh y + i \cos x \sinh y$, and $(\frac{u}{\cosh y})^2 + (\frac{v}{\sinh y})^2 = 1$ with $v \ge 0$. The foci are $\pm \sqrt{\cosh^2 y - \sinh^2 y} = \pm 1$.
2. The union of these half ellipses for $0 < y < 1$: the upper half of the inside of the ellipse with the semi-axes $\cosh 1 = 1.543$ and $\sinh 1 = 1.175$.
3. By @prop:conf-joukowski the circles $|z| = r$, $1 < r < 2$, fill the inside of the ellipse with the semi-axes $\frac52$ and $\frac32$ outside $[-2, 2]$, and $J$ is injective there.
:::

::: solution exr:conf-harmonic-measure
1. Each argument is the imaginary part of a holomorphic logarithm on $\mathbb{H}$, so $u$ is harmonic. For real $x$ between $-1$ and $1$ the arguments tend to $\pi$ and $0$, and for $|x| > 1$ they tend to equal values.
2. $\pi u = \arg \frac{z - 1}{z + 1}$, which is constant on the arcs of circles through $\pm 1$ by part 2 of @thm:conf-cross-ratio.
:::

::: solution exr:conf-schwarz-general
1. $g(z) = f(z)/z^m$ is holomorphic and $|g| < r^{-m}$ on $|z| = r$. Let $r \to 1$ as in the proof of the lemma.
2. For $|z| = r < R$, $|f(z)/z| \le \frac{M}{r}$. The maximum modulus principle and $r \to R$ give $|f(z)| \le \frac{M |z|}{R}$, and $|f'(0)| = |g(0)| \le \frac{M}{R}$.
3. Let $|f| \le M$ on $\mathbb{C}$. Part 2 for $f - f(0)$, with the bound $2M$ on every disc, gives $|f(z) - f(0)| \le \frac{2M |z|}{R}$ for all $R$, so $f$ is constant.
:::

::: solution exr:conf-automorphisms-proof
1. By @prop:conf-inverse, $(g^{-1})'(0) = \frac{1}{g'(0)}$. Both have modulus at most $1$, so $|g'(0)| = 1$.
2. The case of equality makes $g$ a turn, and $f = g \circ \varphi_a$.
3. If $f(a) = a$, then $\varphi_a \circ f \circ \varphi_{-a}$ fixes $0$, so it is a turn $e^{i\theta} z$, and $f = \varphi_{-a} \circ (e^{i\theta} \varphi_a)$.
:::

::: solution exr:conf-schwarz-pick-proof
1. The map $g$ of the proof in the text is holomorphic from $\mathbb{D}$ to $\mathbb{D}$ as a composition. Equality at $\zeta_0 = \varphi_w(z_0) \ne 0$, or for $g'(0)$, makes $g$ a turn by the Schwarz lemma.
2. From $1 - |C(z)|^2 = \frac{4 \operatorname{Im} z}{|z + i|^2}$ and $|C'(z)| = \frac{2}{|z + i|^2}$ we get $\frac{|C'(z)|}{1 - |C(z)|^2} = \frac{1}{2 \operatorname{Im} z}$. Apply @thm:conf-schwarz-pick to $F = C \circ f \circ C^{-1}$ at $C(z)$ and use the chain rule.
3. By the first inequality $\zeta = \varphi_{1/2}(f(z))$ has $|\zeta| \le |z|$, and $f(z) = \varphi_{-1/2}(\zeta)$. By @eq:conf-phi-identity and $|1 + \frac12 \zeta| \le 1 + \frac12 |\zeta|$, $|\varphi_{-1/2}(\zeta)| \le \frac{|\zeta| + \frac12}{1 + \frac12 |\zeta|}$, which increases with $|\zeta|$.
:::

::: solution exr:conf-symmetry-orthogonal
1. At a common point $P$ the circles meet at right angles exactly when the radii $P - c$ and $P - m$ are orthogonal. By Pythagoras this means $|m - c|^2 = R^2 + \rho^2$.
2. Take $c = 0$ and $R = 1$, so $z^* = z/|z|^2$. The line through $z$ and $z^*$ passes through $0$. For a circle with centre $m$ and radius $\rho$ through $z$ and $z^*$, the power $|m|^2 - \rho^2$ of $0$ is $|z| \, |z^*| = 1$, and part 1 applies. Conversely, the same power argument gives $|w| = 1/|z|$ on the ray through $z$, so $w = z^*$.
3. $T$ maps the circles through $z$ and $z^*$ onto the circles through $Tz$ and $Tz^*$, and keeps the right angles at the points of $C$ other than the pole. So $Tz$ and $Tz^*$ have the property of part 2 for $T(C)$.
:::

::: solution exr:conf-lorentz
1. $(AXA^*)^* = AXA^*$, and $\det (AXA^*) = |\det A|^2 \det X = \det X$. The map is linear in $X$.
2. $A v v^* A^* = (Av)(Av)^*$, and $Av$ stands for $T_A(\xi/\eta)$. With $\zeta = \xi/\eta$, the direction of the ray is $\frac{(x, y, w)}{t} = \big( \frac{2\zeta}{1 + |\zeta|^2}, \frac{|\zeta|^2 - 1}{|\zeta|^2 + 1} \big)$, the stereographic projection of $\zeta$.
:::

::: solution exr:conf-lemniscate
1. On $[0, 1]$ the integrand is positive, and $f(1) = \frac{\varpi}{2}$. The substitution $\zeta = i\eta$ gives $f(iz) = i f(z)$, and with $z = 1$ the segment $[0, i]$ goes onto $[0, \frac{i\varpi}{2}]$.
2. With the prevertices $1, i, -1, -i$ and all $\alpha_k = \frac12$, the product is $(1 - z^4)^{-1/2}$. The corners are $f(i^k) = i^k \frac{\varpi}{2}$, and $f(iz) = i f(z)$ makes the image symmetric under the turn by $\frac{\pi}{2}$.
3. $t = \sin u$ gives $\frac{\varpi}{2} = \int_0^{\pi/2} \frac{du}{\sqrt{1 + \sin^2 u}}$, and $K(\frac{1}{\sqrt2}) = \int_0^{\pi/2} \frac{du}{\sqrt{1 - \frac12 \sin^2 u}} = \sqrt2 \int_0^{\pi/2} \frac{du}{\sqrt{1 + \cos^2 u}}$. The change $u \mapsto \frac{\pi}{2} - u$ shows that the two integrals agree. The program gives $K(\frac{1}{\sqrt2}) = 1.854075$, so $\varpi = 2.622057$.
:::

::: solution exr:conf-three-points-compute
1. The matrix is $\begin{pmatrix} -i & i \\ 1 & 1 \end{pmatrix}$ up to a factor, that is, $S(z) = -i \frac{z - 1}{z + 1}$, with $S(1) = 0$, $S(i) = 1$, $S(-1) = \infty$.
2. $S(-i) = -1$ is real, so $-i$ lies on the circle. $S(2) = -\frac{i}{3}$ and $S(\frac{1 + i}{2}) = \frac{2 + i}{5}$ are not real.
3. The two cross-ratios agree to about $10^{-15}$ times their size, the rounding error of a few products and quotients.
:::

::: solution exr:conf-lean
1. and 3. The lemmas give the statements directly.

```lean
import Mathlib

open Metric Set

example (f : ℂ → ℂ) (hd : DifferentiableOn ℂ f (ball 0 1))
    (h_maps : MapsTo f (ball 0 1) (closedBall 0 1)) (h₀ : f 0 = 0) (z : ℂ) (hz : ‖z‖ < 1) :
    ‖f z‖ ≤ ‖z‖ :=
  Complex.norm_le_norm_of_mapsTo_ball hd h_maps h₀ hz

example (f : ℂ → ℂ) (hd : DifferentiableOn ℂ f (ball 0 1))
    (h_maps : MapsTo f (ball 0 1) (closedBall 0 1)) (h₀ : f 0 = 0) :
    ‖deriv f 0‖ ≤ 1 :=
  Complex.norm_deriv_le_one_of_mapsTo_ball hd (by simpa [h₀] using h_maps) one_pos
```

2. The proof uses only $|f| \le 1$ on the circles $|z| = r$, which gives $|f(z)/z| \le \frac1r$. The open disc maps into the closed disc when $f$ maps $\mathbb{D}$ into $\mathbb{D}$, so the Lean statement is a little more general.
:::
