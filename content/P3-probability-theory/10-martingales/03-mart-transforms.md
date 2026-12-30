---
title: Betting strategies as transforms
---

A strategy chooses the stake of round $n$ from what is known after round $n - 1$. If $X_n$ is the fortune of a player who bets $1$ in each round, a player who bets $H_n$ in round $n$ wins $H_n (X_n - X_{n-1})$ in it.

::: definition def:mart-predictable (Predictable process and martingale transform)
A process $(H_n)_{n \ge 1}$ is **predictable** for $(\mathcal{F}_n)$ if $H_n$ is $\mathcal{F}_{n-1}$-measurable for each $n \ge 1$. For an adapted process $(X_n)_{n \ge 0}$ and a predictable $(H_n)$, the **martingale transform** of $X$ by $H$ is
$$ (H \cdot X)_n = \sum_{k=1}^n H_k (X_k - X_{k-1}) , \qquad (H \cdot X)_0 = 0 . $$ {#eq:mart-transform}
:::

::: lean def:mart-predictable
:::

The transform is a discrete stochastic integral $\int H \, dX$. A strategy that bets $2$ after a loss and $1$ after a win is predictable, since $H_k$ depends on the toss $k - 1$ only.

::: theorem thm:mart-transform (You cannot beat a fair game)
Let $(X_n)$ be adapted, and let $(H_n)$ be predictable with $\lvert H_n \rvert \le c_n$ for constants $c_n$.

1. If $(X_n)$ is a martingale, then $(H \cdot X)_n$ is a martingale.
2. If $(X_n)$ is a submartingale and $H_n \ge 0$ for each $n$, then $(H \cdot X)_n$ is a submartingale. The same holds with supermartingales.

In particular $\mathbb{E}[(H \cdot X)_n] = 0$ for each $n$ in part 1.
:::

::: proof
$(H \cdot X)_n$ is $\mathcal{F}_n$-measurable, since $H_k$ is $\mathcal{F}_{k-1}$-measurable and $X_k, X_{k-1}$ are $\mathcal{F}_k$-measurable for $k \le n$. It is integrable, since $\lvert H_k (X_k - X_{k-1}) \rvert \le c_k (\lvert X_k \rvert + \lvert X_{k-1} \rvert)$. The bounded variable $H_{n+1}$ is $\mathcal{F}_n$-measurable, so taking out what is known (@thm:cexp-properties, part 4) gives
$$ \mathbb{E}\big[(H \cdot X)_{n+1} - (H \cdot X)_n \bigm| \mathcal{F}_n\big] = \mathbb{E}[H_{n+1} (X_{n+1} - X_n) \mid \mathcal{F}_n] = H_{n+1} \, \mathbb{E}[X_{n+1} - X_n \mid \mathcal{F}_n] . $$
In part 1 the last factor is $0$. In part 2 it is $\ge 0$, and so is $H_{n+1}$. For supermartingales apply part 2 to $-X$. The mean of a martingale with the value $0$ at time $0$ is $0$.
:::

::: lean thm:mart-transform
:::

Predictability matters: a player who knows the toss before she bets takes $H_k = X_k - X_{k-1}$, and wins $n$ in $n$ fair tosses. The bound on $H$ only makes each term integrable. For instance, $H_n, X_n \in L^2$ for each $n$ is also enough (@exr:mart-transform-l2).

The doubling strategy is the transform with $H_k = 2^{k-1} \mathbf{1}\{\tau \ge k\}$, where $\tau$ is the toss of the first win. The event $\{\tau \ge k\}$ says that the first $k - 1$ tosses are losses, so $H$ is predictable, and $\lvert H_k \rvert \le 2^{k-1}$. By @thm:mart-transform the gain has the mean $0$ at each fixed time $n$. The gain $1$ comes only at the unbounded random time $\tau$, so the question moves from the stakes to the time to stop.

::: check chk:mart-transforms
1. Is $H_n = \mathbf{1}\{X_{n-1} > 0\}$ predictable for the natural filtration of $(X_n)$? Is $H_n = \mathbf{1}\{X_{n+1} > X_n\}$?
2. For a martingale $X$ with each $X_n \in L^2$ and $H_n = X_{n-1}$, show that $(H \cdot X)_n = \frac12\big(X_n^2 - X_0^2 - \sum_{k \le n} (X_k - X_{k-1})^2\big)$. What is it for the fair walk?
:::
