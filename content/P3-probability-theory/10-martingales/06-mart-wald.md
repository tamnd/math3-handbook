---
title: Wald's identities and exit times
---

P1, @thm:wald-identity found the mean of a sum with a random number of terms, independent of the terms. In a game the number of rounds depends on the results. Optional stopping gives Wald's identities for such times.

In this section $\xi_1, \xi_2, \ldots$ are i.i.d. and integrable, $S_n = \xi_1 + \cdots + \xi_n$, and each $\xi_n$ is $\mathcal{F}_n$-measurable and independent of $\mathcal{F}_{n-1}$.

::: theorem thm:mart-wald (Wald's identities) {lean="none: this library has not proved the optional stopping with the sum of the absolute steps as the bound yet"}
Let $\tau$ be a stopping time with $\mathbb{E}[\tau] < \infty$.

1. $S_\tau$ is integrable and $\mathbb{E}[S_\tau] = \mathbb{E}[\xi_1] \, \mathbb{E}[\tau]$.
2. If also $\mathbb{E}[\xi_1] = 0$ and $\operatorname{Var}(\xi_1) = \sigma^2 < \infty$, then $\mathbb{E}[S_\tau^2] = \sigma^2 \, \mathbb{E}[\tau]$.
:::

::: proof
1. Let $\mu = \mathbb{E}[\xi_1]$. The event $\{\tau \ge i\}$ is in $\mathcal{F}_{i-1}$, so $\xi_i$ is independent of it. @prop:pexp-random-sum for the terms $\lvert \xi_i \rvert$ gives
$$ \mathbb{E}[W] = \mathbb{E}\lvert \xi_1 \rvert \, \mathbb{E}[\tau] < \infty , \qquad W = \sum_{i=1}^{\tau} \lvert \xi_i \rvert . $$
$S_n - n\mu$ is a martingale (@prop:mart-examples, part 1, whose proof uses only that $\xi_{n+1}$ is independent of $\mathcal{F}_n$), and part 1 of @thm:mart-optional-stopping at the bounded time $\tau \wedge n$ gives $\mathbb{E}[S_{\tau \wedge n}] = \mu \, \mathbb{E}[\tau \wedge n]$. As $n \to \infty$, $S_{\tau \wedge n} \to S_\tau$ with $\lvert S_{\tau \wedge n} \rvert \le W$, and $\tau \wedge n \uparrow \tau$. Dominated convergence on the left and monotone convergence on the right give the identity.

2. Now $S_n^2 - n\sigma^2$ is a martingale (part 2 of @prop:mart-examples, with the same remark), so $\mathbb{E}[S_{\tau \wedge n}^2] = \sigma^2 \, \mathbb{E}[\tau \wedge n]$. Let $D_k = \xi_k \mathbf{1}\{\tau \ge k\}$, so that $S_{\tau \wedge n} = \sum_{k \le n} D_k$. For $j < k$ the variable $D_j \mathbf{1}\{\tau \ge k\}$ is in $L^2$ and $\mathcal{F}_{k-1}$-measurable, and $\xi_k$ is independent of $\mathcal{F}_{k-1}$ with the mean $0$. So $\mathbb{E}[D_j D_k] = 0$, and for $m < n$,
$$ \mathbb{E}\big[(S_{\tau \wedge n} - S_{\tau \wedge m})^2\big] = \sum_{k=m+1}^n \mathbb{E}[D_k^2] = \sigma^2 \sum_{k=m+1}^n \mathbb{P}(\tau \ge k) . $$
The series $\sum_k \mathbb{P}(\tau \ge k) = \mathbb{E}[\tau]$ converges, so $(S_{\tau \wedge n})$ is a Cauchy sequence in $L^2$. Its limit in $L^2$ agrees with its limit $S_\tau$ almost surely, so $\mathbb{E}[S_{\tau \wedge n}^2] \to \mathbb{E}[S_\tau^2]$. Monotone convergence on the right ends the proof.
:::

Let $\tau$ be the first time the fair walk reaches $1$. If $\mathbb{E}[\tau]$ were finite, the first identity would give $1 = \mathbb{E}[S_\tau] = 0$. So $\mathbb{E}[\tau] = \infty$, although $\tau < \infty$ almost surely.

## Exit times

With steps $\pm 1$, @prop:mart-gambler-ruin gives the mean time $i(N - i)$ to leave $(0, N)$. For other steps the walk jumps over the end by an unknown overshoot. Wald's second identity still gives bounds.

::: proposition prop:mart-exit-time (Mean exit time) {lean="none: the proof needs the second identity of Wald, which this library has not proved yet"}
Let $\mathbb{E}[\xi_1] = 0$, $\operatorname{Var}(\xi_1) = \sigma^2 > 0$ and $\lvert \xi_1 \rvert \le c$. For $a, b > 0$ let $\tau = \min\{n : S_n \notin (-a, b)\}$. Then $\mathbb{E}[\tau] < \infty$ and
$$ \frac{ab}{\sigma^2} \le \mathbb{E}[\tau] \le \frac{(a + c)(b + c)}{\sigma^2} . $$
:::

::: proof
The walk leaves $(-a, b)$ by a step of size at most $c$, so $S_{\tau \wedge n} \in [-a - c, b + c]$ for each $n$. As in part 2 of @thm:mart-wald, $\sigma^2 \, \mathbb{E}[\tau \wedge n] = \mathbb{E}[S_{\tau \wedge n}^2] \le \big(\max(a, b) + c\big)^2$. Monotone convergence gives $\mathbb{E}[\tau] < \infty$. By @thm:mart-wald, $\mathbb{E}[S_\tau] = 0$ and $\mathbb{E}[S_\tau^2] = \sigma^2 \, \mathbb{E}[\tau]$.

Now $S_\tau \le -a$ or $S_\tau \ge b$, so $(S_\tau + a)(S_\tau - b) \ge 0$. Take means and use $\mathbb{E}[S_\tau] = 0$: $\mathbb{E}[S_\tau^2] \ge ab$. Also $-a - c \le S_\tau \le b + c$, so $(S_\tau + a + c)(S_\tau - b - c) \le 0$, and in the same way $\mathbb{E}[S_\tau^2] \le (a + c)(b + c)$.
:::

For steps $\pm 1$ and integers $a$, $b$ the first product is $0$, and $\mathbb{E}[\tau] = ab$. For steps uniform on $[-1, 1]$, $\sigma^2 = \frac13$ and $c = 1$. The Go function `ExitTime` runs $100\,000$ walks from $0$ with seed $4$, for $a = 3$ and $b = 7$.

| quantity | simulated | theory |
| --- | --- | --- |
| $\mathbb{E}[\tau]$ | $72.693$ | between $63$ and $96$ |
| $\mathbb{E}[S_\tau]$ | $0.0075$ | $0$ |
| $\mathbb{E}[S_\tau^2] / \sigma^2$ | $72.433$ | $\mathbb{E}[\tau]$ |

The mean is the lower bound $63$ plus a term for the overshoot. @fig:mart-exit-time shows both cases.

::: figure fig:mart-exit-time {fig=p3-mart-exit-time width=1.0 panels=2}
Mean exit times, from numpy seed $9$. (a) A fair walk with steps $\pm 1$ from $i$ until it hits $0$ or $20$: the parabola $i(20 - i)$ and the means of $2000$ walks from each even start (dots). (b) A walk with steps uniform on $[-1, 1]$ from $0$ until it leaves $(-a, 10 - a)$: the band between the bounds of @prop:mart-exit-time and the means of $2000$ walks for $a = 1, \ldots, 9$ (dots).
:::

::: check chk:mart-wald
1. A fair die is rolled until the first $6$. Find the mean of the sum of the rolls with @thm:mart-wald.
2. In @prop:mart-exit-time with $a = b$, what do the bounds say as $a \to \infty$ with $c$ and $\sigma$ fixed?
3. Why does @thm:mart-wald need $\mathbb{E}[\tau] < \infty$ and not only $\tau < \infty$?
:::
