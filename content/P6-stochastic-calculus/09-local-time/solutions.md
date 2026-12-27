---
title: Solutions
---

## Check yourself

::: answer chk:ltim-opening
1. By @thm:fub-fubini, $\mathbb{E} L^{\varepsilon}_1 = \frac{1}{2\varepsilon} \int_0^1 \mathbb{P}(\lvert B_s \rvert < \varepsilon) \, ds$. The density $p_s$ of $B_s$ is strictly largest at $0$, so $\mathbb{P}(\lvert B_s \rvert < \varepsilon) < 2 \varepsilon \, p_s(0)$. Hence $\mathbb{E} L^{\varepsilon}_1 < \int_0^1 (2 \pi s)^{-1/2} \, ds = \sqrt{2/\pi}$.
2. Substitute $s = cu$: $L^{\varepsilon}_c = \frac{c}{2\varepsilon} \int_0^1 \mathbf{1}\{\lvert B_{cu} \rvert < \varepsilon\} \, du$, which has the law of $\frac{c}{2\varepsilon} \int_0^1 \mathbf{1}\{\lvert B_u \rvert < \varepsilon / \sqrt c\} \, du = \sqrt c \, L^{\varepsilon/\sqrt c}_1$. So $\mathbb{E} L^{\varepsilon}_4 = 2 \, \mathbb{E} L^{\varepsilon/2}_1 \to 2 \sqrt{2/\pi} = 1.5958$.
:::

::: answer chk:ltim-tanaka
1. For $X_t = t$ the integral is a Stieltjes integral, and $\int_0^t \operatorname{sgn}(s - \frac12) \, ds = \lvert t - \frac12 \rvert - \frac12$. So @eq:ltim-tanaka reads $\lvert t - \frac12 \rvert = \frac12 + \lvert t - \frac12 \rvert - \frac12 + L^{1/2}_t$, and $L^{1/2}_t = 0$. This fits the proof: $\langle X \rangle = 0$, so $L^n = 0$ in @eq:ltim-smooth.
2. On this event $B_s \ne a$ for all $s \le t$, so $L^a_t = \int_0^t \mathbf{1}\{B_s \ne a\} \, dL^a_s$, and the support property of @thm:ltim-tanaka makes this $0$.
:::

::: answer chk:ltim-ito-tanaka
1. $f'_-(x) = \mathbf{1}\{x > 0\}$, since the left derivative at $0$ is $0$, and $\mu = \delta_0$. The formula is $X_t^+ = X_0^+ + \int_0^t \mathbf{1}\{X_s > 0\} \, dX_s + \frac12 L^0_t$, the first formula of @eq:ltim-plus at $a = 0$.
2. On the event $G_K$ of the proof, $L^a_t = 0$ for $a$ outside the compact interval $I$, and $\mu(I) < \infty$. The bound $\mathbb{E}[\mathbf{1}_{\Omega_K} L^{b,m}_{t \wedge T_K}] \le C_K$ in the proof of @lem:ltim-measurable passes to $L^b$ by Fatou's lemma. So $\mathbb{E}[\mathbf{1}_{G_K} \int L^a_t \, \mu(da)] \le C_K \, \mu(I)$ by @thm:fub-fubini, and the integral is finite almost surely on $G_K$. The events $G_K$ increase to $\Omega$.
:::

::: answer chk:ltim-occupation
1. Here $\langle \sigma B \rangle_t = \sigma^2 t$. The formula for $\sigma B$ gives $\sigma^2 \int_0^t g(\sigma B_s) \, ds = \int g(a) L^a_t(\sigma B) \, da$. The formula for $B$ with the function $g(\sigma \cdot)$ and the substitution $a = \sigma b$ gives $\sigma^2 \int_0^t g(\sigma B_s) \, ds = \sigma^2 \int g(\sigma b) L^b_t(B) \, db = \int g(a) \, \sigma L^{a/\sigma}_t(B) \, da$. Two locally integrable functions with the same integrals against all such $g$ agree almost everywhere. With Tanaka's formula, $\lvert \sigma B_t - a \rvert = \sigma \lvert B_t - a/\sigma \rvert$ and $\int \operatorname{sgn}(\sigma B - a) \, d(\sigma B) = \sigma \int \operatorname{sgn}(B - a/\sigma) \, dB$, so the identity holds for every $a$.
2. Almost surely none: $\int_0^t \mathbf{1}_C(B_s) \, ds = \int_C L^a_t \, da = 0$, since $C$ has Lebesgue measure $0$.
:::

::: answer chk:ltim-continuity
1. @thm:bmc-kolmogorov-chentsov needs a bound $C \lvert b - a \rvert^{1 + \beta}$ with $\beta > 0$ in one dimension. With $m = 1$ the exponent is $1$.
2. For $a > \max_{s \le 1} B_s$ this is @chk:ltim-tanaka, part 2. At $a = \max_{s \le 1} B_s$ it follows by continuity in $a$.
:::

::: answer chk:ltim-levy
1. $\sup_{s \le t} (s - 1) = t - 1$, so $l(t) = (t - 1)^+$ and $z(t) = 1 - t + (t - 1)^+ = (1 - t)^+$. The path is pushed from the time $1$ on and stays at $0$.
2. No. By the Markov property at the time $\frac12$, the event $A$ that $B_s > 0$ for $s \in [\frac12, 1]$ and $B_1 > S_{1/2}$ has positive probability. On $A$, $L^0_1 = L^0_{1/2}$ by the support property, but $S_1 > S_{1/2}$. So $L^0 = S$ fails at the time $\frac12$ or at the time $1$ with positive probability. By scaling, $\mathbb{P}(L^0_{1/2} = S_{1/2}) = \mathbb{P}(L^0_1 = S_1)$, so this probability is less than $1$.
:::

::: answer chk:ltim-tanaka-sde
1. Yes, part 1 can fail. With $\operatorname{sgn}(0) = 0$ we have $\operatorname{sgn}(x)^2 = \mathbf{1}\{x \ne 0\}$, and $X \equiv 0$ becomes a solution (@chk:wsol-tanaka). For it $\lvert X \rvert - L^0(X) = 0 \ne B$. For a solution that spends time of measure $0$ at $0$, $\int \mathbf{1}\{X = 0\} \, dB = 0$, and part 1 holds. With our convention every solution is a Brownian motion and spends time of measure $0$ at $0$, so the value of $\operatorname{sgn}(0)$ inside Tanaka's formula does not matter there.
2. Yes. $B$ is $(\mathcal{G}_t)$-adapted by part 2, and $\mathcal{G}_s \subseteq \mathcal{F}_s$ under the usual conditions. For $s < t$, the tower property gives $\mathbb{E}[B_t - B_s \mid \mathcal{G}_s] = \mathbb{E}[\mathbb{E}[B_t - B_s \mid \mathcal{F}_s] \mid \mathcal{G}_s] = 0$, and in the same way $B_t^2 - t$ is a $(\mathcal{G}_t)$ martingale. By @thm:bdg-levy, $B$ is a $(\mathcal{G}_t)$ Brownian motion.
:::

::: answer chk:ltim-ray-knight
1. The exponential law with mean $2(1 - \frac12) = 1$, so $\mathbb{P}(L^{1/2}_{T_1} > 1) = e^{-1} = 0.3679$.
2. For $d = 0$ the equation is $dZ = 2 \sqrt Z \, d\beta$, with no drift. Its solution is a nonnegative local martingale, and a martingale here, so its mean stays at its value $\mathbb{E} L^0_{T_1} = 2$ at the level $0$.
:::

## Exercises

::: solution exr:ltim-mean-zero
At $a = 0$, @eq:ltim-mean gives $\mathbb{E} L^0_t = 2 \sqrt t \, \varphi(0) = 2 \sqrt t / \sqrt{2\pi} = \sqrt{2t/\pi}$. By @cor:ctm-maximum, part 2, $S_t$ has the law of $\lvert B_t \rvert$, so $\mathbb{E} S_t = \mathbb{E} \lvert B_t \rvert = \sqrt{2t/\pi}$ as well.
:::

::: solution exr:ltim-plus-negative
At $a = -0.5$, @eq:ltim-plus reads $(B_1 + 0.5)^+ = 0.5 + \int_0^1 \mathbf{1}\{B_s > -0.5\} \, dB_s + \frac12 L^{-0.5}_1$. The integral has mean $0$. By the symmetry $B \mapsto -B$ and @eq:ltim-mean, $\mathbb{E} L^{-0.5}_1 = \mathbb{E} \lvert B_1 + 0.5 \rvert - 0.5 = \mathbb{E} \lvert B_1 - 0.5 \rvert - 0.5 = \mathbb{E} L^{0.5}_1 = 0.3956$. So $\mathbb{E}(B_1 + 0.5)^+ = 0.5 + 0.1978 = 0.6978$. Directly, $\varphi(0.5) + 0.5 \, \Phi(0.5) = 0.3521 + 0.3457 = 0.6978$.
:::

::: solution exr:ltim-support
Fix $\omega$ outside the null set of the support property. If $X_s \ne a$ for all $s \le t$, then $g_t = 0$ and $L^a_t = \int_0^t \mathbf{1}\{X_s \ne a\} \, dL^a_s = 0 = L^a_0$. Otherwise $X_{g_t} = a$ by continuity, and $X_s \ne a$ for $s \in (g_t, t]$. Then $L^a_t - L^a_{g_t} = \int_{(g_t, t]} \mathbf{1}\{X_s \ne a\} \, dL^a_s = 0$. The time $g_t$ is not a stopping time, but the argument is path by path, so this does not matter.
:::

::: solution exr:ltim-levy-prob
$L^0_1$ has the law of $\lvert B_1 \rvert$. Its median $m$ solves $\mathbb{P}(\lvert B_1 \rvert \le m) = \frac12$, so $\Phi(m) = \frac34$ and $m = 0.6745$. Next, $\mathbb{P}(L^0_4 > 1) = \mathbb{P}(\lvert B_4 \rvert > 1) = \mathbb{P}(\lvert B_1 \rvert > \frac12) = 2(1 - \Phi(0.5)) = 0.6171$. Finally $\mathbb{E} L^0_4 = \mathbb{E} \lvert B_4 \rvert = 2 \sqrt{2/\pi} = 1.5958$.
:::

::: solution exr:ltim-occupation-interval
Since $\langle B \rangle_t = t$, the mean of the left side of @eq:ltim-occupation is $\int_0^t \mathbb{E} g(B_s) \, ds = \int_0^t \int g(a) p_s(a) \, da \, ds = \int g(a) \int_0^t p_s(a) \, ds \, da$ by @thm:fub-fubini, as $g \ge 0$. The mean of the right side is $\int g(a) \, \mathbb{E} L^a_t \, da$, by Fubini's theorem again; @lem:ltim-measurable gives the measurability in $(a, \omega)$. So the two functions $h_1(a) = \mathbb{E} L^a_t$ and $h_2(a) = \int_0^t p_s(a) \, ds$ have equal integrals against every such $g$. Both are continuous: $h_1$ by the closed form @eq:ltim-mean, and $h_2$ by dominated convergence, since $p_s(a) \le p_s(0)$ and $\int_0^t p_s(0) \, ds < \infty$. If $h_1(a_0) > h_2(a_0)$, then $h_1 > h_2$ near $a_0$, and a bump $g$ at $a_0$ gives a contradiction. So $h_1 = h_2$ everywhere. Continuity of $h_1$ is the property needed.
:::

::: solution exr:ltim-mean-closed
Write $u = a/\sqrt t$ and use $\varphi'(u) = -u \varphi(u)$. Then $\partial_t \big( 2\sqrt t \, \varphi(u) \big) = t^{-1/2} \varphi(u) + t^{-1/2} u^2 \varphi(u)$, and $\partial_t \big( a (2\Phi(u) - 1) \big) = 2a \varphi(u) \cdot (-a/(2 t^{3/2})) = -t^{-1/2} u^2 \varphi(u)$. The sum is $t^{-1/2} \varphi(a/\sqrt t) = p_t(a)$. Since $\mathbb{E} L^a_0 = 0$, $\mathbb{E} L^a_t = \int_0^t p_s(a) \, ds$. Each $p_s(a)$ is largest at $a = 0$, so the integral is too. By Tonelli's theorem, $\int_{\mathbb{R}} \mathbb{E} L^a_t \, da = \int_0^t \int p_s(a) \, da \, ds = t$, the mean of $\int L^a_t \, da = t$ from @eq:ltim-occupation.
:::

::: solution exr:ltim-skorokhod-lipschitz
For reals, $\lvert \max(0, u) - \max(0, u') \rvert \le \lvert u - u' \rvert$, and for bounded functions, $\lvert \sup_{s \le t} f(s) - \sup_{s \le t} f'(s) \rvert \le \sup_{s \le t} \lvert f(s) - f'(s) \rvert$. With @eq:ltim-skorokhod this gives $\lvert l(s) - l'(s) \rvert \le \sup_{r \le s} \lvert y(r) - y'(r) \rvert$ for every $s \le t$, the first bound. Then $\lvert z - z' \rvert \le \lvert y - y' \rvert + \lvert l - l' \rvert$ gives the second.

For equality, let $0 < \delta < \frac12$, $y(s) = 1 - s$ on $[0, 2]$ and $y(s) = s - 3$ on $[2, 3]$. Let $y' = y + \delta$ on $[0, 2]$ and $y'(s) = y(s) + \delta (5 - 2s)$ on $[2, 3]$, so $\sup \lvert y - y' \rvert = \delta$. At $s = 3$: $l(3) = 1$ and $z(3) = 1$, while $l'(3) = 1 - \delta$, $y'(3) = -\delta$ and $z'(3) = 1 - 2\delta$. So $z(3) - z'(3) = 2\delta$.
:::

::: solution exr:ltim-reflected-start
Tanaka's formula at $a = 0$ gives $\lvert B_t \rvert = \lvert x \rvert + W_t + L^0_t$. $W$ is a continuous local martingale with $W_0 = 0$ and $\langle W \rangle_t = \int_0^t \operatorname{sgn}(B_s)^2 \, ds = t$, so it is a Brownian motion by @thm:bdg-levy. Put $y = \lvert x \rvert + W$, $z = \lvert B \rvert$ and $l = L^0$. Then $z = y + l \ge 0$, $l$ is continuous and increasing with $l(0) = 0$, and $l$ grows only on $\{B = 0\} = \{z = 0\}$. By the uniqueness in @lem:ltim-skorokhod, $(z, l)$ is the pair of $y$, so $\lvert B \rvert$ is a reflected Brownian motion from $\lvert x \rvert$.
:::

::: solution exr:ltim-abs-local-time
Write $L = L^0(B)$ and $W = \int \operatorname{sgn}(B) \, dB$, so $Y = W + L$ by @thm:ltim-tanaka. Tanaka's formula for $Y \ge 0$ at $0$ reads $Y_t = \int_0^t \operatorname{sgn}(Y_s) \, dY_s + L^0_t(Y)$. Here $\operatorname{sgn}(Y_s) = 1$ if $B_s \ne 0$ and $-1$ if $B_s = 0$. The measure $dL$ lives on $\{B = 0\}$, so $\int_0^t \operatorname{sgn}(Y) \, dL = -L_t$. Next $\int_0^t \operatorname{sgn}(Y) \, dW = W_t - 2 \int_0^t \mathbf{1}\{B_s = 0\} \, dW_s = W_t$, since the last integral has the bracket $\int_0^t \mathbf{1}\{B_s = 0\} \, ds = 0$ (@cor:qvs-bracket-zero). So $W_t + L_t = W_t - L_t + L^0_t(Y)$, and $L^0_t(Y) = 2 L_t$. The convention enters through $\operatorname{sgn}(Y) = -1$ on $\{Y = 0\}$. With $\operatorname{sgn}(0) = +1$ the same computation would give $0$.
:::

::: solution exr:ltim-square-plus
The function $f(x) = (x^+)^2$ is convex and $C^1$, with $f'_-(x) = 2x^+$ and $\mu(da) = 2 \cdot \mathbf{1}\{a > 0\} \, da$. With $B_0 = 0$, @eq:ltim-ito-tanaka gives $(B_t^+)^2 = 2 \int_0^t B_s^+ \, dB_s + \int_0^\infty L^a_t \, da$. By @eq:ltim-occupation with $g = \mathbf{1}_{(0, \infty)}$, the last term is $\int_0^t \mathbf{1}\{B_s > 0\} \, ds$. A local time at a single level comes only from an atom of $\mu$, and an atom of $\mu$ is a jump of $f'_-$. Here $f'$ is continuous, so $\mu$ has no atom.
:::

::: solution exr:ltim-one-sided
Use the continuous version of @thm:ltim-trotter, for which @eq:ltim-occupation holds for all $t$ (Step 3 of its proof). With $g = \mathbf{1}_{[0, \varepsilon)}$,
$$ \frac{1}{\varepsilon} \int_0^t \mathbf{1}\{0 \le B_s < \varepsilon\} \, ds = \frac{1}{\varepsilon} \int_0^\varepsilon L^a_t \, da . $$
The right side is an average of $L^a_t$ over $a \in [0, \varepsilon]$, and it tends to $L^0_t$ by continuity in $a$, for all $t$ at once.
:::

::: solution exr:ltim-drift
Here $\langle X \rangle_t = t$ and $X_s$ has the density $p_s(a - \mu s)$. As in @exr:ltim-occupation-interval, @eq:ltim-occupation and @thm:fub-fubini give $\int g(a) \, \mathbb{E} L^a_t(X) \, da = \int g(a) \int_0^t p_s(a - \mu s) \, ds \, da$ for continuous $g \ge 0$ with compact support. The right integrand is continuous in $a$ by dominated convergence, with the bound $p_s(0)$. For the left, @eq:ltim-tanaka for $X$ gives
$$ \mathbb{E} L^a_t(X) = \mathbb{E} \lvert X_t - a \rvert - \lvert a \rvert - \mu \int_0^t \big( 1 - 2 \, \mathbb{P}(X_s \le a) \big) \, ds , $$
since $\int \operatorname{sgn}(X - a) \, dB$ has mean $0$. Each term is continuous in $a$, the last by dominated convergence since $X_s$ has a density for $s > 0$. So the two sides agree for every $a$, and at $a = 0$, $p_s(-\mu s) = (2\pi s)^{-1/2} e^{-\mu^2 s/2}$.
:::

::: solution exr:ltim-joint-law
At $t = 1$, @eq:ctm-joint-density is $h(m, x) = 2 (2m - x) \varphi(2m - x)$ for $m \ge 0$ and $x \le m$. The map $(m, x) \mapsto (m, m - x)$ has a Jacobian determinant of absolute value $1$, so $(S_1, S_1 - B_1)$ has the density $2(m + y) \varphi(m + y)$ for $m, y \ge 0$. By @thm:ltim-levy, $(L^0_1, \lvert B_1 \rvert)$ has the same law as $(S_1, S_1 - B_1)$, so the same density. For $R = L^0_1 + \lvert B_1 \rvert$, the density at $r$ is $\int_0^r 2r \varphi(r) \, dm = 2r^2 \varphi(r) = \sqrt{2/\pi} \, r^2 e^{-r^2/2}$, the density of the length of a standard normal vector in $\mathbb{R}^3$. As a check, integrating out $m$ gives $\int_0^\infty 2(m + y) \varphi(m + y) \, dm = 2 \varphi(y)$, the density of $\lvert B_1 \rvert$.
:::

::: solution exr:ltim-moment-bound
Let $g = \mathbf{1}_{(a, b]}$. By symmetry in the $m$ variables,
$$ \Big( \int_0^T g(B_s) \, ds \Big)^m = m! \int_{0 < s_1 < \dots < s_m < T} g(B_{s_1}) \cdots g(B_{s_m}) \, ds . $$
For $u > 0$ and every starting point $x$, $\mathbb{P}_x(B_u \in (a, b]) \le (b - a) \, p_u(0) = (b - a) (2 \pi u)^{-1/2}$. Condition on $\mathcal{F}_{s_{m-1}}$ and use the Markov property, then on $\mathcal{F}_{s_{m-2}}$, and so on. With $s_0 = 0$ this gives
$$ \mathbb{E}\big[ g(B_{s_1}) \cdots g(B_{s_m}) \big] \le (b - a)^m \prod_{i=1}^m \big( 2 \pi (s_i - s_{i-1}) \big)^{-1/2} . $$
The substitution $u_i = s_i - s_{i-1}$ maps the simplex one to one into $[0, T]^m$ with the Jacobian $1$, and $\int_{[0, T]^m} \prod_i u_i^{-1/2} \, du = (2\sqrt T)^m$. So the mean is at most $m! \, (b - a)^m (2\pi)^{-m/2} 2^m T^{m/2} = m! \, (b - a)^m (2T/\pi)^{m/2}$. For the band, $\mathbf{1}\{\lvert x \rvert < \varepsilon\} \le \mathbf{1}_{(-\varepsilon, \varepsilon]}(x)$, so $\mathbb{E} (L^{\varepsilon}_T)^m \le (2\varepsilon)^{-m} m! \, (2\varepsilon)^m (2T/\pi)^{m/2} = m! \, (2T/\pi)^{m/2}$ for every $\varepsilon$. For $m = 1$ this is the bound of @chk:ltim-opening.
:::

::: solution exr:ltim-filtration
By part 1 of @thm:ltim-no-strong, $\lvert X \rvert = B + L^0(X)$. Here $\lvert X \rvert \ge 0$, $L^0(X)$ is continuous and increasing from $0$, and it grows only on $\{X = 0\} = \{\lvert X \rvert = 0\}$. By the uniqueness in @lem:ltim-skorokhod with $y = B$ and $B_0 = 0$, $L^0_t(X) = \max_{s \le t} (-B_s)$, so $\lvert X_t \rvert = B_t + \max_{s \le t}(-B_s)$. The right side is a measurable function of $(B_s)_{s \le t}$, so $\mathcal{G}_t \subseteq \mathcal{F}^B_t$, and part 2 gives equality. For $A \in \mathcal{F}^B_t = \mathcal{G}_t$, the symmetry in part 3 of the proof gives $\mathbb{P}(\{X_t > 0\} \cap A) = \mathbb{P}(\{X_t < 0\} \cap A)$. Since $\mathbb{P}(X_t = 0) = 0$, both are $\frac12 \mathbb{P}(A)$, so $\mathbb{P}(X_t > 0 \mid \mathcal{F}^B_t) = \frac12$.
:::

::: solution exr:ltim-exp-law
Let $U = 1 + 2\lambda (B - a)^+$ and $V = e^{-\lambda L^a}$. Since $a \ge 0$, @eq:ltim-plus gives $dU = 2\lambda \mathbf{1}\{B > a\} \, dB + \lambda \, dL^a$, and $U_0 = 1$. $V$ is continuous and of finite variation with $dV = -\lambda V \, dL^a$, so $\langle U, V \rangle = 0$, and @thm:itof-product gives
$$ dY = V \, dU + U \, dV = 2\lambda V \mathbf{1}\{B > a\} \, dB + \lambda V \, dL^a - \lambda V \big( 1 + 2\lambda (B - a)^+ \big) \, dL^a . $$
The measure $dL^a$ lives on $\{B = a\}$, where $(B - a)^+ = 0$, so the two $dL^a$ terms cancel. This is the claimed equation, with $Y_0 = 1$. Stopped at $T_1$, the integrand is bounded by $2\lambda$, so $Y_{t \wedge T_1}$ is a martingale (@cor:itoi-isometry) and $\mathbb{E} Y_{t \wedge T_1} = 1$. Also $0 \le Y_{t \wedge T_1} \le 1 + 2\lambda(1 - a)$, since $B \le 1$ before $T_1$. As $t \to \infty$, $Y_{t \wedge T_1} \to (1 + 2\lambda(1 - a)) e^{-\lambda L^a_{T_1}}$, because $T_1 < \infty$ and $B_{T_1} = 1$. Dominated convergence gives $\mathbb{E} e^{-\lambda L^a_{T_1}} = 1/(1 + 2\lambda(1 - a))$. This is the Laplace transform of the exponential law with mean $2(1 - a)$. By the uniqueness theorem for Laplace transforms, which we use without proof, the Laplace transform determines the law of a nonnegative variable [@feller1971, Section XIII.1].
:::

::: solution exr:ltim-compute
`TestEstimates` in `examples/P6/localtime` gives:

| estimate | mean | standard error | exact mean |
|---|---|---|---|
| $\varepsilon = 0.1$ | $0.7455$ | $0.0160$ | $0.7492$ |
| $\varepsilon = 0.03$ | $0.7805$ | $0.0176$ | $0.7830$ |
| $\varepsilon = 0.01$ | $0.7921$ | $0.0180$ | $0.7929$ |
| Tanaka's sum | $0.7944$ | $0.0182$ | $0.7979$ |

Each mean is within one standard error of its exact value. The bias $\sqrt{2/\pi} - \mathbb{E} L^{\varepsilon}_1$ is close to $\varepsilon/2$: $0.0487$, $0.0149$ and $0.0050$. With $1000$ paths the standard error is near $0.017$, so only the bias at $\varepsilon = 0.1$, about three standard errors, can be seen. To see the bias at $\varepsilon = 0.03$ at three standard errors, one needs about twelve times as many paths.
:::

::: solution exr:ltim-lean
The definition follows the recursion. Monotonicity needs only $l_k \le \max(l_k, -y_{k+1})$. The bound $y_k + l_k \ge 0$ holds because $l_k \ge -y_k$ in both cases of the recursion. If $l_{k+1} > l_k$, the maximum is attained by $-y_{k+1}$, so $y_{k+1} + l_{k+1} = 0$. These are the discrete forms of the three properties of @lem:ltim-skorokhod.

```lean
import Mathlib

/-- The pushing term of the discrete map of Skorokhod, by recursion. -/
def skor (y : ℕ → ℝ) : ℕ → ℝ
  | 0 => max 0 (-y 0)
  | k + 1 => max (skor y k) (-y (k + 1))

theorem skor_zero (y : ℕ → ℝ) (h : 0 ≤ y 0) : skor y 0 = 0 := by
  simp only [skor]
  exact max_eq_left (by linarith)

theorem skor_mono (y : ℕ → ℝ) : Monotone (skor y) :=
  monotone_nat_of_le_succ fun _ => le_max_left _ _

theorem skor_nonneg_sum (y : ℕ → ℝ) (k : ℕ) : 0 ≤ y k + skor y k := by
  cases k with
  | zero =>
    simp only [skor]
    have := le_max_right 0 (-y 0)
    linarith
  | succ k =>
    simp only [skor]
    have := le_max_right (skor y k) (-y (k + 1))
    linarith

theorem skor_grows (y : ℕ → ℝ) (k : ℕ) (h : skor y k < skor y (k + 1)) :
    y (k + 1) + skor y (k + 1) = 0 := by
  simp only [skor] at h ⊢
  rcases le_total (skor y k) (-y (k + 1)) with h' | h'
  · rw [max_eq_right h']
    ring
  · rw [max_eq_left h'] at h
    exact absurd h (lt_irrefl _)
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
