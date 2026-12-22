---
title: A walk seen from far away
---

Two games are fair in the sense that the mean gain of a round is $0$. In the first game a round pays $+1$ or $-1$, each with the probability $\frac12$. In the second game a round pays $E - 1$, where $E$ is exponential with the mean $1$. So a player of the second game loses a little in most rounds and wins much in a few. Both gains have the variance $1$.

After ten rounds you can tell from the graph of the total gain which game was played. After $10^4$ rounds, drawn on the same sheet of paper, you cannot (@fig:dnsk-opening). Is this so for every law of the gain?

::: definition def:dnsk-rescaled-walk (Rescaled walk)
Let $\xi_1, \xi_2, \ldots$ be i.i.d. with the mean $0$ and the variance $\sigma^2 \in (0, \infty)$, and let $S_k = \xi_1 + \cdots + \xi_k$, $S_0 = 0$. The **rescaled walk** $\widetilde{W}_n$ is the continuous function on $[0, 1]$ with
$$ \widetilde{W}_n\big(\tfrac kn\big) = \frac{S_k}{\sigma \sqrt n} , \qquad k = 0, 1, \ldots, n , $$ {#eq:dnsk-rescaled}
that is linear on each interval $[\frac{k-1}{n}, \frac kn]$. We call $\xi_k$ the steps and $S$ the walk.
:::

The time shrinks by the factor $n$ and the height by $\sigma \sqrt n$. So $\widetilde{W}_n(1)$ has the variance $1$ for every $n$, and the central limit theorem says that its law tends to $N(0, 1)$.

::: figure fig:dnsk-opening {fig=p4-dnsk-opening width=1.0 panels=3}
Rescaled walks for $n = 10$, $100$ and $10^4$. In each panel one path has steps $\pm 1$ and the other has the steps $E - 1$. All are simulated, from numpy seed $13$. For $n = 10$ the edges of the first path have only two slopes.
:::

::: algorithm alg:dnsk-rescale (Rescaling a walk)
```go file=examples/P4/donsker/donsker.go region=rescale
// Rescale returns the values at the times k/n, k = 0, ..., n, of the rescaled
// walk with the given n steps. Between these times the path is linear.
func Rescale(steps []float64, sigma float64) []float64 {
    w := make([]float64, len(steps)+1)
    scale := sigma * math.Sqrt(float64(len(steps)))
    sum := 0.0
    for k, x := range steps {
        sum += x
        w[k+1] = sum / scale
    }
    return w
}
```
:::

## Two questions about the path

How likely is it that the total gain reaches $\sigma \sqrt n$ at some time up to $n$? And how likely is it that $\widetilde{W}_n$ is above $0$ for at most a tenth of the time? Both questions are about the whole path. The central limit theorem at one time does not answer them. The table gives the fractions in $20000$ simulated games, from seed $1$ for the steps $\pm 1$ and seed $2$ for the steps $E - 1$.

| | reaches $\sigma \sqrt n$: $\pm 1$ | reaches $\sigma \sqrt n$: $E - 1$ | above $0$ for at most $\frac1{10}$: $\pm 1$ | above $0$ for at most $\frac1{10}$: $E - 1$ |
| --- | --- | --- | --- | --- |
| $n = 10$ | 0.2313 | 0.2341 | 0.2480 | 0.3000 |
| $n = 100$ | 0.3220 | 0.2874 | 0.2199 | 0.2306 |
| $n = 1000$ | 0.3134 | 0.3148 | 0.2070 | 0.2142 |
| Brownian motion | 0.3173 | 0.3173 | 0.2048 | 0.2048 |

The last row belongs to a [[brownian-motion|Brownian motion]] $B$ on $[0, 1]$. Its first number is $\mathbb{P}(\max_{t \le 1} B_t \ge 1)$ from @cor:ctm-maximum. Its second number comes from the [[arcsine-law|arcsine law]] at $\frac1{10}$, by @prop:dnsk-arcsine below. The rows come closer to it, for both games.

P3 proved for the steps $\pm 1$ that the values at finitely many times converge (P3, @prop:brown-walk-fdd). It stated without a proof that the whole path converges, for all steps with a finite variance (P3, @prop:brown-donsker). This chapter proves the statement and uses it. The limit does not depend on the law of the steps, so we may compute it with the steps for which it is easiest.

There are two ways to the theorem. The first one works with laws. It needs a space of paths (@sec:dnsk-space), a condition for compactness there (@sec:dnsk-tightness), and the central limit theorem (@sec:dnsk-donsker). Then @sec:dnsk-uses finds the limit laws of the maximum, of the time above $0$ and of the last zero. The second way finds the walk inside the Brownian path (@sec:dnsk-skorokhod). It also carries over statements that hold almost surely, such as the law of the iterated logarithm (@sec:dnsk-lil).

::: check chk:dnsk-opening
1. What is the slope of $\widetilde{W}_n$ on $[\frac{k-1}{n}, \frac kn]$? What happens to a typical slope as $n \to \infty$?
2. Find the exact probability that the first game reaches $\sqrt n$ by the time $n = 4$. How does it compare with $0.3173$?
3. Suppose that the steps have the mean $m \ne 0$. What does $S_{\lfloor nt \rfloor} / \sqrt n$ do for $t > 0$ as $n \to \infty$?
:::
