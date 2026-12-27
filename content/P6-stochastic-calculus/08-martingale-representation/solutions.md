---
title: Solutions
---

## Check yourself

::: answer chk:mrep-opening
1. For $F = B_1$ the constant is $0$ and the integrand is $1$. For $F = 5 + 2 B_{1/2}$ the constant is $5$ and the integrand is $2 \cdot \mathbf{1}_{[0, 1/2]}(s)$.
2. For $H \in L^2(B^1)$ the integral $H \cdot B$ is a martingale from $0$ (@thm:itoi-integral), so $\int_0^1 H \, dB$ has mean $0$ and $\mathbb{E} F = c$.
:::

::: answer chk:mrep-ito-representation
1. In Step 3 and in Step 5. @lem:mrep-dense only reaches the events of $\sigma(\mathcal{F}^0_S \cup \mathcal{N})$, so Step 3 covers $F$ only when $F$ is measurable for the completed σ-algebra of the path. Step 5 also uses it to show that $\mathcal{F}_0$ is trivial. Step 2 works in every filtration for which $B$ is a Brownian motion.
2. $M_t = \mathbb{E}[F \mid \mathcal{F}_t] = F$ for $t \ge \frac12$, so $\int_{1/2}^1 H \, dB = M_1 - M_{1/2} = 0$, and the isometry gives $\mathbb{E} \int_{1/2}^1 H_s^2 \, ds = 0$.
:::

::: answer chk:mrep-martingales
1. Doob's inequality (@prop:ctm-doob) bounds the supremum over all $t \le T$ only for right-continuous submartingales; for other processes that supremum need not even be measurable. A martingale of $(\mathcal{F}_t)$ has a càdlàg modification by @thm:ctm-cadlag, since the filtration satisfies the usual conditions, and the theorem applies to it.
2. $B_t^2 - t = \int_0^t 2 B_s \, dB_s$, so $H = 2 B$. By @eq:mrep-exponential with $f = \theta$, $H_s = \theta \exp(\theta B_s - \theta^2 s/2)$.
:::

::: answer chk:mrep-chaos
1. $B_1^2 = \sum_k \Delta B_k^2 + \sum_{k \ne l} \Delta B_k \Delta B_l$. The off-diagonal sum is $I_2$ of the off-diagonal part of $\mathbf{1}_{[0, 1]^2}$, while $\sum_k \Delta B_k^2$ tends to $1$ in $L^2$, the quadratic variation. Keeping the diagonal cells would give $B_1^2$, which has mean $1$ and is not orthogonal to the constants; the isometry @eq:mrep-chaos-isometry would fail. In the limit, $I_2(\mathbf{1}_{[0, 1]^2}) = B_1^2 - 1$.
2. $B_1^2 = 1 + I_2(\mathbf{1}_{[0, 1]^2})$. For $g = \mathbf{1}_{[0, 1/2]}$ and $h = \mathbf{1}_{[0, 1]}$, @prop:mrep-hermite for $g + h$, $g$ and $h$ with $n = 2$ gives $I_2(g \otimes h + h \otimes g) = 2 B_{1/2} B_1 - 2 \langle g, h \rangle$. So $B_{1/2} B_1 = \frac12 + I_2(f_2)$ with $f_2 = \frac12 (g \otimes h + h \otimes g)$.
:::

::: answer chk:mrep-clark-ocone
1. $D_t F = \cos(B_{1/2}) \mathbf{1}_{[0, 1/2]}(t) + 2 B_1$. For $t \le \frac12$, $\mathbb{E}[\cos(B_{1/2}) \mid \mathcal{F}_t] = \cos(B_t) e^{-(1/2 - t)/2}$, the real part of $\mathbb{E}[e^{i B_{1/2}} \mid \mathcal{F}_t]$. So $F = 1 + \int_0^{1/2} \cos(B_t) e^{-(1/2 - t)/2} \, dB_t + \int_0^1 2 B_t \, dB_t$.
2. The integrand is not adapted, so this is not an Itô integral. The left sums can still be formed, and they give $\sum_k 3 B_1^2 \Delta B_k = 3 B_1^3$, three times $F$. The conditional mean removes the part of $D_t F$ that looks into the future.
:::

::: answer chk:mrep-filtration
1. For $t < 1$ the coin is independent of $\mathcal{F}_t$ and of $B$, so the conditional mean is $\mathbb{E} \xi \cdot B_t = 0$. For $t \ge 1$ it is $\xi B_t$. It jumps at $t = 1$ from $0$ to $\xi B_1 \ne 0$, so it is a martingale of $(\mathcal{G}_t)$ that is not continuous.
2. $\tau_n = \inf \{ t : \lvert B_t \rvert = 1 - 1/n \}$ for $n \ge 2$. For the first jump $\tau$ of a Poisson process of rate $1$, the memoryless law gives $Z_t = e^{-t}/2$ for $t < \tau$ and $Z_t = 0$ for $t \ge \tau$. So $Z$ reaches $0$ by a jump, $M$ is not continuous, and $\inf \{ t : Z_t \le 1/n \} = \tau \wedge \log(n/2)$ is equal to $\tau$ on $\{ \tau < \log(n/2) \}$ instead of before it.
:::

## Exercises

::: solution exr:mrep-square
$\mathbb{E}[B_1^2 \mid \mathcal{F}_s] = B_s^2 + 1 - s$, and $f(s, x) = x^2 + 1 - s$ solves @eq:itof-backward-heat with $\partial_x f = 2x$ and $f(0, 0) = 1$. @cor:itof-time gives the formula. The isometry: $\mathbb{E} \int_0^1 4 B_s^2 \, ds = 2$, and $\operatorname{Var} B_1^2 = 3 - 1 = 2$.
:::

::: solution exr:mrep-exp-integrand
$\mathbb{E}[e^{\theta B_T} \mid \mathcal{F}_s] = u(s, B_s)$ with $u(s, x) = e^{\theta x + \theta^2 (T - s)/2}$. Here $\partial_s u = -\frac{\theta^2}{2} u$ and $\frac12 \partial_{xx} u = \frac{\theta^2}{2} u$, so @cor:itof-time gives
$$ e^{\theta B_T} = e^{\theta^2 T/2} + \int_0^T \theta \, e^{\theta B_s + \theta^2 (T - s)/2} \, dB_s . $$
For $\theta = T = 1$ this is @ex:mrep-exp.
:::

::: solution exr:mrep-second-chaos
With $a$ symmetric, $I_2(f) = 2 \sum_{k < l} a_{kl} \Delta B_k \Delta B_l$. The products with $k < l$ are orthogonal with the mean squares $\lvert A_k \rvert \lvert A_l \rvert$, so $\mathbb{E} I_2(f)^2 = 4 \sum_{k < l} a_{kl}^2 \lvert A_k \rvert \lvert A_l \rvert = 2 \sum_{k \ne l} a_{kl}^2 \lvert A_k \rvert \lvert A_l \rvert = 2 \lVert f \rVert^2$. On a partition with the end points of $A$ and $C$ among its points, $\mathbf{1}_{A \times C} + \mathbf{1}_{C \times A}$ is elementary, and $I_2 = 2 B(A) B(C)$, where $B(A)$ is the increment of $B$ over $A$.

On a partition of mesh $h$, the off-diagonal part of $\mathbf{1}_{[0, 1]^2}$ tends to $\mathbf{1}_{[0, 1]^2}$ in $L^2$, and its integral is $\sum_{k \ne l} \Delta B_k \Delta B_l = B_1^2 - \sum_k \Delta B_k^2$. Since $\mathbb{E} (\sum_k \Delta B_k^2 - 1)^2 = 2 \sum_k \lvert A_k \rvert^2 \le 2h$, the limit is $B_1^2 - 1$.
:::

::: solution exr:mrep-hermite-four
$\mathrm{He}_4 = x \mathrm{He}_3 - 3 \mathrm{He}_2 = x^4 - 6x^2 + 3$. With the moments $1, 3, 15, 105$, $\mathbb{E} \mathrm{He}_4(B_1)^2 = \mathbb{E}[B_1^8 - 12 B_1^6 + 42 B_1^4 - 36 B_1^2 + 9] = 105 - 180 + 126 - 36 + 9 = 24 = 4!$. With $y = x^2$, $y^2 - 6y + 3 = 0$ gives $y = 3 \pm \sqrt 6$, both positive, so the zeros are $\pm \sqrt{3 \pm \sqrt 6}$, that is, $\pm 0.742$ and $\pm 2.334$.
:::

::: solution exr:mrep-fourth
With $W = B_1 - B_s$, $\mathbb{E}[B_1^4 \mid \mathcal{F}_s] = B_s^4 + 6 (1 - s) B_s^2 + 3 (1 - s)^2$, a solution of the backward heat equation with the value $3$ at $(0, 0)$. Its $x$-derivative gives
$$ B_1^4 = 3 + \int_0^1 \big( 4 B_s^3 + 12 (1 - s) B_s \big) \, dB_s . $$
The isometry: $\mathbb{E} (4 B_s^3 + 12 (1 - s) B_s)^2 = 240 s^3 + 288 (1 - s) s^2 + 144 (1 - s)^2 s$, whose integral is $60 + 24 + 12 = 96 = 105 - 9 = \operatorname{Var} B_1^4$. The package has this integrand as `Fourth`.
:::

::: solution exr:mrep-digital-level
As in @ex:mrep-digital, $\mathbb{E}[F \mid \mathcal{F}_t] = \Phi((B_t - a)/\sqrt{1 - t})$ and $H_t = \varphi((B_t - a)/\sqrt{1 - t})/\sqrt{1 - t}$. The same limit as $t \uparrow 1$ works, since $B_1 \ne a$ almost surely, and the isometry gives $\mathbb{E} \int_0^1 H_t^2 \, dt = \operatorname{Var} F = \mathbb{P}(B_1 > a) \mathbb{P}(B_1 \le a) = \Phi(a)(1 - \Phi(a))$.
:::

::: solution exr:mrep-time-integral
$F_m$ is cylindrical with a linear $f$, and for $t \in ((j - 1)/m, j/m]$, $D_t F_m = (m - j + 1)/m$, which differs from $1 - t$ by at most $1/m$. It is not random, so it is its own conditional mean, and $\mathbb{E} F_m = 0$. So $F_m = \int_0^1 D_t F_m \, dB_t$. As $m \to \infty$, $F_m \to \int_0^1 B_s \, ds$ for every continuous path, and in $L^2$ by dominated convergence with the bound $\sup_{s \le 1} \lvert B_s \rvert$, while the integrals converge in $L^2$ to $\int_0^1 (1 - t) \, dB_t$ by the isometry. The variance is $\int_0^1 (1 - t)^2 \, dt = \frac13$.
:::

::: solution exr:mrep-exp-chaos-theta
Take $f = \theta \mathbf{1}_{[0, T]}$ in the proof of @thm:mrep-chaos: $X_T = \theta B_T$ and $V_T = \theta^2 T$. So $f_n = \theta^n \mathbf{1}_{[0, T]^n}/n!$, and $I_n(f_n) = H_n(\theta^2 T, \theta B_T)/n! = \theta^n T^{n/2} \mathrm{He}_n(B_T/\sqrt T)/n!$. The chaos of order $n$ has the second moment $n! \lVert f_n \rVert^2 = (\theta^2 T)^n/n!$, and the sum is $e^{\theta^2 T} = \mathbb{E} e^{2 \theta B_T - \theta^2 T}$.
:::

::: solution exr:mrep-orthogonal
For $n, m \ge 1$, @eq:mrep-hermite writes both factors as integrals, and the isometry in the form $\mathbb{E} (\int a \, dB)(\int b \, dB) = \mathbb{E} \int a b \, ds$ gives
$$ \mathbb{E} H_n(V_t, X_t) H_m(W_t, Y_t) = n m \int_0^t \mathbb{E} \big[ H_{n-1}(V_s, X_s) H_{m-1}(W_s, Y_s) \big] f(s) g(s) \, ds . $$
If one index is $0$ and the other is not, the mean is $0$, since an integral has mean $0$. So for $n \ne m$ the induction ends at $0$. For $n = m$ the hypothesis gives $n^2 \int_0^t (n - 1)! \, C_s^{n-1} \, dC_s = n! \, C_t^n$. Since $H_n(V_T, X_T) = I_n(f^{\otimes n})$, and the symmetrized products of indicators of cells are combinations of such $f^{\otimes n}$ by polarization, $\widetilde{g_1 \otimes \cdots \otimes g_n} = \frac{1}{n!\,2^n} \sum_{\varepsilon \in \{\pm 1\}^n} \varepsilon_1 \cdots \varepsilon_n (\varepsilon_1 g_1 + \dots + \varepsilon_n g_n)^{\otimes n}$, the chaoses of different orders are orthogonal.
:::

::: solution exr:mrep-cadlag-local
If $(T_n)$ localizes $M$, each $M^{T_n}$ is a càdlàg martingale, so it is continuous by @thm:mrep-martingale, and $T_n \uparrow \infty$. A Poisson process has càdlàg paths, and $N_t - t$ would be a càdlàg martingale of $(\mathcal{F}_t)$, so $N$ would be continuous. A continuous process with values in the integers and $N_0 = 0$ is $0$, against $\mathbb{E} N_1 = 1$.
:::

::: solution exr:mrep-two-times
In the proof of @thm:mrep-clark-ocone, $v(r, x_1, x_2) = \int f(x_1, x_2 + \sqrt{t - r} \, y) \varphi(y) \, dy$ for $s \le r < t$, and $g(x) = v(s, x, x)$. The integrand is $\partial_2 v(r, B_s, B_r)$ for $s < r \le t$, and $\int g'(B_r + \sqrt{s - r} \, y) \varphi(y) \, dy$ for $r \le s$. For $F = B_s B_t$, $v = x_1 x_2$, so $\partial_2 v = x_1$ and $g(x) = x^2$. The integrand is $B_s$ on $(s, t]$ and $2 B_r$ on $[0, s]$, and $\mathbb{E} F = s$.
:::

::: solution exr:mrep-coin
The sets $(G \cap \{ \xi = 1 \}) \cup (G' \cap \{ \xi = -1 \})$ with $G, G' \in \mathcal{F}_2$ form a σ-algebra that contains $\mathcal{F}_2$ and $\sigma(\xi)$, so every $F \in L^2(\mathcal{G}_2)$ is $\mathbf{1}_{\{\xi = 1\}} A + \mathbf{1}_{\{\xi = -1\}} C$ with $A, C$ measurable for $\mathcal{F}_2$, and $\mathbb{E} F^2 = (\mathbb{E} A^2 + \mathbb{E} C^2)/2$. With $\mathbf{1}_{\{\xi = 1\}} = (1 + \xi)/2$, $F_1 = (A + C)/2$ and $F_2 = (A - C)/2$. Represent both by @thm:mrep-ito, $F_i = c_i + \int_0^2 H^i \, dB$. On $(1, 2]$ the coin is known, so $\xi \int_1^2 H^2 \, dB = \int_1^2 \xi H^2 \, dB$, and
$$ F = c_1 + \int_0^2 \big( H^1 + \xi H^2 \mathbf{1}_{(1, 2]} \big) \, dB + \xi \Big( c_2 + \int_0^1 H^2 \, dB \Big) , $$
an integral against $B$ plus $\xi$ times a variable of $L^2(\mathcal{F}_1)$.

$\{ \tau \le t \}$ is empty for $t < 1$ and is $\{ \xi = 1 \} \in \mathcal{G}_t$ for $t \ge 1$. Let $\tau_n$ announce $\tau$. Since $\mathcal{G}_t = \mathcal{F}_t$ for $t < 1$, the event $\{ \tau_n < 1 \}$ lies in $\mathcal{F}_1$. On $\{ \xi = 1 \}$, $\tau_n < 1$ for all $n$; on $\{ \xi = -1 \}$, $\tau_n \to \infty$. So $\{ \xi = 1 \} = \bigcap_n \{ \tau_n < 1 \}$ up to a null set, an event of $\mathcal{F}_1$ independent of $\xi$, and $\mathbb{P}(\xi = 1)$ would be $0$ or $1$.
:::

::: solution exr:mrep-maximum
With $W_u = B_{t + u} - B_t$, independent of $\mathcal{F}_t$, and $S' = \max_{u \le 1 - t} W_u$, $S_1 = S_t + (S' - x)^+$ with $x = S_t - B_t \ge 0$. The mean of $(S' - x)^+$ is $\int_x^\infty \mathbb{P}(S' > y) \, dy$, which is the formula. Write $M_t = S_t + \psi(t, S_t - B_t)$ with $\psi(t, x)$ the integral. Then $\partial_x \psi(t, x) = -2 (1 - \Phi(x/\sqrt{1 - t}))$, and $\psi$ is smooth for $t < 1$. Itô's formula for the continuous semimartingale $(S, B)$ gives $dM = (1 + \partial_x \psi) \, dS - \partial_x \psi \, dB + (\cdots) \, dt$. The measure $dS$ lives on $\{ S = B \}$, where $x = 0$ and $1 + \partial_x \psi(t, 0) = 1 - 1 = 0$. What remains besides the $dB$ term is a continuous local martingale of finite variation, so it is $0$. Hence $H_t = -\partial_x \psi = 2 (1 - \Phi((S_t - B_t)/\sqrt{1 - t}))$, a process with values in $[0, 1]$, and the limit $t \uparrow 1$ is as in @ex:mrep-digital. The isometry gives $\mathbb{E} \int_0^1 H_t^2 \, dt = \operatorname{Var} S_1 = 1 - 2/\pi = 0.3634$.

The package checks this on $400$ paths of $4000$ steps from the seed $84$. The maximum over the grid minus the left sums of $H$ has the mean $0.7888$ and the standard deviation $0.0138$ over the paths, against the constant $\mathbb{E} S_1 = \sqrt{2/\pi} = 0.7979$. The small spread shows that the difference is a constant up to the error of the sums. The maximum over the grid misses the top between grid points, which explains the mean that is low by $0.009$, of the order $\sqrt h$.
:::

::: solution exr:mrep-cube-chaos
$x^3 = \mathrm{He}_3 + 3 \mathrm{He}_1$ and $x^4 = \mathrm{He}_4 + 6 \mathrm{He}_2 + 3$, so $B_1^3 = I_3(\mathbf{1}) + 3 I_1(\mathbf{1})$ and $B_1^4 = 3 + 6 I_2(\mathbf{1}) + I_4(\mathbf{1})$, with $\mathbf{1}$ the constant $1$ on the cube of each order. By @eq:mrep-chaos, $\mathbb{E} B_1^6 = 3! + 9 \cdot 1! = 15$ and $\operatorname{Var} B_1^4 = 36 \cdot 2! + 4! = 96$. By @eq:mrep-hermite, the integrand of $\mathrm{He}_3(B_1)$ is $3 H_2(s, B_s) = 3 (B_s^2 - s)$, and that of $3 B_1$ is $3$. The sum is $3 (B_s^2 + 1 - s)$, as in @eq:mrep-cube.
:::

::: solution exr:mrep-product-rule
Write $F$ and $G$ as functions $f$ and $g$ of the values at the union of their times, as after @def:mrep-malliavin. Then $F G = (f g)(B_{u_1}, \dots, B_{u_q})$, and $f g$ is $C^1$ with $\lvert f g \rvert + \lvert \nabla (f g) \rvert \le 2 C^2 e^{2 C \lvert x \rvert}$. From $\nabla(f g) = f \nabla g + g \nabla f$, @eq:mrep-malliavin gives $D_t(F G) = F D_t G + G D_t F$. If $\lvert \nabla f \rvert \le L$, then $\lvert f(x) \rvert \le \lvert f(0) \rvert + L \lvert x \rvert$, so $\psi \circ f$ and $\nabla(\psi \circ f) = \psi'(f) \nabla f$ grow at most like $e^{C L \lvert x \rvert}$ times a constant. The chain rule gives $D_t \psi(F) = \psi'(F) D_t F$. Without the bound on $\nabla f$, $\psi \circ f$ could grow like $e^{e^{\lvert x \rvert}}$.
:::

::: solution exr:mrep-ou
With $\sigma = \sqrt{1 - e^{-2u}}$, $\int e^{\theta (e^{-u} x + \sigma y) - \theta^2/2} \varphi(y) \, dy = e^{\theta e^{-u} x - \theta^2 e^{-2u}/2} = \sum_n (\theta e^{-u})^n \mathrm{He}_n(x)/n!$. Comparing the coefficients of $\theta^n$ gives $P_u \mathrm{He}_n = e^{-n u} \mathrm{He}_n$; the series may be integrated term by term, since $\sum_n \lvert \theta \rvert^n \lvert \mathrm{He}_n(x) \rvert / n!$ is bounded by a constant times $e^{c \lvert x \rvert}$ for each $\theta$.

For the path, $X_T$ becomes $e^{-u} X_T + \sigma X'_T$ with $X'_T = \int f \, dB'$ independent of $X_T$, with the law $N(0, V_T)$. The mean over $B'$ is $\exp(e^{-u} X_T - e^{-2u} V_T/2)$. The generating function @eq:itof-space-time with $\theta$ replaced by $\lambda \theta$ gives $H_n(\lambda^2 V, \lambda X) = \lambda^n H_n(V, X)$, so
$$ \sum_n e^{-n u} \frac{I_n(f^{\otimes n})}{n!} = \sum_n \frac{H_n(e^{-2u} V_T, e^{-u} X_T)}{n!} = \exp \big( e^{-u} X_T - e^{-2u} V_T/2 \big) , $$
the series converging in $L^2$ as in the proof of @thm:mrep-chaos. Both sides define bounded operators on $L^2(\mathcal{F}_T)$: the left one multiplies the chaos of order $n$ by $e^{-n u}$. The right one has norm at most $1$ by Jensen's inequality, since $e^{-u} B + \sigma B'$ is again a Brownian motion. They agree on the span of these exponentials. This span is dense by @lem:mrep-dense and Step 3 of the proof of @thm:mrep-ito, so they agree on $L^2(\mathcal{F}_T)$.
:::

::: solution exr:mrep-compute
With `CutError`, $m = 10^6$ and the seed $83$, the package gives

| $n$ | simulated | standard error | exact | share of $\lvert B_1 \rvert > 3$ |
| --- | --- | --- | --- | --- |
| $2$ | $0.464027$ | $0.005952$ | $0.467206$ | $0.549$ |
| $4$ | $0.094474$ | $0.003470$ | $0.099742$ | $0.664$ |
| $8$ | $0.001359$ | $0.000090$ | $0.001749$ | $0.709$ |

The last column is the part of the mean square $\sum_{k > n} 1/k!$ that comes from $\lvert B_1 \rvert > 3$, by the midpoint rule on $[-16, 16]$, which also reproduces the exact mean square within $10^{-9}$. The error $e^{x - 1/2} - \sum_{k \le n} \mathrm{He}_k(x)/k!$ is small where $\lvert x \rvert$ is small and grows fast outside, so most of it sits on an event of the probability $0.0027$. For $n = 2$ and $4$ the simulation is off by $0.5$ and $1.5$ standard errors. For $n = 8$ it is $22\%$ low, more than $4$ standard errors: the sample sees too few large values, and the standard error, estimated from the same sample, misses them too. So the package checks the order $8$ by the quadrature and gives the simulation a tolerance of $35\%$. A simulation of a rare tail needs importance sampling, or a quadrature as here.
:::

::: solution exr:mrep-hermite-lean
Mathlib defines `hermite (n + 1) = X * hermite n - derivative (hermite n)`. Since $\mathrm{He}_n' = n \mathrm{He}_{n-1}$, which is $\partial_x H_n = n H_{n-1}$ at $t = 1$, this is @eq:mrep-hermite-recurrence. The simplifier unfolds three steps of the recursion and computes the derivatives, and `ring` collects the terms.

```lean
import Mathlib

open Polynomial

theorem mrep_hermite_three : hermite 3 = X ^ 3 - 3 * X := by
  simp [hermite_succ]
  ring
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
