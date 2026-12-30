---
title: Uniform integrability and closed martingales
---

Start again with the urn from one red and one blue ball. After a red first draw, $M_1 = \frac23$, and by @prop:mconv-polya with $r = 2$ and $b = 1$, the limit then has the density $\beta_{2,1}(\theta) = 2\theta$, with the mean $\frac23$. So $\mathbb{E}[M_\infty \mid M_1] = M_1$: the present value is the best guess of the limit. The same holds at each time, since given the first $n$ draws the limit has the law $\beta_{R_n, B_n}$, with the mean $M_n$. The stopped walk of @prop:mconv-not-l1 fails this test, since $X_0 = 0$ and its limit is $1$.

::: definition def:mconv-closed (Closed martingale)
A martingale $(X_n)$ for the filtration $(\mathcal{F}_n)$ is a **closed martingale** if there is an integrable $X$ with
$$ X_n = \mathbb{E}[X \mid \mathcal{F}_n] \qquad \text{for each } n . $$
We say that $X$ closes $(X_n)$. A martingale that is a uniformly integrable family is a **uniformly integrable martingale**.
:::

::: lean def:mconv-closed
:::

By the tower property (@prop:radn-tower), each integrable $X$ and each filtration give a closed martingale $\mathbb{E}[X \mid \mathcal{F}_n]$. The dyadic averages of the opening of Chapter 9 are one. The next result says that a closed martingale is uniformly integrable.

::: proposition prop:mconv-cexp-ui (Conditional expectations are uniformly integrable)
Let $X$ be integrable. Then the family of all $\mathbb{E}[X \mid \mathcal{G}]$, where $\mathcal{G}$ runs over the sub-σ-algebras of $\mathcal{F}$, is uniformly integrable.
:::

::: proof
Let $Y = \mathbb{E}[X \mid \mathcal{G}]$. By @thm:cexp-properties, $\lvert Y \rvert \le \mathbb{E}[\lvert X \rvert \mid \mathcal{G}]$, so $\mathbb{E}\lvert Y \rvert \le \mathbb{E}\lvert X \rvert$, and $\mathbb{P}(\lvert Y \rvert > K) \le \mathbb{E}\lvert X \rvert / K$ by Markov's inequality. The event $A = \{\lvert Y \rvert > K\}$ is in $\mathcal{G}$, so
$$ \mathbb{E}\big[\lvert Y \rvert ; A\big] \le \mathbb{E}\big[\mathbb{E}[\lvert X \rvert \mid \mathcal{G}] ; A\big] = \mathbb{E}\big[\lvert X \rvert ; A\big] . $$
Let $\varepsilon > 0$. The single variable $X$ is uniformly integrable (@prop:pexp-bounded-lp-ui), so by @prop:pexp-ui-forms there is $\delta > 0$ with $\mathbb{E}[\lvert X \rvert ; A] < \varepsilon$ whenever $\mathbb{P}(A) < \delta$. Take $K > \mathbb{E}\lvert X \rvert / \delta$. Then $\mathbb{E}[\lvert Y \rvert ; \lvert Y \rvert > K] < \varepsilon$ for each $\mathcal{G}$.
:::

::: lean prop:mconv-cexp-ui
:::

::: theorem thm:mconv-ui (Uniformly integrable martingales)
For a martingale $(X_n)$, these statements are equivalent:

1. $(X_n)$ is uniformly integrable;
2. $X_n$ converges almost surely and in $L^1$;
3. $(X_n)$ is a closed martingale.

If they hold, the limit $X_\infty$ closes $(X_n)$.
:::

::: proof
1 implies 2. A uniformly integrable family is bounded in $L^1$ (@prop:pexp-ui-forms), so $X_n \to X_\infty$ almost surely by @thm:mconv-doob. Almost sure convergence gives convergence in probability (@thm:pexp-modes), and Vitali's theorem (@thm:pexp-vitali) gives convergence in $L^1$.

2 implies 3. Fix $n$ and $A \in \mathcal{F}_n$. For $m > n$, the martingale property gives $\mathbb{E}[X_m ; A] = \mathbb{E}[X_n ; A]$. Also $\lvert \mathbb{E}[X_m ; A] - \mathbb{E}[X_\infty ; A] \rvert \le \mathbb{E}\lvert X_m - X_\infty \rvert \to 0$. So $\mathbb{E}[X_\infty ; A] = \mathbb{E}[X_n ; A]$ for each $A \in \mathcal{F}_n$. Since $X_n$ is $\mathcal{F}_n$-measurable, $X_n = \mathbb{E}[X_\infty \mid \mathcal{F}_n]$.

3 implies 1. This is @prop:mconv-cexp-ui.
:::

::: lean thm:mconv-ui
:::

So the urn converges in $L^1$, and the stopped walk is not uniformly integrable. @sec:mconv-levy-upward finds the limit of a closed martingale: if $X$ closes $(X_n)$, then $X_\infty = \mathbb{E}[X \mid \mathcal{F}_\infty]$.

## Martingales bounded in $L^p$

For $p > 1$ the condition is easier to check, and the convergence is stronger.

::: proposition prop:mconv-lp (Convergence in $L^p$) {lean="none: the proof needs the inequality of Doob for the powers, which Mathlib does not have and this library has not proved yet"}
Let $p > 1$, and let $(X_n)$ be a martingale with $\sup_n \mathbb{E}\lvert X_n \rvert^p < \infty$. Then $X_n \to X_\infty$ almost surely and in $L^p$, and
$$ \mathbb{E}\Big[\sup_n \lvert X_n \rvert^p\Big] \le \Big(\frac{p}{p - 1}\Big)^p \sup_n \mathbb{E}\lvert X_n \rvert^p . $$
:::

::: proof
By Hölder's inequality the martingale is bounded in $L^1$, so $X_n \to X_\infty$ almost surely by @thm:mconv-doob. Let $X^* = \sup_n \lvert X_n \rvert$. By @thm:mart-doob-lp, $\mathbb{E}[\max_{k \le n} \lvert X_k \rvert^p] \le (p/(p-1))^p \, \mathbb{E}\lvert X_n \rvert^p$, and monotone convergence (N6, @thm:mct-monotone) gives the inequality. Now $\lvert X_n - X_\infty \rvert^p \le (2 X^*)^p$, which is integrable, so $\mathbb{E}\lvert X_n - X_\infty \rvert^p \to 0$ by dominated convergence (N6, @thm:mct-dominated).
:::

For $p = 2$ the condition is a series. The increments $D_k = X_k - X_{k-1}$ of a square integrable martingale are orthogonal: for $j < k$, $\mathbb{E}[D_j D_k] = \mathbb{E}\big[D_j \, \mathbb{E}[D_k \mid \mathcal{F}_{k-1}]\big] = 0$. So
$$ \mathbb{E}[X_n^2] = \mathbb{E}[X_0^2] + \sum_{k=1}^n \mathbb{E}[D_k^2] , $$ {#eq:mconv-orthogonal}
and $(X_n)$ is bounded in $L^2$ exactly when $\sum_k \mathbb{E}[D_k^2] < \infty$. For independent $D_k$ with the mean $0$, this is @thm:slaw-variance-series of Chapter 4, now with no independence needed. The dyadic averages $X_k$ of an $X \in L^2$ satisfy $\mathbb{E}[X_k^2] \le \mathbb{E}[X^2]$ by the conditional Jensen inequality (@thm:cexp-conditional-jensen), so they converge in $L^2$.

## Optional stopping again

Chapter 10 proved $\mathbb{E}[X_\tau] = \mathbb{E}[X_0]$ under two conditions, and both make the stopped martingale uniformly integrable. That condition suffices.

::: proposition prop:mconv-ui-stopping (Optional stopping for uniformly integrable martingales)
Let $(X_n)$ be a martingale and $\tau$ a stopping time.

1. If $\tau < \infty$ almost surely and $(X_{\tau \wedge n})$ is uniformly integrable, then $X_\tau$ is integrable and $\mathbb{E}[X_\tau] = \mathbb{E}[X_0]$.
2. If $(X_n)$ is uniformly integrable with the limit $X_\infty$, and $X_\tau = X_\infty$ on $\{\tau = \infty\}$, then $X_\tau = \mathbb{E}[X_\infty \mid \mathcal{F}_\tau]$.
:::

::: proof
1. The stopped process is a martingale (@prop:mart-stopped). By @thm:mconv-ui it converges in $L^1$, and since $\tau < \infty$ its limit is $X_\tau$. So $\mathbb{E}[X_\tau] = \lim_n \mathbb{E}[X_{\tau \wedge n}] = \mathbb{E}[X_0]$.
2. Let $A \in \mathcal{F}_\tau$ and $n < \infty$. Then $A \cap \{\tau = n\} \in \mathcal{F}_n$, and $X_n = \mathbb{E}[X_\infty \mid \mathcal{F}_n]$ by @thm:mconv-ui, so
$$ \mathbb{E}\big[X_\tau ; A \cap \{\tau = n\}\big] = \mathbb{E}\big[X_\infty ; A \cap \{\tau = n\}\big] . $$
With $A = \{X_\tau > 0\}$ and then $A = \{X_\tau \le 0\}$, the sum over $n$ gives $\mathbb{E}\lvert X_\tau \rvert \le \mathbb{E}\lvert X_\infty \rvert$. So $X_\tau$ is integrable, and the sum over $n \le \infty$ gives $\mathbb{E}[X_\tau ; A] = \mathbb{E}[X_\infty ; A]$. Since $X_\tau$ is $\mathcal{F}_\tau$-measurable, this is the claim.
:::

::: lean prop:mconv-ui-stopping
:::

For the urn, let $\tau$ be the first time with $M_n \ge \frac34$, and $\tau = \infty$ if there is none. Part 2 gives $\mathbb{E}[M_{\tau}] = \mathbb{E}[M_\infty] = \frac12$, with $M_\tau = M_\infty$ on $\{\tau = \infty\}$. Since $M_\tau \ge \frac34$ on $\{\tau < \infty\}$, this bounds $\mathbb{P}(\tau < \infty)$ (@exr:mconv-urn-hit).

::: check chk:mconv-ui
1. Is the martingale $X_n = \prod_{k \le n} \xi_k$ with i.i.d. $\xi_k = 0$ or $2$, each with the probability $\frac12$, uniformly integrable? Is it closed?
2. Why does each bounded martingale converge in $L^1$?
3. For the walk stopped at $1$, which of the three statements of @thm:mconv-ui hold?
:::
