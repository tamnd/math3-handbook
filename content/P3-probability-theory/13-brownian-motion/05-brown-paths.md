---
title: Quadratic variation and rough paths
---

Take one path on $[0, 1]$ from Lévy's construction at level $16$ (Go, seed $5$). Along the dyadic partition of mesh $2^{-j}$, add up the squares of the increments, and also their absolute values.

| mesh | $2^{-4}$ | $2^{-8}$ | $2^{-12}$ | $2^{-16}$ |
| --- | --- | --- | --- | --- |
| $\sum (\Delta B)^2$ | $1.2740$ | $0.9553$ | $1.0112$ | $0.9957$ |
| $\sum \lvert \Delta B \rvert$ | $3.36$ | $12.52$ | $51.06$ | $204.11$ |
| $\sqrt{2/\pi} \, 2^{j/2}$ | $3.19$ | $12.77$ | $51.06$ | $204.26$ |

The sums of squares settle at $1$, the length of the interval. The sums of absolute values double each time the mesh falls by $4$, and they follow $\sqrt{2/\pi} \, 2^{j/2}$. A smooth function behaves the other way round. @fig:brown-quadratic-variation shows three paths.

::: figure fig:brown-quadratic-variation {fig=p3-brown-quadratic-variation width=1.0 panels=2}
Three paths from Lévy's construction at level $16$, from numpy seed $5$. (a) The sum of the squared increments along the dyadic partition of mesh $2^{-j}$, for $j = 0, \ldots, 16$. The sums settle at $1$. (b) The base $2$ logarithm of the sum of the absolute increments, with the dashed line $\log_2\big(\sqrt{2/\pi} \, 2^{j/2}\big)$.
:::

::: definition def:brown-quadratic-variation (Quadratic variation)
Let $f : [0, t] \to \mathbb{R}$, and let $\pi$ be a partition $0 = t_0 < t_1 < \cdots < t_m = t$ with the mesh $\lvert \pi \rvert = \max_k (t_k - t_{k-1})$. Put
$$ Q(f, \pi) = \sum_{k=1}^{m} \big(f(t_k) - f(t_{k-1})\big)^2 . $$
If $Q(f, \pi_n) \to q$ along a sequence of partitions with $\lvert \pi_n \rvert \to 0$, then $f$ has the **quadratic variation** $q$ on $[0, t]$ along $(\pi_n)$.
:::

::: lean def:brown-quadratic-variation
:::

A function with a continuous derivative has the quadratic variation $0$: by the mean value theorem, $Q(f, \pi) \le \max \lvert f' \rvert^2 \sum_k (t_k - t_{k-1})^2 \le \max \lvert f' \rvert^2 \, \lvert \pi \rvert \, t$.

::: theorem thm:brown-quadratic-variation (Quadratic variation of Brownian motion)
Let $B$ be a Brownian motion, $t > 0$, and $(\pi_n)$ partitions of $[0, t]$ with $\lvert \pi_n \rvert \to 0$. Then
$$ \mathbb{E}\big[(Q(B, \pi_n) - t)^2\big] = 2 \sum_k (t_k - t_{k-1})^2 \le 2 \lvert \pi_n \rvert \, t \to 0 . $$
If $\sum_n \lvert \pi_n \rvert < \infty$, for instance for the dyadic partitions, then $Q(B, \pi_n) \to t$ almost surely.
:::

::: proof
Write $\Delta_k = B_{t_k} - B_{t_{k-1}}$ and $h_k = t_k - t_{k-1}$. Then $Q(B, \pi) - t = \sum_k (\Delta_k^2 - h_k)$. The terms are independent with the mean $0$, and since $\mathbb{E} \Delta_k^4 = 3 h_k^2$, each has the variance $3h_k^2 - h_k^2 = 2h_k^2$. The variance of the sum is $2 \sum_k h_k^2 \le 2 \lvert \pi \rvert \sum_k h_k = 2 \lvert \pi \rvert \, t$. For the second claim, Chebyshev's inequality gives $\mathbb{P}\big(\lvert Q(B, \pi_n) - t \rvert > \varepsilon\big) \le 2 \lvert \pi_n \rvert t / \varepsilon^2$. These bounds have a finite sum, and Borel and Cantelli (P1, @thm:borel-cantelli-first) give the almost sure limit.
:::

::: lean thm:brown-quadratic-variation
:::

The Go test checks the variance. For the uniform partition of $[0, 1]$ into $64$ pieces it is $2 \cdot 64 \cdot 64^{-2} = 0.03125$. Over $20\,000$ paths from seed $6$, the mean of $Q$ is $0.9984$ and its sample variance is $0.03171$.

::: algorithm alg:brown-quadratic-variation (Quadratic variation along dyadic partitions) {lean="none: checked by the Go tests"}
```go file=examples/P3/brownian/brownian.go region=qv
// QuadVar returns the sums of squared increments of a path given at the
// times k 2^-L, k = 0, ..., 2^L, along the dyadic partitions of mesh 2^-j
// for j = 0, ..., L. Entry j uses every 2^(L-j)-th point.
func QuadVar(b []float64) []float64 {
    m := len(b) - 1
    var out []float64
    for step := m; step >= 1; step /= 2 {
        q := 0.0
        for k := step; k <= m; k += step {
            d := b[k] - b[k-step]
            q += d * d
        }
        out = append(out, q)
    }
    return out
}

```
:::

::: proposition prop:brown-unbounded-variation (Unbounded variation)
Almost surely, $B$ has infinite total variation on every interval $[s, t]$ with $s < t$.
:::

::: proof
Fix rational $s < t$, and let $\pi_n$ be the dyadic partitions of $[s, t]$. Let $V(B, \pi) = \sum_k \lvert \Delta_k \rvert$. Then
$$ Q(B, \pi_n) \le \max_k \lvert \Delta_k \rvert \cdot V(B, \pi_n) . $$
By @thm:brown-quadratic-variation, applied to the shifted motion of @thm:brown-invariance, $Q(B, \pi_n) \to t - s > 0$ almost surely. The path is uniformly continuous on $[s, t]$, so $\max_k \lvert \Delta_k \rvert \to 0$. Hence $V(B, \pi_n) \to \infty$. The rational pairs are countable, and each interval contains one.
:::

::: lean prop:brown-unbounded-variation
:::

The mean variation in the table is $\mathbb{E} \lvert \Delta_k \rvert = \sqrt{2 h / \pi}$ summed over $2^j$ pieces of length $h = 2^{-j}$, which gives $\sqrt{2/\pi} \, 2^{j/2}$. So a Stieltjes integral $\int f \, dB$ cannot be defined path by path for general continuous integrands, such as $f = B$. Itô's integral in P6 uses @thm:brown-quadratic-variation instead, through the rule $(dB_t)^2 = dt$.

## No derivative anywhere

@fig:brown-zoom shows one path on three windows. It zooms in twice, each time by the factor $16$ in time. The zoom does not show a straighter curve, as it would for a differentiable function.

::: figure fig:brown-zoom {fig=p3-brown-zoom width=1.0 panels=3}
One path from Lévy's construction at level $18$, from numpy seed $6$, on windows of width $1$, $\frac1{16}$ and $\frac1{256}$ around $t = 0.4$, each at $1024$ steps. The box in each of the first two panels marks the next window. The range over a window of width $h$ is of the order $\sqrt{h}$, so the vertical scale shrinks by $4$ at each zoom.
:::

::: theorem thm:brown-nowhere-differentiable (Nowhere differentiability)
Almost surely, the path $t \mapsto B_t$ has a finite derivative at no point of $[0, \infty)$.
:::

::: proof
By the shift of @thm:brown-invariance it suffices to treat the points $t \in [0, 1)$. Suppose that $B$ has a derivative at $t$. Then there are $M$ and $m$ with $\lvert B_s - B_t \rvert \le M (s - t)$ for all $s \in [t, t + 4/m]$. Call the set of paths with such a point $t$ for given $M$ and $m$ the set $A_{M,m}$. We show that $A_{M,m}$ lies in events of arbitrarily small probability.

Let $n \ge m$, and let $k$ be the integer with $(k - 1)/n \le t < k/n$, so $1 \le k \le n$. For $j = k + 1, k + 2, k + 3$, both $j/n$ and $(j - 1)/n$ lie in $[t, t + 4/n]$. So
$$ \lvert B_{j/n} - B_{(j-1)/n} \rvert \le \lvert B_{j/n} - B_t \rvert + \lvert B_t - B_{(j-1)/n} \rvert \le \frac{8M}{n} . $$
Thus $A_{M,m}$ lies in the event
$$ \Omega_{M,n} = \bigcup_{k=1}^{n} \bigcap_{j=k+1}^{k+3} \Big\{ \lvert B_{j/n} - B_{(j-1)/n} \rvert \le \frac{8M}{n} \Big\} . $$
The three increments are independent with the law $N(0, 1/n)$, and the density of $N(0, 1)$ is at most $1/\sqrt{2\pi}$. So
$$ \mathbb{P}(\Omega_{M,n}) \le n \, \mathbb{P}\Big( \lvert Z \rvert \le \frac{8M}{\sqrt{n}} \Big)^3 \le n \Big( \frac{16 M}{\sqrt{2\pi n}} \Big)^3 \to 0 . $$
So $A_{M,m}$ lies in an event of probability $0$. The union of the countably many $A_{M,m}$ contains each path with a derivative somewhere in $[0, 1)$.
:::

::: lean thm:brown-nowhere-differentiable
:::

The proof is due to Dvoretzky, Erdős and Kakutani [@dvoretzky1961]. Three increments are needed: with two, the bound is $n \cdot (16M)^2 / (2\pi n)$, which does not tend to $0$. The proof even shows that no point has $\limsup_{s \downarrow t} \lvert B_s - B_t \rvert / (s - t) < \infty$. Paley, Wiener and Zygmund proved the theorem first, in 1933 [@paley1933b].

Compare this with N3, Chapter 9. Weierstrass's function (N3, @def:baire-weierstrass-function) is one explicit continuous function with no derivative (N3, @prop:baire-weierstrass-function). Baire's theorem shows that such functions form a residual set in $C[0, 1]$ (N3, @thm:baire-nowhere-differentiable). @thm:brown-nowhere-differentiable says that they have the full Wiener measure. Both notions of "typical" agree here.

::: check chk:brown-paths
1. Find $Q(f, \pi)$ for $f(s) = s$ and the uniform partition of $[0, 1]$ into $n$ pieces. What is its limit?
2. Find $\mathbb{E}\, Q(B, \pi)$ and $\operatorname{Var} Q(B, \pi)$ for the partition $0 < \frac14 < 1$ of $[0, 1]$.
3. Find the law of $B_t / t$. Does $\mathbb{P}(\lvert B_t / t \rvert > 1)$ tend to $0$ as $t \downarrow 0$? What does this say about a derivative of $B$ at $0$?
:::
