---
title: The Poisson process
---

Customers come to a counter at random times, three per minute on average. Model the gaps between them as independent exponential times of mean $\frac13$ (P1, @def:exponential-law), and count the arrivals $N_t$ by time $t$. The Go function `CountStats` runs this $10^5$ times on $[0, 2]$ with seed $3$. The count $N_1$ has the mean $3.0089$ and the variance $2.9966$, and the counts of the two minutes have the covariance $-0.0068$. The frequencies of $N_1 = 0, \ldots, 5$ are
$$ 0.0488, \ 0.1487, \ 0.2237, \ 0.2240, \ 0.1679, \ 0.1019 , $$
against the Poisson probabilities $e^{-3} 3^k / k!$, which are $0.0498$, $0.1494$, $0.2240$, $0.2240$, $0.1680$ and $0.1008$. So the counts look Poisson, with mean and variance $3$, and the two minutes look independent.

::: definition def:mkv-poisson-process (Poisson process)
Let $\lambda > 0$. A **Poisson process** of rate $\lambda$ is a family $(N_t)_{t \ge 0}$ of random variables with values in $\{0, 1, 2, \ldots\}$ such that

1. $N_0 = 0$, and each path $t \mapsto N_t$ is increasing, continuous from the right, and rises only by jumps of size $1$;
2. for $0 \le t_0 < t_1 < \cdots < t_k$ the increments $N_{t_1} - N_{t_0}, \ldots, N_{t_k} - N_{t_{k-1}}$ are independent;
3. $N_t - N_s \sim \operatorname{Poisson}(\lambda (t - s))$ for $s < t$.
:::

::: lean def:mkv-poisson-process
:::

The finite-dimensional laws are fixed by parts 2 and 3, so all Poisson processes of rate $\lambda$ have the same law on the paths. The construction is the one of the counter. Let $G_1, G_2, \ldots$ be independent with the law $\operatorname{Exp}(\lambda)$, let $T_n = G_1 + \cdots + G_n$ be the arrival times, with $T_0 = 0$, and let
$$ N_t = \#\{n \ge 1 : T_n \le t\} . $$ {#eq:mkv-gaps}
By the strong law $T_n / n \to 1 / \lambda$, so almost surely $T_n \to \infty$ and $N_t$ is finite for each $t$. Part 1 holds on this event.

::: theorem thm:mkv-poisson-increments (The counts are Poisson) {lean="none: the proof needs the joint law of the arrival times of the process built from independent exponential gaps, which this library has not computed yet"}
The process @eq:mkv-gaps is a Poisson process of rate $\lambda$. Moreover, for each $t \ge 0$ the shifted process $N_{t+u} - N_t$, $u \ge 0$, is a Poisson process of rate $\lambda$ that is independent of $\mathcal{F}_t = \sigma(N_s : s \le t)$.
:::

::: proof
The vector $(G_1, \ldots, G_{n+1})$ has the density $\lambda^{n+1} e^{-\lambda (g_1 + \cdots + g_{n+1})}$ on $(0, \infty)^{n+1}$. The linear map to $(T_1, \ldots, T_{n+1})$ has the determinant $1$, so $(T_1, \ldots, T_{n+1})$ has the density $\lambda^{n+1} e^{-\lambda t_{n+1}}$ on $\{0 < t_1 < \cdots < t_{n+1}\}$. Fix $t > 0$. On the event $\{N_t = n\}$, that is $\{T_n \le t < T_{n+1}\}$, write $T_{n+1} = t + R$. The vector $(T_1, \ldots, T_n, R, G_{n+2}, G_{n+3}, \ldots, G_{n+m})$ then has the density
$$ \lambda^n e^{-\lambda t} \, \mathbf{1}_{\{0 < t_1 < \cdots < t_n < t\}} \cdot \lambda e^{-\lambda r} \cdot \prod_{j=2}^{m} \lambda e^{-\lambda g_{n+j}} $$ {#eq:mkv-poisson-density}
for $r > 0$ and $g_{n+j} > 0$. First integrate out $r$ and the $g_{n+j}$: each factor $\lambda e^{-\lambda r}$ and $\lambda e^{-\lambda g_{n+j}}$ integrates to $1$. This leaves the density $\lambda^n e^{-\lambda t}$ on the simplex $\{0 < t_1 < \cdots < t_n < t\}$. Then integrate over the simplex, which has the volume $t^n / n!$. This gives $\mathbb{P}(N_t = n) = \lambda^n e^{-\lambda t} \cdot t^n / n!$. So $N_t \sim \operatorname{Poisson}(\lambda t)$.

The density @eq:mkv-poisson-density is a product. So given $N_t = n$, the times $R, G_{n+2}, G_{n+3}, \ldots$ are independent with the law $\operatorname{Exp}(\lambda)$, and independent of $(T_1, \ldots, T_n)$. The shifted process has the arrival times $R$, $R + G_{n+2}$, and so on. So it is built by @eq:mkv-gaps from new independent exponential gaps, and it is independent of $N_t$ and $(T_1, \ldots, T_{N_t})$. These variables determine $N_s$ for each $s \le t$, and they generate $\mathcal{F}_t$. This proves the second claim. Part 3 of @def:mkv-poisson-process follows, since $N_t - N_s$ is the count by time $t - s$ of the process shifted by $s$. For part 2, apply the second claim at $t_{k-1}$: the last increment is independent of the earlier ones, which are measurable for $\mathcal{F}_{t_{k-1}}$. Induction on $k$ finishes the proof.
:::

The proof gave more than the counts. On $\{N_t = n\}$ the density of $(T_1, \ldots, T_n)$, after $R$ is integrated out, is $\lambda^n e^{-\lambda t}$ on the simplex, a constant. Divide by $\mathbb{P}(N_t = n)$.

::: proposition prop:mkv-order-statistics (Arrivals given the count) {lean="none: the proof needs the joint density of the arrival times, which this library has not computed yet"}
Given $N_t = n$, the arrival times $(T_1, \ldots, T_n)$ have the density $n! / t^n$ on $\{0 < t_1 < \cdots < t_n < t\}$. This is the law of $n$ independent uniform points of $[0, t]$, put in increasing order.
:::

The order of $n$ independent uniform points is uniform over the $n!$ orders, and the sorted vector has the density $n! / t^n$ on the simplex. So a second way to build the process on $[0, t]$ is to draw $N_t \sim \operatorname{Poisson}(\lambda t)$, then $N_t$ uniform points, and sort them. The Go code builds the process in both ways.

::: algorithm alg:mkv-poisson (The Poisson process by gaps and by order statistics) {lean="none: checked by the Go tests"}
```go file=examples/P3/markov/markov.go region=poisson
// PoissonByGaps returns the arrival times in [0, T] of a Poisson process of
// rate lambda, built from independent exponential gaps.
func PoissonByGaps(rng *rand.Rand, lambda, T float64) []float64 {
    var t []float64
    s := rng.ExpFloat64() / lambda
    for s <= T {
        t = append(t, s)
        s += rng.ExpFloat64() / lambda
    }
    return t
}

// PoissonByOrder returns the arrival times in [0, T] of a Poisson process of
// rate lambda: first the number N of arrivals, with the Poisson law of mean
// lambda T, then N uniform points of [0, T] in increasing order.
func PoissonByOrder(rng *rand.Rand, lambda, T float64) []float64 {
    n := PoissonSample(rng, lambda*T)
    t := make([]float64, n)
    for i := range t {
        t[i] = T * rng.Float64()
    }
    sort.Float64s(t)
    return t
}

// PoissonSample draws from the Poisson law of mean m by inversion of its
// distribution function.
func PoissonSample(rng *rand.Rand, m float64) int {
    u := rng.Float64()
    k, p := 0, math.Exp(-m)
    cdf := p
    for u > cdf && p > 0 {
        k++
        p *= m / float64(k)
        cdf += p
    }
    return k
}

```
:::

With seed $4$ the second method gives the mean $3.0026$, the variance $3.0100$ and the covariance $0.0123$ for the counts of the opening, and frequencies within $0.003$ of the Poisson law. @fig:mkv-poisson shows paths of the process and the law of $N_{10}$, and @fig:mkv-order-statistics tests @prop:mkv-order-statistics.

::: figure fig:mkv-poisson {fig=p3-mkv-poisson width=1.0 panels=2}
The Poisson process of rate $1$ from exponential gaps, from numpy seed $3$. (a) Three paths of $N_t$ on $[0, 20]$, with the line $t$ dashed. (b) The frequencies of $N_{10}$ in $10\,000$ runs, with the probabilities of $\operatorname{Poisson}(10)$ as dots.
:::

::: figure fig:mkv-order-statistics {fig=p3-mkv-order-statistics width=1.0 panels=2}
Processes of rate $10$ on $[0, 1]$, from numpy seed $14$, kept only when $N_1 = 10$. About $0.127$ of the runs are kept, against $\mathbb{P}(N_1 = 10) = 0.125$. (a) The arrivals of eight kept runs. (b) The arrivals of $10\,000$ kept runs, pooled, with the uniform density dashed. The Kolmogorov distance to the uniform law is $0.0036$.
:::

The law of small numbers gives the same process by a second route. Cut $[0, t]$ into $m$ pieces of length $t / m$, and in each piece put one arrival with the probability $\lambda t / m$, independently. The count in $[0, t]$ is $\operatorname{Bin}(m, \lambda t / m)$, which tends to $\operatorname{Poisson}(\lambda t)$ as $m \to \infty$ (P1, @thm:poisson-limit). Counts in disjoint intervals use disjoint pieces, so they are independent. In this sense a Poisson process is the limit of many rare and independent chances of an arrival.

::: check chk:mkv-poisson
1. Find $\mathbb{P}(T_1 > t)$ from @eq:mkv-gaps and from $N_t \sim \operatorname{Poisson}(\lambda t)$. Do they agree?
2. Find $\mathbb{E}[N_t N_s]$ for $s < t$. Hint: $N_t = N_s + (N_t - N_s)$.
3. Given $N_1 = 1$, what is the law of $T_1$? Given $N_1 = 2$, what is $\mathbb{E}[T_1]$?
:::
