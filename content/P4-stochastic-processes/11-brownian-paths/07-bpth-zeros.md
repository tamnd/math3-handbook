---
title: The zero set
---

::: definition def:bpth-zero-set (Zero set)
The **zero set of Brownian motion** is the random set $\mathcal{Z} = \{t \ge 0 : B_t = 0\}$.
:::

::: lean def:bpth-zero-set
:::

By @cor:bpth-zeros-near-zero, almost surely the point $0 \in \mathcal{Z}$ is a limit of other zeros. So the zeros cannot be listed in increasing order.

::: proposition prop:bpth-zero-set (The zero set is closed, unbounded and null)
Almost surely $\mathcal{Z}$ is closed and unbounded, and its Lebesgue measure is $0$.
:::

::: proof
The path is continuous, so $\mathcal{Z}$ is closed. By @thm:bpth-lil, almost surely $B$ takes positive and negative values at arbitrarily large times. Between two such times lies a zero, so $\mathcal{Z}$ is unbounded.

For the measure, let $B^n_t = B_{\lfloor nt \rfloor / n}$. The map $(t, \omega) \mapsto B^n_t(\omega)$ is constant in $t$ on each interval $[\frac kn, \frac{k+1}{n})$, so it is measurable on $[0, \infty) \times \Omega$. Each path is continuous, so $B^n_t(\omega) \to B_t(\omega)$ for all $t$ and $\omega$, and $(t, \omega) \mapsto B_t(\omega)$ is measurable. So the set $\{(t, \omega) : B_t(\omega) = 0\}$ is measurable. By Tonelli's theorem (@thm:fub-tonelli) the Lebesgue measure $\lambda(\mathcal{Z})$ is a random variable, and
$$ \mathbb{E}[\lambda(\mathcal{Z})] = \int_0^\infty \mathbb{P}(B_t = 0) \, dt = 0 , $$
since $B_t \sim N(0, t)$ has no atoms for $t > 0$. A variable that is at least $0$ and has the mean $0$ is $0$ almost surely.
:::

::: lean prop:bpth-zero-set
:::

So $\mathcal{Z}$ is large in one sense and small in another. Almost surely it contains no interval of positive length, and each fixed time $t > 0$ is almost surely outside of it. Chapter 12 proves with the strong Markov property that almost surely no zero is isolated. This does not follow from @cor:bpth-zeros-near-zero, which is about the fixed time $0$, while the other zeros are random times.

A program sees zeros only through sign changes between two grid times.

::: algorithm alg:bpth-zeros (Sign changes on dyadic grids)
```go file=examples/P4/bmpaths/bmpaths.go region=zeros
// SignChanges takes a path at the times k/2^n and returns, for each
// j = 0, ..., n, the number of intervals [k h, (k+1) h] with h = 2^-j and
// k >= 1 whose two end values have different signs.
func SignChanges(b []float64) []int {
    var out []int
    for w := len(b) - 1; w >= 1; w /= 2 {
        count := 0
        for k := w; k+w < len(b); k += w {
            if (b[k] > 0) != (b[k+w] > 0) {
                count++
            }
        }
        out = append(out, count)
    }
    return out
}
```
:::

::: lean alg:bpth-zeros
:::

::: example ex:bpth-sign-changes (How many intervals change sign?)
Let $0 < s < t$. The pair $(B_s / \sqrt s, B_t / \sqrt t)$ is Gaussian with the variances $1$ and the covariance $\sqrt{s/t}$. So it has the law of $(X, X \cos \alpha + Y \sin \alpha)$ with independent $X, Y \sim N(0, 1)$, where $\alpha \in (0, \frac\pi2)$ and $\cos \alpha = \sqrt{s/t}$. The direction of $(X, Y)$ is uniform, and the two variables have different signs for directions in two sectors of the angle $\alpha$. So
$$ \mathbb{P}(B_s B_t < 0) = \frac{\alpha}{\pi} = \frac1\pi \arctan \sqrt{\frac{t - s}{s}} . $$
For $s = kh$ and $t = (k + 1)h$ this is $\frac1\pi \arctan \frac{1}{\sqrt k}$, for every $h$. On the grid of $n$ steps in $[0, 1]$ the expected number of intervals with a sign change, without the first interval, is
$$ \frac1\pi \sum_{k=1}^{n-1} \arctan \frac{1}{\sqrt k} \sim \frac{2}{\pi} \sqrt n . $$
For $n = 2^{12}$ the sum is $40.06$, and $\frac2\pi \sqrt n = 40.74$. The Go test finds the mean $40.30$ over $4000$ paths. The path of the Go seed $4$ has $3$, $12$, $50$, $138$ and $596$ sign changes for $n = 2^4, 2^8, 2^{12}, 2^{16}$ and $2^{20}$. The fraction of the intervals with a sign change falls from $0.19$ to $0.0006$.
:::

The count grows like $\sqrt n$, while the lengths of the intervals are $\frac1n$. So on average the intervals with a sign change have a total length of about $\frac2\pi n^{-1/2}$, which tends to $0$. @fig:bpth-zeros shows them for one path. They come in groups with long gaps between them, since a zero has more zeros close to it.

::: figure fig:bpth-zeros {fig=p4-bpth-zeros width=1.0}
A simulated path with $2^{20}$ steps on $[0, 1]$, from numpy seed $4$, and below it the intervals with a sign change on the grids of mesh $2^{-4}$, $2^{-8}$, $2^{-12}$ and $2^{-16}$. There are $4$, $18$, $84$ and $334$ of them. In the two lowest rows the marks are wider than the intervals, and close marks are merged. A finer grid shows more groups, and more detail in each of them.
:::

::: check chk:bpth-zeros
1. Is $\{t \ge 0 : B_t = 1\}$ closed, unbounded and of Lebesgue measure $0$, almost surely?
2. Compute $\mathbb{P}(B_1 B_2 < 0)$ and $\mathbb{P}(B_1 B_4 < 0)$.
3. Can an interval of the grid contain a zero without a sign change? What does this mean for the counts?
:::
