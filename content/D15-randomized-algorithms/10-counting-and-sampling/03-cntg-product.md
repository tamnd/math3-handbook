---
title: Products of estimates
---

We estimate each ratio $\rho_i$ by a mean of samples, and we multiply the estimates. The ratios are bounded away from $0$, so each estimate has a small relative error. The question is how the relative errors of $\ell$ factors add up in the product. The answer uses only the means and the variances of the factors, and one inequality of Chebyshev.

::: theorem thm:cntg-product-estimator (The product estimator) {lean="none: planned for Math3/D15/Ch10Counting.lean, with the factors as independent real random variables"}
Let $c > 0$, let $s \ge 1$ and $\ell \ge 1$ be integers, and let $X_1, \dots, X_\ell$ be independent random variables with the means $\mu_i = \mathbb{E} X_i > 0$ and
$$
\operatorname{Var} X_i \le \frac{c \, \mu_i^2}{s}
    \qquad (1 \le i \le \ell).
$$
Let $Y = X_1 X_2 \cdots X_\ell$. Then $\mathbb{E} Y = \mu_1 \cdots \mu_\ell$ and
$$
\frac{\operatorname{Var} Y}{(\mathbb{E} Y)^2}
    = \prod_{i=1}^{\ell}
    \Big(1 + \frac{\operatorname{Var} X_i}{\mu_i^2}\Big) - 1
    \le \Big(1 + \frac{c}{s}\Big)^{\ell} - 1 .
$$
If moreover $0 < \varepsilon \le 1$ and $s \ge 16 c \ell/\varepsilon^2$, then $\operatorname{Var} Y/(\mathbb{E} Y)^2 \le \varepsilon^2/8$ and
$$
\mathbb{P}\big(|Y - \mathbb{E} Y| \ge \varepsilon \, \mathbb{E} Y\big)
    \le \tfrac18 .
$$
:::

::: proof
The variables are independent, so the mean of a product is the product of the means. This gives $\mathbb{E} Y = \prod \mu_i$. The squares $X_1^2, \dots, X_\ell^2$ are also independent, so
$$
\mathbb{E} Y^2 = \prod_{i=1}^{\ell} \mathbb{E} X_i^2
    = \prod_{i=1}^{\ell} \big(\mu_i^2 + \operatorname{Var} X_i\big) .
$$
Divide by $(\mathbb{E} Y)^2 = \prod \mu_i^2$ and subtract $1$. Since $\operatorname{Var} Y = \mathbb{E} Y^2 - (\mathbb{E} Y)^2$, this is the identity of the theorem. Each factor is at most $1 + c/s$, which gives the bound.

Now let $s \ge 16 c \ell/\varepsilon^2$. Since $1 + t \le e^t$ for all real $t$,
$$
\Big(1 + \frac{c}{s}\Big)^{\ell} \le e^{c \ell/s}
    \le e^{\varepsilon^2/16} .
$$
For $0 \le t \le 1$ we have $t^j \le t^2$ for $j \ge 2$, so
$$
e^t = 1 + t + \sum_{j \ge 2} \frac{t^j}{j!} \le 1 + t + t^2 (e - 2)
    \le 1 + 2t .
$$
Hence $e^{\varepsilon^2/16} - 1 \le \varepsilon^2/8$. Chebyshev's inequality (@thm:chebyshev-inequality) with the deviation $t = \varepsilon \, \mathbb{E} Y$ gives
$$
\mathbb{P}\big(|Y - \mathbb{E} Y| \ge \varepsilon \, \mathbb{E} Y\big)
    \le \frac{\operatorname{Var} Y}{\varepsilon^2 (\mathbb{E} Y)^2}
    \le \frac{\varepsilon^2/8}{\varepsilon^2} = \frac18 .
$$
:::

We call $Y$ the **product estimator** of the product $\mu_1 \cdots \mu_\ell$. Its relative variance grows like $c \ell/s$. So $s$ must grow linearly with the number $\ell$ of factors, and the total number $\ell s$ of samples grows like $\ell^2$. A factor of $\ell$ is lost because the errors of the factors add up, and the bound $(1 + c/s)^\ell - 1 \approx c\ell/s$ shows that this loss is real when all variances are near their bounds.

::: corollary cor:cntg-median-product (The median of products) {lean="none: planned for Math3/D15/Ch10Counting.lean, from the median lemma of exr:cntg-lean-median and ProbabilityTheory.HasSubgaussianMGF.measure_sum_ge_le_of_iIndepFun"}
Under the hypotheses of @thm:cntg-product-estimator with $s \ge 16 c \ell/\varepsilon^2$, let $0 < \delta < 1$, and let $M$ be the median of $2k + 1$ independent copies of $Y$, where $2k + 1 \ge 8 \ln(1/\delta)$. Then
$$
\mathbb{P}\big((1 - \varepsilon) \mathbb{E} Y \le M
    \le (1 + \varepsilon) \mathbb{E} Y\big) \ge 1 - \delta .
$$
If all copies are positive, the median of the reciprocals $1/Y$ is $1/M$.
:::

::: proof
By @thm:cntg-product-estimator each copy $Z_j$ satisfies $\mathbb{P}(|Z_j - \mathbb{E} Y| > \varepsilon \, \mathbb{E} Y) \le \frac18 \le \frac14$. The median trick (@prop:bins-median-trick) with $\theta = \mathbb{E} Y$ and the error $\varepsilon \, \mathbb{E} Y$ gives $\mathbb{P}(|M - \mathbb{E} Y| > \varepsilon \, \mathbb{E} Y) \le \delta$. This is the claim. For the last sentence, $t \mapsto 1/t$ reverses the order of positive numbers. So the copy in the middle place is the same for the copies and for their reciprocals, as the number of copies is odd.
:::

## Matchings with exact samples

Suppose that we can draw exactly uniform matchings of each graph $G_i$. Fix $s$, and for each $i$ draw $s$ independent uniform matchings of $G_i$, with new random bits for each $i$. Let $X_i$ be the share of these matchings that do not contain $e_i$. Then $s X_i$ has the binomial law with the parameters $s$ and $\rho_i$, so $\mathbb{E} X_i = \rho_i$ and
$$
\operatorname{Var} X_i = \frac{\rho_i (1 - \rho_i)}{s}
    = \frac{\rho_i^2}{s} \Big(\frac{1}{\rho_i} - 1\Big)
    \le \frac{\rho_i^2}{s} ,
$$
since $\rho_i \ge \frac12$ by @prop:cntg-matching-ratios. So @thm:cntg-product-estimator holds with $c = 1$ and $\ell = m$. Run the method with $\varepsilon/2$ in place of $\varepsilon$, so with $s = \lceil 64 m/\varepsilon^2 \rceil$. Then with probability at least $\frac78$ the product $Y$ lies within the factor $1 \pm \varepsilon/2$ of $\mathbb{E} Y = 1/|\mathcal{M}(G)|$. For $\varepsilon \le 1$ we have $1/(1 + \varepsilon/2) \ge 1 - \varepsilon$ and $1/(1 - \varepsilon/2) \le 1 + \varepsilon$, the second since $(1 + \varepsilon)(1 - \varepsilon/2) = 1 + \varepsilon(1 - \varepsilon)/2 \ge 1$. So $1/Y$ lies within the factor $1 \pm \varepsilon$ of $|\mathcal{M}(G)|$. The median of $\lceil 8 \ln(1/\delta) \rceil$ runs, rounded up to an odd number, gives an $(\varepsilon, \delta)$ estimate by @cor:cntg-median-product. If a run gives $Y = 0$, put $1/Y = +\infty$. The map $y \mapsto 1/y$ reverses the order, so the median of the reciprocals is still $1/M$, and $M > 0$ on the event of @cor:cntg-median-product.

```go file=examples/D15/counting/counting.go region=product
// ProductMatchings runs the product estimator for the number of matchings of
// g once, with s exact samples for each ratio. It returns the estimate 1/Y
// and the product Y of the sample means.
func ProductMatchings(g *Graph, s int, rng *rand.Rand) (float64, float64) {
    y := 1.0
    for i := 1; i <= len(g.Edges); i++ {
        gi := NewCounter(g.Prefix(i))
        e := g.Edges[i-1]
        hit := 0
        for k := 0; k < s; k++ {
            if !gi.Sample(gi.All(), rng).Has(e) {
                hit++
            }
        }
        y *= float64(hit) / float64(s)
    }
    if y == 0 {
        return 0, 0
    }
    return 1 / y, y
}

```

The function `Sample` of the package draws an exactly uniform matching of a small graph. It walks down the tree of @ex:cntg-self-reducible and uses exact counts, as @exr:cntg-exact-sampler explains. Exact counts are only possible for small graphs, so this is a test of the estimator and not a method for large graphs. For large graphs the samples come from a Markov chain, and @sec:cntg-jvv-counting deals with the bias that the chain leaves.

::: example ex:cntg-path8 (The path with eight vertices)
The path $P_n$ with $n$ vertices has $2, 3, 5, 8, 13, 21, 34$ matchings for $n = 2, \dots, 8$, the Fibonacci numbers (@exr:cntg-fibonacci). Take the edges of $P_8$ in their order along the path. Then $G_i$ is the path with $i$ edges and $i + 1$ vertices, plus isolated vertices, and the ratios are
$$
\rho_1, \dots, \rho_7 = \tfrac12, \tfrac23, \tfrac35, \tfrac58,
    \tfrac{8}{13}, \tfrac{13}{21}, \tfrac{21}{34} .
$$
For $\varepsilon = \frac12$, $c = 1$ and $\ell = 7$, the theorem asks for $s = \lceil 16 \cdot 7 \cdot 4 \rceil = 448$ samples for each ratio. The program `TestNumbersPathVariance` computes the exact relative variance $\prod (1 + (1 - \rho_i)/(s \rho_i)) - 1 \approx 0.01037$. The bound of the theorem is $(1 + \frac{1}{448})^7 - 1 \approx 0.01573$, and $\varepsilon^2/8 = 0.03125$. @fig:cntg-variance shows the exact value and the bound as functions of $s$.

The program `TestNumbersPathSimulation` runs the estimator $10000$ times with the generator `rand.NewPCG(2026, 10)`. The mean of the estimates $1/Y$ is $34.35$, with the $95\%$ interval $34.35 \pm 0.07$, and their standard deviation is $3.53$. Of the $10000$ estimates, $9999$ lie within $50\%$ of $34$ and $6709$ lie within $10\%$.
:::

::: figure fig:cntg-variance {fig=d15-cntg-variance width=0.85}
The relative variance of the product estimator for $P_8$ against the number $s$ of samples for each ratio, on logarithmic axes. The upper curve is the bound $(1 + 1/s)^7 - 1$ of @thm:cntg-product-estimator, the lower curve is the exact value, and the line is $\varepsilon^2/8$ for $\varepsilon = \frac12$. The mark is at $s = 448$.
:::

::: pitfall pit:cntg-reciprocal-bias (The reciprocal is biased)
The mean $34.35$ of the estimates in @ex:cntg-path8 is above the true count $34$, and the $95\%$ interval does not contain $34$. This is not an error of the program. The function $t \mapsto 1/t$ is convex on $(0, \infty)$, so Jensen's inequality gives $\mathbb{E}[1/Y] \ge 1/\mathbb{E} Y$, with equality only when $Y$ is constant. The theorem does not claim that $1/Y$ is unbiased. It claims that $1/Y$ has a small relative error with a high probability, and this is what a scheme needs.
:::

::: check chk:cntg-product

1. How many samples for each ratio does @thm:cntg-product-estimator ask for when $c = 1$, $\ell = 7$ and $\varepsilon = \frac14$?
2. Why must the samples for different ratios use independent random bits?
:::
