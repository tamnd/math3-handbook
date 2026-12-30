---
title: Doob's decomposition and inequalities
---

A submartingale is a martingale plus a drift known one step ahead, and a martingale cannot wander far unless it ends far away.

## The Doob decomposition

::: theorem thm:mart-doob-decomposition (Doob decomposition)
Let $(X_n)$ be adapted and integrable. Then $X_n = X_0 + M_n + A_n$, where $(M_n)$ is a martingale with $M_0 = 0$ and $(A_n)$ is predictable with $A_0 = 0$. The decomposition is unique up to null sets, and
$$ A_n = \sum_{k=1}^n \mathbb{E}[X_k - X_{k-1} \mid \mathcal{F}_{k-1}] . $$ {#eq:mart-compensator}
$(X_n)$ is a submartingale exactly when $A_n \le A_{n+1}$ almost surely for each $n$.
:::

::: proof
Define $A_n$ by @eq:mart-compensator. Each term is $\mathcal{F}_{k-1}$-measurable and integrable, so $A$ is predictable. Let $M_n = X_n - X_0 - A_n$. Then $M_n$ is adapted and integrable, and
$$ \mathbb{E}[M_k - M_{k-1} \mid \mathcal{F}_{k-1}] = \mathbb{E}[X_k - X_{k-1} \mid \mathcal{F}_{k-1}] - (A_k - A_{k-1}) = 0 , $$
since $A_k - A_{k-1}$ is $\mathcal{F}_{k-1}$-measurable. For the uniqueness, let $X_0 + M + A = X_0 + M' + A'$ be two such decompositions. Then $D = M - M' = A' - A$ is a predictable martingale with $D_0 = 0$, so $D_n = \mathbb{E}[D_n \mid \mathcal{F}_{n-1}] = D_{n-1}$, and $D_n = 0$ by induction. Finally, $A_{n+1} - A_n = \mathbb{E}[X_{n+1} - X_n \mid \mathcal{F}_n]$ is $\ge 0$ exactly when the submartingale inequality holds at time $n$.
:::

::: lean thm:mart-doob-decomposition
:::

This is the **Doob decomposition** of $X$, and $A$ is its compensator. For a martingale $M$ with each $M_n \in L^2$, the submartingale $M_n^2$ has the compensator
$$ \langle M \rangle_n = \sum_{k=1}^n \mathbb{E}\big[(M_k - M_{k-1})^2 \bigm| \mathcal{F}_{k-1}\big] , $$
since $\mathbb{E}[M_k^2 - M_{k-1}^2 \mid \mathcal{F}_{k-1}] = \mathbb{E}[(M_k - M_{k-1})^2 \mid \mathcal{F}_{k-1}]$ by expanding $M_k^2 = \big(M_{k-1} + (M_k - M_{k-1})\big)^2$. This is the predictable quadratic variation, and $\mathbb{E}[M_n^2] = \mathbb{E}[M_0^2] + \mathbb{E}[\langle M \rangle_n]$. For the fair walk $\langle S \rangle_n = n$.

For the submartingale $\lvert S_n \rvert$ of the fair walk, the step from $\lvert S_{k-1} \rvert$ has the conditional mean $0$ when $S_{k-1} \ne 0$, and it is $+1$ when $S_{k-1} = 0$. So
$$ A_n = \#\{k < n : S_k = 0\} , \qquad \mathbb{E}\lvert S_n \rvert = \sum_{k=0}^{n-1} \mathbb{P}(S_k = 0) . $$
The mean distance from $0$ is the mean number of earlier visits to $0$, and the Go function `AbsMeanWalk` computes $\mathbb{E}\lvert S_{100} \rvert = 7.9589$.

## The maximal inequality

The proof of Kolmogorov's maximal inequality (@thm:slaw-maximal) stopped the sum when it first left a band. The same proof gives **Doob's maximal inequality** for every submartingale.

::: theorem thm:mart-doob-maximal (Doob's maximal inequality)
Let $(X_n)$ be a submartingale, $\lambda > 0$, and $\bar X_n = \max_{k \le n} X_k$. Then
$$ \lambda \, \mathbb{P}(\bar X_n \ge \lambda) \le \mathbb{E}\big[X_n \mathbf{1}\{\bar X_n \ge \lambda\}\big] \le \mathbb{E}[X_n^+] . $$
:::

::: proof
Let $A = \{\bar X_n \ge \lambda\}$, and let $\tau = \min\{k : X_k \ge \lambda\} \wedge n$, a stopping time with $\tau \le n$. On $A$, $X_\tau \ge \lambda$. Off $A$, $\tau = n$ and $X_\tau = X_n$. Part 1 of @thm:mart-optional-stopping gives
$$ \mathbb{E}[X_n] \ge \mathbb{E}[X_\tau] = \mathbb{E}[X_\tau \mathbf{1}_A] + \mathbb{E}[X_n \mathbf{1}_{A^c}] \ge \lambda \, \mathbb{P}(A) + \mathbb{E}[X_n \mathbf{1}_{A^c}] . $$
Subtract $\mathbb{E}[X_n \mathbf{1}_{A^c}]$ from both sides. The last bound holds since $X_n \le X_n^+$.
:::

::: lean thm:mart-doob-maximal
:::

For a martingale $(M_n)$ and $p \ge 1$ with $\mathbb{E}\lvert M_n \rvert^p < \infty$ for each $n$, the process $\lvert M_n \rvert^p$ is a submartingale (@prop:mart-convex). The theorem gives
$$ \mathbb{P}\Big(\max_{k \le n} \lvert M_k \rvert \ge \lambda\Big) \le \frac{\mathbb{E}\lvert M_n \rvert^p}{\lambda^p} . $$ {#eq:mart-maximal-p}
For $p = 2$ this is Kolmogorov's inequality, now without independence. The maximum over the path costs nothing compared with Chebyshev's inequality for the end point.

The Go function `MaxAbsWalk` runs $200\,000$ fair walks of $100$ steps with seed $5$. The table compares $\mathbb{P}(\max_{k \le 100} \lvert S_k \rvert \ge l)$ with @eq:mart-maximal-p for $p = 1$, the bound $7.9589 / l$, and for $p = 2$, Kolmogorov's bound $100 / l^2$.

| $l$ | $10$ | $15$ | $20$ | $25$ | $30$ |
| --- | --- | --- | --- | --- | --- |
| simulated | $0.63445$ | $0.26656$ | $0.09231$ | $0.02428$ | $0.00529$ |
| $p = 1$ | $0.7959$ | $0.5306$ | $0.3979$ | $0.3184$ | $0.2653$ |
| $p = 2$ | $1.0000$ | $0.4444$ | $0.2500$ | $0.1600$ | $0.1111$ |

Near $\sqrt{100} = 10$ the bound with $p = 1$ is better, and from $l = 15$ on, $p = 2$ is better. The true tail falls like a Gaussian tail, which @sec:mart-azuma captures. @fig:mart-doob-maximal shows a path and the tail.

::: figure fig:mart-doob-maximal {fig=p3-mart-doob-maximal width=1.0 panels=2}
Doob's maximal inequality for a fair walk of $100$ steps. (a) One path of $\lvert S_k \rvert$ and its running maximum, from numpy seed $10$. (b) The tail $\mathbb{P}(\max_{k \le 100} \lvert S_k \rvert \ge l)$ on a log scale, from $20\,000$ walks with numpy seed $11$ (dots), with the bounds $\mathbb{E}\lvert S_{100} \rvert / l$ of Doob and $100 / l^2$ of Kolmogorov.
:::

## The $L^p$ inequality

Integrated over $\lambda$, the maximal inequality gives **Doob's $L^p$ inequality** for the moments of the maximum.

::: theorem thm:mart-doob-lp (Doob's $L^p$ inequality) {lean="none: Mathlib has the maximal inequality of Doob, but not his inequality for the powers, and this library has not proved it yet"}
Let $p > 1$, and let $(X_n)$ be a nonnegative submartingale with $\mathbb{E}[X_k^p] < \infty$ for each $k$. Then
$$ \mathbb{E}\Big[\max_{k \le n} X_k^p\Big] \le \Big(\frac{p}{p - 1}\Big)^p \, \mathbb{E}[X_n^p] . $$
For a martingale $(M_n)$ with each $M_k \in L^p$, the same holds with $\lvert M_k \rvert$ in place of $X_k$.
:::

::: proof
Let $Y = \bar X_n = \max_{k \le n} X_k$. Then $Y^p \le \sum_{k \le n} X_k^p$, so $\mathbb{E}[Y^p] < \infty$. The layer-cake formula (N6, @prop:fub-layer-cake) with the substitution $t = \lambda^p$, then @thm:mart-doob-maximal and Tonelli's theorem (N6, @thm:fub-tonelli), give
$$ \mathbb{E}[Y^p] = \int_0^\infty p \lambda^{p-1} \, \mathbb{P}(Y > \lambda) \, d\lambda \le \int_0^\infty p \lambda^{p-2} \, \mathbb{E}\big[X_n \mathbf{1}\{Y \ge \lambda\}\big] \, d\lambda = \frac{p}{p - 1} \mathbb{E}[X_n Y^{p-1}] . $$
By Hölder's inequality (N6, @thm:lsp-holder) with the exponents $p$ and $\frac{p}{p - 1}$,
$$ \mathbb{E}[X_n Y^{p-1}] \le \mathbb{E}[X_n^p]^{1/p} \, \mathbb{E}[Y^p]^{(p-1)/p} . $$
If $\mathbb{E}[Y^p] = 0$ there is nothing to prove. Otherwise divide by $\mathbb{E}[Y^p]^{(p-1)/p}$, which is finite, and raise to the power $p$. For a martingale, $\lvert M_n \rvert$ is a nonnegative submartingale by @prop:mart-convex.
:::

For $p = 2$ the constant is $4$: $\mathbb{E}[\max_{k \le n} M_k^2] \le 4 \, \mathbb{E}[M_n^2]$. For the fair walk the run of seed $5$ gives $\mathbb{E}[\max_{k \le 100} S_k^2] = 171.433$, against the bound $400$. For $p = 1$ there is no such inequality (@exr:mart-doob-l1). Chapter 11 uses the $L^p$ inequality to prove that martingales bounded in $L^p$ converge in $L^p$.

::: check chk:mart-doob
1. Find the Doob decomposition of $S_n^2$ for a walk with independent steps of mean $\mu$ and variance $\sigma^2$.
2. Let $(M_n)$ be a martingale with $\mathbb{E}[M_n^2] \le 1$ for each $n$. Bound $\mathbb{P}(\max_{k \le n} \lvert M_k \rvert \ge 10)$ and $\mathbb{E}[\max_{k \le n} M_k^2]$.
3. Check the formula for $\mathbb{E}\lvert S_n \rvert$ for $n = 1, 2, 3$ by listing the paths.
:::
