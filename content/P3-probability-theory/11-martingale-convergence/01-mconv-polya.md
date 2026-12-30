---
title: Pólya's urn
---

Let an urn hold $r$ red and $b$ blue balls, with integers $r, b \ge 1$. At each step we draw a ball uniformly, and put it back with one more ball of its colour. After $n$ draws the urn holds $n + r + b$ balls, $R_n$ of them red, and $M_n = R_n / (n + r + b)$. This is **Pólya's urn**. As in @ex:mart-polya, the next draw is red with probability $M_n$ given the past, so
$$ \mathbb{E}[M_{n+1} \mid \mathcal{F}_n] = \frac{R_n + M_n}{n + r + b + 1} = M_n , $$
and $(M_n)$ is a martingale with values in $[0, 1]$.

## The law of the draws

Take a sequence of $n$ draws with $k$ red. The $i$-th red draw comes when the urn holds $r + i - 1$ red balls, and the $j$-th blue draw when it holds $b + j - 1$ blue balls. The numbers of balls run through $r + b, \ldots, r + b + n - 1$ whatever the order of the draws. So the sequence has the probability
$$ \frac{r (r + 1) \cdots (r + k - 1) \cdot b (b + 1) \cdots (b + n - k - 1)}{(r + b)(r + b + 1) \cdots (r + b + n - 1)} = \frac{B(r + k, \, b + n - k)}{B(r, b)} , $$
where $B(x, y) = \Gamma(x) \Gamma(y) / \Gamma(x + y)$ is the beta function. It depends on $k$ only, so the draws are exchangeable, and
$$ \mathbb{P}(R_n = r + k) = \binom{n}{k} \frac{B(r + k, \, b + n - k)}{B(r, b)} , \qquad k = 0, \ldots, n . $$ {#eq:mconv-beta-binomial}
This is the beta-binomial law. Since $B(x, y) = \int_0^1 \theta^{x - 1} (1 - \theta)^{y - 1} \, d\theta$, the probability of each sequence with $k$ red draws is
$$ \int_0^1 \theta^k (1 - \theta)^{n - k} \, \beta_{r,b}(\theta) \, d\theta , \qquad \beta_{r,b}(\theta) = \frac{\theta^{r-1} (1 - \theta)^{b-1}}{B(r, b)} . $$ {#eq:mconv-mixture}
So the draws have the law of the tosses of a coin whose bias $\Theta$ is first drawn from the beta density $\beta_{r,b}$. For $r = b = 1$ this is the coin with a uniform bias of @prop:cexp-random-bias, and $\mathbb{P}(R_n = k + 1) = \frac{1}{n + 1}$.

::: algorithm alg:mconv-polya (Pólya's urn and its exact law) {lean="none: checked by the Go tests"}
```go file=examples/P3/mconv/mconv.go region=polya
// PolyaPath runs Pólya's urn from r red and b blue balls for n draws. Each
// draw picks a ball uniformly and returns it with one more ball of its
// colour. The result holds the fractions of red balls M_0, ..., M_n.
func PolyaPath(rng *rand.Rand, r, b, n int) []float64 {
    m := make([]float64, n+1)
    red, total := r, r+b
    m[0] = float64(red) / float64(total)
    for k := 1; k <= n; k++ {
        if rng.IntN(total) < red {
            red++
        }
        total++
        m[k] = float64(red) / float64(total)
    }
    return m
}

// BetaBinomial returns the probability that k of the first n draws of the urn
// from r red and b blue balls are red:
// C(n, k) B(r + k, b + n - k) / B(r, b), with B the beta function.
func BetaBinomial(r, b, n, k int) float64 {
    if k < 0 || k > n {
        return 0
    }
    return math.Exp(lchoose(n, k) + lbeta(r+k, b+n-k) - lbeta(r, b))
}

```
:::

The Go test checks that @eq:mconv-beta-binomial sums to $1$ and is uniform for $r = b = 1$. The function `PolyaLimits` runs $10^5$ urns for $1000$ draws. With seed $2$ and $r = b = 1$, the Kolmogorov distance between the law of $M_{1000}$ and the uniform law is $0.00292$. With seed $3$, $r = 1$ and $b = 2$, the distance to the law with the density $2(1 - x)$ is $0.00261$. @fig:mconv-polya-limit shows the law for $r = 1$, $b = 2$ on a smaller run, and the law for $r = 2$, $b = 3$.

::: figure fig:mconv-polya-limit {fig=p3-mconv-polya-limit width=1.0 panels=2}
The fraction $M_{1000}$ of red balls in $10\,000$ urns from numpy seed $2$, as a histogram with the beta density $\beta_{r,b}$. (a) From $r = 1$ and $b = 2$, against $2(1 - x)$; the Kolmogorov distance is $0.0067$. (b) From $r = 2$ and $b = 3$, against $12 x (1 - x)^2$; the distance is $0.0080$.
:::

## The question

From @eq:mconv-beta-binomial, the law of $M_n$ tends to the beta law $\beta_{r,b}$ (@prop:mconv-polya). This says nothing about one run. Independent uniform variables $U_1, U_2, \ldots$ converge in law, and yet no path converges. The coin of @eq:mconv-mixture suggests more. Given $\Theta = \theta$, the strong law gives $R_n / n \to \theta$, so we expect $M_n \to \Theta$ along each run. @sec:mconv-doob proves the convergence from the martingale property, with no coin, and @prop:mconv-polya finds the law of the limit.

::: check chk:mconv-polya
1. The urn holds $2$ red balls and $1$ blue ball. Find the probability that the first three draws are red, blue, red, and check it with the formula for one sequence.
2. For $r = b = 1$, find $\mathbb{P}(M_2 = \frac12)$.
3. Why are the draws of the urn not independent?
:::
