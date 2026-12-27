---
title: Computing
---

A program can apply the delta method without a formula for the derivative. Let the estimate be $\varphi(\bar X)$ for vectors $X_1, \ldots, X_n$. By @thm:dlth-delta its error is nearly the mean of the numbers $\dot\varphi \, (X_i - \mu)$. We put $\bar X$ for $\mu$ and a difference quotient for the derivative.

::: algorithm alg:dlth-delta (Delta method with a numeric derivative)
Input: the rows $x_1, \ldots, x_n \in \mathbb{R}^d$ and a function $\varphi$. Output: the estimate and its standard error.

1. Compute the mean $m$ of the rows and the estimate $\varphi(m)$.
2. For each $j$ let $g_j = \big( \varphi(m + h e_j) - \varphi(m - h e_j) \big) / 2h$ with a small $h$.
3. The standard error is $\frac1n \big( \sum_i (g \cdot (x_i - m))^2 \big)^{1/2}$.
:::

```go file=examples/P7/asymp/asymp.go region=delta
g := make([]float64, len(m)) // the derivative of phi at the mean m
for j := range m {
    h := 1e-5 * (1 + math.Abs(m[j]))
    up, down := slices.Clone(m), slices.Clone(m)
    up[j] += h
    down[j] -= h
    g[j] = (phi(up) - phi(down)) / (2 * h)
}
sum := 0.0
for _, x := range rows {
    d := 0.0
    for j := range m {
        d += g[j] * (x[j] - m[j])
    }
    sum += d * d
}
return phi(m), math.Sqrt(sum) / float64(len(rows))
```

No covariance matrix is stored. The error of step 2 has the order $h^2$ from Taylor's formula and $10^{-16}/h$ from rounding, so $h$ near $10^{-5}$ is good.

## Two more intervals

*Likelihood ratio.* The set $\{ t : Q_n^L(t) \le 3.841 \}$ is an interval if $Q_n^L$ falls up to the estimate and rises after it. Bisection finds the two ends.

```go file=examples/P7/asymp/asymp.go region=ends
search := func(in, out float64) float64 {
    for range 100 {
        mid := (in + out) / 2
        if q(mid) <= c {
            in = mid
        } else {
            out = mid
        }
    }
    return in
}
return search(est, lo), search(est, hi)
```

*Bootstrap-t.* Draw $B$ samples from the data, and compute for each one $t^* = (\varphi(\bar X^*) - \varphi(\bar X))/\mathrm{se}^*$ with its own standard error from @alg:dlth-delta. The quantiles of the $t^*$ replace $\pm 1.96$. The upper quantile gives the lower end.

```go file=examples/P7/asymp/asymp.go region=bootstrap
t, star := make([]float64, B), make([][]float64, len(rows))
for i := range t {
    for j := range star {
        star[j] = rows[rng.IntN(len(rows))]
    }
    e, s := Delta(star, phi)
    t[i] = (e - est) / s
}
slices.Sort(t)
k := int(alpha / 2 * float64(B))
return est - t[B-1-k]*se, est - t[k]*se
```

::: example ex:dlth-three-intervals (Three intervals for one correlation)
For a correlation the rows are $(x, y, x^2, y^2, xy)$, with $\varphi$ from @ex:dlth-correlation. For normal pairs the best means and variances for a fixed $\rho$ can be found by hand, and
$$ Q_n^L(\rho) = n \ln \frac{(1 - \rho r)^2}{(1 - \rho^2)(1 - r^2)} . $$
We simulate $50$ normal pairs and correct them by a linear map so that $r = 0.6$ exactly.

| Method | Interval | Needs normal pairs |
| --- | --- | --- |
| delta method, standard error $0.0900$ | $(0.424, 0.776)$ | no |
| likelihood ratio | $(0.392, 0.750)$ | yes |
| bootstrap-t, $B = 4000$ | $(0.367, 0.782)$ | no |
| Fisher's logarithm | $(0.386, 0.753)$ | yes |

The first interval is symmetric about $0.6$, but the law of $r$ is skew (@fig:dlth-correlation). The other three reach further to the left. The likelihood ratio agrees with Fisher's interval to two decimals without a choice of scale. The bootstrap-t interval is wider: it pays for the estimation of the fourth moments.
:::

A better scale helps the first and the third method. With $z(\varphi)$ in place of $\varphi$ in @alg:dlth-delta the interval is no longer symmetric in $\rho$. The interval from the likelihood ratio does not change (@exr:dlth-invariance).

::: check chk:dlth-computing
1. What does @alg:dlth-delta return for $d = 1$ and $\varphi(x) = x$?
2. Why does the upper quantile of $t^*$ give the lower end of the interval?
3. How many times does the bootstrap-t method evaluate $\varphi$ for $d = 5$ and $B = 4000$?
:::
