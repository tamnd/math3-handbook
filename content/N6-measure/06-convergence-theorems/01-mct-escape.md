---
title: Three ways to lose mass
---

In this chapter $(X, \mathcal{A}, \mu)$ is a measure space, and on $\mathbb{R}$ or $[0, \infty)$ the measure is Lebesgue measure $m$. We write $\int f$ for $\int f \, d\mu$ when the measure is clear.

## The three sequences

Take again the three sequences of @fig:mct-opening:
$$ s_n = \mathbf{1}_{[n, n + 1]}, \qquad t_n = n \mathbf{1}_{(0, 1/n)}, \qquad w_n = \tfrac1n \mathbf{1}_{[0, n]} \qquad (n \ge 1). $$
Each has integral $1$: a rectangle of width $1$ and height $1$, of width $\frac1n$ and height $n$, and of width $n$ and height $\frac1n$. Each tends to $0$ at every point $x \ge 0$:

- $s_n(x) = 0$ as soon as $n > x$;
- $t_n(0) = 0$, and for $x > 0$, $t_n(x) = 0$ as soon as $\frac1n \le x$;
- $0 \le w_n(x) \le \frac1n$.

So $\int \lim_n f_n = 0$ but $\lim_n \int f_n = 1$ for each of them. The mass goes to infinity in three different directions. The bump runs away to the right, the spike runs up, and the plateau spreads out so thinly that no point keeps any of it. The third sequence even converges uniformly, since $\sup w_n = \frac1n$. So uniform convergence, which is enough for the Riemann integral on $[a, b]$ (@prop:nsp-integral-limit), is not enough on a set of infinite measure.

## Envelopes

A function $g$ is an envelope of a sequence $(f_n)$ if $|f_n| \le g$ for all $n$. The smallest envelope is $\sup_n |f_n|$. If some envelope is integrable, then so is the smallest one, and @sec:mct-dominated shows that then no mass can be lost. The three envelopes in the next example are not integrable, and @fig:mct-no-envelope in @sec:mct-dominated draws the third.

::: example ex:mct-envelopes
1. The bumps cover $[0, \infty)$, so $\sup_n s_n = 1$ on $[0, \infty)$, with integral $\infty$.
2. For $x \in (\frac{1}{k + 1}, \frac1k)$ we have $t_n(x) = n$ for $n \le k$ and $t_n(x) = 0$ for $n > k$. So $\sup_n t_n = k$ there, and
$$ \int_{1/(K + 1)}^{1} \sup_n t_n \, dm = \sum_{k=1}^{K} k \Big(\frac1k - \frac1{k + 1}\Big) = \sum_{k=1}^{K} \frac{1}{k + 1}. $$
3. For $x \in (k - 1, k]$ we have $w_n(x) = \frac1n$ for $n \ge k$ and $0$ for $n < k$, so $\sup_n w_n = \frac1k$ there, and
$$ \int_0^K \sup_n w_n \, dm = \sum_{k=1}^{K} \frac1k. $$
:::

In parts 2 and 3 the integrals are partial sums of the harmonic series, so they tend to $\infty$ as $K \to \infty$. The smallest envelope of each sequence has integral $\infty$.

::: algorithm alg:mct-escape (Envelope integrals of the three sequences)
1. given a cut-off level $K$
2. set $A = 0$ and $B = 0$
3. for $k = 1, 2, \dots, K$
4. | set $A = A + \frac1k$, the envelope of the plateaus on $(k - 1, k]$
5. | set $B = B + k \big(\frac1k - \frac1{k + 1}\big)$, the envelope of the spikes on $(\frac1{k + 1}, \frac1k)$
6. return $K$, $A$ and $B$, the envelope integrals of the bumps over $[0, K]$, of the plateaus over $[0, K]$ and of the spikes over $(\frac1{K + 1}, 1]$
:::

Steps 3 to 5 are these lines of the Go package, in exact fractions.

```go file=examples/N6/limits/limits.go region=escape
spread, spike = new(big.Rat), new(big.Rat)
for j := int64(1); j <= int64(k); j++ {
    spread.Add(spread, big.NewRat(1, j))
    width := new(big.Rat).Sub(big.NewRat(1, j), big.NewRat(1, j+1))
    spike.Add(spike, width.Mul(width, big.NewRat(j, 1)))
}
```

For $K = 4$ it returns $4$, $\frac{25}{12}$ and $\frac{77}{60}$, and for $K = 1000$ the last two are about $7.49$ and $6.49$. They grow like $\ln K$, slowly, but without bound.

## What the theorems rule out

Each theorem of this chapter forbids some of the three escapes. The last row uses uniform integrability, which @sec:mct-uniform-integrability defines.

| Theorem | Hypothesis | Bump | Spike | Plateau |
| --- | --- | --- | --- | --- |
| Monotone convergence | $0 \le f_1 \le f_2 \le \cdots$ | not increasing | not increasing | not increasing |
| Dominated convergence | an integrable envelope | envelope not integrable | envelope not integrable | envelope not integrable |
| Vitali | uniformly integrable, $\mu(X) < \infty$ | $\mu(X) = \infty$ | not uniformly integrable | $\mu(X) = \infty$ |

Fatou's lemma allows all three. It says that mass can be lost in the limit but never created.

::: check chk:mct-escape
1. Find $\int \lim_n f_n$ and $\lim_n \int f_n$ for $f_n = \mathbf{1}_{[n, 2n]}$ on $[0, \infty)$, and find the smallest envelope.
2. Does $t_n = n \mathbf{1}_{(0, 1/n)}$ converge uniformly on $(0, 1]$?
3. Let $f_n = n^2 \mathbf{1}_{(0, 1/n)}$. Find $\lim_n \int f_n$. Which way does the mass go?
:::
