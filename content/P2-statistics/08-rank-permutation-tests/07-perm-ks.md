---
title: The Kolmogorov-Smirnov test
---

The tests so far ask about a centre. Sometimes the question is about the whole law: did these data come from the law $F_0$? The [[empirical-distribution-function|empirical distribution function]] $F_n$ (@def:desc-ecdf) estimates the whole law, and its largest distance from $F_0$ gives a [[goodness-of-fit-test]] whose null law is the same for every continuous $F_0$. Unlike the chi-squared test of @prop:hyt-pearson-lr, it needs no grouping of the data into cells.

## The statistic

::: definition def:perm-ks (Kolmogorov-Smirnov statistic)
For an i.i.d. sample with empirical distribution function $F_n$ and a continuous distribution function $F_0$, the Kolmogorov-Smirnov statistic is
$$ D_n = \sup_x |F_n(x) - F_0(x)| . $$
The **Kolmogorov-Smirnov test** of $H_0$: "the law is $F_0$" rejects for large $D_n$.
:::

::: lean def:perm-ks
:::

By the [[glivenko-cantelli-theorem|Glivenko-Cantelli theorem]], $D_n \to 0$ almost surely under $H_0$ (@thm:desc-glivenko-cantelli). Under another law $F$, $D_n$ tends to $\sup_x |F(x) - F_0(x)| > 0$. P1 stated that the law of $D_n$ under $H_0$ does not depend on $F_0$ (@prop:sim-ks-free) and left the proof as an exercise. Here is the proof, with a formula that computes $D_n$ in $n$ steps.

::: theorem thm:perm-ks-distribution-free (The statistic is free of $F_0$)
Let $X_1, \dots, X_n$ be i.i.d. with a continuous distribution function $F_0$. Then
$$ D_n = \max_{1 \le i \le n} \max\Bigl(\frac in - F_0(X_{(i)}), \; F_0(X_{(i)}) - \frac{i-1}{n}\Bigr) , $$
and $D_n$ has the law of the same expression with $F_0(X_{(i)})$ replaced by the order statistics $U_{(i)}$ of $n$ i.i.d. uniform variables on $[0, 1]$.
:::

::: proof
Write $x_{(0)} = -\infty$ and $x_{(n+1)} = \infty$, with $F_0(x_{(0)}) = 0$ and $F_0(x_{(n+1)}) = 1$. On $[x_{(i)}, x_{(i+1)})$ the function $F_n$ equals $\frac in$, and $F_0$ increases from $F_0(x_{(i)})$ to its left limit $F_0(x_{(i+1)})$, by continuity. So the supremum of $|F_n - F_0|$ there is the larger of $|\frac in - F_0(x_{(i)})|$ and $|F_0(x_{(i+1)}) - \frac in|$. Each of $\pm(\frac in - F_0(x_{(i)}))$ and $\pm(F_0(x_{(i+1)}) - \frac in)$ is at most a term of the formula, since $F_0(x_{(i)}) - \frac in < F_0(x_{(i)}) - \frac{i-1}{n}$ and $\frac in - F_0(x_{(i+1)}) < \frac{i+1}{n} - F_0(x_{(i+1)})$. Conversely each term of the formula is a value or a left limit of $F_n - F_0$ or $F_0 - F_n$. So $D_n$ is the maximum of the terms.

Let $U_i = F_0(X_i)$. For $u \in (0, 1)$, let $q = \max\{x : F_0(x) = u\}$, which exists since $F_0$ is continuous and tends to 0 and 1. Then $F_0(x) \le u$ exactly when $x \le q$, so $P(U_i \le u) = F_0(q) = u$: each $U_i$ is uniform on $[0, 1]$, and the $U_i$ are independent. Since $F_0$ is nondecreasing, $F_0(X_{(i)})$ is the $i$-th smallest of the $U_j$. So $D_n$ is the same function of $U_{(1)}, \dots, U_{(n)}$ for every continuous $F_0$.
:::

::: lean thm:perm-ks-distribution-free
:::

```go file=examples/P2/rank/ks.go region=ks
xs := slices.Sorted(slices.Values(x))
n := float64(len(xs))
d := 0.0
for i, v := range xs {
    u := F(v)
    // F_n jumps from i/n to (i+1)/n at xs[i]
    d = max(d, float64(i+1)/n-u, u-float64(i)/n)
}
return d
```

The exact law of $D_n$ for small $n$ comes from the uniform order statistics, by simulation or by an exact algorithm. For large $n$ Kolmogorov found the limit [@kolmogorov1933b]: for $t > 0$,
$$ P(\sqrt n \, D_n \le t) \to K(t) = 1 - 2 \sum_{k=1}^\infty (-1)^{k-1} e^{-2k^2 t^2} . $$ {#eq:perm-kolmogorov}
We state it without proof. Since $K(1.36) = 0.9505$ and $K(1.224) = 0.900$, the test rejects at the level 0.05 when $\sqrt n \, D_n > 1.36$. @fig:perm-kolmogorov shows how close the law of $\sqrt n D_n$ is to $K$ already for $n = 50$. Smirnov published a table of $K$ in 1948 [@smirnov1948].

::: figure fig:perm-kolmogorov {fig=p2-perm-kolmogorov width=0.68}
The empirical distribution function of 5000 simulated values of $\sqrt n D_n$ for $n = 50$ uniform points (seed 87), with Kolmogorov's limit $K(t)$ as a dashed curve.
:::

::: example ex:perm-lan-ks (Lan's waits against an exponential law)
Is the law of Lan's 12 bus waits (@ex:perm-bus-rank-sum) exponential with mean 1, that is, with a mean wait of 10 minutes? Here $F_0(x) = 1 - e^{-x}$. The sorted waits are 0.02, 0.05, 0.11, 0.21, 0.29, 0.42, 0.49, 0.59, 0.60, 0.88, 1.09 and 2.66. The largest of the 24 terms of the formula is at $x_{(9)} = 0.60$, where $F_0(0.60) = 0.451$ and $F_n(0.60) = \frac{9}{12}$, so $D_{12} = 0.75 - 0.451 = 0.299$. The limit law gives $1 - K(\sqrt{12} \cdot 0.299) = 1 - K(1.035) = 0.234$, and the exact law gives 0.191. The test does not reject (@fig:perm-ks).
:::

::: figure fig:perm-ks {fig=p2-perm-ks width=0.68}
The empirical distribution function of Lan's 12 waits (steps) against the exponential distribution function with mean 1 (curve). The vertical segment at $x = 0.60$ marks the largest gap, $D_{12} = 0.299$.
:::

::: pitfall pit:perm-ks-estimated (Parameters fitted to the same data)
The null law of $D_n$ assumes that $F_0$ is fixed before the data are seen. Suppose you fit the mean and the variance of a normal law to the data and then compute $D_n$ against the fitted law. Then $F_0$ follows the data, $D_n$ comes out smaller, and the table of $K$ gives p-values that are too large. Compute the null law by simulation from the fitted model instead, as the parametric bootstrap of Chapter 9 does (@def:boot-parametric).
:::

## Two samples

For samples $X_1, \dots, X_m$ and $Y_1, \dots, Y_n$ with empirical distribution functions $F_m$ and $G_n$, the two-sample statistic is $D_{m,n} = \sup_t |F_m(t) - G_n(t)|$. Both functions change only at data points, and the steps depend only on the order of the pooled values. So $D_{m,n}$ is a rank statistic, and under $H_0 : F = G$ with $F$ continuous its law is the same for every $F$ (@thm:perm-ranks-uniform). As $m, n \to \infty$, $\sqrt{mn/(m+n)} \, D_{m,n}$ has the limit law $K$ too.

For the bus waits, $D_{12,15} = \frac{29}{60} = 0.483$, reached at $t = 0.60$, where $F_{12}(t) = \frac{9}{12}$ and $G_{15}(t) = \frac{4}{15}$. The exact two-sided p-value, a count over the $\binom{27}{12}$ splits, is 0.061, and the limit law gives $1 - K(1.248) = 0.089$. For these small samples the limit is a poor guide.

::: check chk:perm-ks
1. One observation $x_1$ is tested against the uniform law on $[0, 1]$. Show that $D_1 = \max(u, 1 - u)$ with $u = x_1$, and find $P(D_1 \le 0.9)$.
2. For $n = 400$, which values of $D_n$ make the test reject at the level 0.05?
3. Why is $D_{m,n}$ a rank statistic?
:::
