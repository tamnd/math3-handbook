---
title: Solutions
---

## Check yourself

::: answer chk:fpde-examples
1. The factor is $e^{t (2\pi i \xi)^3} = e^{-8\pi^3 i \xi^3 t}$, with the absolute value $1$.
2. The factor of the Schrödinger equation has the absolute value $1$ for all $\xi$. The factors of heat and of the half-plane tend to $0$. The cosine does neither.
3. $\hat u_t = -(1 + 4\pi^2 |\xi|^2) \hat u$, so $\hat u = e^{-t} e^{-4\pi^2 t|\xi|^2} \hat f$ and $u(\cdot, t) = e^{-t} K_t * f$.
:::

::: answer chk:fpde-heat
1. $K_t * K_1 = K_{t + 1}$ by @prop:fpde-heat-good-kernel.
2. $u_t = 2 = u_{xx}$ and $u(x, 0) = x^2$. The growth is polynomial in $x$, uniformly for $0 \le t \le T$, so @prop:fpde-heat-uniqueness gives $u(\cdot, t) = K_t * f$.
3. $K_t = K_t * \delta \to \delta$ in $\mathcal{S}'(\mathbb{R}^n)$. It is not convergence in $L^1$. A limit $h$ in $L^1$ would be $0$ almost everywhere, since $K_t(x) \to 0$ for $x \ne 0$, but $\lVert K_t \rVert_1 = 1$.
:::

::: answer chk:fpde-wave
1. $u(0, t) = \frac12 \int_{-t}^t g$, which is $t$ for $t \le 1$ and $1$ for $t \ge 1$.
2. Near $\xi = 0$ it is close to $2\pi t|\xi|$, which has no derivative at $0$. A function of temperate growth has derivatives of all orders.
3. $\lVert \hat u(t) \rVert_2 = \lVert C_t \hat f \rVert_2 \le \lVert \hat f \rVert_2$. For $t \ne 0$ we have $|C_t| < 1$ almost everywhere, so there is equality only for $f = 0$.
:::

::: answer chk:fpde-half-plane
1. $u(x, y) = e^{-y} \cos x$. It is harmonic, bounded and has the right values, and there is only one such function.
2. Let $u$ be extended by $u(x, -y) = -u(x, y)$. The extension is harmonic on $\mathbb{R}^2$ and $|u| \le |y|$. So it is a polynomial (@exr:tdis-liouville) of degree at most $1$ that vanishes for $y = 0$. Hence $u = cy$ with $0 \le c \le 1$.
3. They are equal, because the transforms $e^{-2\pi y|\xi|} \mathcal{F} f$ and $-i \operatorname{sgn}(\xi) e^{-2\pi y|\xi|} \mathcal{F} f$ have the same absolute value almost everywhere.
:::

::: answer chk:fpde-multipliers
1. The translation $u \mapsto u(\cdot + h)$.
2. The factor $1 - 4\pi^2|\xi|^2$ vanishes on the sphere $|\xi| = \frac{1}{2\pi}$. For example $u(x) = \cos x_1$.
3. $\hat \delta = 1$, and $\int (1 + |\xi|^2)^s \, d\xi < \infty$ on $\mathbb{R}^3$ exactly for $s < -\frac32$. So $\delta \in H^s$ for these $s$, and the solution $\frac{e^{-|x|}}{4\pi|x|}$ of $u - \Delta u = \delta$ is in $H^s$ for $s < \frac12$.
:::

::: answer chk:fpde-schrodinger
1. $u(x, t) = e^{2\pi i k x - 4\pi^2 i k^2 t} = e^{2\pi i k (x - 2\pi k t)}$. The speed is $2\pi k$, half the speed $4\pi k$ of the packet.
2. The same equation. For $v(x, t) = \overline{u(x, -t)}$ we have $i v_t(x, t) = -i \, \overline{u_t(x, -t)} = \overline{(i u_t)(x, -t)} = -\overline{\Delta u(x, -t)} = -\Delta v(x, t)$.
3. No, since $\lVert u(t) \rVert_2 = \lVert f \rVert_2 > 0$ for all $t$.
:::

::: answer chk:fpde-link-n4
1. The terms are $(a_k \cos k\pi t + b_k \sin k\pi t) \sin k\pi x$, and each has the period $2$ in $t$.
2. $e^{-4\pi^2 t \xi^2}$, read off at $\xi = \frac k2$ for $k = 1, 2, \dots$.
:::

## Solutions

::: solution exr:fpde-gaussian
The transform of $e^{-\pi x^2}$ is $e^{-\pi \xi^2}$, so $\hat u(\xi, t) = e^{-\pi(1 + 4\pi t) \xi^2}$ and
$$ u(x, t) = \frac{1}{\sqrt{1 + 4\pi t}} \, e^{-\pi x^2/(1 + 4\pi t)} . $$
The height is $(1 + 4\pi t)^{-1/2}$, and the area is $\hat u(0, t) = 1$.
:::

::: solution exr:fpde-standing
$u(x, t) = \frac12 \big( \sin(x + t) + \sin(x - t) \big) = \sin x \cos t$. The points $x = k\pi$ with $k \in \mathbb{Z}$ never move. Two waves in opposite directions add to a standing wave.
:::

::: solution exr:fpde-hyperbolic
The multiplier is $(2\pi i \xi_1)^2 - (2\pi i \xi_2)^2 = -4\pi^2 (\xi_1^2 - \xi_2^2)$. It vanishes on the two lines $\xi_1 = \pm \xi_2$. So the division is not safe, and the operator is not elliptic.
:::

::: solution exr:fpde-moments
The function $x_j K_t$ is odd in $x_j$ and integrable, so its integral is $0$. By @eq:ftr-gauss-kernel, $\hat K_t(\xi) = e^{-4\pi^2 t|\xi|^2}$, and $\int (-2\pi i x_j)^2 K_t(x) \, dx = \partial_j^2 \hat K_t(0) = -8\pi^2 t$. So $\int x_j^2 K_t = 2t$, and the sum over $j$ is $2nt$. The root of the mean square of the distance is $\sqrt{2nt}$, which grows like $\sqrt t$.
:::

::: solution exr:fpde-one-wave
d'Alembert's formula gives $\frac12 \big( f(x + t) + f(x - t) \big) + \frac12 \big( f(x + t) - f(x - t) \big) = f(x + t)$. Here $u_t = u_x = f'(x + t)$. So $\frac12 \int |u_t|^2 = \frac12 \int |u_x|^2$, and the two parts are equal and constant.
:::

::: solution exr:fpde-plane-box
1. We have $u(x, y) = \frac1\pi \int_{-1}^{1} \frac{y \, ds}{(x - s)^2 + y^2} = \frac1\pi \Big( \arctan \frac{x + 1}{y} - \arctan \frac{x - 1}{y} \Big)$. So $u(0, 1) = \frac2\pi \arctan 1 = \frac12$.
2. $u(1, y) = \frac1\pi \arctan \frac2y \to \frac12$, the mean of the two sides of the jump.
:::

::: solution exr:fpde-double-pole
The transform of $e^{-|x|}$ is $\frac{2}{1 + 4\pi^2 \xi^2}$, so $\hat u = \frac12 \big( \frac{2}{1 + 4\pi^2 \xi^2} \big)^2$. Thus $u$ is half the convolution of $e^{-|x|}$ with itself. For $x \ge 0$ the integral of $e^{-|x - y| - |y|}$ over $y < 0$, over $0 \le y \le x$ and over $y > x$ is $\frac12 e^{-x}$, $x e^{-x}$ and $\frac12 e^{-x}$. So
$$ u(x) = \frac12 (1 + |x|) \, e^{-|x|} . $$
It is the only solution in $\mathcal{S}'(\mathbb{R})$ by @thm:fpde-elliptic. For $x > 0$ we get $u' = -\frac12 x e^{-x}$ and $u'' = \frac12 (x - 1) e^{-x}$, and $u'' = u - e^{-|x|}$ is continuous. But $u'''$ jumps at $0$, so $u$ is twice continuously differentiable, and not three times.
:::

::: solution exr:fpde-multiplier-norm
Plancherel's theorem gives $\lVert T_m f \rVert_2 = \lVert m \mathcal{F} f \rVert_2 \le \lVert m \rVert_\infty \lVert f \rVert_2$. Let $0 \le c < \lVert m \rVert_\infty$. The set where $|m| > c$ has positive measure, so it contains a set $A$ with $0 < |A| < \infty$. For $f = \mathcal{F}^{-1} \mathbf{1}_A$ we get $\lVert T_m f \rVert_2 \ge c \lVert f \rVert_2$. So the norm is $\lVert m \rVert_\infty$.

If $|m| = 1$ almost everywhere, then $T_m$ preserves the norm and has the inverse $T_{\bar m}$, so it is unitary. Conversely let $T_m$ be unitary. Then $\int (|m|^2 - 1) |\mathcal{F} f|^2 = 0$ for all $f$. With $\mathcal{F} f = \mathbf{1}_A$ for all $A$ of finite measure we get $|m| = 1$ almost everywhere.
:::

::: solution exr:fpde-backward
$u_k(x, t) = e^{-k} e^{-4\pi^2 k^2 t} \cos(2\pi k x)$ solves the equation and has the values $f_k$ at $t = 0$. It is the only bounded solution. By @prop:fpde-heat-uniqueness, from the time $-1$ on, such a $u$ satisfies $f_k = K_1 * u(\cdot, -1)$. So $\hat f_k = e^{-4\pi^2 \xi^2} \hat u(\cdot, -1)$ determines $u(\cdot, -1)$, and with it all later values.

The derivative of order $j$ of $f_k$ is at most $(2\pi k)^j e^{-k} \to 0$. For $t < 0$ we have $\sup_x |u_k(x, t)| = e^{4\pi^2 k^2 |t| - k} \to \infty$. So the solution backwards in time does not depend continuously on the data.
:::

::: solution exr:fpde-large-time
We have $(K_t * f - M K_t)(x) = \int \big( K_t(x - y) - K_t(x) \big) f(y) \, dy$. Tonelli's theorem and the change of scale $x = \sqrt t \, z$ give
$$ \lVert K_t * f - M K_t \rVert_1 \le \int |f(y)| \, \big\lVert K_1( \cdot - y/\sqrt t) - K_1 \big\rVert_1 \, dy . $$
As $t \to \infty$ the norm inside tends to $0$ for each $y$ (@prop:lsp-translation), and it is at most $2$. Dominated convergence gives the claim. If two data have the same integral, then the difference of their solutions tends to $0$ in $L^1$: only the total amount $M$ is remembered.
:::

::: solution exr:fpde-plane-growth
We may take $u$ real and $a \ge 0$. By @thm:harm-schwarz-reflection the function $u$ extends to a harmonic function on $\mathbb{R}^2$ with $u(x, -y) = -u(x, y)$. It satisfies $|u(x, y)| \le C (1 + |x| + |y|)^a$, so it is a tempered distribution with $\Delta u = 0$. By @exr:tdis-liouville it is a polynomial. A polynomial that grows slower than the power $1$ on every line is constant. The constant is $u(0, 0) = 0$. The function $u = y$ shows that $a = 1$ is not allowed.
:::

::: solution exr:fpde-poisson-regularity
Let $f = -\Delta u$, so $4\pi^2|\xi|^2 \hat u = \hat f$. For $|\xi| \ge 1$ we have $1 + |\xi|^2 \le 2|\xi|^2$, so
$$ (1 + |\xi|^2)^{s + 2} |\hat u|^2 \le 4 |\xi|^4 (1 + |\xi|^2)^s |\hat u|^2 = \frac{4}{(2\pi)^4} (1 + |\xi|^2)^s |\hat f|^2 , $$
which is integrable. For $|\xi| \le 1$ the weight $(1 + |\xi|^2)^{s + 2}$ is bounded, and $|\hat u|^2$ is integrable. So $u \in H^{s + 2}(\mathbb{R}^n)$.

For $u = 1$ we have $\Delta u = 0$, which is in every $H^s$, but $\hat u = \delta$ is not a function. So $u$ is in no $H^s$.
:::

::: solution exr:fpde-decay
1. For $p = \infty$ this is @prop:fpde-dispersion, and for $p = 2$ it is @thm:fpde-schrodinger. For $2 < p < \infty$,
$$ \lVert u(t) \rVert_p^p = \int |u|^{p - 2} |u|^2 \, dx \le \lVert u(t) \rVert_\infty^{p - 2} \, \lVert u(t) \rVert_2^2 \le \big( (4\pi|t|)^{-n/2} \lVert f \rVert_1 \big)^{p - 2} \, \lVert f \rVert_2^2 . $$
The $p$-th root gives the claim, since $\frac n2 \cdot \frac{p - 2}{p} = n \big( \frac12 - \frac1p \big)$.
2. Let $\varepsilon > 0$, and choose $h \in \mathcal{S}(\mathbb{R}^n)$ with $\lVert f - h \rVert_2 \le \varepsilon$. Let $v$ be the solution with the data $h$. The integral of $|v(\cdot, t)|^2$ over the ball of radius $R$ is at most its volume times $(4\pi|t|)^{-n} \lVert h \rVert_1^2$, and this tends to $0$. By part 3 of @thm:fpde-schrodinger, $\lVert u(t) - v(t) \rVert_2 = \lVert f - h \rVert_2 \le \varepsilon$. So the norm of $u(t)$ in $L^2$ of the ball is at most $2\varepsilon$ for large $|t|$.
:::

::: solution exr:fpde-kirchhoff
Let $\rho = |\xi|$. The mean does not change under rotations, so we may take $\xi = \rho e_3$. For a point of the sphere with the angle $\theta$ from the $x_3$ axis, $y \cdot \xi = t\rho \cos\theta$. The mean is
$$ \frac12 \int_0^\pi e^{2\pi i t \rho \cos\theta} \sin\theta \, d\theta = \frac12 \int_{-1}^1 e^{2\pi i t \rho s} \, ds = \frac{\sin(2\pi t \rho)}{2\pi t \rho} . $$
By inversion $g(x + y) = \int \hat g(\xi) \, e^{2\pi i x \cdot \xi} e^{2\pi i y \cdot \xi} \, d\xi$. We take the mean over $|y| = t$ and use Fubini's theorem:
$$ t \, M_t g(x) = \int \hat g(\xi) \, \frac{\sin(2\pi t|\xi|)}{2\pi|\xi|} \, e^{2\pi i x \cdot \xi} \, d\xi = \int S_t \, \hat g \, e^{2\pi i x \cdot \xi} \, d\xi . $$
This is the part of the solution of @thm:fpde-wave that belongs to $g$. The same formula holds for $f$. Since $\partial_t S_t = C_t$, a derivative in $t$ under the integral gives $\partial_t \big( t \, M_t f(x) \big) = \int C_t \hat f \, e^{2\pi i x \cdot \xi} \, d\xi$, the part that belongs to $f$.
:::

::: solution exr:fpde-fourier-line
The substitution $y = x + 2\sqrt t \, q$ turns the integral into $\int K_t(x - y) f(y) \, dy$, where $K_t(x - y) |f(y)| \le \frac{A}{\sqrt{4\pi t}} e^{ay^2 - (x - y)^2/(4t)}$. For $\tau \le t \le b$ with $0 < \tau < b < \frac{1}{4a}$ and for $|x| \le R$, the exponent is at most $-cy^2 + \frac{R}{2\tau} |y|$ with $c = \frac{1}{4b} - a > 0$. So the integral converges.

Let $(x, t)$ stay in a compact subset of $\mathbb{R} \times (0, \frac{1}{4a})$. Each derivative of $K_t(x - y)$ in $x$ and $t$ is $K_t(x - y)$ times a polynomial in $y$ with bounded coefficients. So all derivatives may be taken under the integral, and $u_t = u_{xx}$ follows from the equation for $K_t$.

For the limit use the first form. If $|x - x_0| \le 1$ and $t \le \frac{1}{32a}$, then $(x + 2\sqrt t \, q)^2 \le 2x^2 + 8tq^2$. So the integrand is at most $A e^{2ax^2} e^{8atq^2 - q^2} \le C e^{-3q^2/4}$. It tends to $f(x_0) e^{-q^2}$ for each $q$ as $(x, t) \to (x_0, 0)$. Dominated convergence gives $u(x, t) \to f(x_0) \frac{1}{\sqrt\pi} \int e^{-q^2} \, dq = f(x_0)$.

The time is the best possible. For $f(x) = e^{ax^2}$ the integral at $x = 0$ is $\frac{1}{\sqrt\pi} \int e^{(4at - 1)q^2} \, dq = (1 - 4at)^{-1/2}$. It tends to $\infty$ as $t \to \frac{1}{4a}$, and it diverges for $t \ge \frac{1}{4a}$.
:::

::: solution exr:fpde-tychonoff
The plan is to bound $g^{(k)}$, to show that all differentiated series converge uniformly on compact sets, and to compare terms.

*The bound.* The function $e^{-1/z^2}$ is holomorphic for $z \ne 0$. For $|\zeta| \le \theta$ with a small fixed $\theta \in (0, 1)$ we have $\operatorname{Re} (1 + \zeta)^{-2} \ge \frac12$ by continuity. So for $t > 0$ and $|z - t| \le \theta t$ we get $|e^{-1/z^2}| \le e^{-1/(2t^2)}$. Cauchy's estimate on the circle of radius $\theta t$ gives $|g^{(k)}(t)| \le \frac{k!}{(\theta t)^k} e^{-1/(2t^2)}$. In particular each $g^{(k)}(t)$ tends to $0$ as $t \to 0$ from the right. So $g$ has derivatives of all orders on $\mathbb{R}$, and they are $0$ for $t \le 0$.

*Convergence.* Since $k! \, k! \le (2k)!$, for $t > 0$
$$ \sum_{k \ge 0} \frac{|g^{(k)}(t)|}{(2k)!} \, x^{2k} \le e^{-1/(2t^2)} \sum_{k \ge 0} \frac{1}{k!} \Big( \frac{x^2}{\theta t} \Big)^k = \exp\Big( \frac{x^2}{\theta t} - \frac{1}{2t^2} \Big) . $$
Let $|x| \le R$. The bound on the right tends to $0$ as $t \to 0$, so the terms with small $t$ add up to little. For $t \ge \tau > 0$ the terms are at most $\frac{1}{k!} \big( \frac{R^2}{\theta \tau} \big)^k$. So the series converges uniformly for $|x| \le R$, $t \in \mathbb{R}$. A derivative of order $j$ in $t$ and $i$ in $x$ has the terms $\frac{g^{(k + j)}(t)}{(2k - i)!} x^{2k - i}$. We have $(k + j)! \le j! \, 2^{k + j} k!$, and $\frac{(2k)!}{(2k - i)!} \le (2k)^i \le C_i 2^k$. So with $x^2$ replaced by $R_1^2$, $R_1 = \max(R, 1)$, these terms are at most
$$ C \, \frac{1}{(\theta t)^j} \, \frac{1}{k!} \Big( \frac{4 R_1^2}{\theta t} \Big)^k e^{-1/(2t^2)} , $$
and the same argument works. Hence $u$ has derivatives of all orders on $\mathbb{R}^2$, and they are the sums of the differentiated terms.

*The equation.* We get
$$ u_{xx} = \sum_{k \ge 1} \frac{g^{(k)}(t)}{(2k - 2)!} \, x^{2k - 2} = \sum_{k \ge 0} \frac{g^{(k + 1)}(t)}{(2k)!} \, x^{2k} = u_t . $$
For $t \le 0$ all terms are $0$. For $t > 0$ we have $u(0, t) = g(t) = e^{-1/t^2} \ne 0$.
:::

::: solution exr:fpde-heat-compute
The exact solution at $t = 1$ is $u(x) = w^{-1/2} e^{-\pi x^2/w}$ with $w = 1 + 4\pi$. The largest errors are $6.7 \cdot 10^{-3}$ for $L = 8$, $9.9 \cdot 10^{-8}$ for $L = 16$, and about $10^{-15}$ for $L = 24$, the size of the rounding errors.

The program finds the solution whose data have the period $L$ and equal $f$ on the interval. Here $f$ is at most $e^{-16\pi} < 10^{-21}$ outside, so these data are $\sum_m f(x + mL)$ up to rounding, and the solution is $\sum_m u(x + mL)$. So the error at $x$ is the sum over $m \ne 0$. It is largest at the end $x = -\frac L2$, where the neighbouring copy adds $u(\frac L2)$. For $L = 8$ this is $w^{-1/2} e^{-16\pi/w} = 6.7 \cdot 10^{-3}$, and for $L = 16$ it is $w^{-1/2} e^{-64\pi/w} = 9.9 \cdot 10^{-8}$. More samples with the same $L$ do not help.
:::

::: solution exr:fpde-lean
```lean
import Mathlib.Analysis.Distribution.FourierMultiplier

open SchwartzMap Laplacian Real

example (n : ℕ) (f : 𝓢(EuclideanSpace ℝ (Fin n), ℂ)) :
    Δ f = -(2 * π) ^ 2 • fourierMultiplierCLM ℂ (‖·‖ ^ 2) f :=
  laplacian_eq_fourierMultiplierCLM f
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
