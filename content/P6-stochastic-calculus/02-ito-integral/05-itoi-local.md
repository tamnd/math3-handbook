---
title: "Local martingales and semimartingales"
---

Brownian motion is not in $\mathbb{H}^2$, and the integrand of $\int_0^t e^{B_s^2} \, dB_s$ is not in $L^2(M)$ for any stopped $M = B^T$ with $T > 1/4$, since $\mathbb{E} e^{2 B_s^2} = \infty$ for $s \ge 1/4$. Stopping removes both limits. This section extends the integral to continuous local martingales and to continuous semimartingales, and proves that left sums converge to it.

Let $M$ be a continuous local martingale with $M_0 = 0$, and let $H$ be progressive with
$$ \int_0^t H_s^2 \, d\langle M \rangle_s < \infty \quad \text{for all } t, \text{ almost surely}. $$ {#eq:itoi-local-condition}
Let $T_n = \inf \{ t : |M_t| \ge n \text{ or } \int_0^t H_s^2 \, d\langle M \rangle_s \ge n \}$. These are stopping times, they increase to $\infty$ by @eq:itoi-local-condition, $M^{T_n}$ is a bounded martingale (@prop:qvs-supermartingale), hence in $\mathbb{H}^2$, and $\lVert H \rVert_{L^2(M^{T_n})}^2 \le n$. For $m > n$, @prop:itoi-stopping (3) gives $(H \cdot M^{T_m})^{T_n} = H \cdot M^{T_n}$. So there is one continuous process $H \cdot M$ with
$$ (H \cdot M)^{T_n} = H \cdot M^{T_n} \quad \text{for all } n . $$ {#eq:itoi-localization}
It is a continuous local martingale with $\langle H \cdot M, N \rangle = \int H \, d\langle M, N \rangle$ for every continuous local martingale $N$, by @eq:itoi-characterization after stopping $N - N_0$ as well (the covariation does not see $N_0$). It is the only such process with the start $0$, and the rules of @prop:itoi-stopping hold for it, by stopping. For $M \in \mathbb{H}^2$ and $H \in L^2(M)$ it agrees with @thm:itoi-integral. A start $M_0 \neq 0$ does not change the integral: $H \cdot M = H \cdot (M - M_0)$.

A progressive process $H$ is locally bounded if $\sup_{s \le t} |H_s| < \infty$ for all $t$, almost surely. Continuous adapted processes are locally bounded, and for them @eq:itoi-local-condition holds for every $M$, since $\int_0^t H^2 \, d\langle M \rangle \le \sup_{s \le t} H_s^2 \, \langle M \rangle_t$. Many books ask instead for stopping times $T_n \uparrow \infty$ with $H \mathbf{1}_{(0, T_n]}$ bounded. That condition implies this one, and the proofs below use only @eq:itoi-local-condition, which holds under both.

::: definition def:itoi-semimartingale-integral (The integral against a semimartingale)
Let $X = X_0 + M + A$ be a continuous semimartingale (@def:qvs-semimartingale), and let $H$ be locally bounded and progressive. The integral of $H$ against $X$ is
$$ (H \cdot X)_t = \int_0^t H_s \, dX_s = (H \cdot M)_t + \int_0^t H_s \, dA_s , $$ {#eq:itoi-semimartingale-integral}
where the last integral is the Stieltjes integral path by path (@prop:qvs-stieltjes-pathwise), an adapted process of finite variation by @prop:qvs-continuous-progressive, part 2.
:::

By @prop:qvs-unique-decomposition the parts $M$ and $A$ are unique, so $H \cdot X$ is well defined. It is a continuous semimartingale with the martingale part $H \cdot M$ and the part of finite variation $\int H \, dA$. Associativity @eq:itoi-associativity holds in this form: $K \cdot (H \cdot X) = (KH) \cdot X$ for locally bounded $H$ and $K$, by the local case and the same rule for Stieltjes integrals.

::: theorem thm:itoi-dominated (Dominated convergence for stochastic integrals)
Let $X$ be a continuous semimartingale, and let $H^n$ and $H$ be progressive with $H^n_s(\omega) \to H_s(\omega)$ for all $s$ and $\omega$. If $|H^n| \le K$ for all $n$, with $K$ locally bounded and progressive, then for every $t$
$$ \sup_{s \le t} |(H^n \cdot X)_s - (H \cdot X)_s| \to 0 \quad \text{in probability}. $$
:::

::: proof
Let $X = X_0 + M + A$ and $D^n = H^n - H$, so $|D^n| \le 2K$ and $D^n \to 0$. For the part $A$, $\sup_{s \le t} |\int_0^s D^n \, dA| \le \int_0^t |D^n| \, d|A|$, which tends to $0$ for almost every $\omega$ by dominated convergence (@thm:mct-dominated) for the finite measure $d|A|$ on $[0, t]$ and the bound $2 \sup_{s \le t} K_s$.

For the part $M$, let $T_p = \inf \{ s : |M_s| \ge p \text{ or } \int_0^s K_r^2 \, d\langle M \rangle_r \ge p \}$. Then $M^{T_p} \in \mathbb{H}^2$, and by @eq:itoi-localization, Doob's inequality (@prop:ctm-doob) and the isometry,
$$ \mathbb{E} \sup_{s \le t} |(D^n \cdot M)_{s \wedge T_p}|^2 \le 4 \, \mathbb{E} \int_0^{t \wedge T_p} (D^n_s)^2 \, d\langle M \rangle_s . $$
The integrand on the right tends to $0$ and is at most $4 K^2$, and $\mathbb{E} \int_0^{T_p} 4 K^2 \, d\langle M \rangle \le 4p$, so the right side tends to $0$ by dominated convergence for the measure $\mu_M$. Hence for $\varepsilon > 0$
$$ \limsup_n \mathbb{P}\Bigl( \sup_{s \le t} |(D^n \cdot M)_s| > \varepsilon \Bigr) \le \mathbb{P}(T_p < t) , $$
and $\mathbb{P}(T_p < t) \to 0$ as $p \to \infty$.
:::

::: proposition prop:itoi-riemann (Left sums converge)
Let $X$ be a continuous semimartingale and $H$ a continuous adapted process. For partitions $0 = t_0 < \dots < t_n = t$ of $[0, t]$ whose mesh tends to $0$,
$$ \sup_{s \le t} \Bigl| \sum_{k=0}^{n-1} H_{t_k} (X_{t_{k+1} \wedge s} - X_{t_k \wedge s}) - \int_0^s H_r \, dX_r \Bigr| \to 0 \quad \text{in probability}. $$
:::

::: proof
Let $H^n = \sum_k H_{t_k} \mathbf{1}_{(t_k, t_{k+1}]}$ on $(0, t]$ and $H^n = H$ elsewhere. By the continuity of $H$, $H^n \to H$ at every point, and $|H^n_s| \le K_s = \sup_{r \le s} |H_r|$, a continuous adapted process. So @thm:itoi-dominated gives $H^n \cdot X \to H \cdot X$ uniformly on $[0, t]$ in probability, and it remains to show that $(H^n \cdot X)_s$ is the sum in the statement for $s \le t$. For the part $A$ this is the Stieltjes integral of a step function. For the part $M$ let $\rho_p = \inf \{ r : |H_r| \ge p \}$, and let $E = \sum_k \xi_k \mathbf{1}_{(t_k, t_{k+1}]}$ with $\xi_k = H_{t_k} \mathbf{1}_{\{\rho_p > t_k\}}$. This is an elementary process, since $|\xi_k| \le p$ and $\xi_k$ is $\mathcal{F}_{t_k}$-measurable. On $(0, t]$, $H^n \mathbf{1}_{[0, \rho_p]} = E \mathbf{1}_{[0, \rho_p]}$, because $s \in (t_k, t_{k+1}]$ and $s \le \rho_p$ give $\rho_p > t_k$. The two sides differ at most at $s = 0$, which has $\mu_M$-measure $0$. So @prop:itoi-stopping (3) with $\tau = t \wedge \rho_p$, in the local form of @eq:itoi-localization, gives
$$ (H^n \cdot M)^\tau = (H^n \mathbf{1}_{[0, \tau]}) \cdot M = (E \mathbf{1}_{[0, \tau]}) \cdot M = (E \cdot M)^\tau . $$
By @cor:itoi-isometry, $E \cdot M$ is the sum @eq:itoi-elementary-integral. On the event $\{\rho_p > t\}$, $\tau = t$ and $\xi_k = H_{t_k}$ for all $k$, so $H^n \cdot M$ equals the sum in the statement on $[0, t]$. These events increase to $\Omega$ as $p \to \infty$.
:::

The convergence is in probability. Along the dyadic partitions of $[0, 1]$ the left sums of $\int B \, dB$ converge almost surely (@ex:bpth-stieltjes and @exr:itoi-dyadic-as), but for general partitions with mesh tending to $0$ they need not. @fig:itoi-riemann-error shows the rate in mean square.

::: figure fig:itoi-riemann-error {fig=p6-itoi-riemann-error width=0.62}
The mean square error of the left sum for $\int_0^1 B \, dB$ with $n$ equal steps, from $20000$ paths for each $n$ (dots), and the exact value $1/(2n)$ (line), on logarithmic axes.
:::

::: example ex:itoi-bdb (The integral of $B$ against $B$)
By @prop:itoi-riemann with left sums, and the identity @eq:itoi-left-identity of Section 2.1,
$$ \int_0^t B_s \, dB_s = \frac{B_t^2 - t}{2} . $$ {#eq:itoi-bdb}
The error of the left sum with $n$ equal steps is $(t - \sum_k \Delta_k^2)/2$, whose mean square is $\frac14 \cdot n \cdot 2 (t/n)^2 = t^2/(2n)$, because the $\Delta_k^2$ are independent with variance $2 (t/n)^2$.
:::

The same computation works for every continuous semimartingale $X = X_0 + M + A$. The identity @eq:itoi-left-identity holds with $X$ in the place of $B$ and $X_t^2 - X_0^2$ in the place of $B_t^2$. The left sums tend to $\int_0^t X \, dX$ by @prop:itoi-riemann, and the sums of the squared increments tend to $\langle X \rangle_t = \langle M \rangle_t$ in probability by @thm:qvs-semimartingale-bracket. So
$$ X_t^2 = X_0^2 + 2 \int_0^t X_s \, dX_s + \langle X \rangle_t . $$ {#eq:itoi-square}
For the Brownian motion with drift $X_t = B_t + \mu t$, this gives $\int_0^t X \, dX = (X_t^2 - t)/2$, the same correction as for $B$. For $X$ of finite variation, $\langle X \rangle = 0$, and @eq:itoi-square is the rule $d(X^2) = 2 X \, dX$ of ordinary calculus. For a continuous local martingale $M$ with $M_0 = 0$, it shows that $M^2 - \langle M \rangle = 2 \int M \, dM$, a local martingale, as @thm:qvs-bracket requires. Chapter 3 extends @eq:itoi-square from $x^2$ to every function in $C^2$, and the result is Itô's formula.

::: check chk:itoi-local
1. Is $\int_0^t e^{B_s^2} \, dB_s$ defined as a local martingale for all $t$?
2. Write $\int_0^t s \, dX_s$ for $X_t = B_t + 3t$ as a martingale plus a process of finite variation.
:::
