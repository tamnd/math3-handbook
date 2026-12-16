---
title: Solutions
---

## Check yourself

::: answer chk:hol-complex-field
1. $(1 + 2i)(3 - i) = 3 - i + 6i - 2i^2 = 5 + 5i$. Next $(1 + i)^2 = 2i$, so $(1 + i)^4 = (2i)^2 = -4$. By @eq:hol-inverse, $1/(3 + 4i) = (3 - 4i)/25$.
2. For $z \neq 0$ we have $z \bar z = |z|^2$, so $1/z = \bar z / |z|^2$. This equals $\bar z$ exactly when $|z|^2 = 1$. The number $0$ has no inverse and has the modulus $0$, so it is in neither set.
3. The proof of @thm:hol-triangle gives $|z + w|^2 = |z|^2 + 2 \operatorname{Re}(z \bar w) + |w|^2$. So equality holds exactly when $\operatorname{Re}(z \bar w) = |z \bar w|$, that is when $z \bar w$ is a real number $\ge 0$. For $z, w \neq 0$ this means $w = tz$ with a real $t > 0$, as in @exr:hol-parallelogram.
:::

::: answer chk:hol-polar
1. $-\sqrt3 + i = 2(\cos\frac{5\pi}{6} + i \sin\frac{5\pi}{6})$ with $\operatorname{Arg} = \frac{5\pi}{6}$. $-2i = 2(\cos(-\frac\pi2) + i \sin(-\frac\pi2))$ with $\operatorname{Arg} = -\frac\pi2$. $-1 - i = \sqrt2 (\cos(-\frac{3\pi}{4}) + i \sin(-\frac{3\pi}{4}))$ with $\operatorname{Arg} = -\frac{3\pi}{4}$.
2. $-8 = 8(\cos\pi + i \sin\pi)$, so @eq:hol-roots gives $2(\cos\frac{\pi + 2\pi k}{3} + i \sin\frac{\pi + 2\pi k}{3})$ for $k = 0, 1, 2$. These are $1 + \sqrt3 i$, $-2$ and $1 - \sqrt3 i$.
3. Let $S$ be the sum and $e_1 = \cos\frac{2\pi}{n} + i \sin\frac{2\pi}{n}$. Multiplication by $e_1$ permutes the $n$-th roots of unity, since $e_1 e_k = e_{k + 1}$ and $e_1 e_{n - 1} = e_0$. So $e_1 S = S$. Since $e_1 \neq 1$ for $n \ge 2$, we get $S = 0$.
:::

::: answer chk:hol-plane-topology
1. The punctured disc is open and path connected, so it is a region. The strip is open and convex, so it is a region. The third set is open, but it is the union of the open first and third quadrants and is not connected. On a path from $1 + i$ to $-1 - i$ inside the set, the real part would change sign, so it would vanish at some point by the intermediate value theorem. That point is not in the set. The set $\mathbb{C} \setminus \mathbb{Z}$ is open since $\mathbb{Z}$ is closed, and each point can be joined by a segment to a point of the line $\operatorname{Im} z = 1$, so it is path connected and a region.
2. The real part of the series is $\sum_{m \ge 1} (-1)^m / (2m)$ and the imaginary part is $\sum_{m \ge 0} (-1)^m / (2m + 1)$. Both converge by the test for alternating series, so the series converges. It does not converge absolutely, since $|i^n / n| = 1/n$ and the harmonic series diverges.
3. $\big| |z_n| - |z| \big| \le |z_n - z|$ by @thm:hol-triangle, and $|\bar z_n - \bar z| = |\overline{z_n - z}| = |z_n - z|$.
:::

::: answer chk:hol-riemann-sphere
1. $P(i) = \frac12 (0, 2, 0) = (0, 1, 0)$ and $P(1 + i) = \frac13 (2, 2, 1)$. By @eq:hol-stereographic-inverse, $P^{-1}(0, -\frac35, \frac45) = (-\frac35 i) / \frac15 = -3i$.
2. By @eq:hol-chordal, $\chi(0, \infty) = 2$, $\chi(1, -1) = 2 \cdot 2 / (\sqrt2 \sqrt2) = 2$ and $\chi(1, i) = 2\sqrt2 / 2 = \sqrt2$. The first two pairs are antipodal points of $S$.
3. The equator $X_3 = 0$ is the image of the unit circle $|z| = 1$. The circle $X_1 = 0$ is the image of the imaginary axis together with $\infty$.
:::

::: answer chk:hol-complex-derivative
1. By @prop:hol-rules, $\big( (z^2 + 1)^3 \big)' = 3(z^2 + 1)^2 \cdot 2z = 6z(z^2 + 1)^2$, and $\big( z/(z - i) \big)' = \big( (z - i) - z \big) / (z - i)^2 = -i/(z - i)^2$ for $z \neq i$.
2. $\big( f(h) - f(0) \big) / h = h \bar h / h = \bar h$, which tends to $0$. So $f'(0) = 0$.
3. Nowhere. The quotient $\operatorname{Re} h / h$ is $1$ for real $h$ and $0$ for imaginary $h$, so it has no limit at $0$. The same holds at each point $a$, since $\operatorname{Re}(a + h) - \operatorname{Re} a = \operatorname{Re} h$.
:::

::: answer chk:hol-cauchy-riemann
1. $z^3 = x^3 - 3xy^2 + i(3x^2 y - y^3)$. So $u_x = 3x^2 - 3y^2 = v_y$ and $u_y = -6xy = -v_x$.
2. Here $u = x^2 + a y^2$ and $v = bxy$. The equation $u_x = v_y$ reads $2x = bx$, so $b = 2$. The equation $u_y = -v_x$ reads $2ay = -by = -2y$, so $a = -1$. The function is then $z^2$.
3. By the product rule of @sec:hol-cauchy-riemann, with $\partial z / \partial \bar z = 0$ and $\partial \bar z / \partial \bar z = 1$, we get $\partial (z^2 \bar z) / \partial \bar z = z^2$. This vanishes only at $0$. The function has continuous partial derivatives, so it has a total derivative everywhere, and by @thm:hol-cauchy-riemann it is complex differentiable exactly at $0$.
:::

::: answer chk:hol-holomorphic
1. On $\mathbb{C} \setminus \{i, -i\}$, where $z^2 + 1 \neq 0$.
2. Let $f^2 = c$. Then $|f| = \sqrt{|c|}$ is constant, so $f$ is constant by @prop:hol-modulus-constant.
3. No. If $f = u + iv$ were holomorphic, then $v_y = u_x = 2x$ and $v_x = -u_y = -2y$. These first partial derivatives of $v$ have continuous partial derivatives, and $\partial_x v_y = 2$ while $\partial_y v_x = -2$. This contradicts @thm:schwarz. Also $\Delta u = 4 \neq 0$, so $u$ is not harmonic.
:::

::: answer chk:hol-pictures
1. For $z = t(1 + i)$ with real $t$ we get $z^2 = 2t^2 i$, so the image under $z^2$ is the ray $\{ si : s \ge 0 \}$, covered twice. For $t \neq 0$ we get $1/z = (1 - i)/(2t)$, so the image under $1/z$ is the line $y = -x$ without $0$; the point $0$ of the line goes to $\infty$.
2. $1/z = (x - iy)/(x^2 + y^2)$. For $c \neq 0$ the curve $x/(x^2 + y^2) = c$ is the circle with the center $\frac{1}{2c}$ and the radius $\frac{1}{2|c|}$, without the point $0$. For $d \neq 0$ the curve $-y/(x^2 + y^2) = d$ is the circle with the center $-\frac{i}{2d}$ and the radius $\frac{1}{2|d|}$, without $0$. The levels $0$ are the two axes without $0$. Two circles with the centers $p$ on the real axis and $q$ on the imaginary axis and the radii $|p|$ and $|q|$ satisfy $|p - q|^2 = |p|^2 + |q|^2$. So at each common point the radii are orthogonal, and so are the circles. This agrees with @cor:hol-orthogonal-levels, since $(1/z)' = -1/z^2 \neq 0$.
3. The step $k = n/2$ gives $z = 0$, where $1/z$ is not finite. The program closes the piece there and draws two pieces, on the segments $[-\frac n2, -1]$ and $[1, \frac n2]$ of the real axis. The points nearest to $0$ give long steps of the image, and when a step is longer than $J$, a piece is closed there too, and pieces with one point are dropped. The program never joins the two pieces through $\infty$.
:::

## Exercises

::: solution exr:hol-arithmetic
1. $(1 + 5i)(2 - i) = 2 - i + 10i - 5i^2 = 7 + 9i$, and the sum is $10 + 7i$.
2. $\dfrac{1 + i}{2 - 3i} = \dfrac{(1 + i)(2 + 3i)}{13} = \dfrac{-1 + 5i}{13}$.
3. $2027 = 4 \cdot 506 + 3$, so $i^{2027} = i^3 = -i$. Next $(1 - i)^2 = -2i$, so $(1 - i)^{10} = (-2i)^5 = -32 i^5 = -32 i$.
:::

::: solution exr:hol-moduli
1. $|3 + 4i| = 5$, $|(1 + i)^7| = (\sqrt2)^7 = 8\sqrt2$, and the third modulus is $|2 + i|^3 / |1 - 2i|^2 = 5^{3/2} / 5 = \sqrt5$.
2. Conjugation keeps products and $\bar 1 = 1$, so $\bar z \cdot \overline{1/z} = \overline{z \cdot (1/z)} = 1$, and $\overline{1/z} = 1/\bar z$. For $n \ge 0$, $|z^n| = |z|^n$ follows from $|zw| = |z||w|$ by induction. Also $|z| \cdot |1/z| = 1$, so $|z^{-n}| = |1/z^n| = 1/|z|^n$.
3. The first set is the set of points at equal distance from $1$ and $-1$, the imaginary axis. Since $|z - i|^2 - |z + i|^2 = -4 \operatorname{Im} z$, the second set is the upper half plane $\operatorname{Im} z > 0$.
:::

::: solution exr:hol-polar-roots
1. $1 - \sqrt3 i = 2(\cos(-\frac\pi3) + i \sin(-\frac\pi3))$ with $\operatorname{Arg} = -\frac\pi3$, and $-5 = 5(\cos\pi + i \sin\pi)$ with $\operatorname{Arg} = \pi$.
2. $(1 - \sqrt3 i)^6 = 2^6 (\cos(-2\pi) + i \sin(-2\pi)) = 64$.
3. $i = \cos\frac\pi2 + i \sin\frac\pi2$, so the cube roots have the arguments $\frac\pi6$, $\frac{5\pi}{6}$ and $\frac{3\pi}{2}$. They are $\frac{\sqrt3}{2} + \frac i2$, $-\frac{\sqrt3}{2} + \frac i2$ and $-i$. Next $-16 = 16(\cos\pi + i \sin\pi)$, so the fourth roots are $2(\cos(\frac\pi4 + \frac{k\pi}{2}) + i \sin(\frac\pi4 + \frac{k\pi}{2}))$. These are the four numbers $\pm\sqrt2 \pm \sqrt2 i$.
:::

::: solution exr:hol-cr-check
1. $u = x^3 - 3xy^2 - 2x$ and $v = 3x^2 y - y^3 - 2y$. Then $u_x = 3x^2 - 3y^2 - 2 = v_y$ and $u_y = -6xy = -v_x$. The partial derivatives are continuous, so $f$ is holomorphic on $\mathbb{C}$ by @thm:hol-cr-sufficient, with $f' = 3z^2 - 2$.
2. With $r^2 = x^2 + y^2$ we have $u = x/r^2$ and $v = -y/r^2$. Then $u_x = (y^2 - x^2)/r^4 = v_y$ and $u_y = -2xy/r^4 = -v_x$, and these are continuous on $\mathbb{C} \setminus \{0\}$. So $f$ is holomorphic there, with $f' = u_x + i v_x = -(x - iy)^2 / r^4 = -\bar z^2 / |z|^4 = -1/z^2$.
3. $u = x^2$ and $v = y^2$, so $u_y = 0 = -v_x$, and $u_x = v_y$ reads $2x = 2y$. The partial derivatives are continuous, so $f$ has a total derivative at each point (@thm:c1-implies-differentiable). By @thm:hol-cauchy-riemann, $f$ is complex differentiable exactly on the line $y = x$, with $f'(x + ix) = 2x$. The line contains no disc, so $f$ is holomorphic on no open set.
:::

::: solution exr:hol-parallelogram
1. $|z \pm w|^2 = |z|^2 \pm 2 \operatorname{Re}(z \bar w) + |w|^2$. Add the two equations. The points $0$, $z$, $z + w$ and $w$ are the corners of a parallelogram with the diagonals $z + w$ and $z - w$. So the law says that the squares of the two diagonals have the same sum as the squares of the four sides.
2. By part 1, equality holds exactly when $\operatorname{Re}(z \bar w) = |z||w| = |z \bar w|$, that is when $z \bar w = s$ is a real number $> 0$. Then $w = s / \bar z = (s / |z|^2) z$. Conversely, $w = tz$ with $t > 0$ gives $|z + w| = (1 + t)|z| = |z| + |w|$.
3. $|1 - \bar w z|^2 = 1 - 2 \operatorname{Re}(\bar w z) + |w|^2 |z|^2$ and $|z - w|^2 = |z|^2 - 2 \operatorname{Re}(z \bar w) + |w|^2$. The middle terms are equal, so the difference is $1 + |z|^2 |w|^2 - |z|^2 - |w|^2 = (1 - |z|^2)(1 - |w|^2) > 0$. Since $|\bar w z| < 1$, the number $1 - \bar w z$ is not $0$, and dividing by $|1 - \bar w z|^2$ gives the inequality.
:::

::: solution exr:hol-inversion-sphere
1. $1/z = \bar z / |z|^2 = (x - iy)/|z|^2$ and $|1/z|^2 = 1/|z|^2$. As in the previous solution, multiply the numerator and the denominator by $|z|^2$:
$$ P(1/z) = \frac{(2x, \; -2y, \; 1 - |z|^2)}{|z|^2 + 1} = R(P(z)) . $$
Also $R(0, 0, -1) = (0, 0, 1)$, so $R$ exchanges $P(0)$ and $P(\infty) = N$.
2. Let $J$ be the map $z \mapsto 1/z$ of $\hat{\mathbb{C}}$. Part 1 gives $P \circ J = R \circ P$. The rotation $R$ keeps distances, so $\chi(Jz, Jw) = |R P(z) - R P(w)| = |P(z) - P(w)| = \chi(z, w)$.
3. Let $C$ be a circle of $\mathbb{C}$, or a line together with $\infty$. By @thm:hol-stereographic-circles, $P(C)$ is a circle on $S$, the section by a plane $\Pi$. Then $R(P(C))$ is the section of $S$ by the plane $R(\Pi)$, again a circle. By the theorem again, $J(C) = P^{-1}(R(P(C)))$ is a circle of $\mathbb{C}$, or a line together with $\infty$. It is a line exactly when it contains $\infty = J(0)$, that is when $C$ passes through $0$.
:::

::: solution exr:hol-where-differentiable
1. $u = x^2 + y^2$ and $v = 0$, so @eq:hol-cauchy-riemann reads $2x = 0$ and $2y = 0$. The partial derivatives are continuous, so $f$ has a total derivative everywhere, and by @thm:hol-cauchy-riemann it is complex differentiable only at $0$, where $f'(0) = 0$.
2. $z \operatorname{Re} z = x^2 + ixy$, so $u_x = 2x$, $v_y = x$, $u_y = 0$ and $v_x = y$. The equations give $x = 0$ and $y = 0$. So $f$ is complex differentiable only at $0$, with $f'(0) = 0$, and holomorphic on no open set.
3. $f$ vanishes on both axes, so $u_x = u_y = 0$ at $0$, and $v = 0$. So the equations hold at $0$. For real $t > 0$ and $h = t(1 + i)$ we get $\big( f(h) - f(0) \big)/h = t / (t(1 + i)) = (1 - i)/2$, while for real $h$ the quotient is $0$. So the quotient has no limit at $0$. By @thm:hol-cauchy-riemann, $f$ has no total derivative at $0$.
:::

::: solution exr:hol-harmonic-conjugate
1. $u_{xx} + u_{yy} = 6x - 6x = 0$. The equations require $v_y = u_x = 3x^2 - 3y^2$, so $v = 3x^2 y - y^3 + \varphi(x)$. Then $v_x = 6xy + \varphi'(x)$ must equal $-u_y = 6xy$, so $\varphi$ is a constant $c$. So $v = 3x^2 y - y^3 + c$ and $u + iv = z^3 + ic$.
2. $\Delta u = e^x \cos y - e^x \cos y - 0 = 0$. Next $v_y = u_x = e^x \cos y - 2y$ gives $v = e^x \sin y - y^2 + \varphi(x)$, and $v_x = e^x \sin y + \varphi'(x) = -u_y = e^x \sin y + 2x$ gives $\varphi = x^2 + c$. So $u + iv = E(z) + iz^2 + ic$, where $E$ is the function of @ex:hol-exponential-cr.
3. $\Delta u = 2 + 4 = 6 \neq 0$. As in the answer to @chk:hol-holomorphic, a function $v$ with $v_y = u_x = 2x$ and $v_x = -u_y = -4y$ would have $\partial_x v_y = 2$ and $\partial_y v_x = -4$, against @thm:schwarz.
:::

::: solution exr:hol-grid-compute
1. The map is $f(z) = 1 - 2/(z + 1)$, with the pole $-1$, and $f(-1) = \infty$, $f(\infty) = 1$. The lines $x = -1$ and $y = 0$ pass through the pole. On these lines the program meets values that are not finite, or long steps near the pole, and so it closes a piece there and draws each image in two pieces. For example $f(-1 + iy) = 1 + 2i/y$, so the line $x = -1$ goes to the line $\operatorname{Re} w = 1$, and the program draws the two parts $\operatorname{Im} w \ge \frac12$ and $\operatorname{Im} w \le -\frac12$. The real axis goes to the real axis. The other lines go to circles through $1$, by @exr:hol-inversion-sphere and the form of $f$.
2. The imaginary axis goes to the unit circle without $1$, and the right half plane to the open unit disc. Indeed $|f(z)| < 1$ exactly when $|z - 1| < |z + 1|$, that is when $\operatorname{Re} z > 0$, and $|f(z)| = 1$ exactly when $\operatorname{Re} z = 0$. Conversely, for $w \neq 1$ the number $z = (1 + w)/(1 - w)$ has $f(z) = w$ and $\operatorname{Re} z = (1 - |w|^2)/|1 - w|^2$, which is positive for $|w| < 1$ and $0$ for $|w| = 1$.
3. Here $f'(z) = 2/(z + 1)^2$ and $f'(2 + i) = 2/(8 + 6i) = 0.16 - 0.12i$. The program gives the defects about $5.0 \cdot 10^{-6}$, $5.0 \cdot 10^{-10}$ and $4.2 \cdot 10^{-11}$. The central quotient has an error of the order $h^2$ from the Taylor formula, so the defect first falls by $10^{-4}$ when $h$ falls by $10^{-2}$. For small $h$ the rounding error, of the order $10^{-16}/h$, is larger, and at $h = 10^{-8}$ the defect grows again to about $7 \cdot 10^{-9}$.
:::

::: solution exr:hol-lean
The norm in Mathlib is the modulus, and the lemmas for normed fields and inner product spaces apply to $\mathbb{C}$. The lemma `Complex.mul_conj` gives $z \bar z$ as the real number `Complex.normSq z`, and `Complex.normSq_eq_norm_sq` turns it into `‖z‖ ^ 2`. The parallelogram law holds in each inner product space over $\mathbb{R}$, and $\mathbb{C}$ is one.

```lean
import Mathlib
open ComplexConjugate

example (z w : ℂ) : ‖z * w‖ = ‖z‖ * ‖w‖ := norm_mul z w

example (z w : ℂ) : ‖z + w‖ ≤ ‖z‖ + ‖w‖ := norm_add_le z w

example (z : ℂ) : z * conj z = ((‖z‖ ^ 2 : ℝ) : ℂ) := by
  rw [Complex.mul_conj, Complex.normSq_eq_norm_sq]

example (z w : ℂ) : ‖z + w‖ ^ 2 + ‖z - w‖ ^ 2 = 2 * ‖z‖ ^ 2 + 2 * ‖w‖ ^ 2 := by
  have := parallelogram_law_with_norm ℝ z w
  nlinarith [this]
```

The lemma `parallelogram_law_with_norm` states the law with products such as `‖z + w‖ * ‖z + w‖`, and `nlinarith` turns them into squares.
:::

::: solution exr:hol-cr-polar
1. Let $\omega = \cos\theta_0 + i \sin\theta_0$, so $a = r_0 \omega$. Let $\gamma$ be a differentiable curve with $\gamma(t_0) = a$. By @eq:hol-linear-approximation, $f(\gamma(t)) - f(a) = \big( f'(a) + r(\gamma(t) - a) \big) (\gamma(t) - a)$. Divide by $t - t_0$ and let $t \to t_0$: then $(f \circ \gamma)'(t_0) = f'(a) \gamma'(t_0)$. For the ray $\gamma(r) = r\omega$ this gives $U_r + i V_r = f'(a) \omega$. For the circle $\gamma(\theta) = r_0(\cos\theta + i \sin\theta)$ we have $\gamma'(\theta_0) = i r_0 \omega$, so $U_\theta + i V_\theta = i r_0 f'(a) \omega = i r_0 (U_r + i V_r)$. Compare the real and the imaginary parts: $U_\theta = -r_0 V_r$ and $V_\theta = r_0 U_r$.
2. From $U_r + i V_r = f'(a) \omega$ and $\bar\omega \omega = 1$.
3. $U = \ln r$ and $V = \theta$ give $U_r = 1/r = V_\theta / r$ and $V_r = 0 = -U_\theta / r$. For $\theta = \operatorname{Arg} z \in (-\pi, \pi)$ the formula $\tan(\theta/2) = \sin\theta / (1 + \cos\theta) = y/(|z| + x)$ gives $\operatorname{Arg} z = 2\arctan\big( y/(|z| + x) \big)$, since $|z| + x > 0$ off $(-\infty, 0]$. A computation gives $v_x = -y/|z|^2$ and $v_y = x/|z|^2$, and $u = \frac12 \ln(x^2 + y^2)$ gives $u_x = x/|z|^2$ and $u_y = y/|z|^2$. These are continuous and satisfy @eq:hol-cauchy-riemann, so $f$ is holomorphic by @thm:hol-cr-sufficient. By part 2, $f'(a) = \bar\omega \cdot \frac{1}{r_0} = 1/a$.
:::

::: solution exr:hol-line-constant
1. The function $g = (f - c)/w$ is holomorphic on $U$ with real values, so $\operatorname{Im} g = 0$ is constant. By @prop:hol-modulus-constant, $g$ is constant, and so is $f = c + wg$.
2. For $f = u + iv$, $(a - ib)(u + iv) = (au + bv) + i(av - bu)$. So $\operatorname{Re}\big( (a - ib) f \big) = 0$, and $(a - ib) f$ is constant by @prop:hol-modulus-constant. Since $a - ib \neq 0$, $f$ is constant.
3. The function $(f + \bar f)/2 = \operatorname{Re} f$ is then holomorphic with real values. By part 1 it is constant, and so $f$ is constant by @prop:hol-modulus-constant.
:::

::: solution exr:hol-angles
1. As in the solution of @exr:hol-cr-polar, $(f \circ \gamma_j)'(0) = f'(a) \gamma_j'(0)$, and these velocities are not $0$. The quotient of the new velocities is $f'(a) \gamma_2'(0) / \big( f'(a) \gamma_1'(0) \big) = \gamma_2'(0) / \gamma_1'(0)$, so the angle is the same.
2. The curves $\bar\gamma_j$ have the velocities $\overline{\gamma_j'(0)}$, with the quotient $\overline{\gamma_2'(0) / \gamma_1'(0)}$. Conjugation changes the sign of each argument (@def:hol-argument).
3. Let the lines be $\{ t v_j : t \in \mathbb{R} \}$ with $|v_j| = 1$ and $v_2 / v_1 = \cos\alpha + i \sin\alpha$. Their images are the rays $\{ s v_j^2 : s \ge 0 \}$, and by @prop:hol-polar-product, $v_2^2 / v_1^2 = \cos 2\alpha + i \sin 2\alpha$. In @fig:hol-level-curves the set $u = 0$ is the pair of diagonals, which $z^2$ maps to the imaginary axis, and the set $v = 0$ is the pair of axes, which $z^2$ maps to the real axis. The rays in the image meet at the angle $\pi/2$, so the lines at $0$ meet at the angle $\pi/4$. Part 1 does not apply, since $f'(0) = 0$.
:::

::: solution exr:hol-looman
1. If the partial derivatives are continuous, @thm:hol-cr-sufficient applies. In general the four partial derivatives need not be continuous, and a function with partial derivatives need not have a total derivative. So the proof cannot use @thm:hol-cauchy-riemann. The proof of Looman and Menchoff uses the category theorem of Baire.
2. Let $E$ be the function of @ex:hol-exponential-cr. Then $g(w) = E(-w)$, so $g$ is entire by @prop:hol-rules. The map $z \mapsto 1/z^4$ is holomorphic on $\mathbb{C} \setminus \{0\}$, and so is $f$, by the chain rule of @prop:hol-rules.
3. For real $t \neq 0$, $t^4$ and $(it)^4$ are both the real number $t^4$, so $f(t) = f(it) = g(t^{-4}) = e^{-1/t^4}$. Since $e^s \ge s$ for $s > 0$, we have $0 < e^{-1/t^4} \le t^4$. So the quotients $f(t)/t$ and $f(it)/t$ tend to $0$, and $u_x = v_x = u_y = v_y = 0$ at $0$. At the other points @eq:hol-cauchy-riemann holds by part 2 and @thm:hol-cauchy-riemann.
4. For $z = t(1 + i)/\sqrt2$ we have $z^2 = t^2 i$ and $z^4 = -t^4$. So $f(z) = g(-t^{-4}) = e^{1/t^4}$, which tends to $\infty$ as $t \to 0$. So $f$ is not continuous at $0$, and by @prop:hol-linear-approximation it is not complex differentiable there.
:::

::: solution exr:hol-no-three
1. $|L_x y|^2 = |x|^2 |y|^2$ for all $y$ means $\langle (L_x^{\mathsf T} L_x - |x|^2 I) y, y \rangle = 0$ for all $y$. The matrix $L_x^{\mathsf T} L_x - |x|^2 I$ is symmetric, and a symmetric matrix $B$ with $\langle By, y \rangle = 0$ for all $y$ is $0$, by $\langle B(y + y'), y + y' \rangle = 0$.
2. $L_{u + tv} = L_u + t L_v$ by bilinearity, and $|u + tv|^2 = 1 + t^2$. Part 1 gives $L_u^{\mathsf T} L_u + t (L_u^{\mathsf T} L_v + L_v^{\mathsf T} L_u) + t^2 L_v^{\mathsf T} L_v = (1 + t^2) I$. With $L_u^{\mathsf T} L_u = L_v^{\mathsf T} L_v = I$ this leaves $t(L_u^{\mathsf T} L_v + L_v^{\mathsf T} L_u) = 0$ for all $t$.
3. $A^{\mathsf T} = L_v^{\mathsf T} L_u = -A$ by part 2. The square matrix $L_u$ satisfies $L_u^{\mathsf T} L_u = I$, so it is orthogonal and $L_u L_u^{\mathsf T} = I$ too. Then $A^{\mathsf T} A = L_v^{\mathsf T} L_u L_u^{\mathsf T} L_v = L_v^{\mathsf T} L_v = I$. So $A^2 = -A^{\mathsf T} A = -I$.
4. $(\det A)^2 = \det(-I) = (-1)^3 = -1$, which is impossible for the real number $\det A$. In $\mathbb{R}^2$ we get $\det(-I) = 1$, and there is no contradiction: for $u = 1$ and $v = i$ the matrix $A$ is the rotation by $\pi/2$, the multiplication by $i$.
:::
