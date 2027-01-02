---
title: Estimating the variance, and couplings
---

The central limit theorem of @sec:drmc-chain-clt gives the error bar $1.96\,\sigma_\infty(f)/\sqrt n$ for a chain average, but $\sigma^2_\infty(f)$ is a sum of infinitely many covariances and is not known. This section estimates it from the same run, and it closes with couplings, the other route to the rates of this chapter.

## Batch means

::: definition def:drmc-batch-means (Batch means estimator) {lean="none: not in Mathlib"}
Let $Y_i = f(X_i)$ for $1 \le i \le n$, and let $n = ab$ with integers $a \ge 2$ and $b \ge 1$. The batch means are $\bar Y_j = \frac1b \sum_{i = (j-1)b + 1}^{jb} Y_i$ for $1 \le j \le a$, and $\bar Y = \frac1a \sum_j \bar Y_j$. The **batch means estimator** of $\sigma^2_\infty(f)$ is
$$ \hat\sigma^2_{BM} = \frac{b}{a - 1} \sum_{j=1}^a \bigl( \bar Y_j - \bar Y \bigr)^2 . $$
:::

This is the [[batch-means-estimator|batch means estimator]] of Flegal and Jones [@flegaljones2010, eq. (6)]. The idea is the central limit theorem at the scale $b$: each $\sqrt b(\bar Y_j - \pi(f))$ is close to $\mathcal{N}(0, \sigma^2_\infty(f))$, and batches far apart are nearly independent. So $\hat\sigma^2_{BM}$ is close to a sample variance of $a$ nearly independent draws from this law. Two errors compete. A small $b$ leaves a bias, since the covariances at lags above $b$ are lost. A small number $a$ of batches leaves a large variance.

::: proposition prop:drmc-batch-means (Consistency of batch means, stated) {lean="none: stated result; not in Mathlib"}
Let the chain start from $\pi$ and be geometrically ergodic, let $P(x, \cdot) \ge s(x) Q$ for a measurable $s : E \to [0, 1]$ and a probability $Q$, and let $\mathbb{E}_\pi|f|^{4 + \delta + \eta} < \infty$ for some $\delta > 0$ and $\eta > 0$. Let $b_n \to \infty$ and $n/b_n \to \infty$, both nondecreasing, and let the random constant of a strong invariance principle for $f$ have a finite fourth moment [@flegaljones2010, eq. (14)]. Put $\alpha = 1/(4 + \delta)$.

1. If $b_n^{-1} n^{2\alpha} (\log n)^3 \to 0$, then $\mathbb{E}\bigl( \hat\sigma^2_{BM} - \sigma^2_\infty(f) \bigr)^2 \to 0$.
2. If $b_n^{-1} n^{1/2 + \alpha} (\log n)^{3/2} \to 0$, then $\frac{n}{b_n} \operatorname{Var}(\hat\sigma^2_{BM}) \to 2\sigma^4_\infty(f)$.
:::

These are Theorems 3 and 4 of Flegal and Jones [@flegaljones2010]. They also quote an expansion of the bias, $b \, (\mathbb{E}\hat\sigma^2_{BM} - \sigma^2_\infty) \to \Gamma = -2\sum_{k \ge 1} k\gamma_k$, for uniformly ergodic chains [@flegaljones2010, eq. (8)]. Bias and variance together give a mean square error of about $\Gamma^2/b^2 + 2b\sigma^4_\infty/n$, which is least for $b$ proportional to $n^{1/3}$ [@flegaljones2010, Section 3.2]. In their examples $b = \lfloor n^{1/2} \rfloor$ worked well, and as a default they recommend a spectral variance estimator with the Tukey-Hanning window and the same $b$ [@flegaljones2010, Section 4.3].

For AR(1) with $\rho = 0.9$ and $f(x) = x$, $\gamma_k = \rho^k$, so $\sigma^2_\infty = 19$ and $\Gamma = -2\rho/(1 - \rho)^2 = -180$. The program ran $20$ chains of length $n = 10^6$ from $\pi$, with the seeds $(2026, 890)$ to $(2026, 909)$. When $b$ does not divide $n$, it uses the first $ab$ values, with $a = \lfloor n/b \rfloor$. For each $b$ it gives the mean of the $20$ estimates, with its standard error, and their standard deviation.

| $b$ | mean (se) | sd | $19 - 180/b$ | $19\sqrt{2b/n}$ |
| --- | --- | --- | --- | --- |
| $10$ | $7.28$ $(0.01)$ | $0.05$ | $1.00$ | $0.08$ |
| $30$ | $13.27$ $(0.03)$ | $0.13$ | $13.00$ | $0.15$ |
| $100$ | $17.21$ $(0.05)$ | $0.24$ | $17.20$ | $0.27$ |
| $300$ | $18.49$ $(0.10)$ | $0.45$ | $18.40$ | $0.47$ |
| $1000$ | $18.89$ $(0.20)$ | $0.89$ | $18.82$ | $0.85$ |
| $3000$ | $19.07$ $(0.24)$ | $1.06$ | $18.94$ | $1.47$ |
| $10000$ | $19.17$ $(0.63)$ | $2.80$ | $18.98$ | $2.69$ |

@fig:drmc-batch-means plots the table. For this chain the mean of the estimator is known exactly. Let $V_m = m \operatorname{Var}_\pi\bigl( \frac1m \sum_{i=1}^m X_i \bigr) = 1 + 2\sum_{1 \le k < m} (1 - k/m) \rho^k$. A geometric sum gives $V_m = 19 - 180(1 - 0.9^m)/m$ for $\rho = 0.9$. Since $\pi(f) = 0$, $\sum_j (\bar Y_j - \bar Y)^2 = \sum_j \bar Y_j^2 - a \bar Y^2$, so $\mathbb{E}\hat\sigma^2_{BM} = \frac{b}{a - 1} \bigl( a V_b/b - V_{ab}/b \bigr) = V_b - (V_{ab} - V_b)/(a - 1)$. For $n = 10^6$ the last term is below $0.0002$ for every $b$ in the table. So the exact mean is $19 - 180(1 - 0.9^{b})/b$ to the precision of the table, and it differs from the expansion $19 - 180/b$ by $180 \cdot 0.9^{b}/b$. This term is below $10^{-3}$ for $b \ge 100$, and there the bias expansion fits within two standard errors, although AR(1) is not uniformly ergodic. For $b = 30$ the expansion is low by $0.27$, about nine standard errors. The exact mean $19 - 6(1 - 0.9^{30}) = 13.25$ explains the gap, since the expansion omits $180 \cdot 0.9^{30}/30 = 0.25$. For $b = 10$ the expansion fails. It predicts $1.00$, but the exact mean $19 - 180(1 - 0.9^{b})/b$ is $7.28$, because the omitted term $180 \cdot 0.9^{b}/b$ is not small. The estimate is still far below $19$. The standard deviations agree roughly with $19\sqrt{2b/n}$. Among $b \ge 30$ the worst case is $b = 3000$, and a standard deviation from $20$ runs is itself uncertain. The rule $b = \lfloor n^{1/2} \rfloor = 1000$ is close to the value $b^* = (\Gamma^2 n/\sigma^4_\infty)^{1/3} = 448$ that minimizes the approximate mean square error.

::: figure fig:drmc-batch-means {fig=c13-drmc-batch-means width=0.85}
Batch means estimates of $\sigma^2_\infty = 19$ for AR(1) with $\rho = 0.9$ and $n = 10^6$, against the batch size $b$ on a log scale. Dots: the mean of $20$ runs, with bars of two standard deviations of one run. Dashed: the bias expansion $19 - 180/b$. Dotted: the true value $19$.
:::

*Effective sample size.* An average of $n$ independent draws from $\pi$ has the variance $\operatorname{Var}_\pi f / n$; the chain average has about $\sigma^2_\infty(f)/n$. So the chain is worth $n \operatorname{Var}_\pi f / \sigma^2_\infty(f)$ independent draws, its *effective sample size*. For AR(1) with $\rho = 0.9$ this is $n/19 = 0.0526\,n$. For the Gibbs sampler of the standard bivariate normal law with the correlation $\rho$, Section 7.5 showed that the first coordinate is an AR(1) chain with the coefficient $\rho^2$. So $\sigma^2_\infty = (1 + \rho^2)/(1 - \rho^2) = 9.5263$ for $\rho = 0.9$, and the effective sample size is $0.1050\,n$. Batch means with $b = 1000$ over $20$ chains of length $10^6$, with the seeds $(2026, 910)$ to $(2026, 929)$, give $9.32$, and the spread of the $20$ runs gives the standard error $0.11$. The theory gives the standard error $9.5263\sqrt{2 \cdot 1000/10^6}/\sqrt{20} = 0.095$. The expansion with $\Gamma = -2 \cdot 0.81/0.19^2 = -44.9$ gives the mean $9.5263 - 44.9/1000 = 9.48$. So the estimate is $1.7$ theoretical standard errors low, a deviation that is not rare.

## Couplings

A coupling of two chains with the kernel $P$ is a pair $(X_n, X'_n)$ on one probability space whose two coordinates are chains with the kernel $P$. If $X'_0 \sim \pi$, the coupling inequality (@lem:coupling-inequality) gives $d_{TV}(\mathcal{L}(X_n), \pi) \le \mathbb{P}(X_n \ne X'_n)$. Under Doeblin's condition the two copies flip one coin with the probability $\varepsilon$ of heads at each step, and on heads both draw the same point from $\nu$. They meet at the first head, so $\mathbb{P}(X_n \ne X'_n) \le (1 - \varepsilon)^n$; this is the proof of @thm:gssc-doeblin.

Under a drift condition the same coin is available only when both copies lie in $C = \{V \le R\}$. The drift for $V(x) + V(y)$ brings the pair back to $C \times C$ at a geometric rate, as in Case A of the proof of @thm:drmc-harris-contraction. Each visit is a chance to meet. Rosenthal made this quantitative [@rosenthal1995, Theorem 12]. Let $V$ satisfy @eq:drmc-drift, and let $P(x, \cdot) \ge \varepsilon Q$ on $\{V \le d\}$ for a probability $Q$, with $d > 2K/(1 - \gamma)$. Then for $0 < r < 1$ and the initial law $\mu$,
$$ \begin{aligned} d_{TV}\bigl( \mu P^k, \pi \bigr) &\le (1 - \varepsilon)^{rk} + \bigl( \alpha^{-(1-r)} A^r \bigr)^k \Bigl( 1 + \frac{K}{1 - \gamma} + \mu(V) \Bigr) , \\ \alpha^{-1} &= \frac{1 + 2K + \gamma d}{1 + d} , \qquad A = 1 + 2(\gamma d + K) . \end{aligned} $$
Here $\alpha$, $A$, $d$ and $r$ are Rosenthal's constants, local to this display.

Couplings also remove the bias of a finite run. Run two copies, one a step behind the other, with a coupling that makes them meet at a random time and stay together after it. A telescoping sum of the differences between the copies then corrects the average of a short run, and the result has the mean $\pi(f)$ exactly. This chapter gives no theorem on it.

::: check chk:drmc-batch-means

1. For AR(1) with $\rho = 0.5$ and $f(x) = x$, compute $\sigma^2_\infty$, $\Gamma$ and the effective sample size of a run of $10^4$ steps.
2. Why does $\hat\sigma^2_{BM}$ underestimate $\sigma^2_\infty$ for positively correlated chains when $b$ is small?
3. In Rosenthal's bound, why must $r$ be small?
:::
