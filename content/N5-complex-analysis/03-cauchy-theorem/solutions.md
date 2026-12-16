---
title: Solutions
---

## Check yourself

::: answer chk:cint-curves
1. The segment is $z(t) = 1 + t(i - 1)$ for $0 \le t \le 1$, with $z'(t) = i - 1$. The circle is $z(t) = -1 + 2e^{it}$ for $0 \le t \le 2\pi$, with $z'(t) = 2i e^{it}$.
2. Of $-C(0, 1)$, by the change of variable $t \mapsto 2\pi - t$.
3. The sides have the lengths $3$, $4$ and $5$, so the length is $12$.
:::

::: answer chk:cint-contour-integral
1. With $z = t(1 + i)$ and $dz = (1 + i) \, dt$, the integral is $(1 + i)^3 \int_0^1 t^2 \, dt = \frac{(1 + i)^3}{3} = \frac{-2 + 2i}{3}$.
2. On the segment $z^2 = 2i t^2$ has the real part $0$, so $|e^{z^2}| = 1$. The length is $\sqrt2$, and the bound is $\sqrt2$.
3. The first integral is $0$ and the second is $3 \cdot 2\pi i = 6\pi i$, by @prop:cint-circle-powers.
:::

::: answer chk:cint-primitives
1. A primitive is $z^3 - z^2$. Its value at $2i$ is $-8i + 4$, and at $1$ it is $0$. So the integral is $4 - 8i$.
2. Yes, $-1/z$ is a primitive of $1/z^2$. The function $1/z$ has none, by @ex:cint-no-log.
3. In the definition of $F$. Each point $z$ must be joined to the fixed point by a polygon in $U$, and a region has this property because it is connected.
:::

::: answer chk:cint-goursat
1. The point $z_0$ lies in each $T_n$, and so does $z \in \partial T_n$. Two points of a set are at most its diameter apart.
2. The integral is $0$ both ways. A primitive is $z^3/3$, and a closed curve starts and ends at the same point.
3. The point $z_0$ common to all $T_n$ lies in $T$, and $f$ must be differentiable there.
:::

::: answer chk:cint-disc
1. Yes, about each real point $c \in (-2, 1)$, and about no other point. A segment from such a $c$ meets the real axis only at $c$, or lies on it to the left of $1$.
2. Both integrals are $0$. The first integrand is entire. The second is holomorphic on the disc $D(3, 2)$, since $|3 \mp i| = \sqrt{10} > 2$.
3. Here $\partial f/\partial \bar z = 2 z \bar z = 2|z|^2$, so the integral is $2i \int_0^{2\pi} \int_0^1 2r^2 \, r \, dr \, d\theta = 2i \cdot 2\pi \cdot \frac12 = 2\pi i$.
:::

::: answer chk:cint-index
1. The curve runs three times around $0$ clockwise, so $n(\gamma, 0) = -3$.
2. By @ex:cint-index-circle, the first integral is $2\pi i$, since $\frac12$ lies inside the circle. The second is $0$, since $2$ lies in the unbounded component.
3. Each angle is $\operatorname{Arg}(i) = \frac{\pi}{2}$. The sum is $2\pi$, and the index is $1$.
:::

::: answer chk:cint-homotopy
1. The map $H(s, t) = e^{2\pi i s} + 3t$ is a homotopy in $\mathbb{C}$. No homotopy avoids $0$: in $\mathbb{C} \setminus \{0\}$ the integrals of $1/z$ would agree, but they are $2\pi i$ and $0$.
2. Yes. The map $(r, \theta) \mapsto r e^{i\theta}$ takes the convex rectangle $(1, 2) \times (-\pi, \pi)$ onto the slit annulus, with the continuous inverse $z \mapsto (|z|, \operatorname{Arg} z)$.
3. No. The integral of $1/z$ along $C(0, 1)$ is $2\pi i \ne 0$, so @thm:cint-simply-connected fails there.
:::

::: answer chk:cint-general
1. The index is $2$ for $|a| < 1$, $1$ for $1 < |a| < 2$ and $0$ for $|a| > 2$.
2. For $0 < \rho_1 < \rho_2 < 1$ the cycle $C(0, \rho_2) - C(0, \rho_1)$ has the index $1 - 1 = 0$ at $0$, and $0$ at each $a$ with $|a| \ge 1$. So @thm:cint-general gives equal integrals.
3. Since $\frac{z}{z^2 - 1} = \frac12 \big( \frac{1}{z - 1} + \frac{1}{z + 1} \big)$, each small circle gives $\pi i$, and the integral is $2\pi i$.
:::

## Solutions

::: solution exr:cint-compute-integrals
1. A primitive of $z^2 + 1$ is $\frac{z^3}{3} + z$. Since $(2 + i)^3 = 2 + 11i$, the first integral is $\frac{2 + 11i}{3} + 2 + i = \frac{8 + 14i}{3}$. For the second, $z = 1 + t(i - 1)$, $\bar z = 1 - t(1 + i)$ and $dz = (i - 1) \, dt$. So the integral is $(i - 1) \int_0^1 (1 - t(1 + i)) \, dt = (i - 1) \frac{1 - i}{2} = i$.
2. The polynomial has a primitive, so the first integral is $0$. The second is $2\pi i$ by @prop:cint-circle-powers.
3. On the right side,
$$ \int_{-1}^{1} \frac{i \, dy}{1 + iy} = i \int_{-1}^{1} \frac{1 - iy}{1 + y^2} \, dy = i \int_{-1}^{1} \frac{dy}{1 + y^2} = \frac{\pi i}{2} , $$
since the odd part has the integral $0$. The map $z \mapsto iz$ takes each side to the next one, and $\frac{d(iz)}{iz} = \frac{dz}{z}$. So each side gives $\frac{\pi i}{2}$, and the whole integral is $2\pi i$. This agrees with the index $1$ of the square about $0$.
:::

::: solution exr:cint-length-estimates
1. On $|z| = 2$ we have $|e^z| = e^{\operatorname{Re} z} \le e^2$ and $|z^2 + 1| \ge 4 - 1 = 3$. The length is $4\pi$, so the bound is $\frac{4\pi e^2}{3}$.
2. Each point of the segment has $\operatorname{Im} z = 1$, so $|z| \ge 1$ and $|z^{-4}| \le 1$. The length is $2$.
3. For $R > 2$ we have $|z^2 + 4| \ge R^2 - 4$ on $S_R$, whose length is $\pi R$. The integral is at most $\frac{\pi R}{R^2 - 4}$, which behaves like $\frac{\pi}{R}$.
:::

::: solution exr:cint-indices-picture
1. Here $\gamma(t) = \frac32 \cos t + \frac{i}{2} \sin t$, an ellipse run counterclockwise. So $n(\gamma, 0) = 1$ and $n(\gamma, 2) = 0$, since $2$ lies outside.
2. For $t \in (\frac{2\pi}{3}, \frac{4\pi}{3})$ the factor $1 + 2\cos t$ is negative, and the curve runs through a small inner loop that meets the real axis at $0$ and $1$. The outer loop meets the real axis at $0$ and $3$. The ray from $0.5$ to the right crosses the curve at $1$ and $3$, both times upwards, so the index is $2$. The ray from $2$ to the right crosses only at $3$, and the index is $1$. The ray from $-1$ to the left does not cross the curve, so the index is $0$.
3. The circles do not meet, since $|2 - 0| = 2 > 1 + \frac12$. The index is $2$ for $|a| < 1$, $-1$ for $|a - 2| < \frac12$ and $0$ at all other points off the trace.
:::

::: solution exr:cint-reverse-join
1. Both curves run from $0$ to $1 + i$. For $f(z) = z$ both integrals are $\frac{(1 + i)^2}{2} = i$. For $\bar z$, the segment $\gamma_1$ gives $\int_0^1 t \, dt = \frac12$, and $\gamma_2$ with $z = 1 + it$ gives $\int_0^1 (1 - it) i \, dt = i + \frac12$, so $\gamma_1 + \gamma_2$ gives $1 + i$. Along $-\gamma_3$, $z = t(1 + i)$ and $\int_0^1 t(1 - i)(1 + i) \, dt = 1$.
2. The function $z$ has the primitive $z^2/2$, so its integral depends only on the end points. The function $\bar z$ has no primitive. The difference $i$ is the integral along the closed triangle, which is $2i$ times its area $\frac12$, as in @exr:cint-conjugate-area.
3. The length is $1 + 1 + \sqrt2 = 2 + \sqrt2$.
:::

::: solution exr:cint-conjugate-area
1. With $z = c + re^{it}$ we get $\bar z \, dz = (\bar c + re^{-it}) \, ire^{it} \, dt = (i r \bar c e^{it} + ir^2) \, dt$. The first term has the integral $0$, and the second gives $2\pi i r^2$.
2. The function $f(z) = \bar z$ is smooth, with $\partial f/\partial \bar z = 1$. By @eq:cint-green, $\oint_\gamma \bar z \, dz = 2i \iint_D 1 \, dx \, dy = 2i \operatorname{Area}(D)$.
3. The triangle has the area $\frac12$, so the integral is $i$, as found in @sec:cint-goursat.
:::

::: solution exr:cint-primitive-gauss
1. A primitive is $F(z) = \frac12 e^{z^2}$. The integral is $F(-1) - F(1) = \frac12 (e - e) = 0$.
2. The curve runs from $\gamma(0) = 0$ to $\gamma(1) = 1$, so the integral is $\frac12 (e - 1)$.
3. The function $e^{z^2}$ is entire, and $\mathbb{C}$ is star-shaped, so @thm:cint-cauchy-disc gives a primitive. If $(p e^{z^2})' = e^{z^2}$, then $p' + 2zp = 1$. For $p \ne 0$ of degree $d$, the left side has the degree $d + 1 \ge 1$, and for $p = 0$ it is $0$. Neither is the constant $1$.
:::

::: solution exr:cint-two-paths
1. On the right half plane the principal logarithm is a primitive, so the right half gives $\log i - \log(-i) = \pi i$. The left half is $e^{it}$ for $t$ from $-\frac{\pi}{2}$ down to $-\frac{3\pi}{2}$, and gives $\int i \, dt = -\pi i$.
2. Let $L(z) = \log |z| + i\theta$ with $z = |z| e^{i\theta}$ and $0 < \theta < 2\pi$. It is holomorphic on the plane cut along $[0, \infty)$, with $L' = 1/z$ and $L(-1) = \pi i$. The left half of the circle lies in this plane. So the integral is $L(i) - L(-i) = \frac{\pi i}{2} - \frac{3\pi i}{2} = -\pi i$.
3. The integral is $\int_{-\pi/2}^{5\pi/2} i \, dt = 3\pi i$. If $\gamma_1$ and $\gamma_2$ run from $-i$ to $i$, then $\gamma_1 - \gamma_2$ is closed, and its integral is $2\pi i$ times its index about $0$. So all values lie in $\pi i + 2\pi i \mathbb{Z}$. Each value $\pi i + 2\pi i k$ occurs, for the right half joined after $k$ turns around $C(0, 1)$ from $-i$, run backwards if $k < 0$.
:::

::: solution exr:cint-index-components
1. For $|h| < \delta/2$, where $\delta$ is the distance from $a$ to $\gamma^*$,
$$ \frac{1}{z - a - h} - \frac{1}{z - a} = \frac{h}{(z - a - h)(z - a)} . $$
Divide by $2\pi i h$ and integrate. As $h \to 0$ the integrand converges to $(z - a)^{-2}$ uniformly on $\gamma^*$, since the denominators stay above $\delta^2/2$. Apply @prop:cint-uniform-limit to each sequence $h_n \to 0$.
2. The function $(z - a)^{-2}$ has the primitive $-(z - a)^{-1}$ on $\mathbb{C} \setminus \{a\}$, so its integral along the closed curve $\gamma$ is $0$.
3. A component of the open set $\mathbb{C} \setminus \gamma^*$ is open and connected, so it is a region, and a function with the derivative $0$ on a region is constant (@thm:hol-zero-derivative). The program of @alg:cint-index, with the limaçon as a polygon of $400$ corners, returns $2$, $1$ and $0$ at $0.5$, $2$ and $-1$.
:::

::: solution exr:cint-exp-series
1. The series $e^z / z = \sum_{n \ge 0} z^{n - 1}/n!$ converges uniformly on the circle. Only the term $n = 0$ survives, and the integral is $2\pi i$.
2. With $z = e^{it}$, $\frac{e^z}{z} \, dz = i e^{e^{it}} \, dt$, and $e^{e^{it}} = e^{\cos t} (\cos(\sin t) + i \sin(\sin t))$. So $i \int_0^{2\pi} e^{e^{it}} \, dt = 2\pi i$. The real and imaginary parts of $\int_0^{2\pi} e^{e^{it}} \, dt = 2\pi$ give the two integrals.
3. Now only the term $n = 1$ survives, and $\oint \frac{e^z}{z^2} \, dz = 2\pi i$. With $z = e^{it}$ the integrand is $i e^{\cos t} e^{i(\sin t - t)} \, dt$. So $\int_0^{2\pi} e^{\cos t} \cos(t - \sin t) \, dt = 2\pi$.
:::

::: solution exr:cint-trapezoid-compute
1. The errors $|T_N| = 2\pi/(2^N - 1)$ are about $0.2027$, $6.142 \cdot 10^{-3}$, $5.992 \cdot 10^{-6}$ and $5.715 \cdot 10^{-12}$ for $N = 5$, $10$, $20$ and $40$. The program gives these values up to rounding errors near $10^{-16}$.
2. The sum is $\frac{1}{N} \sum_k e^{z_k} z_k^{-k}$, and the sum of the powers of $\omega$ keeps the terms $z^m/m!$ with $N$ dividing $m - k$. So $\frac{1}{2\pi i} T_N = \sum_{j \ge 0} \frac{1}{(k + jN)!}$, and the error is at most about $1/32! \approx 3.8 \cdot 10^{-36}$. The program gives $1/k!$ to the last digit.
3. Now $a_m = -1.1^{-m - 1}$, and @eq:cint-trapezoid-error gives the error $2\pi/(1.1^N - 1)$, about $10.3$, $3.94$, $1.10$ and $0.142$. The ratio $q = r/\rho = 1/1.1$ is close to $1$, since the pole at $1.1$ is close to the circle.
:::

::: solution exr:cint-lean
The two lemmas give the two statements, once the exponent is written as an integer.

```lean
import Mathlib

open Complex

example (c : ℂ) : (∮ z in C(c, 1), (z - c)⁻¹) = 2 * Real.pi * I :=
  circleIntegral.integral_sub_center_inv c one_ne_zero

example (c : ℂ) (R : ℝ) : (∮ z in C(c, R), (z - c) ^ (2 : ℤ)) = 0 :=
  circleIntegral.integral_sub_zpow_of_ne (by norm_num) c c R
```

The first lemma needs $R \ne 0$, as in @prop:cint-circle-powers, since the circle of radius $0$ gives $0$. The second lemma holds for every centre $w$ and every $R$. For $n \ne -1$ the value is $0$ when the function has a primitive on the circle. Mathlib defines the integral of a function that is not integrable as $0$, so the cases where $w$ lies on the circle need no hypothesis.
:::

::: solution exr:cint-goursat-rectangle
1. The four boundaries together run along $\partial Q$ once, and along each inner segment twice in opposite directions. Those integrals cancel.
2. Let $d$ be the diagonal and $\ell$ the perimeter of $Q$. One of the four parts $Q_1$ has $|\oint_{\partial Q_1} f| \ge \frac14 |\oint_{\partial Q} f|$. Repeating gives nested rectangles $Q_n$ with diagonal $d/2^n$, perimeter $\ell/2^n$ and $|\oint_{\partial Q} f| \le 4^n |\oint_{\partial Q_n} f|$. Their common point $z_0$ lies in $U$. Write $f(z) = f(z_0) + f'(z_0)(z - z_0) + \eta(z)(z - z_0)$ with $\eta(z) \to 0$. The linear part has a primitive, so $|\oint_{\partial Q_n} f| \le \max_{Q_n} |\eta| \cdot \frac{d}{2^n} \cdot \frac{\ell}{2^n}$. Hence $|\oint_{\partial Q} f| \le d \ell \max_{Q_n} |\eta| \to 0$. The diagonal and the perimeter of $Q$ take the place of the diameter and the perimeter of $T$.
3. On a disc in $U$, @exr:cint-primitive-rectangles gives a primitive, so the integral along $\partial T$ is $0$ for each triangle in the disc. For a triangle $T \subseteq U$, the discs in $U$ cover the compact set $T$. Let $\lambda$ be a Lebesgue number of this cover (@thm:cpt-lebesgue-number). Cut $T$ by the midpoint subdivision until each small triangle has a diameter less than $\lambda$. Each lies in a disc, and the boundary integrals add up to $\oint_{\partial T} f$, as in @eq:cint-four-triangles.
:::

::: solution exr:cint-primitive-rectangles
1. The corner $w = \operatorname{Re} z + i \operatorname{Im} c$ has $|w - c| = |\operatorname{Re}(z - c)| \le |z - c|$. Each point of the two segments has a distance at most $|z - c| < R$ from $c$. So $\sigma_z$ lies in $D$.
2. For real $h$, the paths $\sigma_{z + h}$ and $\sigma_z$ together with $[z, z + h]$ bound a rectangle with sides parallel to the axes, possibly of width $0$. Its boundary integral is $0$, so $F(z + h) - F(z) = \int_{[z, z + h]} f$. For imaginary $h$, $\sigma_{z + h}$ is $\sigma_z$ followed by $[z, z + h]$.
3. As in @lem:cint-derivative-integral, $\int_{[z, z + h]} f = h f(z) + o(|h|)$. So $\partial F/\partial x = f$ and, with $h = ik$, $\partial F/\partial y = i f$. Both partial derivatives are continuous, and $\partial F/\partial y = i \, \partial F/\partial x$. So $F$ is holomorphic by @thm:hol-cr-sufficient, with $F' = \partial F/\partial x = f$.
:::

::: solution exr:cint-close-curves
1. The maximum exists and is less than $\delta$, so $\eta > 0$. Both curves are uniformly continuous, which gives $n$. Let $t_j = \frac{j}{n}$. For $s \in [t_j, t_{j + 1}]$, $|\gamma_0(s) - \gamma_0(t_j)| < \eta/2$ and
$$ |\gamma_1(s) - \gamma_0(t_j)| \le |\gamma_1(s) - \gamma_1(t_j)| + |\gamma_1(t_j) - \gamma_0(t_j)| < \frac{\eta}{2} + \delta - \eta < \delta . $$
2. Let $F_j$ be a primitive of $f$ on $D_j = D(\gamma_0(t_j), \delta)$, and let $\sigma_j = [\gamma_0(t_j), \gamma_1(t_j)]$. The segment $\sigma_j$ lies in $D_j$ and in $D_{j - 1}$, which are convex and contain both its end points. By @thm:cint-primitive-integral, the integral of $f$ along $\gamma_0$ on $[t_j, t_{j + 1}]$, then $\sigma_{j + 1}$, then $\gamma_1$ backwards on $[t_j, t_{j + 1}]$, then $\sigma_j$ backwards, is $0$. Add over $j$. The segments $\sigma_j$ cancel, since $\sigma_n = \sigma_0$ for closed curves. So $\oint_{\gamma_0} f - \oint_{\gamma_1} f = 0$.
3. Take $U = \mathbb{C} \setminus \{a\}$ and $f(z) = 1/(z - a)$. Then $D(\gamma_0(s), \delta) \subseteq U$ for all $s$. For a polygon through the points $\gamma_0(t_j)$, parametrized linearly on each $[t_j, t_{j + 1}]$, the uniform continuity of $\gamma_0$ gives $|\gamma_0(s) - P(s)| < \delta$ once $N$ is large.
:::

::: solution exr:cint-square-root
1. By @cor:cint-log-simply-connected there is $g$ with $e^g = f$, and $h = e^{g/2}$ has $h^2 = f$. Then $-h$ is a second square root. If $h_1^2 = h_2^2 = f$, the quotient $h_1/h_2$ is continuous with values in $\{1, -1\}$, so it is constant on the region $U$ by @prop:mcon-constant.
2. If $1 - 1/z^2 = -s$ with $s \ge 0$, then $z^2 = 1/(1 + s) \in (0, 1]$ and $z \in [-1, 1]$. So for $z \notin [-1, 1]$ the value $1 - 1/z^2$ lies in the slit plane, where the principal square root is holomorphic. The function $h(z) = z \sqrt{1 - 1/z^2}$ is holomorphic there, and $h(z)^2 = z^2 - 1$. So @cor:cint-log-simply-connected gives a sufficient condition, not a necessary one.
3. From $h^2 = z$ we get $2 h h' = 1$, so $h$ has no zeros and $h'/h = \frac{1}{2z}$. So $\oint_{C(0, 1)} \frac{h'}{h} \, dz = \pi i$. With $w = h(z)$ the same integral is $\oint_{h \circ C(0, 1)} \frac{dw}{w}$, which is $2\pi i$ times an integer by @thm:cint-index-integer. The value $\pi i$ is not of this form.
:::

::: solution exr:cint-fresnel
1. On the arc $z = Re^{i\theta}$ we have $|e^{-z^2}| = e^{-R^2 \cos 2\theta}$. The function $\cos 2\theta$ is concave on $[0, \frac{\pi}{4}]$, so it lies above its chord $1 - \frac{4\theta}{\pi}$. So the integral along the arc is at most
$$ R \int_0^{\pi/4} e^{-R^2 (1 - 4\theta/\pi)} \, d\theta = \frac{\pi}{4R} \big( 1 - e^{-R^2} \big) \to 0 . $$
The length estimate gives only the bound $\frac{\pi R}{4}$ here, since $\cos 2\theta = 0$ at $\theta = \frac{\pi}{4}$.
2. On the ray $z = t e^{i\pi/4}$ we have $z^2 = it^2$ and $dz = e^{i\pi/4} \, dt$. By @thm:cint-cauchy-disc, $\int_0^R e^{-x^2} \, dx + \int_{\text{arc}} e^{-z^2} \, dz - e^{i\pi/4} \int_0^R e^{-it^2} \, dt = 0$. As $R \to \infty$, @thm:gaussian-integral gives $e^{i\pi/4} \int_0^\infty e^{-it^2} \, dt = \frac{\sqrt{\pi}}{2}$.
3. Since $e^{-i\pi/4} = \frac{1 - i}{\sqrt2}$ and $e^{-it^2} = \cos t^2 - i \sin t^2$, the real and imaginary parts give $\int_0^\infty \cos t^2 \, dt = \int_0^\infty \sin t^2 \, dt = \frac{\sqrt{\pi}}{2\sqrt2}$.
:::

::: solution exr:cint-dixon
1. Off the diagonal $g$ is continuous. Near a point $(w_0, w_0)$, take a disc $D \subseteq U$ about $w_0$. For $z, w \in D$, the function $f$ is a primitive of $f'$, so $f(z) - f(w) = \int_{[w, z]} f'$, and
$$ g(z, w) = \int_0^1 f'(w + s(z - w)) \, ds , $$
also for $z = w$. Since $f'$ is continuous, this is continuous in $(z, w)$.
2. For $w \in U \cap V$, $h(w) = \oint_\Gamma \frac{f(z)}{z - w} \, dz - 2\pi i \, n(\Gamma, w) f(w)$, and the last term is $0$. A point outside $U$ is off $\Gamma^*$ and has the index $0$, so it lies in $V$. The set $V$ is open by @thm:cint-index-integer.
3. On $U$, $h$ is continuous, and its integral along the boundary of each triangle is $0$ by Fubini and Goursat's theorem for $g(\cdot, w)$. By Morera's theorem of Chapter 4 it is holomorphic. On $V$ it is an integral of the Cauchy type, which is holomorphic by Chapter 4. The set $V$ contains all $w$ with $|w|$ large, and there $|h(w)| \le L(\Gamma) \max |f| / \operatorname{dist}(w, \Gamma^*) \to 0$. So $h$ is a bounded entire function with the limit $0$, and $h = 0$ by Liouville's theorem. For $w \in U \setminus \Gamma^*$ this is the integral formula. Applied to $F(z) = (z - w) f(z)$, it gives $0 = n(\Gamma, w) F(w) = \frac{1}{2\pi i} \oint_\Gamma f(z) \, dz$.
:::

::: solution exr:cint-pringsheim
1. Call a square good if it has such a subdivision. If the four quarters of a square are good, the square is good. Suppose that $Q$ is not good. Then one quarter is not good, and repetition gives nested squares $Q_n$ that are not good, with a common point $z_0 \in U$. Since $f$ is differentiable at $z_0$, there is $r > 0$ with $|f(z) - f(z_0) - f'(z_0)(z - z_0)| < \varepsilon |z - z_0|$ for $|z - z_0| < r$. For large $n$, $Q_n \subseteq D(z_0, r)$, and $Q_n$ with the point $z_0$ is a good subdivision of itself, which is a contradiction.
2. The boundary integrals of the $Q_j$ add up to $\oint_{\partial Q} f$, since the inner edges are run twice in opposite directions. On $Q_j$, subtract the linear function $f(z_j) + f'(z_j)(z - z_j)$, which has a primitive. The rest is at most $\varepsilon \operatorname{diam}(Q_j)$ on $\partial Q_j$, so $|\oint_{\partial Q_j} f| \le 4\varepsilon \sqrt2 \, s_j^2$. The sum is at most $4\sqrt2 \, \varepsilon \operatorname{Area}(Q)$, and $\varepsilon$ is arbitrary.
3. The triangle proof chooses at each step the part with the largest integral, so it follows one nested sequence and needs no finite cover of $T$. Triangles with one vertex at $c$ are what @cor:cint-primitive-star needs on a star-shaped set. Rectangles give a primitive only through paths parallel to the axes, as in @exr:cint-primitive-rectangles, which works on a disc but not on every star-shaped set.
:::
