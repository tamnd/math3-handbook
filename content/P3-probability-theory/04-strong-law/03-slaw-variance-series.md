---
title: Series with summable variances
---

The maximal inequality controls all the partial sums after a place $m$ at once. If the variances after $m$ have a small sum, then all these partial sums stay close to $S_m$, with a probability close to $1$. This is the Cauchy criterion for the series, on an event of large probability.

## The theorem of Khinchin and Kolmogorov

::: theorem thm:slaw-variance-series (Series with summable variances)
Let $X_1, X_2, \ldots$ be independent with the mean $0$, and suppose that $\sum_n \operatorname{Var}(X_n) < \infty$. Then $\sum_n X_n$ converges almost surely. Its sum $S$ has the mean $0$ and the variance $\sum_n \operatorname{Var}(X_n)$, and $S_n \to S$ in $L^2$.
:::

::: proof
Fix $m$ and $\varepsilon > 0$, and let $M_m = \sup_{k > m} |S_k - S_m|$. By @thm:slaw-maximal, applied to $X_{m+1}, \ldots, X_n$,
$$ \mathbb{P}\Big( \max_{m < k \le n} |S_k - S_m| > \varepsilon \Big) \le \frac{1}{\varepsilon^2} \sum_{m < k \le n} \operatorname{Var}(X_k) \le \frac{1}{\varepsilon^2} \sum_{k > m} \operatorname{Var}(X_k) . $$
The events on the left increase with $n$, and their union is $\{M_m > \varepsilon\}$. By continuity from below, $\mathbb{P}(M_m > \varepsilon) \le \varepsilon^{-2} \sum_{k > m} \operatorname{Var}(X_k)$.

Let $W_m = \sup_{j, k > m} |S_j - S_k|$. Then $W_m \le 2 M_m$, and $W_m$ decreases in $m$ to a limit $W$. For each $m$,
$$ \mathbb{P}(W > 2 \varepsilon) \le \mathbb{P}(W_m > 2 \varepsilon) \le \mathbb{P}(M_m > \varepsilon) \le \frac{1}{\varepsilon^2} \sum_{k > m} \operatorname{Var}(X_k) , $$
and the right side tends to $0$ as $m \to \infty$, since the series of variances converges. So $\mathbb{P}(W > 2\varepsilon) = 0$ for each $\varepsilon$, and $W = 0$ almost surely, as a countable union over $\varepsilon = 1/j$ shows. On $\{W = 0\}$ the sequence $(S_n)$ is a Cauchy sequence of real numbers, so it converges.

For the second part, $\mathbb{E}[(S_n - S_m)^2] = \sum_{m < k \le n} \operatorname{Var}(X_k)$ for $m < n$. So $(S_n)$ is a Cauchy sequence in $L^2$, and it has a limit in $L^2$. By Chebyshev's inequality, convergence in $L^2$ gives convergence in probability. So a subsequence converges almost surely to this limit (@prop:pexp-subsequence), and the limit is $S$. Then $\mathbb{E}[S] = \lim \mathbb{E}[S_n] = 0$ and $\operatorname{Var}(S) = \lim \operatorname{Var}(S_n) = \sum_n \operatorname{Var}(X_n)$.
:::

::: lean thm:slaw-variance-series
:::

The theorem answers the first question of the chapter: the harmonic series with signs converges almost surely, since $\sum_k 1/k^2 < \infty$. Its sum has the variance $\pi^2/6$, as in @ex:slaw-harmonic-law. If the terms do not have the mean $0$, the theorem applies to $X_n - \mathbb{E}[X_n]$. So $\sum_n X_n$ converges almost surely when $\sum_n \mathbb{E}[X_n]$ converges and $\sum_n \operatorname{Var}(X_n) < \infty$.

::: example ex:slaw-uniform-terms (Uniform terms)
Let $X_n$ be uniform on $[-1/n, 1/n]$, independent. Then $\mathbb{E}[X_n] = 0$ and $\operatorname{Var}(X_n) = 1/(3n^2)$, with the sum $\pi^2/18 = 0.548$. So $\sum_n X_n$ converges almost surely, and its sum has the standard deviation $0.740$. The same holds for $X_n$ uniform on $[-n^{-0.51}, n^{-0.51}]$, with the variances $n^{-1.02}/3$, although the terms are much larger.
:::

## Series with signs

For the terms $\varepsilon_n a_n$ the variance condition is also necessary. The proof uses the lower bound of @lem:slaw-lower-maximal.

::: proposition prop:slaw-rademacher (Series with random signs)
Let $\varepsilon_1, \varepsilon_2, \ldots$ be independent fair signs, and let $a_1, a_2, \ldots$ be real numbers. If $\sum_n a_n^2 < \infty$, then $\sum_n \varepsilon_n a_n$ converges almost surely. If $\sum_n a_n^2 = \infty$, then it diverges almost surely.
:::

::: proof
The first part is @thm:slaw-variance-series, since $\operatorname{Var}(\varepsilon_n a_n) = a_n^2$.

For the second part, the event $C$ that the series converges is a tail event, so $\mathbb{P}(C)$ is $0$ or $1$ by @thm:indep-kolmogorov-01. Suppose that $\mathbb{P}(C) = 1$. The terms of a convergent series tend to $0$, and $|\varepsilon_n a_n| = |a_n|$, so $a_n \to 0$, and $|a_n| \le c$ for all $n$ for some $c$. The partial sums of a convergent series are bounded, so $\sup_n |S_n| < \infty$ almost surely. Choose $\lambda$ with $\mathbb{P}(\sup_n |S_n| \le \lambda) \ge \frac12$. For each $n$, @lem:slaw-lower-maximal gives
$$ \frac12 \le \mathbb{P}\Big( \max_{k \le n} |S_k| \le \lambda \Big) \le \frac{(\lambda + c)^2}{\sum_{k \le n} a_k^2} . $$
The right side tends to $0$ when $\sum_k a_k^2 = \infty$. This is a contradiction, so $\mathbb{P}(C) = 0$.
:::

::: lean prop:slaw-rademacher
:::

::: example ex:slaw-power-signs (The series of the terms $\pm n^{-a}$)
By @prop:slaw-rademacher, $\sum_n \varepsilon_n n^{-a}$ converges almost surely for $a > \frac12$ and diverges almost surely for $a \le \frac12$. The program computes the sum of the variances $\sum_{n \le N} n^{-2a}$ up to $N = 10^6$: it is $74.8071$ for $a = 0.4$, $5.2761$ for $a = 0.6$ and $1.6449$ for $a = 1$. For $a = 0.4$ it grows like $N^{0.2}/0.2$. For $a = 0.6$ it tends to $\zeta(1.2) = 5.5916$, but slowly: the rest after $N$ is about $N^{-0.2}/0.2 = 0.32$.

At $a = \frac12$ the variance grows like $\log N$, and @fig:slaw-opening shows the spread of the paths growing like $\sqrt{\log N}$. A simulation up to $10^6$ terms cannot tell $a = 0.5$ from $a = 0.6$ with certainty, but the theorem can.
:::

::: algorithm alg:slaw-random-series (Paths and tails of a random series) {lean="none: checked by the Go tests"}
The first part follows one path of $\sum_k \varepsilon_k a_k$ and records the partial sums at the given places. The second part estimates $\mathbb{P}(\max_{m < k \le n} |S_k - S_m| \ge \lambda)$ over many paths, and returns it with the bound $\sum_{m < k \le n} a_k^2 / \lambda^2$ of @thm:slaw-maximal. The table of @ex:slaw-tail-harmonic comes from this part.

```go file=examples/P3/series/series.go region=paths
out := make([]float64, 0, len(ns))
s, k := 0.0, 0
for _, n := range ns {
    for k < n {
        k++
        s += Sign(rng) * a(k) // the next term eps_k a_k
    }
    out = append(out, s)
}
return out
```

```go file=examples/P3/series/series.go region=tail
hits := 0
for range paths {
    s := 0.0
    for k := m + 1; k <= n; k++ {
        s += Sign(rng) * a(k)
        if math.Abs(s) >= lambda { // the path leaves the band
            hits++
            break
        }
    }
}
v := 0.0
for k := m + 1; k <= n; k++ {
    v += a(k) * a(k)
}
return float64(hits) / float64(paths), v / (lambda * lambda)
```
:::

::: check chk:slaw-variance-series
1. Does $\sum_n \varepsilon_n / (\sqrt{n} \log n)$ converge almost surely? Does $\sum_n \varepsilon_n / \sqrt{n \log n}$?
2. In the proof of @thm:slaw-variance-series, why is it not enough to show that $\mathbb{P}(|S_n - S_m| > \varepsilon) \to 0$ as $m, n \to \infty$?
3. Let $X_n$ be independent with $\mathbb{E}[X_n] = 1/n$ and $\operatorname{Var}(X_n) = 1/n^2$. Does $\sum_n X_n$ converge almost surely?
:::
