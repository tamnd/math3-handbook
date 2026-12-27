---
title: Solutions
---

## Check yourself

::: answer chk:wsol-opening
1. $X - 3 = \int \operatorname{sgn}(X) \, dB$ is a continuous local martingale from $0$ with the bracket $\int_0^t \operatorname{sgn}(X_s)^2 \, ds = t$. By @thm:bdg-levy it is a Brownian motion, so $X$ is a Brownian motion from $3$.
2. The first step is $\operatorname{sgn}(0) \cdot (-X_h) = X_h$, where $X$ gives $-X_h$. After that $\operatorname{sgn}(-X_{t_k}) (-\Delta X) = \operatorname{sgn}(X_{t_k}) \, \Delta X$ whenever $X_{t_k} \ne 0$, so the steps agree.
:::

::: answer chk:wsol-weak
1. No. With the Brownian motion $B$ the right side is $\int \mathbf{1}_{\{-B \ne 0\}} \, dB = B$ by the argument of the example, and $B \ne -B$. But $X = -B$ is a solution with the Brownian motion $-B$.
2. $X_t = B_t$, so the law of $X$ is $\mathbb{W}$. Every solution equals its own Brownian motion, so two solutions with one $B$ agree, and pathwise uniqueness holds.
:::

::: answer chk:wsol-yamada-watanabe
1. In Step 2. The independence of $\theta_t B^j$ from $\mathcal{F}_t$ makes $Q^j(\cdot, A)$ for $A \in \mathcal{C}_t$ depend only on $w$ up to time $t$, and this makes $w$ a Brownian motion for the joint filtration $(\mathcal{G}_t)$.
2. $X = B$ on every space, so $Q(w, \cdot) = \delta_w$, and $F$ is the identity of $C^d$ with $d = m = 1$.
:::

::: answer chk:wsol-martingale-problem
1. Here $a(y) = \nu^2 y^2$ and $b(y) = \mu y$, so $\mathcal{L} f(y) = \mu y f'(y) + \frac12 \nu^2 y^2 f''(y)$.
2. Then $M = X - x$ and $B = \int 1 \, dM = X - x$: the Brownian motion is the path itself, moved to start at $0$.
:::

::: answer chk:wsol-existence
1. Twice. The functional $\Phi$ is continuous on $C^d$ only if $\mathcal{L} f$ is continuous, and the error $\mathcal{L}^h_r - \mathcal{L} f(X^h_r)$ is small only by the uniform continuity of $a$ and $b$ on compact sets.
2. @thm:bmc-kolmogorov-chentsov needs a power of $t - s$ above $1$. The compensated Poisson process $N_t - t$ also has $\mathbb{E} \lvert (N_t - t) - (N_s - s) \rvert^2 = t - s$, and its paths jump.
:::

::: answer chk:wsol-uniqueness
1. $u_f(t, y) = \mathbb{E} f(y + \sqrt t Z)$, the solution of the heat equation of @prop:itof-heat. The identity says that given $\mathcal{C}_s$, the increment $X_t - X_s$ is $N(0, t - s)$ and independent of the past: the Markov property of Brownian motion.
2. The induction needs $\mathbb{E}^{\mathbb{P}} h(V) = \mathbb{E}^{\mathbb{P}'} h(V)$ for $V = (X_{t_1}, \dots, X_{t_{n-1}})$ and one bounded function $h$. If the two laws of $V$ agree, this holds for every bounded Borel $h$.
:::

::: answer chk:wsol-strong-markov
1. Steps 1 to 3 use only that $\mathbb{P}_x$ is a solution. Step 4 uses uniqueness from each point $X_\tau(\omega)$, and the existence of $\mathbb{P}_y$ for every $y$ to make sense of the right side.
2. The time $\tau$ may be unbounded, even infinite, and @thm:ctm-optional-stopping needs bounded times. On $G \cap \{\tau \le n\}$ we may replace $\tau$ by $\tau \wedge n$, and this set lies in $\mathcal{C}_{\tau \wedge n}$.
:::

::: answer chk:wsol-tanaka
1. Yes: then $\operatorname{sgn}(-y) = -\operatorname{sgn}(y)$ for all $y$, and $-X$ solves with the same $B$. But $X \equiv 0$ is then a solution too, since its integrand is $0$. So uniqueness in law fails, and Part 2 breaks because $\operatorname{sgn}^2 \ne 1$ at $0$.
2. Lévy's characterization holds on every filtered space with the usual conditions, so every solution has the law $\mathbb{W}$, wherever it lives.
:::

## Exercises

::: solution exr:wsol-sgn-start
By @thm:bdg-levy, $B$ is a Brownian motion, since $\langle B \rangle_t = t$. By @eq:itoi-associativity, $\int_0^t \operatorname{sgn}(X) \, dB = \int_0^t \operatorname{sgn}(X)^2 \, dX = X_t - x$. For any solution, $X - x$ is a continuous local martingale from $0$ with the bracket $t$, so it is a Brownian motion $W$ by @thm:bdg-levy.
:::

::: solution exr:wsol-reflect-later
Since $X$ is a Brownian motion, $\tau < \infty$ almost surely, and $X_\tau = 0$ by continuity. For $t \le \tau$ there is nothing to show. For $t > \tau$, Part 3 of @prop:wsol-tanaka gives $\int_\tau^t \operatorname{sgn}(-X_s) \, dB_s = -\int_\tau^t \operatorname{sgn}(X_s) \, dB_s = -(X_t - X_\tau) = Y_t$. Since $\operatorname{sgn}(Y_s) = \operatorname{sgn}(-X_s)$ for $s > \tau$, $Y_t = \int_0^t \operatorname{sgn}(Y_s) \, dB_s$. The same works with $\inf\{t \ge q : X_t = 0\}$ for each rational $q$, and these solutions differ.
:::

::: solution exr:wsol-drift-bm
For $X = x + \mu t + B$, Itô's formula gives $f(X_t) = f(x) + \int f'(X) \, dB + \int (\mu f' + \frac12 f'')(X) \, ds$, and the integral against $B$ is a martingale for $f \in C_c^\infty$. For any solution, $M = X - x - \mu t$ is a continuous local martingale with $\langle M \rangle_t = t$ by part 2 of @thm:wsol-equivalence, so $M$ is a Brownian motion by @thm:bdg-levy. Hence $\mathbb{E} X_t = x + \mu t$ and $\operatorname{Var} X_t = t$.
:::

::: solution exr:wsol-ou-generator
$\mathcal{L} f(y) = -\theta y f'(y) + \frac12 \sigma^2 f''(y)$. For $f(y) = y^2$ this is $-2 \theta y^2 + \sigma^2$, and for $f(y) = e^{iuy}$ it is $(-i \theta u y - \frac12 \sigma^2 u^2) e^{iuy}$. With $\tau_R$ the exit time of $[-R, R]$, $\mathbb{E} X_{t \wedge \tau_R}^2 = x^2 + \mathbb{E} \int_0^{t \wedge \tau_R} (\sigma^2 - 2 \theta X_s^2) \, ds$. Let $R \to \infty$, by the bound on $\mathbb{E} \sup_{s \le t} X_s^2$ of @prop:ssde-moments for the law of the strong solution, which is the only law by pathwise uniqueness (@thm:ssde-existence) and @thm:wsol-yamada-watanabe: $v(t) = x^2 + \int_0^t (\sigma^2 - 2\theta v) \, ds$. So $v' = -2\theta v + \sigma^2$ and $v(t) = x^2 e^{-2\theta t} + \sigma^2 (1 - e^{-2 \theta t})/(2\theta)$, the mean square of the law in @prop:ssde-ou.
:::

::: solution exr:wsol-lipschitz-law
On a space with a Brownian motion $B$ put $X^{(0)} = x$ and $X^{(n+1)} = x + \int b(X^{(n)}) \, ds + \int \sigma(X^{(n)}) \, dB$. By induction, $X^{(n)} = F_n(B)$ almost surely, with Borel maps $F_n$ that depend only on $b$, $\sigma$ and $x$. Indeed, if $X^{(n)} = F_n(B)$, then by @lem:wsol-law the integral $\int \sigma(X^{(n)}) \, dB$ is the limit in probability of $\Phi_k(F_n(B), B)$. The law of $B$ is always $\mathbb{W}$, so a subsequence that converges almost surely can be chosen once for all spaces, and its limit is a Borel function of $B$. The proof of @thm:ssde-existence shows that $X^{(n)}$ converges uniformly on compact sets almost surely, so $F = \lim F_n$ exists $\mathbb{W}$-almost surely, and $F(B)$ is the strong solution. A weak solution $(X, B)$ and $F(B)$ live on one space with one $B$, so $X = F(B)$ by pathwise uniqueness (@thm:ssde-existence). Its law is the image of $\mathbb{W}$ under $F$, the same on every space.
:::

::: solution exr:wsol-drift-bracket
Let $f_R \in C_c^\infty$ agree with $y$ on $[-R, R]$, and let $\tau_R$ be the exit time of $(-R, R)$. Then $M^{f_R}_{t \wedge \tau_R} = M_{t \wedge \tau_R}$, a stopped martingale, so $M$ is a local martingale. With $g_R$ equal to $y^2$ on $[-R, R]$, $X^2_t - x^2 - \int (2 X b(X) + a(X)) \, ds$ is a local martingale. By @thm:itof-product, $X^2 - x^2 - 2 \int X \, dX - \langle M \rangle$ vanishes, and $2 \int X \, dX = 2 \int X \, dM + 2 \int X b(X) \, ds$. So $\langle M \rangle - \int a(X) \, ds$ is a continuous local martingale of finite variation, hence $0$ by @thm:qvs-fv-constant. Then $M^2 - \int a(X) \, ds = M^2 - \langle M \rangle$ is a local martingale.
:::

::: solution exr:wsol-time-change
$M = X - x$ is a continuous local martingale with $\langle M \rangle_t = \int_0^t \sigma(X_s)^2 \, ds \ge c^2 t$, so $\langle M \rangle_\infty = \infty$, and @thm:bdg-dds gives $M_t = W_{\langle M \rangle_t}$. The bracket $A = \langle M \rangle$ is strictly increasing with $A'(t) = \sigma(x + W_{A_t})^2$ for almost every $t$, so its inverse $T$ has $T'(u) = \sigma(x + W_u)^{-2}$ for almost every $u$; this $T$ is the clock. Hence $T = \int \sigma(x + W)^{-2} \, dr$, a Borel functional of $W$, and $X_t = x + W_{T^{-1}(t)}$ is a Borel functional $G(W)$. Since $W$ has the law $\mathbb{W}$ for every solution, the law of $X$ is the image of $\mathbb{W}$ under $G$.
:::

::: solution exr:wsol-kolmogorov-tightness
Let $K$ bound $\lvert b \rvert$ and $\lvert \sigma \rvert$. For $s < t \le 1$, $\lvert \int_s^t b(X^h_{\eta(r)}) \, dr \rvert \le K (t - s)$, and by @thm:bdg-bdg with $p = 4$ the stochastic part has $\mathbb{E} \lvert \cdot \rvert^4 \le C_4 \mathbb{E} (\int_s^t \lvert \sigma \rvert^2 dr)^2 \le C_4 K^4 (t - s)^2$. So in dimension one $\mathbb{E} \lvert X^h_t - X^h_s \rvert^4 \le 8 (K^4 + C_4 K^4) (t - s)^2$ for $t - s \le 1$, with no $h$ and no continuity; in $\mathbb{R}^d$ the constant gets a factor that depends on $d$. Steps 1 and 2 of the proof of @thm:bmc-kolmogorov-chentsov with the exponents $4$ and $1 + 1$, as in Step 2 of the proof of @thm:wsol-existence, give $\mathbb{E} \sup_{s \ne t} \lvert X^h_t - X^h_s \rvert / \lvert t - s \rvert^\gamma \le C'$ for $\gamma < \frac14$, uniformly in $h$. By Markov's inequality the modulus tends to $0$ in probability uniformly in $h$, and $X^h_0 = x$. So the conditions of @thm:dnsk-tightness hold.
:::

::: solution exr:wsol-ou-laws
The proof of @eq:wsol-conditional uses only that $u_f$ is a bounded solution of @eq:wsol-backward with bounded derivatives. The formula of @ex:wsol-ou-backward gives one for the real and imaginary parts of $f(y) = e^{iuy}$, so $\mathbb{E}[e^{iuX_t} \mid \mathcal{C}_s] = \exp(i u X_s e^{-(t-s)} - \frac12 u^2 s_{t-s}^2)$. Multiply by $e^{i v X_s}$ and take means: the characteristic function of $(X_s, X_t)$ is Gaussian, with $\operatorname{Cov}(X_s, X_t) = e^{-(t - s)} \operatorname{Var} X_s = e^{-(t-s)} s_s^2$. By induction all finite-dimensional laws are Gaussian with these means and covariances, which are those of @prop:ssde-ou with $\theta = \sigma = 1$.
:::

::: solution exr:wsol-indicator-family
For $t \le s$, $X_t = 0$ and the integrand $\mathbf{1}_{\{0 \ne 0\}}$ is $0$. For $t > s$, $\int_s^t \mathbf{1}_{\{X_r \ne 0\}} \, dB_r = (B_t - B_s) - \int_s^t \mathbf{1}_{\{B_r - B_s = 0\}} \, dB_r$, and the last integral is $0$ by the argument of @ex:wsol-indicator. So $X$ solves the equation. $X_1 = B_1 - B_{1 \wedge s}$ has the law $N(0, (1 - s)^+)$. Different $s \in [0, 1]$ give different laws, so there are infinitely many.
:::

::: solution exr:wsol-gbm-markov
The coefficients $\nu y$ and $\mu y$ are Lipschitz, so @thm:ssde-existence gives a strong solution with pathwise uniqueness, and @thm:wsol-yamada-watanabe gives uniqueness in law. By Itô's formula the solution is $x \exp((\mu - \frac12 \nu^2) t + \nu B_t)$, and by part 1 of @thm:wsol-equivalence its law solves the martingale problem. Part 3 does not apply, since $\sigma(y) = \nu y$ vanishes at $0$, so we show directly that every solution $\mathbb{P}$ from $x$ is this law. Let $c = 2 \lvert \mu \rvert + 3 \nu^2$.

If $x = 0$, let $\tau_n$ be the exit time of $(-n, n)$ and take $g \in C_c^\infty$ equal to $y^2$ on $[-n, n]$, where $\mathcal{L} g = (2 \mu + \nu^2) y^2$. Optional stopping (@thm:ctm-optional-stopping) for $M^g$ at $t \wedge \tau_n$ gives $\mathbb{E} X_{t \wedge \tau_n}^2 = (2\mu + \nu^2) \, \mathbb{E} \int_0^{t \wedge \tau_n} X_s^2 \, ds \le c \int_0^t \mathbb{E} X_{s \wedge \tau_n}^2 \, ds$. This function of $t$ is bounded by $n^2$, so @lem:ssde-gronwall with $a = 0$ gives $X_{t \wedge \tau_n} = 0$ almost surely. As $\tau_n \to \infty$ and the paths are continuous, $X = 0$, the solution from $0$.

If $x \ne 0$, let $n > \max(\lvert x \rvert, 1/\lvert x \rvert)$, let $\rho_n$ be the exit time of $\{1/n < \lvert y \rvert < n\}$, and take $g \in C_c^\infty$ equal to $y^{-2}$ on $\{1/n \le \lvert y \rvert \le n\}$, where $\mathcal{L} g = (3 \nu^2 - 2 \mu) y^{-2}$. In the same way $\mathbb{E} X_{t \wedge \rho_n}^{-2} \le x^{-2} + c \int_0^t \mathbb{E} X_{s \wedge \rho_n}^{-2} \, ds$, and @lem:ssde-gronwall gives $\mathbb{E} X_{t \wedge \rho_n}^{-2} \le x^{-2} e^{c t}$. On the event that $\lvert X \rvert$ reaches $1/n$ before the time $t$ and before it reaches $n$, $X_{t \wedge \rho_n}^{-2} = n^2$, so this event has a probability at most $n^{-2} x^{-2} e^{ct}$. If $X$ vanishes in $[0, t]$ with $\sup_{s \le t} \lvert X_s \rvert < m$, this event occurs for every $n \ge m$. Let $n \to \infty$, then $m \to \infty$ and $t \to \infty$: almost surely $X$ never vanishes. So $\nu X$ is continuous and never $0$, $B = \int (\nu X)^{-1} \, dM$ is defined for the $M$ of part 2 of @thm:wsol-equivalence, and $\langle B \rangle_t = \int_0^t (\nu X_s)^{-2} \nu^2 X_s^2 \, ds = t$. By @thm:bdg-levy, $B$ is a Brownian motion, and $\int \nu X \, dB = M$ by @eq:itoi-associativity. So $(X, B)$ is a weak solution from $x$ under $\mathbb{P}$, and by uniqueness in law $\mathbb{P}$ is the law above. The martingale problem is well posed.

With $F_x(w)(t) = x \exp((\mu - \frac12 \nu^2) t + \nu w(t))$ we have $\mathbb{P}_x(A) = \int \mathbf{1}_A(F_x(w)) \, \mathbb{W}(dw)$. The map $(x, w) \mapsto F_x(w)$ is continuous, so $x \mapsto \mathbb{P}_x(A)$ is Borel by @thm:fub-fubini. The first time $\tau$ at the level $2$ is a stopping time by @prop:ctm-hitting-times, and $X_\tau = 2$ on $\{\tau < \infty\}$. By @thm:wsol-strong-markov, on $\{\tau < \infty\}$, $\mathbb{P}(\tau < \infty, X_{\tau + 1} > 4 \mid \mathcal{C}_\tau) = \mathbb{P}_2(X_1 > 4) = \mathbb{P}(\nu Z > \log 2 - \mu + \frac12 \nu^2) = 1 - \Phi((\log 2 - \mu + \frac12 \nu^2)/\nu)$.
:::

::: solution exr:wsol-bounded-drift
Here $a = 1$, so $a$ is uniformly elliptic with $\lambda = 1$, and @thm:wsol-existence applies. Steps 1 to 3 are unchanged. In Step 4, $\sigma^{-1} = 1$, so the Brownian motion of part 3 of @thm:wsol-equivalence is $B = M = X - x - \int b(X) \, ds$, a continuous local martingale with $\langle B \rangle_t = t$. If $b$ is only Borel, Step 3 fails: $\mathcal{L} f$ is not continuous, so the functional $\Phi$ is not continuous on $C^d$ with $d = 1$, and weak convergence does not pass to the limit. Chapter 7 gives a solution for bounded Borel $b$ by a change of measure.
:::

::: solution exr:wsol-c2
Let $\varphi_R(y) = \varphi(y / R)$ with $\varphi \in C_c^\infty$, $0 \le \varphi \le 1$ and $\varphi = 1$ on the unit ball. Then $f \varphi_R$ is $C^2$ with compact support, and $M^{f \varphi_R}$ is a martingale; for $C^2$ functions with compact support this follows from $C_c^\infty$ by smoothing, since $M^g$ depends continuously on $g$ in the $C^2$ norm. Since $f$ has bounded derivatives, $\lvert f(y) \rvert \le C (1 + \lvert y \rvert)$ and $\lvert \nabla f(y) \rvert \le C$. The derivatives of $\varphi_R$ of order $k$ are at most $C R^{-k}$ and vanish outside a ball of radius $c R$, where $\lvert y \rvert / R \le c$. So $\lvert \mathcal{L}(f \varphi_R) \rvert \le C'$ for all $R \ge 1$, by the bounds on $a$ and $b$. By part 2 of @thm:wsol-equivalence and @prop:ctm-doob, $\mathbb{E} \sup_{s \le t} \lvert X_s \rvert^2 \le C (1 + \lvert x \rvert^2 + t^2)$. So $\lvert M^{f \varphi_R}_t \rvert \le C (1 + \sup_{s \le t} \lvert X_s \rvert) + C' t$, an integrable bound. So $M^{f \varphi_R}_t \to M^f_t$ in $L^1$ by dominated convergence, and the martingale property passes to the limit.
:::

::: solution exr:wsol-power
The integrand at $0$ is $\lvert 0 \rvert^\alpha = 0$, so $X = 0$ solves. $\mathbb{E} \lvert W_r \rvert^{-2\alpha} = r^{-\alpha} \mathbb{E} \lvert Z \rvert^{-2\alpha}$, finite since $2\alpha < 1$, and integrable in $r$ near $0$ since $\alpha < 1$. So $\mathbb{E} T_u < \infty$. The integrand is positive except on the Lebesgue-null zero set of $W$, so $T$ is strictly increasing and absolutely continuous, and $T_u \to \infty$ since $W$ spends infinite time in $[-1, 1]$. With $A = T^{-1}$ we get $A_t = \int_0^t \lvert W_{A_s} \rvert^{2\alpha} \, ds$. Each $A_t$ is a stopping time of $(\mathcal{F}^W_u)$, since $\{A_t \le u\} = \{T_u \ge t\}$. Put $\mathcal{G}_t = \mathcal{F}^W_{A_t}$; since $A$ is continuous and increasing, $(\mathcal{G}_t)$ satisfies the usual conditions, since $(\mathcal{F}^W_u)$ does. Let $s < t$, $n \in \mathbb{N}$ and $G \in \mathcal{G}_s$. The set $G \cap \{A_s \le n\}$ lies in $\mathcal{F}^W_{A_s \wedge n}$, and on $\{A_s > n\}$ both $A_s \wedge n$ and $A_t \wedge n$ equal $n$. So @thm:ctm-optional-stopping for the bounded times $A_s \wedge n \le A_t \wedge n$ shows that $W_{A_t \wedge n}$ and $W_{A_t \wedge n}^2 - A_t \wedge n$ are $(\mathcal{G}_t)$ martingales. With the $(\mathcal{G}_t)$ stopping times $\rho_n = \inf\{t : A_t \ge n\}$ we have $A_{t \wedge \rho_n} = A_t \wedge n$ and $\rho_n \to \infty$. So $X = W_A$ is a continuous local martingale for $(\mathcal{G}_t)$ with $\langle X \rangle_t = A_t = \int_0^t \lvert X_s \rvert^{2\alpha} \, ds$. The set $\{t : X_t = 0\}$ has measure $\int \mathbf{1}_{\{W_u = 0\}} \, dT_u = 0$. So $B = \int \lvert X \rvert^{-\alpha} \, dX$ has the bracket $t$, is a Brownian motion, and $X = \int \lvert X \rvert^\alpha \, dB$. This $X$ is not $0$, so there are two laws.
:::

::: solution exr:wsol-cir-law
The coefficients $\kappa (\theta - y)$ and $\sigma \sqrt{\lvert y \rvert}$ satisfy the conditions of @thm:ssde-yamada, with $h(u) = \sigma \sqrt u$, so pathwise uniqueness holds. By @thm:wsol-yamada-watanabe uniqueness in law holds. With $\tau_R$ the exit time of $(-R, R)$ and $f$ equal to $y$ there, $\mathbb{E} X_{t \wedge \tau_R} = x + \kappa \, \mathbb{E} \int_0^{t \wedge \tau_R} (\theta - X_s) \, ds$. The coefficients grow at most linearly, so Doob's inequality and Grönwall's lemma, after the same stopping, give $\mathbb{E} \sup_{s \le t} X_s^2 < \infty$, and $R \to \infty$ gives $m(t) = x + \kappa \int_0^t (\theta - m) \, ds$. So $m(t) = \theta + (x - \theta) e^{-\kappa t}$.
:::

::: solution exr:wsol-engelbert-schmidt
Let $g = \sigma^{-2}$. For $R > 0$, the heat kernel bound $\int_0^u (2\pi r)^{-1/2} e^{-y^2/(2r)} \, dr \le \sqrt{2u/\pi}$ gives
$$ \mathbb{E} \int_0^u g(x + W_r) \mathbf{1}_{\{\lvert W_r \rvert \le R\}} \, dr \le \sqrt{2u/\pi} \int_{-R}^{R} g(x + y) \, dy < \infty . $$
On each path $\lvert W \rvert \le R$ on $[0, u]$ for some $R$, so $T_u < \infty$ almost surely. Since $g > 0$, $T$ is strictly increasing. For $T_u \to \infty$, cut the path at the successive returns to $0$ after a visit to $1$. By the strong Markov property of $W$ the cycles are independent and have the same law, and each adds an amount to $T$ with a positive mean, since $g > 0$. By the strong law of large numbers the sum over the cycles is infinite. Then $A = T^{-1}$ is continuous with $A_t = \int_0^t \sigma(x + W_{A_s})^2 \, ds$, and, by the argument in the solution of @exr:wsol-power, $X - x = W_A$ is a continuous local martingale for the filtration $(\mathcal{F}^W_{A_t})$ with $\langle X \rangle_t = A_t = \int_0^t \sigma(X_s)^2 \, ds$. Hence $B = \int \sigma(X)^{-1} \, dX$ has $\langle B \rangle_t = t$, is a Brownian motion by @thm:bdg-levy, and $\int \sigma(X) \, dB = X - x$ by @eq:itoi-associativity.
:::

::: solution exr:wsol-compute
`TestComputeExercise` in `examples/P6/weaksolutions` (seed $63$, independent paths for each $h$) gives:

| $h$ | $\mathbb{E} X_1$ | $\mathbb{E} X_1^2$ | $\mathbb{P}(X_1 \le 1)$ |
| --- | --- | --- | --- |
| $2^{-2}$ | $1.4078$ | $7.2316$ | $0.3338$ |
| $2^{-3}$ | $1.3615$ | $6.9579$ | $0.3245$ |
| $2^{-4}$ | $1.3666$ | $6.8465$ | $0.3149$ |
| $2^{-5}$ | $1.3638$ | $6.8084$ | $0.3115$ |
| $2^{-6}$ | $1.3542$ | $6.7658$ | $0.3098$ |
| $2^{-7}$ | $1.3527$ | $6.7550$ | $0.3100$ |
| $2^{-8}$ | $1.3695$ | $6.7447$ | $0.3050$ |

The standard error of $\mathbb{E} X_1$ is about $0.0071$, so a change between two rows has the standard error $0.010$. The mean changes by $0.046$ from $2^{-2}$ to $2^{-3}$ and by less than $0.02$ after that. The probability has the standard error $0.0015$, so changes of $0.004$ are within two standard errors; it settles from $2^{-5}$ on, with one change of $0.005$ at the end. The second moment has the standard error about $0.014$, so a change between two rows has the standard error about $0.019$. The change $0.043$ from $2^{-5}$ to $2^{-6}$ is above two of these, and from $2^{-6}$ on the changes are below one. The coefficients are Lipschitz, so a strong solution exists and is unique by @thm:ssde-existence. Also $a = (2 + \cos)^2 \ge 1$ is continuous, so @thm:wsol-existence and @thm:wsol-stroock-varadhan give one law, and @thm:ssde-euler says the scheme converges to it.
:::

::: solution exr:wsol-peano-lean
At $t \ge 0$, $\sqrt{\lvert t^2/4 \rvert} = t/2$, the derivative of $t^2/4$. The zero function has derivative $0 = \sqrt{\lvert 0 \rvert}$. The two functions differ at $t = 2$. `ODE_solution_unique` needs a Lipschitz right side, and $\sqrt{\lvert x \rvert}$ is not Lipschitz near $0$: its slope $1/(2\sqrt x)$ is unbounded. This is the deterministic case of @ex:wsol-indicator and of @exr:wsol-power: a coefficient that vanishes at $0$ but is not Lipschitz there lets the solution stay at $0$ or leave it.

```lean
import Mathlib

theorem wsol_two_solutions :
    (∀ t : ℝ, 0 ≤ t → HasDerivAt (fun _ : ℝ => (0 : ℝ)) (Real.sqrt |(0 : ℝ)|) t) ∧
    (∀ t : ℝ, 0 ≤ t → HasDerivAt (fun s : ℝ => s ^ 2 / 4) (Real.sqrt |t ^ 2 / 4|) t) ∧
    ((fun s : ℝ => s ^ 2 / 4) 0 = 0 ∧ (fun s : ℝ => s ^ 2 / 4) 2 ≠ 0) := by
  refine ⟨fun t _ => ?_, fun t ht => ?_, by norm_num, by norm_num⟩
  · simpa using hasDerivAt_const t (0 : ℝ)
  · have h : Real.sqrt |t ^ 2 / 4| = t / 2 := by
      rw [abs_of_nonneg (by positivity), show t ^ 2 / 4 = (t / 2) ^ 2 by ring]
      exact Real.sqrt_sq (by linarith)
    rw [h]
    convert (hasDerivAt_pow 2 t).div_const 4 using 1
    norm_num
    ring
```

The code was checked with Lean 4.36.0 and Mathlib.
:::
