---
title: Solutions
---

## Check yourself

::: answer chk:itof-opening
1. The chain rule predicts $B_t^3 = B_0^3 + 3 \int_0^t B_s^2 \, dB_s$. With $f(x) = x^3$ and $f''(x) = 6x$, @eq:itof-one adds $\frac12 \int_0^t 6 B_s \, ds = 3 \int_0^t B_s \, ds$.
2. For $x \in C^1$ the sum $\sum_k f''(\xi_k) (\Delta x_k)^2$, with $\xi_k$ between $x_{t_k}$ and $x_{t_{k+1}}$, is at most $\max \lvert f'' \rvert \cdot \max_k \lvert \Delta x_k \rvert \cdot \sum_k \lvert \Delta x_k \rvert$, with the maximum of $\lvert f'' \rvert$ over the range of $x$. The last sum is at most $t \max \lvert x' \rvert$, and $\max_k \lvert \Delta x_k \rvert \to 0$ with the mesh.
:::

::: answer chk:itof-product
1. The process $e^t$ has finite variation, so its bracket with $B^2$ is $0$, and $d(B_t^2 e^t) = e^t (2 B_t \, dB_t + dt) + B_t^2 e^t \, dt = 2 e^t B_t \, dB_t + e^t (1 + B_t^2) \, dt$.
2. $\langle M, A \rangle = 0$, so $M_t A_t = M_0 A_0 + \int_0^t M_s \, dA_s + \int_0^t A_s \, dM_s$, integration by parts as in ordinary calculus: the bracket term is $0$ because $A$ has finite variation.
:::

::: answer chk:itof-formula
1. With $f = \cos$, $d \cos(B_t) = -\sin(B_t) \, dB_t - \frac12 \cos(B_t) \, dt$. So $\cos(B_t) + \frac12 \int_0^t \cos(B_s) \, ds = \cos(B_0) - \int_0^t \sin(B_s) \, dB_s$ is a local martingale, and the process of finite variation is $\frac12 \int_0^t \cos(B_s) \, ds$.
2. Here $\partial_1 f = x_2$, $\partial_2 f = x_1$, $\partial_{12} f = \partial_{21} f = 1$ and $\partial_{11} f = \partial_{22} f = 0$. So $d(B^1 B^2) = B^2 \, dB^1 + B^1 \, dB^2 + d\langle B^1, B^2 \rangle$, which is @eq:itof-product; the last term is $0$ by the table.
:::

::: answer chk:itof-time
1. By @cor:itof-time, $d e^{B_t + ct} = e^{B_t + ct} (dB_t + (c + \frac12) \, dt)$, so $c = -\frac12$.
2. Yes: $\Delta h = 2 - 2 = 0$. The mean is $\mathbb{E} (B^1_t)^2 - \mathbb{E} (B^2_t)^2 = t - t = 0$, in agreement with the martingale $h(B_t) = 2 \int_0^t B^1 \, dB^1 - 2 \int_0^t B^2 \, dB^2$.
:::

::: answer chk:itof-exponential
1. $\langle X \rangle_t = 4t$, so $\mathcal{E}(X)_t = \exp(2 (B_t - B_0) + t - 2t) = \exp(2 (B_t - B_0) - t)$, and $d\mathcal{E}(X) = \mathcal{E}(X) (2 \, dB + dt)$.
2. The bracket $\langle X + Y + \langle X, Y \rangle \rangle$ is $\langle X + Y \rangle = \langle X \rangle + 2 \langle X, Y \rangle + \langle Y \rangle$, because $\langle X, Y \rangle$ has finite variation. So the exponent of $\mathcal{E}(X + Y + \langle X, Y \rangle)$ is $(X - X_0 - \frac12 \langle X \rangle) + (Y - Y_0 - \frac12 \langle Y \rangle)$, the sum of the two exponents.
:::

::: answer chk:itof-bessel
1. $\partial_i \lvert x \rvert = x_i / \lvert x \rvert$ and $\partial_{ii} \lvert x \rvert = 1/\lvert x \rvert - x_i^2 / \lvert x \rvert^3$. The sum over $i$ is $d / \lvert x \rvert - 1/\lvert x \rvert = (d - 1)/\lvert x \rvert$, and half of it at $x = B$ is the drift $(d - 1)/(2R)$.
2. For $d = 3$, $h(\rho) = 1/\rho$, so $\mathbb{P}_x(S_1 < S_4) = (1/4 - 1/2)/(1/4 - 1) = 1/3$.
:::

::: answer chk:itof-moments
1. $\mathbb{E} \int_0^t B_s^{2n - 2} \, ds = \int_0^t m_{2n - 2}(s) \, ds < \infty$, so the integrand lies in $L^2$ and the integral is the value at $t$ of a martingale in $\mathbb{H}^2$ that starts at $0$ (@cor:itoi-isometry).
2. $m_8(t) = \frac{8 \cdot 7}{2} \int_0^t 15 s^3 \, ds = 28 \cdot \frac{15}{4} t^4 = 105 t^4$, and $105 = 7!!$.
:::

## Exercises

::: solution exr:itof-cube
With $f(x) = x^3$, @eq:itof-one gives $B_t^3 = 3 \int_0^t B_s^2 \, dB_s + 3 \int_0^t B_s \, ds$. So $B_t^3 - 3 \int_0^t B_s \, ds = 3 \int_0^t B_s^2 \, dB_s$ is a continuous local martingale; it is a martingale, since $\mathbb{E} \int_0^t B_s^4 \, ds = t^3 < \infty$. Divided by $3$, the identity says $\int_0^t B^2 \, dB - B_t^3/3 = -\int_0^t B_s \, ds$, the difference of @exr:itoi-cube.
:::

::: solution exr:itof-tb
Take $X_t = t$ and $Y = B$ in @eq:itof-product. The process $t$ is continuous and of finite variation, so $\langle t, B \rangle = 0$, and $t B_t = 0 \cdot B_0 + \int_0^t s \, dB_s + \int_0^t B_s \, ds$. The integral against $ds$ is the Stieltjes integral of @thm:bv-parts. Moving it to the other side gives the identity.
:::

::: solution exr:itof-exp-b
With $f = \exp$, $e^{B_t} = e^{B_0} + \int_0^t e^{B_s} \, dB_s + \frac12 \int_0^t e^{B_s} \, ds$.

For $f(t, x) = e^{x - t/2}$, $\partial_t f + \frac12 \partial_{xx} f = -\frac12 f + \frac12 f = 0$, so @cor:itof-time gives $e^{B_t - t/2} = e^{B_0} + \int_0^t e^{B_s - s/2} \, dB_s$. With the product rule, $e^{-t/2}$ has finite variation and the bracket term is $0$: $d(e^{B_t} e^{-t/2}) = e^{-t/2} (e^{B_t} \, dB_t + \frac12 e^{B_t} \, dt) - \frac12 e^{B_t} e^{-t/2} \, dt = e^{B_t - t/2} \, dB_t$.
:::

::: solution exr:itof-independent
The coordinates have $\langle B^1, B^2 \rangle = 0$ (@ex:qvs-correlated), so @eq:itof-product has no bracket term. The coordinates $B^1_t$ and $B^2_t$ are independent with variance $t$, so $\mathbb{E} (B^1_t B^2_t)^2 = \mathbb{E} (B^1_t)^2 \, \mathbb{E} (B^2_t)^2 = t^2$. With the isometry, the two integrals are martingales in $\mathbb{H}^2$ on $[0, t]$; by @eq:itoi-polarized the mean of their product is $\mathbb{E} \int_0^t B^1_s B^2_s \, d\langle B^2, B^1 \rangle_s = 0$, and so
$$ \mathbb{E} (B^1_t B^2_t)^2 = \mathbb{E} \int_0^t (B^1_s)^2 \, ds + \mathbb{E} \int_0^t (B^2_s)^2 \, ds = \frac{t^2}{2} + \frac{t^2}{2} = t^2 . $$
:::

::: solution exr:itof-heat-exp
1. $\partial_t g = -\frac{\theta^2}{2} g$ and $\partial_{xx} g = \theta^2 g$, so $\partial_t g + \frac12 \partial_{xx} g = 0$. By @prop:itof-heat, $g(t, B_t)$ is a continuous local martingale, and so is $\mathcal{E}(\theta B)_t = g(t, B_t) / g(0, B_0)$.
2. $\partial_t f = \frac{\theta^2}{2} f$ and $\partial_{xx} f = -\theta^2 f$, so $f$ solves @eq:itof-backward-heat. By @cor:itof-time, $f(t, B_t) = f(0, B_0) - \theta \int_0^t \sin(\theta B_s) \, e^{\theta^2 s/2} \, dB_s$. On $[0, T]$ the integrand is bounded by $\lvert \theta \rvert e^{\theta^2 T/2}$, so by @cor:itoi-isometry the integral is a martingale on $[0, T]$, for every $T$. For $B_0 = 0$ the mean of $f(t, B_t)$ is $f(0, 0) = 1$, so $\mathbb{E} \cos(\theta B_t) = e^{-\theta^2 t/2}$. The law of $B_t$ is symmetric, so $\mathbb{E} \sin(\theta B_t) = 0$ and $\mathbb{E} e^{i \theta B_t} = e^{-\theta^2 t/2}$.
:::

::: solution exr:itof-hermite-four
1. $\partial_t H_4 = -6x^2 + 6t$ and $\frac12 \partial_{xx} H_4 = 6x^2 - 6t$, so the sum is $0$. By @cor:itof-time with $H_4(0, 0) = 0$ and $\partial_x H_4 = 4x^3 - 12tx$, $H_4(t, B_t) = \int_0^t (4 B_s^3 - 12 s B_s) \, dB_s$.
2. For each $n$, $H_n(t, B_t) = \int_0^t \partial_x H_n(s, B_s) \, dB_s$ in the same way, and $\partial_x H_n$ is a polynomial in $s$ and $x$. By @prop:itof-moments, $\mathbb{E} \int_0^t (\partial_x H_n(s, B_s))^2 \, ds$ is a finite sum of terms $c \int_0^t s^j m_{2i}(s) \, ds$, all finite. So each integral is a martingale in $\mathbb{H}^2$ on $[0, t]$. By the isometry,
$$ \mathbb{E} H_4(t, B_t)^2 = \int_0^t \mathbb{E} (4 B_s^3 - 12 s B_s)^2 \, ds = \int_0^t (16 \cdot 15 s^3 - 96 s \cdot 3 s^2 + 144 s^2 \cdot s) \, ds = \int_0^t 96 s^3 \, ds = 24 t^4 . $$
:::

::: solution exr:itof-even-moments
The partial sums of $e^{\theta B_t} = \sum_n \theta^n B_t^n / n!$ are bounded by $e^{\lvert \theta \rvert \lvert B_t \rvert} \le e^{\theta B_t} + e^{-\theta B_t}$, whose mean is $2 e^{\theta^2 t/2} < \infty$. By dominated convergence (@thm:mct-dominated), $\mathbb{E} e^{\theta B_t} = \sum_n \theta^n m_n(t) / n!$. On the other side $e^{\theta^2 t/2} = \sum_k \theta^{2k} t^k / (2^k k!)$. Two power series that agree on $\mathbb{R}$ have the same coefficients, so $m_{2k + 1}(t) = 0$ and
$$ m_{2k}(t) = \frac{(2k)!}{2^k \, k!} \, t^k = (2k - 1)!! \, t^k , $$
since $(2k)! = (2 \cdot 4 \cdots 2k) \cdot (1 \cdot 3 \cdots (2k - 1)) = 2^k k! \, (2k - 1)!!$.
:::

::: solution exr:itof-exp-bounded
1. $Z_t = \exp(\int_0^t H \, dB - \frac12 \int_0^t H^2 \, ds)$, so
$$ Z_t^2 = \exp \Bigl( \int_0^t 2H \, dB - \frac12 \int_0^t 4H^2 \, ds \Bigr) \exp \Bigl( \int_0^t H^2 \, ds \Bigr) = \mathcal{E}(2 H \cdot B)_t \, e^{\int_0^t H_s^2 \, ds} \le e^{c^2 t} \, \mathcal{E}(2 H \cdot B)_t . $$
The process $\mathcal{E}(2 H \cdot B)$ is a positive continuous local martingale by @thm:itof-exponential, hence a supermartingale (@prop:qvs-supermartingale) with mean at most $1$. So $\mathbb{E} Z_t^2 \le e^{c^2 t}$.
2. By @thm:itof-exponential, $Z = 1 + \int Z H \, dB$. By part 1 and Fubini's theorem, $\mathbb{E} \int_0^t Z_s^2 H_s^2 \, ds \le c^2 \int_0^t e^{c^2 s} \, ds < \infty$, so $ZH$ lies in $L^2$ on $[0, t]$, and the integral is a martingale on $[0, t]$ by @cor:itoi-isometry. As $t$ is arbitrary, $Z$ is a martingale.
:::

::: solution exr:itof-squared-bessel
$R$ is a continuous semimartingale with martingale part $W$, so $\langle R \rangle = \langle W \rangle$ and $\langle R \rangle_t = t$. Itô's formula for $f(x) = x^2$, or @eq:itoi-square, gives
$$ dZ = 2R \, dR + d\langle R \rangle = 2R \, dW + (d - 1) \, dt + dt = 2 \sqrt{Z} \, dW + d \, dt , $$
since $R = \sqrt Z$ for $R > 0$. This is @eq:itof-squared-bessel.
:::

::: solution exr:itof-bessel-mean
By part 2 of @ex:itof-powers, $R_t^2 = \lvert x \rvert^2 + 2 \sum_i \int_0^t B^i_s \, dB^i_s + dt$, so $R_t^2 - dt$ is $\lvert x \rvert^2$ plus a continuous local martingale. Each integrand satisfies $\mathbb{E} \int_0^t (B^i_s)^2 \, ds = \int_0^t (x_i^2 + s) \, ds < \infty$, so each integral is a martingale on $[0, t]$ by @cor:itoi-isometry, with mean $0$. Hence $\mathbb{E} R_t^2 = \lvert x \rvert^2 + dt$. For $d = 3$, $\lvert x \rvert = 1$ and $t = 1$ this is $4$, and the simulated $4.0277$ lies $0.55$ standard errors above it.
:::

::: solution exr:itof-annulus-rd
For $d = 2$, $h(\rho) = \ln \rho$ and
$$ \mathbb{P}_x(S_a < S_b) = \frac{\ln b - \ln \lvert x \rvert}{\ln b - \ln a} ; $$
for $d \ge 3$, $h(\rho) = \rho^{2 - d}$ and
$$ \mathbb{P}_x(S_a < S_b) = \frac{\lvert x \rvert^{2 - d} - b^{2 - d}}{a^{2 - d} - b^{2 - d}} . $$
As $b$ increases, $S_b$ increases to $\infty$, because a continuous path is bounded on each $[0, T]$. So the events $\{S_a < S_b\}$ increase to $\{S_a < \infty\}$, and $\mathbb{P}_x(S_a < \infty)$ is the limit of the formulas. For $d = 2$ the limit is $1$: the motion reaches every sphere around $0$, and in the same way every disc, which is the recurrence of @prop:ctm-recurrence. For $d \ge 3$ the limit is $(a / \lvert x \rvert)^{d - 2} < 1$, which is transience. For $d = 3$, $a = 1/2$ and $\lvert x \rvert = 1$ it is $1/2$; the outer sphere of radius $4$ in @ex:itof-annulus lowers it to $3/7$.
:::

::: solution exr:itof-log
The function $\ln \lvert x \rvert$ is in $C^2$ and harmonic on $U = \mathbb{R}^2 \setminus \{0\}$, and $B$ stays in $U$ by @prop:itof-polar. @thm:itof-ito on $U$ gives $\ln \lvert B_t \rvert = \ln \lvert x \rvert + \sum_i \int_0^t B^i_s \lvert B_s \rvert^{-2} \, dB^i_s$, a continuous local martingale.

For the mean, $B_t = x + \sqrt t \, Z$ in law, so $\ln \lvert B_t \rvert - \frac12 \ln t$ has the law of $\ln \lvert Z + y \rvert$ with $y = x / \sqrt t \to 0$. For $\lvert y \rvert \le 1$, $\mathbb{E} (\ln \lvert Z + y \rvert)^2$ is bounded: where $\lvert Z + y \rvert \ge 1$, $0 \le \ln \lvert Z + y \rvert \le \lvert Z \rvert + 1$; where $\lvert Z + y \rvert < 1$, the density of $Z + y$ is at most $1/(2\pi)$, so the contribution is at most $\frac{1}{2\pi} \int_{\lvert u \rvert < 1} (\ln \lvert u \rvert)^2 \, du = \int_0^1 \rho (\ln \rho)^2 \, d\rho = \frac14$. A family bounded in $L^2$ is uniformly integrable, and $\ln \lvert Z + y \rvert \to \ln \lvert Z \rvert$ almost surely, since $Z \ne 0$ almost surely. By @thm:mct-vitali the means converge. So $\mathbb{E} \ln \lvert B_t \rvert = \frac12 \ln t + \mathbb{E} \ln \lvert Z \rvert + o(1)$ tends to $\infty$, and the mean of a martingale would be constant.
:::

::: solution exr:itof-inverse-l2
Let $p_t(y) = (2 \pi t)^{-3/2} e^{-\lvert y - x \rvert^2 / (2t)}$ be the density of $B_t$. Split $\mathbb{E} N_t^2 = \int \lvert y \rvert^{-2} p_t(y) \, dy$ at $\lvert y \rvert = 1/2$. Where $\lvert y \rvert \ge 1/2$ the integrand is at most $4 p_t(y)$, which contributes at most $4$. Where $\lvert y \rvert < 1/2$, $\lvert y - x \rvert \ge 1/2$, so $p_t(y) \le (2\pi t)^{-3/2} e^{-1/(8t)}$. With $u = 1/t$, the function $(u / 2\pi)^{3/2} e^{-u/8}$ is largest at $u = 12$, where it is $0.589$. And $\int_{\lvert y \rvert < 1/2} \lvert y \rvert^{-2} \, dy = 4\pi \cdot \frac12 = 2\pi$. So
$$ \mathbb{E} N_t^2 \le 4 + 0.589 \cdot 2\pi \le 7.71 \qquad (t > 0), $$
and $N_0 = 1$. A family bounded in $L^2$ is uniformly integrable. $N$ is a continuous local martingale and not a martingale by @prop:itof-inverse-strict; its mean $2\Phi(1/\sqrt t) - 1$ (@eq:qvs-inverse-norm-mean) falls to $0$.
:::

::: solution exr:itof-exp-sup
First, $Z_t \to 0$. The process $Y = \mathcal{E}(B/2)$, $Y_t = e^{B_t/2 - t/8}$, is a martingale by @prop:itof-exp-bm, and $\sqrt{Z_t} = e^{-t/8} Y_t$. By Doob's inequality (@prop:ctm-doob) on $[n, n + 1]$,
$$ \mathbb{P} \Bigl( \sup_{n \le t \le n + 1} \sqrt{Z_t} > \varepsilon \Bigr) \le \mathbb{P} \Bigl( \sup_{n \le t \le n + 1} Y_t > \varepsilon e^{n/8} \Bigr) \le \frac{\mathbb{E} Y_{n + 1}}{\varepsilon e^{n/8}} = \frac{e^{-n/8}}{\varepsilon} . $$
These bounds have a finite sum over $n$, so by the Borel-Cantelli lemma $\sup_{[n, n + 1]} Z \le \varepsilon^2$ for all large $n$, almost surely. As $\varepsilon > 0$ is arbitrary, $Z_t \to 0$ almost surely.

Let $a \ge 1$ and $T_a = \inf \{ t : Z_t = a \}$; for $a = 1$, $T_a = 0$. The stopped process $Z^{T_a}$ is a martingale (@thm:ctm-optional-stopping) with values in $(0, a]$, so $\mathbb{E} Z_{t \wedge T_a} = 1$. As $t \to \infty$, $Z_{t \wedge T_a} \to a$ on $\{T_a < \infty\}$ and $\to 0$ on $\{T_a = \infty\}$. By bounded convergence $1 = a \, \mathbb{P}(T_a < \infty)$. Since $Z$ is continuous and tends to $0$, its supremum is attained, so $\{\sup_t Z_t \ge a\} = \{T_a < \infty\}$ and $\mathbb{P}(\sup_t Z_t \ge a) = 1/a$. Letting $a$ decrease to a given value shows that $\mathbb{P}(\sup_t Z_t > a) = 1/a$ too.
:::

::: solution exr:itof-taylor
Let $0 = t_0 < \dots < t_n = t$ have mesh $\delta \to 0$, and write $\Delta_k = B_{t_{k+1}} - B_{t_k}$, $h_k = t_{k+1} - t_k$ and $M = \sup \lvert f'' \rvert$. Taylor's formula with a mean value $\xi_k$ between $B_{t_k}$ and $B_{t_{k+1}}$ gives $f(B_t) - f(B_0) = S_1 + \frac12 (S_2 + S_3 + S_4)$ with
$$ \begin{aligned} S_1 &= \sum_k f'(B_{t_k}) \Delta_k , & S_2 &= \sum_k f''(B_{t_k}) h_k , \\ S_3 &= \sum_k f''(B_{t_k}) (\Delta_k^2 - h_k) , & S_4 &= \sum_k (f''(\xi_k) - f''(B_{t_k})) \Delta_k^2 . \end{aligned} $$
$S_1 \to \int_0^t f'(B) \, dB$ in probability by @prop:itoi-riemann, and $S_2 \to \int_0^t f''(B_s) \, ds$ for every path, as a Riemann sum of a continuous function. The terms $Y_k$ of $S_3$ are orthogonal: for $j < k$, $\mathbb{E}[Y_j Y_k] = \mathbb{E}[Y_j f''(B_{t_k}) \mathbb{E}[\Delta_k^2 - h_k \mid \mathcal{F}_{t_k}]] = 0$. And $\mathbb{E} Y_k^2 \le M^2 \mathbb{E} (\Delta_k^2 - h_k)^2 = 2 M^2 h_k^2$. So $\mathbb{E} S_3^2 \le 2 M^2 \sum_k h_k^2 \le 2 M^2 t \delta \to 0$. For $S_4$, let $K = \max_{s \le t} \lvert B_s \rvert$ and $w(r) = \sup \{ \lvert f''(u) - f''(v) \rvert : \lvert u \rvert, \lvert v \rvert \le K, \lvert u - v \rvert \le r \}$. Then $\lvert S_4 \rvert \le w(\max_k \lvert \Delta_k \rvert) \sum_k \Delta_k^2$. The path is uniformly continuous on $[0, t]$ and $f''$ on $[-K, K]$, so the first factor tends to $0$ for every path, and $\sum_k \Delta_k^2 \to t$ in probability (@thm:brown-quadratic-variation). So $S_4 \to 0$ in probability, and the limit of the right side is @eq:itof-one. The boundedness of $f''$ was used only for $S_3$; localization removes it, as in Step 2 of @thm:itof-ito.
:::

::: solution exr:itof-c1
Let $\rho_n \ge 0$ be smooth with support in $[-1/n, 1/n]$ and integral $1$, and $f_n = f * \rho_n$. Then $f_n \in C^\infty$, $f_n \to f$ and $f_n' = f' * \rho_n \to f'$ uniformly on compact sets, since $f$ and $f'$ are continuous. Since $f'$ is absolutely continuous, $f_n'' = f'' * \rho_n$, so $\lvert f_n'' \rvert \le M = \sup \lvert f'' \rvert$. On each $[-K, K]$, $f_n'' \to f''$ in $L^1$: approximate $f''$ in $L^1([-K-1, K+1])$ by a continuous $g$ (@thm:lsp-dense), use $\lVert (f'' - g) * \rho_n \rVert_{L^1([-K, K])} \le \lVert f'' - g \rVert_{L^1([-K-1, K+1])}$ and $g * \rho_n \to g$ uniformly. By @prop:lsp-riesz-subsequence and a diagonal choice over $K = 1, 2, \dots$, a subsequence, still written $f_n''$, converges to $f''$ outside a Lebesgue null set $\mathcal{N}$.

Itô's formula for $f_n$ reads $f_n(B_t) = f_n(B_0) + \int_0^t f_n'(B) \, dB + \frac12 \int_0^t f_n''(B_s) \, ds$. The left side tends to $f(B_t)$. The integrands $f_n'(B_s)$ tend to $f'(B_s)$ and are bounded by $\sup \{ \lvert f'(y) \rvert : \lvert y \rvert \le \max_{r \le s} \lvert B_r \rvert + 1 \}$, a continuous adapted process; by @thm:itoi-dominated the stochastic integrals converge in probability. For the last term, $B_s$ has a density for $s > 0$, so by Fubini's theorem (@thm:fub-fubini) $\mathbb{E} \int_0^t \mathbf{1}_{\mathcal{N}}(B_s) \, ds = \int_0^t \mathbb{P}(B_s \in \mathcal{N}) \, ds = 0$. So almost surely $f_n''(B_s) \to f''(B_s)$ for almost every $s$, with the bound $M$, and dominated convergence (@thm:mct-dominated) gives $\int_0^t f_n''(B_s) \, ds \to \int_0^t f''(B_s) \, ds$. The same computation shows that two versions of $f''$, which differ on a null set, give the same time integral.

For $f(x) = x \lvert x \rvert / 2$, $f'(x) = \lvert x \rvert$ and $f'' = \operatorname{sgn}$ off $0$, so
$$ \frac{B_t \lvert B_t \rvert}{2} = \frac{B_0 \lvert B_0 \rvert}{2} + \int_0^t \lvert B_s \rvert \, dB_s + \frac12 \int_0^t \operatorname{sgn}(B_s) \, ds . $$
For a general continuous semimartingale $X$ the step with Fubini's theorem fails, since $X$ may spend positive time in a null set; Chapter 9 handles this with local time.
:::

::: solution exr:itof-moments-mc
The test `TestMomentsSizes` of `examples/P6/itoformula` does this, with `Moments` and the seed $11$; the first $n$ draws of the one stream serve each $n$.

| $n$ | mean of $B_1^4$ | standard error | $\sqrt{96/n}$ | mean of $B_1^6$ | standard error | $\sqrt{10170/n}$ |
| --- | --- | --- | --- | --- | --- | --- |
| $10^3$ | $2.9203$ | $0.2465$ | $0.3098$ | $12.7329$ | $1.6471$ | $3.1890$ |
| $10^4$ | $3.0357$ | $0.0908$ | $0.0980$ | $14.4258$ | $0.7991$ | $1.0085$ |
| $10^5$ | $2.9584$ | $0.0301$ | $0.0310$ | $14.5058$ | $0.3069$ | $0.3189$ |
| $10^6$ | $3.0044$ | $0.0098$ | $0.0098$ | $15.0263$ | $0.1021$ | $0.1008$ |

The standard errors fall by a factor near $\sqrt{10}$ at each step, and every mean lies within $1.6$ predicted standard errors of $3$ or $15$. For small $n$ the sample standard error of $B_1^6$ is far below the prediction, half of it at $n = 10^3$. The variance of $Z^6$ involves $\mathbb{E} Z^{12} = 10395$, and $77$ percent of this comes from draws with $\lvert Z \rvert > 3$, which have probability $0.0027$. A sample of $1000$ has about three of them, and it can easily miss the largest ones. So for heavy tailed quantities a small sample underestimates its own error, and the exact variance from @prop:itof-moments is the safer guide.
:::

::: solution exr:itof-discrete-product
The proof is by induction on $n$. For $n = 0$ both sides are $0$. For the step, the sum gains the term for $k = n$, and $x_{n+1} y_{n+1} - x_n y_n = x_n \Delta y_n + y_n \Delta x_n + \Delta x_n \Delta y_n$ is algebra. This is the identity behind @thm:itof-product: the last sum is the term that becomes $\langle X, Y \rangle$.

```lean
import Mathlib

open Finset

example (x y : ℕ → ℝ) (n : ℕ) :
    x n * y n - x 0 * y 0 =
      ∑ k ∈ range n, (x k * (y (k + 1) - y k) + y k * (x (k + 1) - x k)
        + (x (k + 1) - x k) * (y (k + 1) - y k)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ← ih]
    ring
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
