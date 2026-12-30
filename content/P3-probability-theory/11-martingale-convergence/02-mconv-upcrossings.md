---
title: Upcrossings
---

A sequence of real numbers fails to converge in $[-\infty, \infty]$ exactly when its $\liminf$ is below its $\limsup$. Then there are rationals $a < b$ between them, and the sequence goes from below $a$ to above $b$ infinitely often. Doob's idea is to count these crossings and to show that a martingale makes only finitely many.

## Counting upcrossings

::: definition def:mconv-upcrossing (Upcrossings)
Let $a < b$ and let $x_0, x_1, \ldots$ be real numbers. Put $\tau_0 = -1$ and, for $j \ge 1$,
$$ \sigma_j = \min\{k > \tau_{j-1} : x_k \le a\} , \qquad \tau_j = \min\{k > \sigma_j : x_k \ge b\} , $$
with $\min \emptyset = \infty$. Each pair $\sigma_j < \tau_j < \infty$ is an **upcrossing** of $[a, b]$. The number of upcrossings by time $n$ is $U_n[a, b] = \max\{j : \tau_j \le n\}$, with $\max \emptyset = 0$.
:::

::: lean def:mconv-upcrossing
:::

The sequence $0, 1, 2, 1, 0, 2$ makes two upcrossings of $[\frac12, 2]$, and $3, 0, 1, 0, 1$ makes none. For an adapted process $(X_n)$, each $\sigma_j$ and $\tau_j$ is a stopping time, since the first time after a stopping time at which $X$ enters a Borel set is a stopping time. The function `Upcrossings` of `examples/P3/mconv` counts them.

::: algorithm alg:mconv-upcrossings (Counting upcrossings) {lean="none: checked by the Go tests"}
```go file=examples/P3/mconv/mconv.go region=upcrossings
// Upcrossings counts the completed upcrossings of [a, b] by the path x. An
// upcrossing starts at a time when the path is at most a, and it ends at the
// first later time when the path is at least b.
func Upcrossings(x []float64, a, b float64) int {
    count, below := 0, false
    for _, v := range x {
        if !below && v <= a {
            below = true
        } else if below && v >= b {
            count++
            below = false
        }
    }
    return count
}

```
:::

## The buy-low strategy

Think of $X_n$ as the price of a share. A trader buys one share when the price is at most $a$, and sells it when the price first reaches $b$. Then she waits for the price to fall to $a$ again. Her holding at time $k$ is
$$ H_k = \sum_{j \ge 1} \mathbf{1}\{\sigma_j < k \le \tau_j\} . $$
The event $\{\sigma_j < k \le \tau_j\} = \{\sigma_j \le k - 1\} \setminus \{\tau_j \le k - 1\}$ lies in $\mathcal{F}_{k-1}$, so $H$ is predictable with values in $\{0, 1\}$. Each completed upcrossing gains at least $b - a$. If she holds a share at time $n$, the open trade has gained $X_n - X_{\sigma_j} \ge X_n - a$. So
$$ (H \cdot X)_n \ge (b - a) \, U_n[a, b] - (X_n - a)^- . $$ {#eq:mconv-strategy}
@fig:mconv-upcrossings shows a path with its upcrossings and the gains of the trader.

::: figure fig:mconv-upcrossings {fig=p3-mconv-upcrossings width=1.0 panels=2}
The buy-low strategy on a fair walk of $200$ steps from numpy seed $10$, with $a = -2$ and $b = 2$. (a) The path, with the times of holding shaded. Each shaded stretch that ends at $b$ is an upcrossing. (b) The gain $(H \cdot X)_n$ of the trader (thick) and the lower bound $(b - a) U_n - (X_n - a)^-$ of @eq:mconv-strategy (thin).
:::

## Doob's upcrossing inequality

For a martingale, the strategy has the mean gain $0$ (@thm:mart-transform), so @eq:mconv-strategy bounds the mean number of upcrossings by the mean loss of the open trade.

::: theorem thm:mconv-upcrossing (Doob's upcrossing inequality)
Let $(X_n)$ be a submartingale and $a < b$. Then for each $n$,
$$ (b - a) \, \mathbb{E}\big[U_n[a, b]\big] \le \mathbb{E}\big[(X_n - a)^+\big] - \mathbb{E}\big[(X_0 - a)^+\big] . $$ {#eq:mconv-upcrossing}
:::

::: proof
Let $Y_n = (X_n - a)^+$. The function $x \mapsto (x - a)^+$ is convex and nondecreasing, so $(Y_n)$ is a submartingale (@prop:mart-convex). The process $X$ is at most $a$ exactly when $Y = 0$, and at least $b$ exactly when $Y \ge b - a$. So $Y$ has the same times $\sigma_j, \tau_j$ for the interval $[0, b - a]$, and the same holding $H$. For $Y$ the open trade has gained $Y_n - Y_{\sigma_j} = Y_n \ge 0$, so @eq:mconv-strategy for $Y$ gives $(H \cdot Y)_n \ge (b - a) U_n[a, b]$.

The process $1 - H$ is predictable with values in $\{0, 1\}$, so $((1 - H) \cdot Y)_n$ is a submartingale that starts at $0$ (@thm:mart-transform), and its mean is $\ge 0$. Since $(H \cdot Y)_n + ((1 - H) \cdot Y)_n = Y_n - Y_0$,
$$ (b - a) \, \mathbb{E}\big[U_n[a, b]\big] \le \mathbb{E}\big[(H \cdot Y)_n\big] \le \mathbb{E}[Y_n - Y_0] . $$
:::

::: lean thm:mconv-upcrossing
:::

This is the **upcrossing inequality**. The bound depends on the end point $X_n$ only. For the fair walk with $a = 0$ and $b = 2$, the bound at $n = 100$ is $\frac12 \mathbb{E}[S_{100}^+] = \frac14 \mathbb{E}\lvert S_{100} \rvert = 1.9897$, from the value $7.9589$ of Chapter 10. The Go function `WalkUpcrossings` runs $200\,000$ walks with seed $4$ and finds the mean $1.9875$. Here the bound is an equality. The walk moves in steps of $1$, so it never overshoots $a$ or $b$, and at an even time an open trade ends at a point $\le 0$. For $[-2, 2]$ the mean is $0.7445$ against the bound $\frac14 \big(\mathbb{E}[(S_{100} + 2)^+] - 2\big) = 0.7648$. @fig:mconv-strategy shows both sides of the proof on $10\,000$ walks: the gains of the strategy average $0$, and the mean count of upcrossings stays under the bound at each $n$.

::: figure fig:mconv-strategy {fig=p3-mconv-strategy width=1.0 panels=2}
The strategy of @fig:mconv-upcrossings on $10\,000$ fair walks of $200$ steps from numpy seed $11$, with $a = -2$ and $b = 2$. (a) The final gain $(H \cdot X)_{200}$, with its mean $0.02$ dashed. Each upcrossing adds $4$, and an open trade can lose much more. (b) The mean of $U_n[-2, 2]$ every $10$ steps (dots) and the bound $\frac14 \big(\mathbb{E}[(S_n + 2)^+] - 2\big)$ (curve). At $n = 200$ they are $1.1509$ and $1.1728$.
:::

::: check chk:mconv-upcrossings
1. Count the upcrossings of $[0, 1]$ by $0, 2, -1, 1, 1, 0, 3, 1$.
2. Let $(X_n)$ be a martingale with $\lvert X_n \rvert \le 1$. Bound $\mathbb{E}\big[U_n[-\frac12, \frac12]\big]$ for each $n$.
3. Why does the proof use $Y_n = (X_n - a)^+$ instead of $X_n$?
:::
