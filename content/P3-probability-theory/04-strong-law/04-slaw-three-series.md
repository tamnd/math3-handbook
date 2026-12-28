---
title: The three series theorem
---

A series can converge although the variances of its terms add up to infinity. In @chk:slaw-random-series the term $X_k$ is $\pm 2^k$ with the probability $2^{-k}$ and $0$ otherwise. Then $\operatorname{Var}(X_k) = 2^k$, but $\sum_k \mathbb{P}(X_k \ne 0) = 1$, so by the first lemma of Borel and Cantelli only finitely many terms are not $0$, and the series converges. The large values are rare, and they do not matter. The method is to cut them off.

::: definition def:slaw-truncation (Truncation)
Let $X$ be a random variable and $c > 0$. The truncation of $X$ at the level $c$ is $Y = X \mathbf{1}\{|X| \le c\}$. It is bounded by $c$, so it has all moments, and $Y = X$ on the event $\{|X| \le c\}$.
:::

::: lean def:slaw-truncation
:::

For a series $\sum_n X_n$ and a level $c$, three series of numbers measure the three ways in which it can fail to converge. @fig:slaw-truncation shows them for one term: the mass beyond the level, the mean of the truncation and its spread.

::: figure fig:slaw-truncation {fig=p3-slaw-truncation width=0.8}
The density of a heavy tailed law, a Student law with one and a half degrees of freedom, cut at the level $c = 2$. The two shaded tails beyond $\pm c$ give $\mathbb{P}(|X| > c)$, the first series. The truncation $Y$ lives on $[-c, c]$; its mean (the marked point) and its variance (the bar of one standard deviation) give the second and the third series.
:::

## The theorem

::: theorem thm:slaw-three-series (Kolmogorov's three series theorem) {lean="none: this library has only one direction, that the sum converges almost surely when the three series converge, not the converse"}
Let $X_1, X_2, \ldots$ be independent, let $c > 0$, and let $Y_n = X_n \mathbf{1}\{|X_n| \le c\}$. Then $\sum_n X_n$ converges almost surely if and only if the three series
$$ \text{(i)} \ \sum_n \mathbb{P}(|X_n| > c) , \qquad \text{(ii)} \ \sum_n \mathbb{E}[Y_n] , \qquad \text{(iii)} \ \sum_n \operatorname{Var}(Y_n) $$
all converge. If one of them diverges, then $\sum_n X_n$ diverges almost surely.
:::

The last sentence comes from the 0-1 law: the series converges with the probability $0$ or $1$, and the theorem says that the probability is not $1$. Since the condition does not depend on the level, the three series converge for each $c > 0$ as soon as they converge for one. This statement is the **three series theorem**.

::: proof
Sufficiency. Suppose that the three series converge. By (iii) and @thm:slaw-variance-series applied to $Y_n - \mathbb{E}[Y_n]$, the series $\sum_n (Y_n - \mathbb{E}[Y_n])$ converges almost surely. With (ii), $\sum_n Y_n$ converges almost surely. By (i) and the first lemma of Borel and Cantelli (@thm:borel-cantelli-first), almost surely $|X_n| > c$ for only finitely many $n$. So $X_n = Y_n$ for all large $n$, and $\sum_n X_n$ converges almost surely.

Necessity. Suppose that $\sum_n X_n$ converges almost surely. Then $X_n \to 0$ almost surely, so the event $\{|X_n| > c \text{ for infinitely many } n\}$ has the probability $0$. The events $\{|X_n| > c\}$ are independent, so by the second lemma of Borel and Cantelli (@thm:borel-cantelli-second) the series (i) converges. As in the sufficiency part, $X_n = Y_n$ for all large $n$, so $\sum_n Y_n$ converges almost surely.

For (iii), we make the means $0$ by a copy. On the product space $(\Omega \times \Omega, \mathbb{P} \otimes \mathbb{P})$ of N6 (@def:fub-product-measure), put $Y_n(\omega, \omega') = Y_n(\omega)$ and $Y'_n(\omega, \omega') = Y_n(\omega')$, and let $Z_n = Y_n - Y'_n$. The $Z_n$ are independent: for finitely many $k$ and $A_k, B_k \in \sigma(X_k)$, the measure $\mathbb{P} \otimes \mathbb{P}$ of $\bigcap_k (A_k \times B_k)$ is $\prod_k \mathbb{P}(A_k) \, \mathbb{P}(B_k)$, and these rectangles form π-systems that generate $\sigma(X_k) \otimes \sigma(X_k)$ (@thm:indep-pi-system). They have the mean $0$, the bound $|Z_n| \le 2c$ and $\operatorname{Var}(Z_n) = 2 \operatorname{Var}(Y_n)$. Both $\sum_n Y_n$ and $\sum_n Y'_n$ converge almost surely, so $\sum_n Z_n$ converges almost surely, and its partial sums $T_n$ are bounded. Choose $\lambda$ with $\mathbb{P}(\sup_n |T_n| \le \lambda) \ge \frac12$. By @lem:slaw-lower-maximal, for each $n$ with $\sum_{k \le n} \operatorname{Var}(Y_k) > 0$,
$$ \frac12 \le \mathbb{P}\Big( \max_{k \le n} |T_k| \le \lambda \Big) \le \frac{(\lambda + 2c)^2}{2 \sum_{k \le n} \operatorname{Var}(Y_k)} . $$
So $\sum_k \operatorname{Var}(Y_k) \le (\lambda + 2c)^2$, and (iii) converges.

For (ii), the series $\sum_n (Y_n - \mathbb{E}[Y_n])$ converges almost surely by (iii) and @thm:slaw-variance-series. The series $\sum_n Y_n$ converges almost surely too. So there is an outcome at which both converge, and at this outcome their difference $\sum_n \mathbb{E}[Y_n]$, a series of numbers, converges.
:::

The copy $Y'_n$ is a symmetrization: $Z_n = Y_n - Y'_n$ is symmetric, and it has the mean $0$ whatever the means of the $Y_n$ are. Many proofs on random series use this trick.

## Worked series

::: example ex:slaw-random-exponents (Random exponents)
Let $U_n$ be uniform on $[0, 1]$ and $\varepsilon_n$ fair signs, all independent, and let $X_n = \varepsilon_n n^{-1/2 - U_n}$. The size of each term lies between $n^{-3/2}$ and $n^{-1/2}$, the terms of two series of @ex:slaw-power-signs, one convergent and one divergent.

Take $c = 1$. Then $|X_n| \le 1$, so (i) is $0$. The law of $X_n$ is symmetric, so $\mathbb{E}[Y_n] = 0$ and (ii) is $0$. For (iii),
$$ \operatorname{Var}(Y_n) = \mathbb{E}[n^{-1 - 2U_n}] = \int_0^1 n^{-1-2u} \, du = \frac{1 - n^{-2}}{2 n \log n} \quad (n \ge 2) , $$
and $\sum_n 1/(n \log n) = \infty$. So the series diverges almost surely.

The program sums the variances: $2.2447$ up to $N = 10^3$ and $2.5912$ up to $N = 10^6$. The sum grows like $\frac12 \log \log N$, which rises by $0.35$ from $10^3$ to $10^6$. A path up to $10^6$ terms looks like a convergent series, and only the theorem shows that it diverges.
:::

::: example ex:slaw-rare-terms (Rare large terms)
For the series of @chk:slaw-random-series, take $c = 1$. Then (i) is $\sum_k 2^{-k} = 1$, and $Y_k = 0$ for each $k$, so (ii) and (iii) are $0$. The theorem confirms that the series converges almost surely, although the sum of the variances is infinite.
:::

::: example ex:slaw-positive-terms (Series of nonnegative terms)
Let $X_n \ge 0$ be independent. Take $c = 1$. The variance of $Y_n$ is at most $\mathbb{E}[Y_n^2] \le \mathbb{E}[Y_n]$, since $0 \le Y_n \le 1$. So (iii) converges when (ii) does. Since $\min(X_n, 1) = \mathbf{1}\{X_n > 1\} + X_n \mathbf{1}\{X_n \le 1\}$, the series (i) and (ii) add up to
$$ \sum_n \Big( \mathbb{P}(X_n > 1) + \mathbb{E}[X_n \mathbf{1}\{X_n \le 1\}] \Big) = \sum_n \mathbb{E}[\min(X_n, 1)] . $$
In short, $\sum_n X_n < \infty$ almost surely if and only if $\sum_n \mathbb{E}[\min(X_n, 1)] < \infty$.
:::

::: algorithm alg:slaw-three-series (The three series of a discrete law) {lean="none: checked by the Go tests"}
For a law given by its values and their probabilities for each $n$, the program adds up to $N$ the three series of @thm:slaw-three-series at the level $c$. Each term is exact, so the only error is the tail beyond $N$. The test checks it on the terms $\pm 1/n$, where the first two series are $0$ and the third is $\sum_n n^{-2} = \pi^2/6$.

```go file=examples/P3/series/series.go region=three
for n := 1; n <= N; n++ {
    vals, probs := law(n)
    e1, e2 := 0.0, 0.0
    for i, x := range vals {
        if math.Abs(x) > c {
            p += probs[i] // the first series: a value beyond the level
            continue
        }
        e1 += probs[i] * x // the truncated mean and second moment
        e2 += probs[i] * x * x
    }
    m += e1
    v += e2 - e1*e1
}
return p, m, v
```
:::

::: check chk:slaw-three-series
1. Let $X_n$ be exponential with the mean $1/n^2$, independent. Does $\sum_n X_n$ converge almost surely? Use the three series with $c = 1$, and also a direct argument.
2. Suppose the three series converge for $c = 1$. Show directly that the series (i) converges for $c = 2$.
3. Let $X_n = \varepsilon_n$ with probability $1/n^2$ and $X_n = 0$ otherwise. Decide the convergence of $\sum_n X_n$ with the theorem and with the lemma of Borel and Cantelli.
:::
