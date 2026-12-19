---
title: Solutions
---

## Check yourself

::: answer chk:cvar-linear
1. $\det T = 3 \cdot 2 - 0 \cdot 1 = 6$, so the area is $6\pi$.
2. $T(x, y) = (x + y)(1, 2)$, so the image lies on a line, which is a null set. Here $\det T = 0$.
3. $m(T(E)) = |{-1}| \, m(E) = m(E)$.
:::

::: answer chk:cvar-cubes
1. $D\varphi(x, y) = \begin{pmatrix} 2x & -2y \\ 2y & 2x \end{pmatrix}$, so $\det D\varphi(1, 0.5) = 5$, and the parallelogram has the area $5 \cdot 0.16 = 0.8$.
2. No, since $|\psi(x) - \psi(0)| / |x| = |x|^{-1/2}$ is not bounded. But $\psi$ is Lipschitz on each set $\{ |x| \ge \frac1k \}$, so it still carries null sets to null sets.
3. $\det D\varphi(x, y) = 2y$, so the critical points form the line $y = 0$, and the critical values form the line $\{ (x, 0) \}$, a null set.
:::

::: answer chk:cvar-theorem
1. $\det D\varphi = 2^n$, so $\int f \, dm = 2^n \int f(2x) \, dx$, and $\int f(2x) \, dx = 2^{-n} \int f \, dm$.
2. A null set $E$ has the null image $\varphi(E)$ by @cor:cvar-c1-measurable.
3. No. It is a $C^1$ bijection, but its inverse $y^{1/3}$ has no derivative at $0$.
:::

::: answer chk:cvar-polar
1. $\int_0^R \int_0^{2\pi} d\theta \, r \, dr = \pi R^2$.
2. For no $a$: near $0$ it needs $a < n$, and at infinity $a > n$.
3. The reflection $\xi_n \mapsto -\xi_n$ carries $A$ to the lower half, and the cone over the equator lies in a hyperplane. So $\sigma(A) = \frac{n \omega_n}{2}$.
:::

::: answer chk:cvar-gaussian
1. $\omega_7 = \frac{2\pi}{7} \cdot \frac{8\pi^2}{15} = \frac{16\pi^3}{105} \approx 4.725$.
2. $\pi^{3/2}$.
3. $(\frac12)^{10} = \frac{1}{1024}$, about $0.001$.
:::

::: answer chk:cvar-link-p1
1. $\varphi(x) = e^x$ maps $(0, 1)$ onto $(1, e)$, and $(\varphi^{-1})'(y) = \frac1y$. So $Y$ has the density $\frac1y$ on $(1, e)$.
2. $f_{X+Y}(s) = \int_0^1 \mathbf{1}_{(0, 1)}(s - y) \, dy$, which is $s$ on $[0, 1]$, $2 - s$ on $[1, 2]$ and $0$ elsewhere.
3. $X^2 + Y^2 = -2 \ln U_1 \le 2 \ln 2$ exactly when $U_1 \ge \frac12$, so the probability is $\frac12$.
:::

## Exercises

::: solution exr:cvar-three-matrices
The determinants are $3 \cdot 2 - 1 = 5$, $4 - 4 = 0$ and $0 + 6 = 6$, so by @thm:cvar-linear the areas are $5$, $0$ and $6$.
:::

::: solution exr:cvar-polar-jacobian
$\det DP = \cos\theta \cdot r \cos\theta - (-r \sin\theta) \sin\theta = r$. For the spherical map, expand the determinant along the last row $(\cos\phi, 0, -r \sin\phi)$. The result is $-r^2 \sin\phi$, so $|\det| = r^2 \sin\phi$ for $0 < \phi < \pi$.
:::

::: solution exr:cvar-gaussian-disc
By @eq:cvar-polar-plane the integral is $2\pi \int_0^R e^{-r^2} r \, dr = \pi (1 - e^{-R^2})$, which tends to $\pi$.
:::

::: solution exr:cvar-ellipsoid
The ellipsoid is $T(\overline{B})$ for the closed unit ball $\overline{B}$ and $T(x, y, z) = (ax, by, cz)$. The sphere is null, so by @thm:cvar-linear the volume is $abc \, \omega_3 = \frac43 \pi abc$.
:::

::: solution exr:cvar-power-ball3
By @prop:cvar-power-integrable with $n = 3$ and $3 \omega_3 = 4\pi$: exactly for $a < 3$, and the integral is $\frac{4\pi}{3 - a}$.
:::

::: solution exr:cvar-normal-ratio
Put $\varphi(x, y) = (x / y, y)$ on $\{ y \ne 0 \}$, with the inverse $(z, y) \mapsto (zy, y)$ and $|\det D\varphi^{-1}| = |y|$. By @prop:cvar-density, $(X / Y, Y)$ has the density $\frac{1}{2\pi} e^{-(z^2 + 1) y^2 / 2} |y|$. Integrate over $y$:
$$ f(z) = \frac{2}{2\pi} \int_0^\infty e^{-(1 + z^2) y^2 / 2} \, y \, dy = \frac{1}{\pi (1 + z^2)} , $$
the Cauchy density.
:::

::: solution exr:cvar-ball-four
$e^{-|x|^2}$ is radial, and $\int_0^\infty e^{-r^2} r^3 \, dr = \frac12 \int_0^\infty t e^{-t} \, dt = \frac12$ with $t = r^2$. So $\pi^2 = 4 \omega_4 \cdot \frac12$, and $\omega_4 = \frac{\pi^2}{2}$.
:::

::: solution exr:cvar-cantor-image
$c$ is continuous and increasing with $c(0) = 0$ and $c(1) = 1$, so $c([0, 1]) = [0, 1]$. A point $x \notin K$ lies in a removed interval $(a, b)$ with $a \in K$, and $c$ is constant on $[a, b]$, so $c(x) = c(a)$. So $c(K) = [0, 1]$, although $m(K) = 0$. This does not contradict @thm:cvar-lipschitz-null: it shows that $c$ is not Lipschitz.
:::

::: solution exr:cvar-gaussian-matrix
By the spectral theorem $A = B^2$ for a symmetric positive definite $B$, and $\det B = \sqrt{\det A}$. Then $x \cdot Ax = |Bx|^2$. Apply @eq:cvar-cov to the linear map $B$ and $f(y) = e^{-|y|^2}$: $\pi^{n/2} = \int e^{-|Bx|^2} \det B \, dm(x)$. Divide by $\det B$.
:::

::: solution exr:cvar-lower-dimension
Put $\Phi(x, t) = \psi(x)$ for $x \in \mathbb{R}^k$ and $t \in \mathbb{R}^{n-k}$. It is $C^1$ on $\mathbb{R}^n$, and $\psi(\mathbb{R}^k)$ is the image of the null set $\mathbb{R}^k \times \{0\}$. So it is null by @cor:cvar-c1-measurable.
:::

::: solution exr:cvar-compute
The program gave:

| $k$ | `ImageArea(k)` | `Quadrature(k)` |
| --- | --- | --- |
| $10$ | $5.850000$ | $5.660000$ |
| $100$ | $5.663700$ | $5.666600$ |
| $1000$ | $5.666625$ | $5.666666$ |

Both tend to $\frac{17}{3} \approx 5.666667$. The midpoint rule is low by $\frac{h^2}{12}$ times the area for each square $x^2$ or $y^2$, so `Quadrature(k)` is $\frac{17}{3} - \frac{2}{3k^2}$ exactly. The count errs only in the squares that meet the boundary of $\varphi(Q)$.
:::

::: solution exr:cvar-lean
`MeasureTheory.Measure.integral_comp_mul_left` says $\int g(ax) \, dx = |a^{-1}| \int g$. We checked this with Lean 4.36.0 and Mathlib.

```lean
import Mathlib.MeasureTheory.Measure.Haar.NormedSpace
import Mathlib.MeasureTheory.Function.Jacobian

open MeasureTheory

theorem integral_comp_two_mul (f : ℝ → ℝ) :
    ∫ x : ℝ, f (2 * x) = (1 / 2) * ∫ x : ℝ, f x := by
  rw [Measure.integral_comp_mul_left, smul_eq_mul]
  norm_num

#check @MeasureTheory.integral_image_eq_integral_abs_det_fderiv_smul
```

The `#check` prints the theorem for a measurable set `s` and a map `f` that is one-to-one on `s`, with the derivative `f' x` at each point of `s` within `s`. It says that the integral of `g` over `f '' s` is the integral of `|(f' x).det| • g (f x)` over `s`. It asks for no continuity of the derivative.
:::

::: solution exr:cvar-fold
$\det D\varphi = 2y$, so the critical values form the line $\{ (x, 0) \}$. $\varphi(E) = [0, 1]^2$ has the measure $1$, but $\int_E 2|y| \, dm = 2$. Each point $(x, v)$ with $v > 0$ has the two preimages $(x, \pm\sqrt{v})$, so the integral counts $\varphi(E)$ twice.
:::

::: solution exr:cvar-injective
The set $U' = \{ \det D\varphi \ne 0 \}$ is open. By the inverse function theorem (@thm:inverse-function) and since $\varphi$ is one-to-one, $\varphi(U')$ is open and $\varphi : U' \to \varphi(U')$ is a $C^1$ diffeomorphism. By @thm:cvar-sard, $\varphi(U \setminus U')$ is null. So
$$ \int_{\varphi(U)} f \, dm = \int_{\varphi(U')} f \, dm = \int_{U'} (f \circ \varphi) |\det D\varphi| \, dm = \int_U (f \circ \varphi) |\det D\varphi| \, dm . $$
For example, $\varphi(x) = x^3$ on $\mathbb{R}$ has $\varphi'(0) = 0$.
:::

::: solution exr:cvar-sphere-uniform
Let $I \subseteq (0, \infty)$ and $A \subseteq S^{n-1}$ be Borel. By @thm:cvar-polar,
$$ \mathbb{P}(|X| \in I, \ X / |X| \in A) = (2\pi)^{-n/2} \, \sigma(A) \int_I e^{-r^2/2} r^{n-1} \, dr . $$
This is a product of a function of $A$ and a function of $I$, so $|X|$ and $X / |X|$ are independent. With $I = (0, \infty)$ it is $c \, \sigma(A)$, and $A = S^{n-1}$ gives $c = 1 / \sigma(S^{n-1})$.
:::

::: solution exr:cvar-ball-recursion
Write $x = (y, t)$ with $y \in \mathbb{R}^{n-1}$. The section of the ball at $t \in (-1, 1)$ is the ball of radius $\sqrt{1 - t^2}$ in $\mathbb{R}^{n-1}$, of measure $(1 - t^2)^{(n-1)/2} \omega_{n-1}$ by @prop:omeas-dilation. Tonelli's theorem gives the formula. For $n = 3$: $\omega_3 = \pi \int_{-1}^1 (1 - t^2) \, dt = \frac{4\pi}{3}$.
:::

::: solution exr:cvar-jacobi1841
By the chain rule $D(\varphi \circ \psi)(x) = D\varphi(\psi(x)) \, D\psi(x)$, and the determinant of a product is the product of the determinants (@thm:det-product).

For $\varphi(x', t) = (x', h(x', t))$ with $x' \in \mathbb{R}^{n-1}$, $\det D\varphi = \partial_t h$. Fix $x'$. The map $t \mapsto h(x', t)$ is a $C^1$ diffeomorphism of the section $U_{x'}$ onto the section $V_{x'}$, since $\varphi$ is a diffeomorphism. By the case $n = 1$,
$$ \int_{V_{x'}} f(x', y) \, dy = \int_{U_{x'}} f(x', h(x', t)) \, |\partial_t h(x', t)| \, dt . $$
Integrate over $x'$, and use Tonelli's theorem on both sides.
:::

::: solution exr:cvar-lax1999
Let $F(t) = \int_{-\infty}^t f$, and take $S \ge R$ with $f = 0$ outside $[-S, S]$. Then $(F \circ \varphi)' = (f \circ \varphi) \varphi'$, and $f(\varphi(x)) = f(x) = 0$ for $|x| > S$. So
$$ \int f(\varphi(x)) \varphi'(x) \, dx = F(\varphi(S)) - F(\varphi(-S)) = F(S) - F(-S) = \int f(y) \, dy . $$
For the given $\varphi$, $\varphi'(\pm 1) = 1$, so it is $C^1$. Now $\varphi(x) = 0$ at $x = 0$ and where $3(1 - x^2)^2 = 1$, at $x = \pm \sqrt{1 - 1/\sqrt{3}} \approx \pm 0.650$. There $\varphi'(0) = -2$ and $\varphi' = 4\sqrt{3} - 4 \approx 2.93$. The signs $+$, $-$, $+$ add up to $1$. With $|\varphi'|$ in place of $\varphi'$, each value near $0$ would count $3$ times. So the formula with $|\det|$ needs a one-to-one map, and the formula with $\det$ does not.
:::
