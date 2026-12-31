---
title: Scaling and other symmetries
---

Cut a Brownian path to the window $[0, \frac1{16}]$, stretch time by $16$ and space by $\sqrt{16} = 4$. @fig:brown-scaling does this from numpy seed $4$. The stretched piece looks like a new Brownian path on $[0, 1]$: no feature tells which panel is the zoom.

::: figure fig:brown-scaling {fig=p3-brown-scaling width=1.0 panels=2}
Brownian scaling, from numpy seed $4$. (a) A path $B$ on $[0, 1]$ from Lévy's construction at level $16$, drawn at the mesh $2^{-10}$, with the window $[0, \frac1{16}]$ shaded. (b) The rescaled copy $4 B_{t/16}$ on $[0, 1]$. Both drawn paths have sums of squared increments within $0.15$ of $1$, as @sec:brown-paths predicts for any Brownian path on $[0, 1]$.
:::

The first tool is a law of large numbers for $B_t$, with a bound on the maximum of the path that we use again later.

::: proposition prop:brown-lln (Law of large numbers)
Let $B$ be a Brownian motion. Then for each $T > 0$,
$$ \mathbb{E}\Big[\sup_{s \le T} B_s^2\Big] \le 4T , $$ {#eq:brown-doob}
and $B_t / t \to 0$ almost surely as $t \to \infty$.
:::

::: proof
Fix $j$. The values $B(kT 2^{-j})$, $k = 0, \ldots, 2^j$, form a martingale, since their increments are independent with the mean $0$. Doob's $L^2$ inequality (@thm:mart-doob-lp with $p = 2$) gives $\mathbb{E}\big[\max_k B(kT 2^{-j})^2\big] \le 4 \, \mathbb{E}[B_T^2] = 4T$. As $j$ grows the maximum increases, and by continuity of the paths its limit is $\sup_{s \le T} B_s^2$. Monotone convergence (N6, @thm:mct-monotone) gives @eq:brown-doob.

The increments $B_n - B_{n-1}$ are independent $N(0, 1)$, so $B_n / n \to 0$ almost surely by the strong law (@thm:slaw-kolmogorov). Let $R_n = \sup_{0 \le s \le 1} \lvert B_{n+s} - B_n \rvert$. The process $(B_{n+s} - B_n)_{s \ge 0}$ has independent increments with the laws $N(0, \cdot)$, so it is a Brownian motion by @prop:brown-increments. By @eq:brown-doob, $\mathbb{E} R_n^2 \le 4$. For $\varepsilon > 0$ Chebyshev's inequality gives $\mathbb{P}(R_n > \varepsilon n) \le 4 / (\varepsilon^2 n^2)$, and these numbers have a finite sum. By Borel and Cantelli, $R_n / n \to 0$ almost surely. For $n \le t < n + 1$,
$$ \Big\lvert \frac{B_t}{t} \Big\rvert \le \frac{\lvert B_n \rvert + R_n}{n} \to 0 . $$
:::

::: lean prop:brown-lln
:::

## The invariance theorem

::: theorem thm:brown-invariance (Invariance of Brownian motion)
Let $B$ be a Brownian motion. Then each of the following is a Brownian motion.

1. Symmetry: $(-B_t)_{t \ge 0}$.
2. Scaling: $(c^{-1/2} B_{ct})_{t \ge 0}$ for each $c > 0$.
3. Shift: $(B_{s+t} - B_s)_{t \ge 0}$ for each $s \ge 0$. It is independent of $\mathcal{F}_s = \sigma(B_u : u \le s)$.
4. Time inversion: $X_0 = 0$ and $X_t = t B_{1/t}$ for $t > 0$.
:::

::: proof
In each case the new family is a linear image of $B$ at finitely many times, so it is a Gaussian process with the mean $0$. We check the covariances and the paths.

1. The covariance is unchanged, and the paths are continuous.
2. $c^{-1} \min(cs, ct) = \min(s, t)$, and the paths are continuous.
3. $\min(s + t, s + u) - s - s + s = \min(t, u)$, and the paths are continuous. For $u \le s$ and $t \ge 0$, $\operatorname{Cov}(B_u, B_{s+t} - B_s) = u - u = 0$. So for $u_1, \ldots, u_m \le s$ and $t_1, \ldots, t_l$, the vectors $(B_{u_i})$ and $(B_{s + t_j} - B_s)$ are independent by @prop:lind-uncorrelated-independent. The events of such finite families form π-systems that generate $\mathcal{F}_s$ and the σ-algebra of the shifted process. @thm:indep-pi-system gives the independence.
4. For $s, t > 0$, $st \min(1/s, 1/t) = st / \max(s, t) = \min(s, t)$. The path is continuous for $t > 0$. At $0$, put $u = 1/t$: then $X_t = B_u / u \to 0$ as $t \to 0$, almost surely, by @prop:brown-lln.
:::

::: lean thm:brown-invariance
:::

Part 2 is **Brownian scaling**, the fact behind @fig:brown-scaling. It turns questions about long times into questions on $[0, 1]$. For instance, let $M_t = \max_{s \le t} B_s$. Then $M_t = \sqrt{t} \max_{s \le 1} t^{-1/2} B_{ts}$, and the last maximum is that of a Brownian motion on $[0, 1]$. So
$$ \mathbb{P}(M_t \ge a) = \mathbb{P}\big(M_1 \ge a / \sqrt{t}\big) . $$ {#eq:brown-max-scaling}
In the same way, the time $\tau_a = \inf\{t : B_t = a\}$ of the first visit to $a > 0$ has the law of $a^2 \tau_1$. A level twice as far takes four times as long.

Part 3 says that the path starts afresh at each fixed time $s$. This is the weak Markov property, and Mathlib has it as `IsPreBrownianReal.indepFun_shift`. The strong Markov property, at stopping times, needs more work and belongs to P4.

Time inversion moves the behaviour of $B$ near $t = 0$ to its behaviour near $t = \infty$, and back. Questions about small times then have a zero-one answer.

::: proposition prop:brown-blumenthal (Blumenthal's zero-one law)
Let $\mathcal{F}_{0+} = \bigcap_{t > 0} \sigma(B_s : s \le t)$. Each event in $\mathcal{F}_{0+}$ has the probability $0$ or $1$.
:::

::: lean prop:brown-blumenthal
:::

We do not prove this here. The proof uses the Markov property at the time $0+$ and is in P4 [@morters2010, Theorem 2.7]. Compare it with Kolmogorov's zero-one law (@thm:indep-kolmogorov-01), which concerns independent variables.

Here is one use. Let $\tau = \inf\{t > 0 : B_t > 0\}$. For each $t > 0$, $\mathbb{P}(\tau \le t) \ge \mathbb{P}(B_t > 0) = \frac12$. So $\mathbb{P}(\tau = 0) = \lim_n \mathbb{P}(\tau \le 1/n) \ge \frac12$. The event $\{\tau = 0\}$ lies in $\mathcal{F}_{0+}$, so its probability is $1$. By symmetry the path is also negative at times arbitrarily close to $0$. Between a positive and a negative value the path has a zero, so almost surely $B$ has infinitely many zeros in each interval $(0, \varepsilon)$.

::: check chk:brown-invariance
1. Find the law of $2 B_{t/4}$, and the law of $B_{9} - B_{5}$.
2. Use @eq:brown-max-scaling to compare $\mathbb{P}(M_4 \ge 2)$ with $\mathbb{P}(M_1 \ge 1)$.
3. Is $(B_{2t} - B_t)_{t \ge 0}$ a Brownian motion? Find $\operatorname{Var}(B_{2t} - B_t)$ and its covariance at $s$ and $t$.
:::
