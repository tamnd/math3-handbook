---
title: Growth in a random environment
---

Good years and bad years come in a random order. Let a population double in a good year and keep $45\%$ of its members in a bad year, each with probability $1/2$. The mean factor is $1.225$ per year. Does the population grow?

## The mean and the typical path

::: theorem thm:popm-geometric-mean (Typical growth and mean growth) {lean="none: the proof uses the strong law of large numbers of P3; Mathlib has a strong law, but not this model"}
Let $\lambda_1, \lambda_2, \ldots$ be i.i.d. random variables with $\lambda_1 > 0$ and $\mathbb{E} \lvert \ln \lambda_1 \rvert < \infty$. Let $N_0 > 0$ be a number, and let $N_t = \lambda_t N_{t-1}$ for $t \ge 1$. Then:

1. $\frac1t \ln N_t \to \mathbb{E} \ln \lambda_1$ almost surely.
2. $\mathbb{E} N_t = N_0 (\mathbb{E} \lambda_1)^t$, where $\mathbb{E} \lambda_1 \in (0, \infty]$.
3. $e^{\mathbb{E} \ln \lambda_1} \le \mathbb{E} \lambda_1$, with equality if and only if $\lambda_1$ is almost surely constant.
4. If $\mathbb{E} \ln \lambda_1 < 0$, then $N_t \to 0$ almost surely. If $\mathbb{E} \ln \lambda_1 > 0$, then $N_t \to \infty$ almost surely.
:::

::: proof
*Part 1.* We have $\ln N_t = \ln N_0 + \sum_{s=1}^t \ln \lambda_s$. The terms $\ln \lambda_s$ are i.i.d. and integrable, so @prop:slaw-iid-truncation gives $\frac1t \sum_{s \le t} \ln \lambda_s \to \mathbb{E} \ln \lambda_1$ almost surely ([[kolmogorov-strong-law]]). Also $\frac1t \ln N_0 \to 0$.

*Part 2.* The factors are independent and $\ge 0$, so the mean of the product $N_t = N_0 \lambda_1 \cdots \lambda_t$ is the product of the means. This holds also when a mean is $\infty$, by monotone convergence.

*Part 3.* Let $\mu = \mathbb{E} \ln \lambda_1$ and $X = \ln \lambda_1$. Since $e^y \ge 1 + y$, with equality only at $y = 0$, we have $e^X \ge e^\mu (1 + X - \mu)$, with equality only where $X = \mu$. Take the mean: $\mathbb{E} \lambda_1 \ge e^\mu (1 + \mu - \mu) = e^\mu$. If $\mathbb{E} \lambda_1 = e^\mu$, then the difference $e^X - e^\mu(1 + X - \mu) \ge 0$ has the mean $0$, so it is $0$ almost surely, and $X = \mu$ almost surely. The converse is clear.

*Part 4.* Let $\mu < 0$. By part 1, almost surely $\ln N_t \le t \mu / 2$ for all large $t$, so $\ln N_t \to -\infty$. The case $\mu > 0$ is the same with $\ln N_t \ge t \mu / 2$.
:::

So the mean grows at the rate $\ln \mathbb{E} \lambda$. But almost every path grows at the rate $\mathbb{E} \ln \lambda$, which is smaller unless the years are all alike. The number $e^{\mathbb{E} \ln \lambda}$ is the geometric mean of the factor. Lewontin and Cohen made this point in 1969, in these words. "Even though the expectation of population size may grow infinitely large with time, the probability of extinction may approach unity, owing to the difference between the geometric and arithmetic mean growth rates" [@lewontincohen1969, Abstract].

::: example ex:popm-good-bad (Two sorts of years)
Let $\lambda = 2$ or $\lambda = 0.45$, each with probability $1/2$. Then $\mathbb{E} \lambda = 1.225$, and $\mathbb{E} N_{20} = 1.225^{20} N_0 = 57.9 \, N_0$. But
$$ \mathbb{E} \ln \lambda = \tfrac12 (\ln 2 + \ln 0.45) = \tfrac12 \ln 0.9 = -0.0527 , $$
so almost every path tends to $0$, with the typical factor $e^{-0.0527} = 0.9487$ per year. After 20 years with 10 good years, $N_{20} = 0.9^{10} N_0 = 0.349 \, N_0$. A path with $k$ good years in 20 reaches the mean $57.9 \, N_0$ only if $2^k \, 0.45^{20 - k} \ge 1.225^{20}$, that is, $k \ge 14$. This has the probability $2^{-20} \sum_{k=14}^{20} \binom{20}{k} = 0.058$. The mean is high because of these few lucky paths.
:::

@fig:popm-random shows paths of this example.

::: figure fig:popm-random {fig=c23-popm-random width=0.7}
Twenty paths of $\ln N_t$ for @ex:popm-good-bad, with $N_0 = 1$ and $t = 0, 1, \dots, 100$. The upper line is $t \ln 1.225$, the logarithm of the mean $\mathbb{E} N_t$. The lower line is $t \, \mathbb{E} \ln \lambda = -0.0527 \, t$, the typical path of @thm:popm-geometric-mean.
:::

::: pitfall pit:popm-many-populations (Many populations in one environment)
The mean $\mathbb{E} N_t$ is the average over many populations that each meet their own sequence of years. Plants in one field meet the same years. Their total is then one path, and it follows the rate $\mathbb{E} \ln \lambda$, not $\ln \mathbb{E} \lambda$. In @ex:popm-good-bad, a field of a million plants still dies out, since every plant has the same factor in each year.
:::

## Random matrices

With classes, each year has its own projection matrix $A_t$, and $n(t) = P_t \, n(0)$ with $P_t = A_t \cdots A_1$. Fix a norm on $\mathbb{R}^m$ and its operator norm on matrices, which is submultiplicative: $\lVert M M' \rVert \le \lVert M \rVert \, \lVert M' \rVert$. Write $\ln 0 = -\infty$ and $\ln^+ x = \max(0, \ln x)$. The rate of the means comes from a lemma on sequences.

::: lemma lem:popm-fekete (Subadditive sequences) {lean="none: Mathlib has Fekete's lemma for real sequences, Subadditive.tendsto_lim, but not with the value minus infinity"}
Let $a_t \in [-\infty, \infty)$ for $t \ge 1$, with $a_{s+t} \le a_s + a_t$ for all $s, t \ge 1$. Then $a_t / t \to \gamma = \inf_{t \ge 1} a_t / t$, a limit in $[-\infty, \infty)$.
:::

::: proof
Each $a_t / t \ge \gamma$, so it suffices to show $\limsup a_t / t \le c$ for each real $c > \gamma$. Choose $k$ with $a_k / k < c$. Each $t > k$ is $t = q k + j$ with $q \ge 1$ and $1 \le j \le k$, and the inequality gives $a_t \le q a_k + a_j$. If $a_k = -\infty$, then $a_t = -\infty$ for all $t > k$. If not, let $M = \max(0, a_1, \ldots, a_k) < \infty$. Then $a_t / t \le (q k / t)(a_k / k) + M / t$. As $t \to \infty$, $q k / t \to 1$ and $M / t \to 0$, so $\limsup a_t / t \le a_k / k < c$.
:::

::: proposition prop:popm-random-matrices (Growth with random matrices) {lean="none: the proof is the subadditive lemma above, with values in the extended reals that the Mathlib form does not take"}
Let $A_1, A_2, \ldots$ be i.i.d. random real $m \times m$ matrices with $\mathbb{E} \ln^+ \lVert A_1 \rVert < \infty$, and let $a_t = \mathbb{E} \ln \lVert P_t \rVert$.

1. Each $a_t$ lies in $[-\infty, \infty)$, and $\frac1t a_t \to \gamma = \inf_t a_t / t$, with $-\infty \le \gamma < \infty$.
2. (Stated.) Almost surely, $\frac1t \ln \lVert P_t \rVert \to \gamma$.
3. Let all $A_t \ge 0$, let $n(0) > 0$, and take the norm $\lVert x \rVert_1 = \sum_i \lvert x_i \rvert$. Then $\frac1t \ln \lVert n(t) \rVert_1 - \frac1t \ln \lVert P_t \rVert \to 0$ for every path, where the difference is read as $0$ if $P_t = 0$.
:::

Part 2 is a theorem of Furstenberg and Kesten. We take it from Cohen, who states it for stationary sequences and gives its form for i.i.d. matrices [@cohen1988, Theorem C, page 72]. We do not prove part 2 here. The number $\gamma$ is the stochastic growth rate of the population, and $e^\gamma$ takes the place of $\lambda$.

::: proof
*Part 1.* Since the norm is submultiplicative, $\ln^+ \lVert P_t \rVert \le \sum_{s \le t} \ln^+ \lVert A_s \rVert$, which has a finite mean. So $a_t < \infty$. Also $P_{s+t} = Q \, P_s$ with $Q = A_{s+t} \cdots A_{s+1}$, so $\ln \lVert P_{s+t} \rVert \le \ln \lVert Q \rVert + \ln \lVert P_s \rVert$. The matrices $A_{s+1}, \ldots, A_{s+t}$ are i.i.d. with the law of $A_1$, so $Q$ has the law of $P_t$ and $\mathbb{E} \ln \lVert Q \rVert = a_t$. Hence $a_{s+t} \le a_t + a_s$, and @lem:popm-fekete gives the limit.

*Part 3.* For a matrix $M \ge 0$ the operator norm for $\lVert \cdot \rVert_1$ is the largest column sum, $\max_j (\mathbf{1}^{\mathsf T} M)_j$. Let $c_1 = \min_j n_j(0) > 0$ and $c_2 = \sum_j n_j(0)$. Since $n(t) = P_t n(0) \ge 0$,
$$ c_1 \lVert P_t \rVert \le \mathbf{1}^{\mathsf T} P_t \, n(0) = \lVert n(t) \rVert_1 \le c_2 \lVert P_t \rVert . $$
Take logarithms and divide by $t$. If $P_t = 0$, both logarithms are $-\infty$, and the difference is $0$ by our rule.
:::

For $m = 1$ the proposition gives $\gamma = \mathbb{E} \ln \lambda_1$, as in @thm:popm-geometric-mean. If $\mathbb{E} A_1$ is finite, the means $\mathbb{E} P_t = (\mathbb{E} A_1)^t$ grow like $\rho(\mathbb{E} A_1)^t$ by @thm:man-gelfand, while the typical path grows like $e^{\gamma t}$.

## Seeds that wait

An annual plant lives for one season, but its seeds can wait in the soil. Each year a fraction $g \in [0, 1]$ of the seeds germinates. A seed that germinates gives a random number $Y_t$ of new seeds. A seed that waits survives in the soil with the probability $\sigma > 0$. So
$$ N_{t+1} = \big( g Y_t + (1 - g) \sigma \big) N_t , \qquad \Lambda(g) = \mathbb{E} \ln \big( g Y + (1 - g) \sigma \big) . $$ {#eq:popm-seed-bank}
By @thm:popm-geometric-mean, $\Lambda(g)$ is the growth rate of almost every path when the yields $Y_t$ are i.i.d. with the law of $Y$ and $\Lambda(g)$ is finite.

::: proposition prop:popm-seed-bank (When to keep seeds in the soil) {lean="none: Mathlib has concave functions and integrals, but not this model"}
Let $\sigma > 0$, and let $Y \ge 0$ be a random variable with $\mathbb{E} Y < \infty$. Put $\sigma / 0 = \infty$.

1. $\Lambda$ is finite on $[0, 1)$, $\Lambda(1) = \mathbb{E} \ln Y \in [-\infty, \infty)$, and $\Lambda$ is concave on $[0, 1]$.
2. The mean factor $g \, \mathbb{E} Y + (1 - g) \sigma$ is linear in $g$. If $\mathbb{E} Y > \sigma$, it is largest at $g = 1$.
3. $\Lambda(g) \le \Lambda(1)$ for all $g \in [0, 1]$ if and only if $\mathbb{E}(\sigma / Y) \le 1$.
:::

::: proof
*Part 1.* For $g < 1$, $(1 - g) \sigma \le g Y + (1 - g) \sigma \le Y + \sigma$, and $\ln (Y + \sigma) \le Y + \sigma$ has a finite mean. So $\Lambda(g)$ is finite. For each value $y$ of $Y$, the function $g \mapsto \ln(g y + (1 - g) \sigma)$ is the logarithm of a positive affine function on $[0, 1)$, so it is concave, also on $[0, 1]$ with values in $[-\infty, \infty)$. The mean of concave functions is concave.

*Part 2.* This is clear from linearity.

*Part 3.* Let $\phi_y(g) = \ln(g y + (1 - g) \sigma)$, and first let $\mathbb{E}(\sigma / Y) < \infty$. Then $Y > 0$ almost surely. Since $\ln y \ge 1 - 1/y$, we get $\Lambda(1) \ge 1 - \mathbb{E}(1/Y) > -\infty$. For $y > 0$ the function $\phi_y$ is concave and differentiable on $[0, 1]$, with $\phi_y'(1) = 1 - \sigma / y$. So the slope $q_y(g) = (\phi_y(1) - \phi_y(g)) / (1 - g)$ is nonincreasing in $g \in [0, 1)$, and it tends to $1 - \sigma / y$ as $g \uparrow 1$. It is at most $q_y(0) = \ln(y / \sigma) \le y / \sigma$, which has a finite mean. By monotone convergence for a decreasing family with an integrable upper bound,
$$ \frac{\Lambda(1) - \Lambda(g)}{1 - g} = \mathbb{E} \, q_Y(g) \to 1 - \mathbb{E}(\sigma / Y) \quad (g \uparrow 1) , $$
and the left side is nonincreasing in $g$. So it is $\ge 0$ for all $g < 1$ if and only if its limit is $\ge 0$, that is, $\mathbb{E}(\sigma / Y) \le 1$.

Now let $\mathbb{E}(\sigma / Y) = \infty$. If $\Lambda(1) = -\infty$, then $\Lambda(0) = \ln \sigma > \Lambda(1)$. If $\Lambda(1)$ is finite, then $Y > 0$ almost surely, and the argument above gives the limit $1 - \mathbb{E}(\sigma / Y) = -\infty$. So $\Lambda(g) > \Lambda(1)$ for $g$ near $1$. In both cases $g = 1$ is not a maximum.
:::

A trait that lowers the mean factor but raises the rate $\mathbb{E} \ln \lambda$ of the typical path is **bet hedging**. Childs, Metcalf and Rees write that "the canonical example of diversified bet-hedging is seed dormancy in annual plants", after Cohen [@childsmetcalfrees2010, Section 2; @cohen1966b]. They give the condition $s \mathbb{E}[1/F_t] > 1$ for some delay to be best, with $s$ the survival in the soil and $F_t$ the yield [@childsmetcalfrees2010, Section 3]. This is part 3 with $\sigma = s$ and $Y = F_t$.

::: example ex:popm-seed-bank (A good year in two of three)
Let $\sigma = 1$, and let $Y = 3$ with probability $2/3$ and $Y = 0.1$ with probability $1/3$. Then $\mathbb{E} Y = 2.03 > \sigma$, so the mean factor is largest at $g = 1$. But $\mathbb{E}(\sigma / Y) = \frac23 \cdot \frac13 + \frac13 \cdot 10 = 3.56 > 1$, so $g = 1$ is not the best for the typical path. Here
$$ \Lambda(g) = \tfrac23 \ln(1 + 2g) + \tfrac13 \ln(1 - 0.9 g) , \qquad \Lambda'(g) = \frac{4/3}{1 + 2g} - \frac{0.3}{1 - 0.9 g} . $$
$\Lambda'(g) = 0$ gives $4 (1 - 0.9 g) = 0.9 (1 + 2g)$, so $g = 31/54 = 0.574$.

| $g$ | $0$ | $0.25$ | $0.5$ | $0.574$ | $0.75$ | $1$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\Lambda(g)$ | 0 | 0.185 | 0.263 | 0.267 | 0.236 | $-0.035$ |

With $g = 0.574$ the typical path grows by the factor $e^{0.267} = 1.31$ per year. With $g = 1$ it dies out, although its mean factor is $2.03$.
:::

```go file=examples/C23/structured/random.go region=seedbank
// SeedRate returns E ln(g Y + (1 - g) sigma) for a yield Y that takes the value y[k] with
// the probability p[k], and the survival sigma of a seed in the soil.
func SeedRate(g, sigma float64, y, p []float64) float64 {
    s := 0.0
    for k := range y {
        s += p[k] * math.Log(g*y[k]+(1-g)*sigma)
    }
    return s
}
```

The test `TestSeedBank` finds the best $g$ by a search over $[0, 1]$, which works since $\Lambda$ is concave, and compares it with $31/54$.

::: check chk:popm-random-environment
1. In @ex:popm-good-bad, why does every path with 13 good years in 20 end below the mean?
2. Let $\sigma = 1$ and $Y = y > 1$ be constant. Which $g$ is best, and does this agree with @prop:popm-seed-bank?
3. Why does part 3 of @prop:popm-random-matrices need $n(0) > 0$ and not only $n(0) \ge 0$?
:::
