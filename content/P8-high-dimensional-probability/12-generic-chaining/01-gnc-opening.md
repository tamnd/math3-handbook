---
title: One net for each point
---

Consider again the points $t_k = e_k/\sqrt{1 + \log k}$ and the process $X_k = \langle g, t_k \rangle$. By @prop:chn-gap the mean of $\sup_k \lvert X_k \rvert$ is at most $2.1$, and the entropy integral is infinite. We look for the step at which chaining loses. Put $a_k = \lvert t_k \rvert = 1/\sqrt{1 + \log k}$.

## Nets with a given size

Chapter 10 fixes the radius of a net and counts its points. Now we fix the number of points and measure the distances. The level $m$ gets a set $T_m$ with at most $2^{2^m}$ points. The union bound over $2^{2^m}$ links of length $\delta$ costs about $\delta \, 2^{m/2}$. So a chain through the points nearest to $t$ costs, up to a constant,
$$ \sum_{m \ge 0} 2^{m/2} d(t, T_m) , \qquad d(t, T_m) = \min_{s \in T_m} d(s, t) . $$ {#eq:gnc-one-point}
In the proof of @thm:chn-dudley the longest link of each level stands in the sum. So that bound has the size
$$ \sum_{m \ge 0} \sup_{t} 2^{m/2} d(t, T_m) . $$ {#eq:gnc-sup-inside}
Can this number be much larger than the supremum of @eq:gnc-one-point over $t$?

::: example ex:gnc-first-points (The first $n$ points)
Let $T_0 = \{t_n\}$. For $m \ge 1$ let $T_m$ hold $t_n$ and the first $2^{2^m} - 1$ points, or all points if there are fewer.

*One point.* Let $2 \le k < n$. If $t_k \notin T_m$, then $k \ge 2^{2^m}$, so $2^m \le \log_2 k$. The distance from $t_k$ to $T_m$ is at most $\lvert t_k - t_n \rvert \le \sqrt2 \, a_k$. The sum of $2^{m/2}$ over all $m$ with $2^m \le \log_2 k$ is at most $\frac{\sqrt2}{\sqrt2 - 1} \sqrt{\log_2 k}$. Therefore
$$ \sum_{m \ge 0} 2^{m/2} d(t_k, T_m) \le \frac{2}{\sqrt2 - 1} \cdot \sqrt{\frac{\log k}{\log 2 \, (1 + \log k)}} < 5.8 . $$ {#eq:gnc-first-points}
For $k = 1$ only the term $m = 0$ is left, and it is at most $\sqrt2$. So the bound $5.8$ holds for every point and every $n$.

*All points at once.* Let $V_0, V_1, \ldots$ be any sets of points with $\lvert V_m \rvert \le 2^{2^m}$. If $2^{2^m} < n$, then some $k \le 2^{2^m} + 1$ has $t_k \notin V_m$, and its distance from each other point is more than $a_k$. So the term of the level $m$ in @eq:gnc-sup-inside is at least $2^{m/2} (1 + \log(2^{2^m} + 1))^{-1/2} \ge 0.69$. The number of these levels has the order $\log \log n$. So the sum @eq:gnc-sup-inside tends to $\infty$ with $n$, for every choice of the sets.
:::

@fig:gnc-opening shows both sums. For $k \approx 2^{2^M}$ the levels near $M$ have most of the cost. So each level has its own expensive points.

::: figure fig:gnc-opening {fig=p8-gnc-opening width=1.0 panels=2}
The points $t_k$ of Section 12.1 for a large $n$, against $\log_2 \log_2 k$. (a) The length $a_k$. The vertical dashed lines are at $k = 2^{2^m}$, and the number $m$ stands at the points that are reached at the level $m$. (b) The sum @eq:gnc-one-point for the point $t_k$ (solid), the number $5.8$ (dashed) and the partial sums of @eq:gnc-sup-inside (dots).
:::

The point near $0$ is necessary. If $T_m$ holds only the first $2^{2^m}$ points, then each of them has at least a length of about $2^{-m/2}$. So each level before $t_k$ costs at least a constant, and the sum for $t_k$ grows like $\log \log k$.

## The order of the two steps

The union bound holds for all links of all levels together, with an exception of small probability. Outside the exception we add the links of one point $t$. Only then we take the supremum over $t$. This order is **generic chaining**.

For each set $T$ we can now ask for the sets $T_m$ with the least supremum of @eq:gnc-one-point. This value bounds $\mathbb{E} \sup_t X_t$ from above, up to a constant. Is it always the truth for a Gaussian process? Talagrand proved in 1987 that it is.

::: check chk:gnc-opening
1. Which points are in $T_1$ and in $T_2$ for $n = 100$ in @ex:gnc-first-points?
2. Compute the sum @eq:gnc-one-point for $t_1$ and for $t_4$, with $n = 100$.
:::
