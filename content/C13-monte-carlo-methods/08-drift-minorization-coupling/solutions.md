---
title: Solutions
---

## Check yourself

::: answer chk:drmc-opening

1. First, binning loses information: the binned distance is at most $d_{TV}(P^n(x_0, \cdot), \pi)$, so the statistic is biased down. Second, $\hat p_j$ is random, and $\mathbb{E}|\hat p_j - \frac{1}{20}| \ge |\mathbb{E}\hat p_j - \frac{1}{20}|$, so the noise biases it up. This is the floor $0.0173$ of the text.
2. $\pi(|x| > 403) = (2/\pi)\arctan(1/403) = 0.0016$, and $\hat d_{400} = 0.032$. The bound of the text is of the right order of magnitude but smaller: it counts only the mass that the chains cannot reach yet.
3. One bin has $\hat p_j = 1$ and the other $19$ bins have $\hat p_j = 0$. So $\hat d_0 = \frac12 \bigl( (1 - \frac{1}{20}) + 19 \cdot \frac{1}{20} \bigr) = \frac12 (0.95 + 0.95) = 0.95$.
:::

::: answer chk:drmc-drift

1. $\pi(V) = 1 + \mathbb{E}Z^2 = 2$, and $K/(1 - \gamma) = 2(1 - \rho^2)/(1 - \rho^2) = 2$. The bound $\pi(V) \le K/(1 - \gamma)$ of @prop:drmc-invariant-exists holds with equality, since the drift holds with equality.
2. $d_\beta(1, 2) = 2 + 0 + 3 = 5$, and $[\varphi]_\beta = |\varphi(2) - \varphi(1)|/d_\beta(1, 2) = 1/5$.
3. The proof replaces $\varphi$ by $\varphi + c$, and $\mu_1(c) - \mu_2(c) = c(\mu_1(E) - \mu_2(E))$ is $0$ only if the two masses agree. For measures of different masses the constants $\varphi = c$ have $[\varphi]_\beta = 0$, so the supremum in Part 3 is infinite.
:::

::: answer chk:drmc-harris

1. $\gamma_0 = \frac12 + \frac{2}{8} = \frac34$ and $\beta = \varepsilon_0/K = \frac14$. Then $1 - \varepsilon + \varepsilon_0 = \frac34$ and $(2 + \beta\gamma_0 R)/(2 + \beta R) = (2 + \frac32)/(2 + 2) = \frac78$, so $\bar\alpha = \frac78$.
2. Only in the constants: it gives $2K/R < 1 - \gamma$, so $\gamma_0 < 1$ and the bound $f(R) < 1$ in Case A. Case B uses only $x, y \in C$.
3. The uniqueness step applies the contraction to $\pi$ and $\pi'$, and this needs both in $\mathcal{P}_V$. Then $\rho_\beta(\pi, \pi')$ is finite, and $\rho \le \bar\alpha\rho$ forces $\rho = 0$. For $\rho = \infty$ the inequality says nothing.
:::

::: answer chk:drmc-countable

1. $\lambda = 2\sqrt{0.3 \cdot 0.7} = 2\sqrt{0.21} = 0.9165$. With $z^2 = q/p = 7/3$, $V(4) = z^4 = 49/9 = 5.44 \le 6.79$, and $V(5) = z^5 = 5.44 \cdot 1.5275 = 8.32 > 6.79$.
2. The number $N = N_0 + \max_{z \in F} k_z$ and the minimum $\theta$ of $P^n(z, y_0)$ over $z \in F$ and $N \le n \le N + k$ are taken over $F$. For an infinite $F$, $N$ can be infinite and $\theta$ can be $0$.
3. Let $\pi$ be an invariant probability for $p = q = 1/2$. The equation at $0$ reads $\pi(0) = q\pi(0) + q\pi(1)$, so $p\pi(0) = q\pi(1)$. The equation at $x \ge 1$ then gives $p\pi(x) = q\pi(x + 1)$ by induction, so $\pi$ is constant, and no constant has the mass $1$. So the walk is not positive recurrent. A geometric drift toward a finite set with $V \ge 1$ would make it positive recurrent by @prop:drmc-countable-geometric.
:::

::: answer chk:drmc-mh-geometric

1. With $g = \frac12$ on $[-1, 1]$ and $s = a/2$, $r(\frac12) = 1 - \frac12 \int_0^1 (1 - e^{-z/2})^2 \, dz = 1 - \frac12 (-2 + 4e^{-1/2} - e^{-1}) = 2 - 2e^{-1/2} + \frac12 e^{-1} = 0.970878$.
2. A step from $x$ lands in $[x - b, x + b]$. For $x \ge x_0 + b$ this interval lies in $[x_0, \infty)$, where @eq:drmc-exp-tails holds. So each inward move is accepted, each outward move by $z$ is accepted with the probability at most $e^{-az}$, and $V(x \pm z) = e^{s(x \pm z)}$. For $x_0 \le x < x_0 + b$ an inward step can leave the region of the tail condition.
3. The bound is $2^{-n}$, and $2^{-n} < 10^{-6}$ exactly when $n \ge 20$, since $2^{20} = 1048576$.
:::

::: answer chk:drmc-poisson

1. $Pg(x) = (\rho^2 x^2 + s^2 - 1)/(1 - \rho^2) = \rho^2 (x^2 - 1)/(1 - \rho^2)$, so $g - Pg = x^2 - 1 = f - \pi(f)$.
2. Part 4 integrates $g^2$ and $\bar f g$ against $\pi$. These are bounded by a multiple of $1 + V^{2\theta}$, and $\pi(V) < \infty$ controls this only for $2\theta \le 1$.
3. The proof applies @cor:drmc-m-step to $W = V^\theta$, which needs the level set $\{W \le R_W\} = \{V \le R_W^{1/\theta}\}$ to be small. The height $R_W^{1/\theta}$ depends on $\theta$, $\gamma$ and $K$, so one fixed small level set is not enough.
:::

::: answer chk:drmc-martingale-clt

1. Yes. $\mathbb{E}[\xi_k \mid \mathcal{F}_{k-1}] = \varepsilon_{k-1} \mathbb{E}\varepsilon_k = 0$, and $v_k = \varepsilon_{k-1}^2 \mathbb{E}\varepsilon_k^2 = 1$. So the theorem applies with $\sigma^2 = 1$, although the $\xi_k$ are not independent.
2. The indicator must be $\mathcal{F}_{k-1}$-measurable, so that part 4 of @thm:cexp-properties takes it out and $\tilde X_k$ stays a martingale difference. $V_k$ is $\mathcal{F}_{k-1}$-measurable, but $V_{k+1}$ and $S_k$ are only $\mathcal{F}_k$-measurable.
3. $h(1) = e(1 - 1) - 1 = -1$, so $|h(1)| = 1 \le e/2 = 1.359$.
:::

::: answer chk:drmc-chain-clt

1. $\sigma^2_\infty = (1 + \rho)/(1 - \rho) = 0.5/1.5 = 1/3$. Negative correlations make the average more accurate than an average of independent draws.
2. The difference $\xi_k$ pairs $g(X_k)$ with $Pg(X_{k-1})$. The sum of $g(X_k) - Pg(X_k)$ for $0 \le k \le n - 1$ contains $Pg(X_{n-1})$, which pairs with $g(X_n)$ in $\xi_n$. So $g(X_n)$ is added and subtracted, and it stays in the boundary term.
3. Every step uses $\mathbb{E}_\mu V(X_k) \le B$. Without it, $g(X_k)$ need not be integrable, so Step 1 fails first; the bounds of Steps 2 to 4 also fail. The theorem itself can still hold, but this proof does not show it.
:::

::: answer chk:drmc-batch-means

1. $\gamma_k = 0.5^k$, so $\sigma^2_\infty = 1.5/0.5 = 3$, $\Gamma = -2 \cdot 0.5/0.25 = -4$, and the effective sample size is $10^4/3 = 3333$.
2. The variance of $\sqrt b \, \bar Y_j$ is $\gamma_0 + 2\sum_{k < b} (1 - k/b)\gamma_k$. For positive $\gamma_k$ this is smaller than $\sigma^2_\infty$, since the weights $1 - k/b$ are below $1$ and the terms with $k \ge b$ are missing.
3. The second term decays only if $\alpha^{-(1-r)} A^r < 1$. Here $\alpha^{-1} < 1$ but $A > 1$, so this needs $r < \log\alpha / \log(\alpha A)$. A larger $r$ helps the first term, so $r$ is a compromise.
:::

## Exercises

::: solution exr:drmc-ar1-quartic
With $\mathbb{E}Z^2 = 1$, $\mathbb{E}Z^4 = 3$ and the odd moments $0$,
$$ PV(x) = 1 + \mathbb{E}(\rho x + sZ)^4 = 1 + \rho^4 x^4 + 6\rho^2 s^2 x^2 + 3s^4 . $$
For $A > 0$, $Cx^2 \le Ax^4 + C^2/(4A)$. With $C = 6\rho^2 s^2$ and $A = (1 - \rho^4)/2$ this gives $6\rho^2 s^2 x^2 \le \frac{1 - \rho^4}{2} x^4 + \frac{18\rho^4 s^4}{1 - \rho^4}$. So $PV(x) \le \gamma x^4 + K \le \gamma V(x) + K$ with the stated $\gamma$ and $K$.
:::

::: solution exr:drmc-ar1-square
Write $X_k = \rho^k X_0 + N_k$, where $N_k$ is $\mathcal{N}(0, 1 - \rho^{2k})$ and independent of $X_0$. Then $X_k^2 = \rho^{2k} X_0^2 + 2\rho^k X_0 N_k + N_k^2$, and
$$ \operatorname{Cov}(X_0^2, X_k^2) = \rho^{2k} \operatorname{Var}(X_0^2) + 2\rho^k \mathbb{E}[X_0^3] \mathbb{E}[N_k] = 2\rho^{2k} . $$
So $\sigma^2_\infty(f) = 2 + 4\sum_{k \ge 1} \rho^{2k} = 2(1 + \rho^2)/(1 - \rho^2)$. For the check, $Pg = \rho^2 g$, so $g^2 - (Pg)^2 = (1 - \rho^4) g^2$ and $\pi(g^2) = \pi((x^2 - 1)^2)/(1 - \rho^2)^2 = 2/(1 - \rho^2)^2$. The product is $2(1 + \rho^2)/(1 - \rho^2)$.
:::

::: solution exr:drmc-independence-normal
$w(x) = \dfrac{(2\pi)^{-1/2} e^{-x^2/2}}{(4\pi)^{-1/2} e^{-x^2/4}} = \sqrt2 \, e^{-x^2/4}$, so $M = \sqrt2$ at $x = 0$, and $d_{TV}(\mu P^n, \pi) \le (1 - 1/\sqrt2)^n = 0.2929^n$. For $q = \mathcal{N}(0, 1/2)$, $w(x) = 2^{-1/2} e^{x^2/2}$ is not bounded. Then $q/\pi$ has the essential infimum $0$, and the chain is not even geometrically ergodic [@mengersentweedie1996, Theorem 2.1].
:::

::: solution exr:drmc-jensen
(a) For $u + v > 0$ let $t = u/(u + v) \in [0, 1]$. Then $t^\theta + (1 - t)^\theta \ge t + (1 - t) = 1$, and multiplying by $(u + v)^\theta$ gives the claim. (b) The map $y \mapsto y^\theta$ is concave on $[0, \infty)$, and Jensen's inequality for the probability $P(x, \cdot)$ gives $PV^\theta(x) \le (PV(x))^\theta$. Then $(PV)^\theta \le (\gamma V + K)^\theta \le \gamma^\theta V^\theta + K^\theta$ by (a). (c) $PV^{1/2}(0) = \mathbb{E}(1 + s^2 Z^2)^{1/2}$ and $(PV(0))^{1/2} = (1 + s^2)^{1/2}$. Jensen's inequality is strict, since the square root is strictly concave and $1 + s^2 Z^2$ is not constant for $s > 0$.
:::

::: solution exr:drmc-doeblin-case
(a) $PV = 1 = \gamma + (1 - \gamma)$. Also $\|\varphi\|_\beta = \sup|\varphi|/(1 + \beta)$, so $\rho_\beta$ is $(1 + \beta)$ times the supremum of $|\mu_1(\psi) - \mu_2(\psi)|$ over $|\psi| \le 1$, which is $2d_{TV}$ by @eq:drmc-tv-functions.

(b) Here $2K/(1 - \gamma) = 2$, and for $R > 2$ the level set is $E$, which is $(1, \varepsilon, \nu)$-small. Let $\eta > 0$, and take $\varepsilon_0 < \min(\eta, \varepsilon)$ and $\gamma = \eta/2$. Then $\beta = \varepsilon_0/(1 - \gamma)$ is fixed, and as $R \to \infty$,
$$ \frac{2 + \beta\gamma_0 R}{2 + \beta R} = \frac{2 + 2\beta(1 - \gamma) + \beta\gamma R}{2 + \beta R} \to \gamma = \frac{\eta}{2} . $$
For large $R$ this term is below $\eta$, so $\bar\alpha \le \max(1 - \varepsilon + \eta, \eta) \le 1 - \varepsilon + \eta$. By (a) the contraction is a contraction in $d_{TV}$, and it gives $d_{TV}(\mu P^n, \pi) \le \bar\alpha^n d_{TV}(\mu, \pi)$. So Harris's theorem gives every rate above the rate $1 - \varepsilon$ of @thm:gssc-doeblin, but not that rate.
:::

::: solution exr:drmc-periodic
(a) For each $m$, $P^m(0, \cdot)$ and $P^m(1, \cdot)$ are point masses at two different points. If both were $\ge \varepsilon\nu$, then $\nu$ would give the mass $0$ to each point, which is impossible for a probability. (b) $V(1) = PV(0) \le \gamma V(0) + K$ and $V(0) = PV(1) \le \gamma V(1) + K$. So $V(1) \le \gamma^2 V(1) + (1 + \gamma)K$, that is, $V(1) \le K/(1 - \gamma)$; the same holds for $V(0)$. Every level set at a height $R > 2K/(1 - \gamma)$ is therefore $E$, which is not small by (a).
:::

::: solution exr:drmc-variance-formula
By Part 1 of @prop:drmc-poisson-solution, $|\bar f|$ and $|g|$ are at most a constant times $1 + V^\theta$. So $g^2$, $\bar f g$ and $\bar f^2$ are at most a constant times $1 + V^{2\theta} \le 2 + V$, and they are $\pi$-integrable, since $\pi(V) \le K/(1 - \gamma)$. The equation gives $Pg = g - \bar f$, so $(Pg)^2 = g^2 - 2\bar f g + \bar f^2$, and $\pi(g^2 - (Pg)^2) = 2\pi(\bar f g) - \pi(\bar f^2)$. For the series, $|\bar f \sum_{n \le N} P^n\bar f| \le |\bar f| \sum_n |P^n \bar f|$, which is at most a constant times $(1 + V^\theta)^2$ by Part 1. Dominated convergence gives $\pi(\bar f g) = \sum_{n \ge 0} \pi(\bar f P^n \bar f)$. Then $2\pi(\bar f g) - \pi(\bar f^2) = \pi(\bar f^2) + 2\sum_{n \ge 1} \pi(\bar f P^n \bar f)$.
:::

::: solution exr:drmc-two-state
The invariant law is $\pi = (q, p)/(p + q)$, so $\bar f(0) = -p/(p + q)$ and $\bar f(1) = q/(p + q)$. Then
$$ P\bar f(0) = (1 - p)\bar f(0) + p\bar f(1) = \frac{-p(1 - p) + pq}{p + q} = (1 - p - q)\bar f(0) , $$
and in the same way $P\bar f(1) = (1 - p - q)\bar f(1)$. Let $\lambda = 1 - p - q$, with $|\lambda| < 1$. Then $P^n\bar f = \lambda^n \bar f$, so $g = \sum_n \lambda^n \bar f = \bar f/(p + q)$, and $\pi(g) = 0$. Every other solution differs from $g$ by a constant, since $(g_1 - g_2) = P(g_1 - g_2)$ and $P^n(g_1 - g_2) \to \pi(g_1 - g_2)$. By @eq:drmc-variance-series,
$$ \sigma^2_\infty(f) = \pi(\bar f^2)\Bigl( 1 + 2\sum_{n \ge 1} \lambda^n \Bigr) = \operatorname{Var}_\pi f \cdot \frac{1 + \lambda}{1 - \lambda} = \operatorname{Var}_\pi f \cdot \frac{2 - p - q}{p + q} . $$
For $p = 0.2$ and $q = 0.3$: $\pi = (0.6, 0.4)$, $g(0) = -0.8$, $g(1) = 1.2$, $\operatorname{Var}_\pi f = 0.24$ and $\sigma^2_\infty(f) = 0.72$.
:::

::: solution exr:drmc-independent-clt
Let $\mathcal{F}_k = \sigma(\xi_1, \ldots, \xi_k)$. Since $\xi_k$ is independent of $\mathcal{F}_{k-1}$, $\mathbb{E}[\xi_k \mid \mathcal{F}_{k-1}] = \mathbb{E}\xi_k = 0$ and $v_k = \mathbb{E}\xi_k^2$. Condition 1 of @thm:drmc-martingale-clt is the hypothesis on the averages of $\mathbb{E}\xi_k^2$, and the conditional Lindeberg sums are the given deterministic sums. The theorem gives the limit $\mathcal{N}(0, \sigma^2)$. @thm:lind-lindeberg-feller gives the same result for the array $\xi_k/\sqrt n$, $k \le n$, whose variances sum to $\frac1n\sum_{k \le n}\mathbb{E}\xi_k^2 \to \sigma^2$.
:::

::: solution exr:drmc-random-variance
$Z$ is $\mathcal{F}_{k-1}$-measurable and bounded, and $\varepsilon_k$ is independent of $\mathcal{F}_{k-1}$. So $\mathbb{E}[\xi_k \mid \mathcal{F}_{k-1}] = Z\mathbb{E}\varepsilon_k = 0$ and $v_k = Z^2$. Since $|\xi_k| \le 2$, the Lindeberg sums are $0$ once $\varepsilon\sqrt n \ge 2$. But $\frac1n\sum_{k \le n} v_k = Z^2$ is not a constant. Let $T_n = n^{-1/2}\sum_{k \le n}\varepsilon_k$, which is independent of $Z$ and tends in law to $\mathcal{N}(0, 1)$. Then
$$ \mathbb{E} e^{itZT_n} = \tfrac12 \mathbb{E}e^{itT_n} + \tfrac12 \mathbb{E}e^{2itT_n} \to \tfrac12 e^{-t^2/2} + \tfrac12 e^{-2t^2} , $$
the characteristic function of the mixture $\frac12\mathcal{N}(0, 1) + \frac12\mathcal{N}(0, 4)$. Its variance is $5/2$ and its fourth moment is $\frac12 \cdot 3 + \frac12 \cdot 48 = 25.5$. A normal law with the variance $5/2$ has the fourth moment $3 \cdot 25/4 = 18.75$, so the limit is not normal.
:::

::: solution exr:drmc-laplace
For $0 \le u \le v$, $\log\pi(v) - \log\pi(u) = -(v - u)$, and the case $v \le u \le 0$ is symmetric; so $a = 1$ and $x_0 = 0$. The step density is $g = \frac12$ on $[-1, 1]$, so $b = \delta = 1$ and $c = \frac12$. With $s = \frac12$,
$$ r(\tfrac12) = 1 - \frac12\int_0^1 (1 - e^{-z/2})^2 \, dz = 2 - 2e^{-1/2} + \tfrac12 e^{-1} = 0.970878 , $$
the same value as for the normal target in @sec:drmc-mh-geometric, and $K = e^{s(x_0 + 2b)} = e$. For $\pi \propto e^{-|x|^{1/2}}$, $\log\pi(v) - \log\pi(u) = -(v - u)/(\sqrt v + \sqrt u)$ for $0 \le u < v$. For large $u$ this is above $-a(v - u)$ for every fixed $a > 0$, so @eq:drmc-exp-tails fails. In fact $\int e^{s|x|} \pi(dx) = \infty$ for every $s > 0$, so the chain is not geometrically ergodic [@mengersentweedie1996, Theorem 3.3].
:::

::: solution exr:drmc-batch-compute
Differentiate $\sum_{k \ge 0} \rho^k = 1/(1 - \rho)$ to get $\sum_{k \ge 1} k\rho^{k-1} = 1/(1 - \rho)^2$; so $\sum_{k \ge 1} k\rho^k = \rho/(1 - \rho)^2$ and $\Gamma = -2\rho/(1 - \rho)^2$. The functions `AR1Path` and `BatchVar` in `examples/C13/drift` do the runs. For $\rho = 0.5$, $\sigma^2_\infty = 3$ and $\Gamma = -4$, so the bias is below $0.04$ for $b \ge 100$. For $\rho = 0.99$, $\sigma^2_\infty = 199$ and $\Gamma = -19800$. The bias is about $-20$ at $b = 1000$, a tenth of the value, and about $-2$ at $b = 10^4$, where the relative standard deviation $\sqrt{2b/n}$ is already $0.14$. The correlations last about $1/(1 - \rho)$ steps, and a batch must be much longer than that. For $\rho = 0.99$ a run of $10^6$ steps is too short for a good estimate.
:::

::: solution exr:drmc-independence-no-gap
(a) $w(x) = e^x/2$. The probability of a move from $x$ is $\int q(y)\min(1, w(y)/w(x)) \, dy \le \int q(y) w(y) \, dy / w(x) = \int \pi(y) \, dy / w(x) = 1/w(x)$. (b) For $t > 1/2$, $A_t = (\log 2t, \infty)$ and $\pi(A_t) = 1/(2t)$. For $\varphi = \mathbf{1}_{A_t}$, $(\varphi(x) - \varphi(y))^2$ is $1$ when one point is in $A_t$ and the other is not. By reversibility (@thm:mhgs-detailed-balance) the two such parts of $\mathcal{E}$ are equal, so $\mathcal{E}(\mathbf{1}_{A_t}) = \int_{A_t} P(x, A_t^c) \, \pi(dx)$. By (a), $P(x, A_t^c) \le 1/w(x) < 1/t$ on $A_t$, so $\mathcal{E}(\mathbf{1}_{A_t}) \le \pi(A_t)/t$. (c) $\operatorname{Var}_\pi \mathbf{1}_{A_t} = \pi(A_t)(1 - \pi(A_t))$, so the ratio is at most $1/(t(1 - 1/(2t))) = 2/(2t - 1)$, which tends to $0$. This exercise is ours.
:::

::: solution exr:drmc-harris-ar1
(a) $C = \{|x| \le \sqrt{R - 1}\}$, and @prop:gssc-ar1-small gives $\varepsilon = 2\Phi(-|\rho|\sqrt{R - 1}/s)$. Since $\bar\alpha \ge 1 - \varepsilon + \varepsilon_0 > 1 - \varepsilon$, $1 - \bar\alpha < \varepsilon$. (b) Every admissible $R$ satisfies $R > 2K/(1 - \gamma) = 4$, so $\sqrt{R - 1} > \sqrt3$, and $\Phi$ is increasing. (c) Let $t = \sqrt3|\rho|/s$, which tends to $\infty$ as $|\rho| \to 1$. Since $1 - |\rho| \ge (1 - \rho^2)/2 = s^2/2$ and $s^2 = 3\rho^2/t^2$,
$$ \frac{1 - \bar\alpha}{1 - |\rho|} < \frac{4\Phi(-t)}{s^2} \le \frac{4 e^{-t^2/2}}{t s^2 \sqrt{2\pi}} = \frac{4t e^{-t^2/2}}{3\rho^2\sqrt{2\pi}} \to 0 . $$
The theorem predicts about $1/(1 - \bar\alpha)$ steps. Since $1 - \bar\alpha < 2\Phi(-t) \le 2e^{-t^2/2}/(t\sqrt{2\pi})$, this number grows at least like $t e^{t^2/2}$, while the true number grows like $1/(1 - |\rho|)$. Near $|\rho| = 1$ the bound is far too slow. This exercise is ours.
:::

::: solution exr:drmc-cauchy
(a) An accepted step has length at most $b$, and a rejected step has length $0$. So $|X_n| \le |x| + nb$ under $\mathbb{P}_x$, and $B = \{|y| > |x| + nb\}$ has $P^n(x, B) = 0$. Then $d_{TV}(P^n(x, \cdot), \pi) \ge |P^n(x, B) - \pi(B)| = \pi(B)$.

(b) The arctangent is concave on $[0, 1]$ with $\arctan 1 = \pi/4$, so $\arctan u \ge \pi u/4$ there. For $t \ge 1$, $\pi(|y| > t) = (2/\pi)\arctan(1/t) \ge 1/(2t)$. So $d_{TV}(P^n(x, \cdot), \pi) \ge 1/(2(|x| + nb))$ for $|x| + nb \ge 1$. A bound $M(x) r^n$ with $r < 1$ fails for every $x$, since $r^n(|x| + nb) \to 0$. So the chain is not geometrically ergodic.

(c) Fix one $x$ with $d_{TV}(P^n(x, \cdot), \pi) \le M(x) r^n$ for all $n$. For $u \ge |x| + b$, let $n = \lfloor (u - |x|)/b \rfloor \ge 1$. Then $u \ge |x| + nb$, and by (a), $\pi(|y| > u) \le M(x) r^n \le M(x) r^{-1} e^{-\lambda(u - |x|)}$ with $\lambda = \log(1/r)/b > 0$. For $0 < t < \lambda$,
$$ \int e^{t|y|} \pi(dy) = 1 + \int_0^\infty t e^{tu} \pi(|y| > u) \, du < \infty . $$
This is the case of bounded steps of [@jarnertweedie2003, Theorem 2.2]. This exercise is ours.
:::

::: solution exr:drmc-lean-contraction
On paper: for $n = 0$ both sides are $\operatorname{dist}(x, y)$. If the bound holds for $n$, then $\operatorname{dist}(T^{n+1}x, T^{n+1}y) \le a \operatorname{dist}(T^n x, T^n y) \le a \cdot a^n \operatorname{dist}(x, y)$, using $a \ge 0$. The Lean proof follows the same induction. Mathlib has the same fact for Lipschitz maps with a constant in $\mathbb{R}_{\ge 0}$ as `LipschitzWith.iterate`.

```lean
example {X : Type*} [PseudoMetricSpace X] (T : X → X) (a : ℝ) (ha : 0 ≤ a)
    (hT : ∀ x y, dist (T x) (T y) ≤ a * dist x y) (n : ℕ) (x y : X) :
    dist (T^[n] x) (T^[n] y) ≤ a ^ n * dist x y := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', pow_succ]
    calc dist (T (T^[n] x)) (T (T^[n] y)) ≤ a * dist (T^[n] x) (T^[n] y) := hT _ _
      _ ≤ a * (a ^ n * dist x y) := mul_le_mul_of_nonneg_left ih ha
      _ = a ^ n * a * dist x y := by ring
```
:::
