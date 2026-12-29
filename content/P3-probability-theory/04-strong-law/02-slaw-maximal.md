---
title: Kolmogorov's maximal inequality
---

Chebyshev's inequality bounds one partial sum: $\mathbb{P}(|S_n| \ge \lambda) \le \operatorname{Var}(S_n) / \lambda^2$ when $S_n$ has the mean $0$. For independent terms the same bound holds for the largest of $|S_1|, \ldots, |S_n|$. All the theorems of this chapter rest on it. We first count the paths of three fair signs.

::: example ex:slaw-maximal-three (Three signs)
Let $S_k = \varepsilon_1 + \cdots + \varepsilon_k$ for three fair signs. The eight paths have the probability $\frac18$ each, and $\operatorname{Var}(S_3) = 3$.

- $\max_{k \le 3} |S_k| \ge 2$ holds when $\varepsilon_1 = \varepsilon_2$, since then $|S_2| = 2$. If $\varepsilon_1 \ne \varepsilon_2$, then $S_2 = 0$ and $|S_3| = 1$. So the probability is $\frac12$, and the bound $3 / 2^2 = \frac34$ holds.
- $\max_{k \le 3} |S_k| \ge 3$ holds only for the two paths with three equal signs. So the probability is $\frac14$, against the bound $\frac13$.

For $\lambda = 2$ the maximum reaches the level with the probability $\frac12$, while $\mathbb{P}(|S_3| \ge 2) = \frac14$. Both are below the bound $\frac34$. For ten signs and $\lambda = 5$ the program counts the $2^{10}$ paths and finds $\mathbb{P}(\max_{k \le 10} |S_k| \ge 5) = 0.2188$, against the bound $10/25 = 0.4$.
:::

## The inequality

::: theorem thm:slaw-maximal (Kolmogorov's maximal inequality)
Let $X_1, \ldots, X_n$ be independent with the mean $0$ and finite variances, and let $S_k = X_1 + \cdots + X_k$. Then for each $\lambda > 0$,
$$ \mathbb{P}\Big( \max_{k \le n} |S_k| \ge \lambda \Big) \le \frac{\operatorname{Var}(S_n)}{\lambda^2} = \frac{1}{\lambda^2} \sum_{k \le n} \operatorname{Var}(X_k) . $$
:::

::: lean thm:slaw-maximal
:::

The idea of the proof is to stop the path at the first time $\tau$ at which it leaves the band $(-\lambda, \lambda)$, as in @fig:slaw-maximal. At that time $|S_\tau| \ge \lambda$, and after it the path goes on with increments that are independent of the past. So on average $S_n^2$ is at least $S_\tau^2$.

::: figure fig:slaw-maximal {fig=p3-slaw-maximal width=0.8}
A path of $S_k$ for $40$ fair signs, with the band $[-\lambda, \lambda]$ for $\lambda = 6$. The first time $\tau$ at which $|S_k| \ge \lambda$ is marked. The event $\{\tau = k\}$ depends only on the first $k$ steps, and the steps after $\tau$ are independent of it.
:::

::: proof
Let $\tau$ be the first $k \le n$ with $|S_k| \ge \lambda$, and $\tau = \infty$ if there is no such $k$. Let $A_k = \{\tau = k\} = \{|S_1| < \lambda, \ldots, |S_{k-1}| < \lambda, |S_k| \ge \lambda\}$. The events $A_1, \ldots, A_n$ are disjoint, and their union is $A = \{\max_{k \le n} |S_k| \ge \lambda\}$. Each $A_k$ is in $\sigma(X_1, \ldots, X_k)$.

For $k \le n$ write $S_n = S_k + (S_n - S_k)$. Then
$$ S_n^2 \ge S_k^2 + 2 S_k (S_n - S_k) . $$
Multiply by $\mathbf{1}_{A_k}$ and take means. The variable $S_k \mathbf{1}_{A_k}$ is a function of $X_1, \ldots, X_k$, and $S_n - S_k$ is a function of $X_{k+1}, \ldots, X_n$. By @thm:indep-grouping they are independent, so by @prop:indep-mean-product
$$ \mathbb{E}[S_k \mathbf{1}_{A_k} (S_n - S_k)] = \mathbb{E}[S_k \mathbf{1}_{A_k}] \, \mathbb{E}[S_n - S_k] = 0 . $$
So $\mathbb{E}[S_n^2 \mathbf{1}_{A_k}] \ge \mathbb{E}[S_k^2 \mathbf{1}_{A_k}] \ge \lambda^2 \mathbb{P}(A_k)$, since $|S_k| \ge \lambda$ on $A_k$. Add over $k$:
$$ \operatorname{Var}(S_n) = \mathbb{E}[S_n^2] \ge \sum_{k \le n} \mathbb{E}[S_n^2 \mathbf{1}_{A_k}] \ge \lambda^2 \sum_{k \le n} \mathbb{P}(A_k) = \lambda^2 \, \mathbb{P}(A) . $$
:::

The inequality is **Kolmogorov's maximal inequality**. The variable $\tau$ is a stopping time, as in Chapter 2: the event $\{\tau = k\}$ is decided by the first $k$ terms. Chapter 10 studies such times, and Doob's inequality there extends @thm:slaw-maximal to martingales.

::: pitfall pit:slaw-maximal-dependent (The maximal inequality needs independence)
Let $\varepsilon$ be a fair sign, and put $X_1 = \varepsilon$ and $X_2 = -\varepsilon$. Both have the mean $0$. Then $S_2 = 0$, so $\operatorname{Var}(S_2) = 0$, but $|S_1| = 1$ for each outcome. The bound $\mathbb{P}(\max_{k \le 2} |S_k| \ge 1) \le 0$ fails. In the proof, $S_2 - S_1 = -\varepsilon$ is not independent of $S_1$.
:::

## The tail of a series

For a series, the inequality bounds the oscillation of all partial sums after a place $m$. Apply @thm:slaw-maximal to $X_{m+1}, \ldots, X_n$:
$$ \mathbb{P}\Big( \max_{m < k \le n} |S_k - S_m| \ge \lambda \Big) \le \frac{1}{\lambda^2} \sum_{m < k \le n} \operatorname{Var}(X_k) . $$

::: example ex:slaw-tail-harmonic (The tail of the harmonic series with signs)
Take $X_k = \varepsilon_k / k$, $m = 100$ and $n = 10^4$. The sum of the variances is $\sum_{100 < k \le 10^4} 1/k^2 = 0.00985$. The program runs $10^4$ paths with seed $5$ and counts those with $\max_{100 < k \le 10^4} |S_k - S_{100}| \ge \lambda$.

| $\lambda$ | fraction of paths | bound $0.00985 / \lambda^2$ |
| --- | --- | --- |
| $0.1$ | $0.6158$ | $0.985$ |
| $0.2$ | $0.0874$ | $0.246$ |
| $0.3$ | $0.0040$ | $0.109$ |

The bound is far from sharp, but it holds for all $n$ at once. As $m \to \infty$ the bound tends to $0$, and this proves the convergence in @sec:slaw-variance-series.
:::

## Two more maximal inequalities

For symmetric terms the maximum of the partial sums is compared with the last sum, with no moments at all. A random variable $X$ is symmetric when $X$ and $-X$ have the same law.

::: proposition prop:slaw-levy-inequality (Lévy's inequality)
Let $X_1, \ldots, X_n$ be independent and symmetric. Then for each real $\lambda$,
$$ \mathbb{P}\Big( \max_{k \le n} S_k \ge \lambda \Big) \le 2 \, \mathbb{P}(S_n \ge \lambda) , \qquad \mathbb{P}\Big( \max_{k \le n} |S_k| \ge \lambda \Big) \le 2 \, \mathbb{P}(|S_n| \ge \lambda) . $$
:::

::: proof
Let $\tau$ be the first $k \le n$ with $S_k \ge \lambda$. On $\{\tau = k\} \cap \{S_n - S_k \ge 0\}$ we have $S_n \ge \lambda$. The event $\{\tau = k\}$ depends on $X_1, \ldots, X_k$, and $T = S_n - S_k$ on the other terms, so they are independent. The variable $T$ is symmetric, so $\mathbb{P}(T \ge 0) = \mathbb{P}(T \le 0)$, and these two add up to at least $1$. So $\mathbb{P}(T \ge 0) \ge \frac12$, and
$$ \mathbb{P}(S_n \ge \lambda) \ge \sum_{k \le n} \mathbb{P}(\tau = k) \, \mathbb{P}(S_n - S_k \ge 0) \ge \frac12 \, \mathbb{P}\Big(\max_{k \le n} S_k \ge \lambda\Big) . $$
For the second inequality use the first $k$ with $|S_k| \ge \lambda$, and the event that $S_n - S_k$ has the sign of $S_k$ or is $0$.
:::

::: lean prop:slaw-levy-inequality
:::

::: example ex:slaw-levy-signs (Lévy's inequality for sixteen signs)
For $16$ fair signs the program counts the $2^{16}$ paths. For $\lambda = 2, 4, 6$ it finds $\mathbb{P}(\max_{k \le 16} S_k \ge \lambda) = 0.6291, 0.3323, 0.1435$, against $2 \, \mathbb{P}(S_{16} \ge \lambda) = 0.8036, 0.4545, 0.2101$. For fair signs, a reflection of the path after the time $\tau$ of the proof gives $\mathbb{P}(\max_{k \le n} S_k \ge \lambda) = \mathbb{P}(S_n \ge \lambda) + \mathbb{P}(S_n > \lambda)$ for whole numbers $\lambda \ge 1$, so the bound loses only the term $\mathbb{P}(S_n = \lambda)$.
:::

The next lemma bounds the same probability from below. For bounded terms with a large variance, a path is unlikely to stay in a narrow band for a long time.

::: lemma lem:slaw-lower-maximal (The maximal inequality from below)
Let $X_1, \ldots, X_n$ be independent with the mean $0$, $|X_k| \le c$ for all $k$ and $\operatorname{Var}(S_n) > 0$. Then for each $\lambda > 0$,
$$ \mathbb{P}\Big( \max_{k \le n} |S_k| \le \lambda \Big) \le \frac{(\lambda + c)^2}{\operatorname{Var}(S_n)} . $$
Equivalently, $\mathbb{P}(\max_{k \le n} |S_k| > \lambda) \ge 1 - (\lambda + c)^2 / \operatorname{Var}(S_n)$.
:::

::: proof
Let $\tau$ be the first $k \le n$ with $|S_k| > \lambda$, $\tau = \infty$ if there is none, and $T = \min(\tau, n)$. Then $S_T = \sum_{k \le n} X_k \mathbf{1}\{\tau \ge k\}$. The event $\{\tau \ge k\}$ is decided by $X_1, \ldots, X_{k-1}$, so $X_k$ is independent of it.

Square $S_T$ and take the mean. For $j < k$ the term $X_j \mathbf{1}\{\tau \ge j\} \mathbf{1}\{\tau \ge k\}$ is a function of $X_1, \ldots, X_{k-1}$, and $X_k$ has the mean $0$, so the cross terms vanish. So
$$ \mathbb{E}[S_T^2] = \sum_{k \le n} \mathbb{E}[X_k^2] \, \mathbb{P}(\tau \ge k) \ge \operatorname{Var}(S_n) \, \mathbb{P}(\tau > n) . $$
If $\tau > n$, then $|S_T| = |S_n| \le \lambda$. If $\tau = k \le n$, then $|S_{k-1}| \le \lambda$ and $|X_k| \le c$, so $|S_T| \le \lambda + c$. So $\mathbb{E}[S_T^2] \le (\lambda + c)^2$, and $\{\tau > n\}$ is the event of the lemma.
:::

::: lean lem:slaw-lower-maximal
:::

::: example ex:slaw-stay-band (Staying in a band)
For fair signs, $c = 1$ and $\operatorname{Var}(S_n) = n$, so the lemma bounds the probability that $|S_k| \le \lambda$ for all $k \le n$ by $(\lambda + 1)^2 / n$. The program computes the exact probability by a recursion over the law of $S_k$ on the paths that stay in the band.

| $n$ | $\lambda$ | exact | bound $(\lambda + 1)^2 / n$ |
| --- | --- | --- | --- |
| $10$ | $2$ | $0.3164$ | $0.9$ |
| $100$ | $2$ | $7.55 \times 10^{-7}$ | $0.09$ |
| $100$ | $5$ | $0.0388$ | $0.36$ |
| $1000$ | $20$ | $0.0775$ | $0.441$ |

The bound is weak, but it tends to $0$ when the variance tends to infinity and the band stays fixed. This is what the necessity part of the three series theorem needs.
:::

::: check chk:slaw-maximal
1. For four fair signs, compute $\mathbb{P}(\max_{k \le 4} |S_k| \ge 2)$ and compare it with Kolmogorov's bound.
2. In the proof of @thm:slaw-maximal, where is the independence used, and where the mean $0$?
3. For fair signs and $n = 100$, what bound does @lem:slaw-lower-maximal give for the probability that $|S_k| \le 4$ for all $k \le 100$?
:::
