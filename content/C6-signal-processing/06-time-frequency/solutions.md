---
title: Solutions
---

## Check yourself

::: answer chk:tfrq-opening
1. For $r(t) = f(-t)$ we have $\hat r(\xi) = \hat f(-\xi)$. So the moduli agree only if $|\hat f(-\xi)| = |\hat f(\xi)|$. This holds for real $f$ but not for all complex $f$.
2. The transform of the second signal is $(-1)^k$ times that of the first, so the moduli are equal.
3. $\frac{1}{\sqrt{4000}} = 0.0158$ s, about $16$ ms.
:::

::: answer chk:tfrq-stft
1. $\lVert f \rVert^2 \lVert g \rVert^2 = 4$.
2. Two orthogonal ones, with $\langle g, h \rangle = 0$, for example an even and an odd window.
3. $\frac{1}{4\pi \cdot 0.005} = 15.9$ Hz.
:::

::: answer chk:tfrq-discrete
1. $8$ pieces with $4$ numbers each, that is $32$.
2. Yes, with $C = 1$. But the pieces do not overlap, so a change in the table gives jumps at the borders of the pieces.
3. $\Phi(-x) = -\Phi x$ has the same moduli as $\Phi x$.
:::

::: answer chk:tfrq-frames
1. Yes. The sum of the squares is $2x^2 + y^2$, so the best bounds are $1$ and $2$, and the frame is not tight.
2. $\tilde\varphi_n = \frac12 \varphi_n$.
3. The factor is $\frac{11 - 9}{11 + 9} = \frac{1}{10}$, so $6$ steps.
:::

::: answer chk:tfrq-gabor
1. Three moved windows overlap at each place, so $G = 3$. The frame is tight with $A = \frac3b$.
2. $200$ times and $2$ frequencies, so about $400$. Here $ab = \frac12$, and the box has the area $200$.
3. A Gaussian is not $0$ outside any bounded interval.
:::

::: answer chk:tfrq-balian-low
1. $\frac{100}{\pi^2} = 10.13$, since $\sin 200\pi = 0$.
2. There $ab = \frac12$, and the system is a tight frame but not an orthonormal basis.
3. In Parseval's identity for $\langle u, v \rangle$.
:::

::: answer chk:tfrq-mdct
1. $w[0] = w[1]$ and $2w[0]^2 = 1$, so $w[0] = \pm\frac{1}{\sqrt2}$.
2. $(M + 1) N$. The surplus of $N$ comes from the two ends.
3. The dropped energy is $478 - 7.072^2 - 20.038^2 = 26.5$, so the norm is $5.14$.
:::

::: answer chk:tfrq-chirp
1. $f = \frac12 \cos(2\pi \cdot 105 t) + \frac12 \cos(2\pi \cdot 95 t)$, so $f_+ = \cos(10\pi t) \, e^{200\pi i t}$. The instantaneous frequency is $100$ Hz wherever $\cos(10\pi t) \ne 0$.
2. For the Gaussian window with $\sigma = \frac{1}{\sqrt{400\pi}} = 28.2$ ms.
3. The product under the integral for $u$ is $e^{2\pi i \xi_0 s}$ times the product for $f$ at $x - x_0$. The factor moves $\xi$ to $\xi - \xi_0$.
:::

## Solutions

::: solution exr:tfrq-count
Piece $m$ ends at the sample $64m + 255$, and this must be at most $7999$. So $m \le 121$, and there are $122$ pieces. The frequencies are $\frac{8000}{256} = 31.25$ Hz apart.
:::

::: solution exr:tfrq-tone-window
Here $d = 10$ Hz, so @eq:tfrq-tones requires $\sigma > \frac{1}{20\pi} = 15.9$ ms. At this limit the spread in frequency is $\frac{1}{4\pi\sigma} = 5$ Hz, half the distance of the tones. The box has the half-sides $15.9$ ms and $5$ Hz.
:::

::: solution exr:tfrq-mercedes
The coefficients of $f = (x, y)$ are $x$ and $-\frac x2 \pm \frac{\sqrt3}{2} y$. The squares of the last two add up to $\frac{x^2}{2} + \frac{3y^2}{2}$, so the sum of all three is $\frac32 (x^2 + y^2)$. For $f = (2, 1)$ the coefficients are $2$ and $-1 \pm \frac{\sqrt3}{2}$, and by @eq:tfrq-tight
$$ (2, 1) = \frac43 \varphi_1 + \frac{\sqrt3 - 2}{3} \varphi_2 - \frac{\sqrt3 + 2}{3} \varphi_3 . $$
Check: the first entry is $\frac43 + \frac{2}{3} = 2$, and the second is $\frac{\sqrt3}{2} \cdot \frac{2\sqrt3}{3} = 1$.
:::

::: solution exr:tfrq-overlap-add
The inverse discrete transform gives $x_m[j] = x[j + mH] \, w[j]$ for $0 \le j < N$, and both sides are $0$ for other $j$. With $j = n - mH$,
$$ \sum_{m} v[n - mH] \, x_m[n - mH] = \sum_{m} v[n - mH] \, w[n - mH] \, x[n] = C \, x[n] . $$
For $H > N$ some $n$ lie in no piece. Then the sum @eq:tfrq-cola is $0$ there, so the condition with $C \ne 0$ already forces $H \le N$.
:::

::: solution exr:tfrq-hann-third
At each place three windows overlap, with the angles $\alpha_j = \theta + \frac{2\pi j}{3}$, $j = 0, 1, 2$. The sums of $\cos \alpha_j$ and of $\cos 2\alpha_j$ are $0$, because $e^{2\pi i j/3}$ and $e^{4\pi i j/3}$ add up to $0$. So the sum of the windows is $3 \cdot \frac12 = \frac32$, and by @eq:tfrq-hann-square the sum of the squares is $3 \cdot \frac38 = \frac98$. For $H = \frac N2$ the angles are $\theta$ and $\theta + \pi$. The sum of the windows is still constant, equal to $1$, but the terms $\cos 2\alpha_j$ do not cancel, and the sum of the squares is $\frac34 + \frac14 \cos 2\theta$.
:::

::: solution exr:tfrq-three-vectors
The sum of the squares is $x^2 + (x + y)^2 + (x - y)^2 = 3x^2 + 2y^2$. So $\Phi^* \Phi$ is diagonal with the entries $3$ and $2$. The best bounds are $2$ and $3$, and the dual frame is $(\frac13, 0)$, $(\frac13, \frac12)$, $(\frac13, -\frac12)$.
:::

::: solution exr:tfrq-triangle-window
The support has the length $2 = \frac1b$. For $0 \le t \le 1$ the windows at $0$ and $1$ are nonzero, so $G(t) = (1 - t)^2 + t^2$, continued with the period $1$. It lies between $\frac12$ (at $t = \frac12$) and $1$. So the best bounds are $A = \frac{1}{2b} = 1$ and $B = \frac1b = 2$. The dual window is $\tilde g = \frac{g}{2G}$, that is $\frac{1 - |t|}{2(1 - |t|)^2 + 2t^2}$ for $|t| \le 1$.
:::

::: solution exr:tfrq-density
By Tonelli's theorem $\int_0^a G(t) \, dt = \sum_n \int_0^a |g(t - na)|^2 \, dt = \lVert g \rVert^2$. The theorem gives $bA \le G \le bB$ almost everywhere, and integration over $[0, a]$ gives $abA \le \lVert g \rVert^2 \le abB$. For an orthonormal basis $A = B = 1$ and $\lVert g \rVert = 1$, so $ab = 1$.
:::

::: solution exr:tfrq-envelope
We have $\hat f(\xi) = \frac12 \hat u(\xi - \nu) + \frac12 \hat u(\xi + \nu)$. For $\xi > 0$ the second term is $0$, since $\xi + \nu > \nu$. For $\xi < 0$ the first is $0$. So the transform of $f_+$, which is $2\hat f(\xi)$ for $\xi > 0$ and $0$ for $\xi < 0$, is $\hat u(\xi - \nu)$ almost everywhere. This is the transform of $u(t) e^{2\pi i \nu t}$. Since $u$ is real and smooth, @eq:tfrq-instantaneous gives $\nu_f(t) = \nu$ wherever $u(t) \ne 0$.
:::

::: solution exr:tfrq-sine-window
With $\alpha_n = \frac{\pi(n + 1/2)}{2N}$ we have $\alpha_{2N-1-n} = \pi - \alpha_n$, so $w[2N - 1 - n] = w[n]$. Also $\alpha_{n+N} = \alpha_n + \frac\pi2$, so $w[n + N] = \cos \alpha_n$, and the squares add up to $1$.

For the general case put $w[n] = \sin \beta[n]$ for $0 \le n < N$ and continue it by the symmetry. Then $w[n + N] = w[N - 1 - n] = \sin \beta[N - 1 - n]$. By the condition on $\beta$ this is $\cos \beta[n]$, and the squares add up to $1$. The numbers $\beta[n] = \alpha_n$ give the sine window.
:::

::: solution exr:tfrq-frame-algorithm
Let $T = \Phi^* \Phi$, $R = I - \frac{2}{A + B} T$ and $\rho = \frac{B - A}{B + A}$. Since $h = Tu$, one step gives $u - u_{k+1} = u - u_k - \frac{2}{A + B} T(u - u_k) = R (u - u_k)$. By @eq:tfrq-frame, $\langle f, Rf \rangle$ lies between $(1 - \frac{2B}{A + B}) \lVert f \rVert^2 = -\rho \lVert f \rVert^2$ and $\rho \lVert f \rVert^2$. The operator $R$ is self-adjoint, so $\lVert R \rVert \le \rho$ by @prop:sptr-numerical-norm. With $u_0 = 0$ we obtain $\lVert u - u_K \rVert = \lVert R^K u \rVert \le \rho^K \lVert u \rVert$. For a tight frame with $A = B$ we have $\rho = 0$, and one step is exact. If one step is exact for all $h$, then $R = 0$, so $T = \frac{A + B}{2} I$, and the frame is tight.
:::

::: solution exr:tfrq-chirp
By @eq:tfrq-chirp-stft, with $\eta = \xi - cx$, $|V_{g_\sigma} f| = (2\pi\sigma^2)^{-1/4} |\hat k(\eta)|$ for $k(s) = e^{-\pi z s^2}$ and $z = \frac{1}{4\pi\sigma^2} - ic$. By @exr:tdis-chirp $\hat k(\eta) = z^{-1/2} e^{-\pi \eta^2/z}$, so $|\hat k(\eta)|^2$ is a multiple of $e^{-2\pi \eta^2 \operatorname{Re}(1/z)}$. With $p = \frac{1}{4\pi\sigma^2}$ we have $\operatorname{Re} \frac1z = \frac{p}{p^2 + c^2}$. This is a normal shape of variance
$$ \frac{1}{4\pi \operatorname{Re}(1/z)} = \frac{p}{4\pi} + \frac{c^2}{4\pi p} = \frac{1}{16\pi^2\sigma^2} + c^2 \sigma^2 . $$
Its integral over $\eta$ is $\int |g_\sigma|^2 = 1$ by Plancherel's theorem, so it is the density.

At a fixed $\xi$ the variable $\eta = \xi - cx$ has the slope $-c$ in $x$. So the standard deviation in $x$ is that of the ridge divided by $|c|$, the root of $\frac{1}{16\pi^2 c^2 \sigma^2} + \sigma^2$. It is smallest for the same $\sigma^2 = \frac{1}{4\pi|c|}$, with the value $\frac{1}{\sqrt{2\pi|c|}}$.
:::

::: solution exr:tfrq-marginals
Fix $x$. The function $k(s) = f(x + \frac s2) \overline{f(x - \frac s2)}$ is in $\mathcal{S}(\mathbb{R})$, and $W_f(x, \cdot) = \hat k$. By the inversion theorem (@thm:ftr-inversion) $\int \hat k(\eta) \, d\eta = k(0) = |f(x)|^2$.

For the second marginal substitute $u = y + \frac s2$, $v = y - \frac s2$ in the double integral over $y$ and $s$. The determinant has the absolute value $1$, and $s = u - v$. The integral of $|f(u)| |f(v)|$ is finite, so by Fubini's theorem
$$ \int_{\mathbb{R}} W_f(y, \xi) \, dy = \iint f(u) \, \overline{f(v)} \, e^{-2\pi i (u - v) \xi} \, du \, dv = \hat f(\xi) \, \overline{\hat f(\xi)} . $$
Integration of the first marginal over $x$ gives $\lVert f \rVert^2$.
:::

::: solution exr:tfrq-unit-tight
Let $e_1, \dots, e_d$ be the standard basis. The frame formula for each $e_i$ gives $Ad = \sum_i \sum_j |\langle \varphi_j, e_i \rangle|^2 = \sum_j \lVert \varphi_j \rVert^2 = n$. For $f = \varphi_i$ it gives $\sum_j |\langle \varphi_j, \varphi_i \rangle|^2 = \frac nd$, and the sum over $i$ is $\frac{n^2}{d}$.

In general let $T = \Phi^* \Phi$ have the eigenvalues $\lambda_1, \dots, \lambda_d \ge 0$. Then $\sum_i \lambda_i = \operatorname{tr} T = \operatorname{tr} \Phi\Phi^* = n$, and $\sum_{i, j} |\langle \varphi_i, \varphi_j \rangle|^2 = \operatorname{tr} (\Phi\Phi^*)^2 = \operatorname{tr} T^2 = \sum_i \lambda_i^2$. By the Cauchy-Schwarz inequality this is at least $\frac1d \big( \sum_i \lambda_i \big)^2 = \frac{n^2}{d}$. Equality holds exactly when all $\lambda_i$ are equal, that is for tight frames.
:::

::: hint exr:tfrq-painless-report
Take $g(t) = \sin \big( \frac\pi2 \nu(\frac t\lambda) \big)$ for $t \le a$ and $g(t) = \cos \big( \frac\pi2 \nu(\frac{t - a}{\lambda}) \big)$ for $t \ge a$. Since $\lambda \le a$, at most two moved windows overlap at each place, and there the squares are $\sin^2$ and $\cos^2$ of the same angle. So $G = 1$ and $A = \frac1b$. Near $t = \lambda$ and near $t = a$ the window is constant because $\nu$ is, so the parts fit smoothly. When $ab \to 1$, $\lambda \to 0$, the flanks become steep, and the window tends to a box.
:::

::: hint exr:tfrq-hudson
1. For this $g$ the function $W_g$ is positive everywhere. If $W_f \ge 0$ and $W_f$ is not almost everywhere $0$, then the right side of @eq:tfrq-smoothing is positive.
2. Complete the square: $V_g f(x, \xi) = e^{-\pi x^2} F(x - i\xi)$. With the Cauchy-Schwarz inequality this gives $|F(z)| \le C e^{\pi (\operatorname{Re} z)^2}$, so the order is at most $2$.
3. An entire function without zeros and of order at most $2$ is $e^q$ with a polynomial $q$ of degree at most $2$. On the imaginary axis $F(-i\xi)$ is the transform of $f(t) e^{-\pi t^2}$, so it tends to $0$ as $|\xi| \to \infty$. Hence $q(-i\xi)$ has a quadratic part with a negative real part. The inverse transform shows that $f(t) e^{-\pi t^2}$ is a Gaussian, and $f \in L^2(\mathbb{R})$ gives $\operatorname{Re} \alpha > 0$.
:::

::: solution exr:tfrq-compute
The result depends on the random numbers. With the generator $s \leftarrow 1664525 s + 1013904223 \bmod 2^{32}$, the values $\frac{s}{2^{31}} - 1$ and the seeds $1, \dots, 10$, the tests of the package `timefreq` give
$$ 0.0062, \ 0.1357, \ 0.1831, \ 0.0014, \ 0.1600, \ 0.2531, \ 0.1978, \ 0.2511, \ 0.2336, \ 0.0017 . $$
The runs with the seeds $1$, $4$ and $10$ approach $\pm x$, and the other seven stop at a wrong record. In all runs the error never rises.
:::

::: solution exr:tfrq-lean
The square of $\sqrt3$ is $3$, and the rest is a polynomial identity.

```lean
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.LinearCombination

example (x y : ℝ) :
    x ^ 2 + (-x / 2 + √3 / 2 * y) ^ 2 + (-x / 2 - √3 / 2 * y) ^ 2
      = 3 / 2 * (x ^ 2 + y ^ 2) := by
  have h : √3 ^ 2 = (3 : ℝ) := Real.sq_sqrt (by norm_num)
  linear_combination y ^ 2 / 2 * h
```
:::
