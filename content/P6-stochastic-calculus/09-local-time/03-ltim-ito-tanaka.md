---
title: "The formula of Itô and Tanaka"
---

Let $f$ be convex on $\mathbb{R}$. Its difference quotients increase, so it has a left derivative $f'_-$ and a right derivative $f'_+$ at every point, both increasing, with $f'_-$ left continuous and $f'_- \le f'_+$. Moreover $f(y) - f(x) = \int_x^y f'_-(u) \, du$. The second derivative of $f$ is the measure $\mu = f''$ on $\mathbb{R}$ with
$$ \mu([x, y)) = f'_-(y) - f'_-(x) \qquad (x < y) , $$
which is finite on compact sets. For $f \in C^2$, $\mu(da) = f''(a) \, da$. For $f(x) = \lvert x - b \rvert$, $f'_-(x) = \operatorname{sgn}(x - b)$ with our convention at $0$, and $\mu = 2 \delta_b$. If $f = f_1 - f_2$ is a difference of convex functions, $f'_-$ and $\mu = \mu_1 - \mu_2$ are defined by subtraction, and $\mu$ is a signed measure, finite on compact sets. @fig:ltim-convex shows $f(x) = \lvert x \rvert + x^2/2$, with $f'_-(x) = \operatorname{sgn}(x) + x$ and $\mu = 2 \delta_0 + da$.

::: figure fig:ltim-convex {fig=p6-ltim-convex width=0.95 panels=2}
(a) The convex function $f(x) = \lvert x \rvert + x^2/2$ and its two one-sided tangents $y = x$ and $y = -x$ at $0$ (dashed). (b) Its left derivative $f'_-(x) = \operatorname{sgn}(x) + x$, with the value $-1$ at $0$ (filled dot). The jump of height $2$ at $0$ is the mass $\mu(\{0\})$, and the slope $1$ elsewhere is the density of $\mu$.
:::

The formula of this section integrates the local times $L^a_t$ against $\mu(da)$. This needs $a \mapsto L^a_t$ to be measurable, while @thm:ltim-tanaka defines each $L^a$ only up to a null set that depends on $a$. The next lemma chooses the versions together. As in the proof of @thm:ltim-tanaka, let
$$ L^{a,n}_t = \int_0^t \rho_n(X_s - a) \, d\langle X \rangle_s . $$
For $K > 0$ let $\Omega_K = \{\lvert X_0 \rvert < K\}$, an event of $\mathcal{F}_0$, and let $T_K$ be the first time that $\lvert X \rvert$, $\langle M \rangle$ or $\lvert A \rvert$ reaches $K$. So $T_K = 0$ off $\Omega_K$, and on $\Omega_K$ the three processes are at most $K$ on $[0, T_K]$.

::: lemma lem:ltim-measurable (Local times measurable in the level)
Let $X$ be a continuous semimartingale. For every $a \in \mathbb{R}$ and $t \ge 0$, $L^{a, k^2}_t \to L^a_t$ almost surely as $k \to \infty$. So $\mathcal{L}^a_t = \liminf_k L^{a, k^2}_t$ is measurable in $(a, \omega)$ for each $t$, increasing in $t$, and $\mathcal{L}^a_t = L^a_t$ almost surely for each $a$ and $t$. Moreover, with $C_K = 3K + \sqrt K$ and $c$ the lower bound of $\rho$ on $[\frac14, \frac34]$,
$$ \mathbb{E}\big[ \mathbf{1}_{\Omega_K} \lvert L^{a,n}_{t \wedge T_K} - L^a_{t \wedge T_K} \rvert \big] \le \frac2n + \Big( \frac{8 C_K}{c n} \Big)^{1/2} + 2 \, \mathbb{E}\Big[ \mathbf{1}_{\Omega_K} \int_0^{t \wedge T_K} \mathbf{1}\{0 < X_r - a < 1/n\} \, d\lvert A \rvert_r \Big] . $$ {#eq:ltim-error}
:::

::: proof
Subtract @eq:ltim-tanaka from @eq:ltim-smooth written for $X - a$. With $H_r = f_n'(X_r - a) - \operatorname{sgn}(X_r - a)$,
$$ L^{a,n}_s - L^a_s = \big[ f_n(X_s - a) - \lvert X_s - a \rvert \big] - \big[ f_n(X_0 - a) - \lvert X_0 - a \rvert \big] - \int_0^s H_r \, dM_r - \int_0^s H_r \, dA_r . $$
The brackets are each at most $1/n$. We have $\lvert H \rvert \le 2$, and $H_r = 0$ unless $0 < X_r - a < 1/n$, by the properties of $f_n'$; this bounds the last term by the last term of @eq:ltim-error.

For the martingale term, first a bound for every level $b$ and every $m$. Since $f_m$ is $1$-Lipschitz, @eq:ltim-smooth gives, on $\Omega_K$ at $s = t \wedge T_K$,
$$ L^{b,m}_s \le \lvert X_s - X_0 \rvert + \Big\lvert \int_0^s f_m'(X - b) \, dM \Big\rvert + \lvert A \rvert_s \le 3K + \Big\lvert \int_0^s f_m'(X - b) \, dM \Big\rvert . $$
Since $\Omega_K \in \mathcal{F}_0$, $\mathbf{1}_{\Omega_K}$ can be moved into the integrand, and the isometry (@cor:itoi-isometry) bounds the mean of the last term on $\Omega_K$ by $(\mathbb{E}[\mathbf{1}_{\Omega_K} \langle M \rangle_{T_K}])^{1/2} \le \sqrt K$. So $\mathbb{E}[\mathbf{1}_{\Omega_K} L^{b,m}_{t \wedge T_K}] \le C_K$. Next, $\rho_{2n} \ge 2nc$ on $[\frac{1}{8n}, \frac{3}{8n}]$, an interval of length $\frac{1}{4n}$. Four shifts of it, by $b_j = \frac{2j - 1}{8n}$ for $j = 0, 1, 2, 3$, cover $(0, 1/n)$, so
$$ \mathbf{1}\{0 < y < 1/n\} \le \frac{1}{2nc} \sum_{j=0}^{3} \rho_{2n}(y - b_j) , \qquad \mathbb{E}\Big[ \mathbf{1}_{\Omega_K} \int_0^{t \wedge T_K} \mathbf{1}\{0 < X_r - a < 1/n\} \, d\langle M \rangle_r \Big] \le \frac{4 C_K}{2nc} . $$
With $H^2 \le 4 \cdot \mathbf{1}\{0 < X - a < 1/n\}$ and the isometry, $\mathbb{E}[\mathbf{1}_{\Omega_K} (\int_0^{t \wedge T_K} H \, dM)^2] \le 8 C_K/(cn)$. The Cauchy-Schwarz inequality gives @eq:ltim-error.

Now let $n = k^2$. By Chebyshev's inequality, the martingale term exceeds $\delta$ on $\Omega_K$ with probability at most $8 C_K/(c \delta^2 k^2)$, which is summable, so by the lemma of Borel and Cantelli it tends to $0$ almost surely on $\Omega_K$. The brackets tend to $0$, and so does the integral against $d\lvert A \rvert$, path by path, by dominated convergence: $\mathbf{1}\{0 < x < 1/n\} \to 0$ for every $x$. So $L^{a,k^2}_t \to L^a_t$ almost surely on $\Omega_K \cap \{T_K > t\}$, and these events increase to $\Omega$ as $K \to \infty$. Finally, $a \mapsto L^{a,n}_t$ is continuous, by dominated convergence, since $\rho_n$ is bounded and continuous. A function continuous in $a$ and measurable in $\omega$ is measurable in $(a, \omega)$, and a $\liminf$ of measurable functions is measurable. Each $L^{a,n}_t$ increases in $t$, and so does $\mathcal{L}^a_t$.
:::

From now on, $L^a_t$ denotes the version $\mathcal{L}^a_t$ of @lem:ltim-measurable, until Section 9.5 replaces it by a continuous one for Brownian motion.

::: theorem thm:ltim-ito-tanaka (The formula of Itô and Tanaka)
Let $f$ be a difference of convex functions, with the left derivative $f'_-$ and the second derivative $\mu$, and let $X$ be a continuous semimartingale. Almost surely, for all $t \ge 0$,
$$ f(X_t) = f(X_0) + \int_0^t f'_-(X_s) \, dX_s + \frac12 \int_{\mathbb{R}} L^a_t \, \mu(da) . $$ {#eq:ltim-ito-tanaka}
:::

We call @eq:ltim-ito-tanaka the **Itô-Tanaka formula**. For $f(x) = \lvert x - b \rvert$ it is Tanaka's formula @eq:ltim-tanaka, since $\mu = 2\delta_b$. For $f \in C^2$ it must agree with Itô's formula, and Section 9.4 draws the consequence.

::: proof
Both sides are linear in $f$, so let $f$ be convex and $\mu \ge 0$. Let $f_n(x) = \int f(x - y) \rho_n(y) \, dy$, a function in $C^\infty$, since its derivatives fall on $\rho_n$. Writing $f(x - y) = f(x_0 - y) + \int_{x_0}^x f'_-(u - y) \, du$ and using Fubini's theorem, $f_n'(x) = \int f'_-(x - y) \rho_n(y) \, dy$. As $n \to \infty$, $f_n(x) \to f(x)$, and $f_n'(x) \to f'_-(x)$, because $\rho_n$ lives on $(0, 1/n)$ and $f'_-$ is left continuous. For $x < x'$, Fubini's theorem gives
$$ \begin{aligned} f_n'(x') - f_n'(x) &= \int \rho_n(y) \, \mu([x - y, x' - y)) \, dy = \int \mu(da) \int_x^{x'} \rho_n(z - a) \, dz \\ &= \int_x^{x'} \Big( \int \rho_n(z - a) \, \mu(da) \Big) dz , \end{aligned} $$
so $f_n''(x) = \int \rho_n(x - a) \, \mu(da)$. Itô's formula for $f_n$ and Fubini's theorem once more give
$$ f_n(X_t) = f_n(X_0) + \int_0^t f_n'(X_s) \, dX_s + \frac12 \int_{\mathbb{R}} L^{a,n}_t \, \mu(da) . $$

Let $n \to \infty$ with $t$ fixed. The left side tends to $f(X_t)$, and $f_n(X_0) \to f(X_0)$. The integrands $f_n'(X_s)$ tend to $f'_-(X_s)$ and are bounded by $h(X^*_s)$, where $X^*_s = \sup_{r \le s} \lvert X_r \rvert$ and $h(r) = \sup \{ \lvert f'_-(u) \rvert : \lvert u \rvert \le r + 1 \}$. This bound is a Borel function of a continuous adapted process, so it is progressive and locally bounded, and @thm:itoi-dominated gives $\int_0^t f_n'(X) \, dX \to \int_0^t f'_-(X) \, dX$ in probability.

For the last term, let $G_K = \Omega_K \cap \{T_K > t\}$ and $I = [-K - 1, K]$. On $G_K$ the path stays in $[-K, K]$ up to $t$, so $L^{a,n}_t = 0$ and $L^a_t = 0$ almost surely for $a \notin I$. For $a \in I$, @eq:ltim-error bounds $\mathbb{E}[\mathbf{1}_{G_K} \lvert L^{a,n}_t - L^a_t \rvert]$. Integrate over $a$ with Fubini's theorem. The last term of @eq:ltim-error becomes $2 \, \mathbb{E}[\mathbf{1}_{\Omega_K} \int_0^{t \wedge T_K} \mu((X_r - 1/n, X_r)) \, d\lvert A \rvert_r]$, and
$$ \mathbb{E}\Big[ \mathbf{1}_{G_K} \int_{\mathbb{R}} \lvert L^{a,n}_t - L^a_t \rvert \, \mu(da) \Big] \le \mu(I) \Big( \frac2n + \Big( \frac{8 C_K}{c n} \Big)^{1/2} \Big) + 2 \, \mathbb{E}\Big[ \mathbf{1}_{\Omega_K} \int_0^{t \wedge T_K} \mu((X_r - \tfrac1n, X_r)) \, d\lvert A \rvert_r \Big] . $$
The intervals $(x - 1/n, x)$ decrease to the empty set, so $\mu((x - 1/n, x)) \to 0$ for every $x$. It is bounded by $\mu(I)$, and $\mathbb{E}[\mathbf{1}_{\Omega_K} \lvert A \rvert_{T_K}] \le K$, so the last term tends to $0$ by dominated convergence. Since $\mathbb{P}(G_K) \to 1$ as $K \to \infty$, $\int L^{a,n}_t \, \mu(da) \to \int L^a_t \, \mu(da)$ in probability.

So @eq:ltim-ito-tanaka holds almost surely at each fixed $t$, and so at all rational $t$ at once. The process $f(X_t) - f(X_0) - \int_0^t f'_-(X_s) \, dX_s$ is continuous in $t$, and $\int L^a_t \, \mu(da)$ is increasing in $t$. An increasing function that agrees with a continuous function at the rational points agrees with it everywhere, so @eq:ltim-ito-tanaka holds for all $t$.
:::

For the function $f(x) = \lvert x \rvert + x^2/2$ of @fig:ltim-convex, the formula gives
$$ f(B_t) = \int_0^t (\operatorname{sgn}(B_s) + B_s) \, dB_s + L^0_t + \frac12 \int_{\mathbb{R}} L^a_t \, da . $$
The atom of $\mu$ produces the local time at $0$. The density part produces $\frac12 \int L^a_t \, da$, which is $t/2$ by the next section: the correction term of Itô's formula for $x^2/2$.

::: check chk:ltim-ito-tanaka
1. Find $f'_-$ and $\mu$ for $f(x) = \max(x, 0)$, and write @eq:ltim-ito-tanaka for it. Which formula of Section 9.2 do you get?
2. For a convex $f$, why is $\int L^a_t \, \mu(da)$ finite almost surely, although $\mu(\mathbb{R})$ may be infinite?
:::
