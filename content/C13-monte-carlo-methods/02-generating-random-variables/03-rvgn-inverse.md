---
title: Inversion
---

From now on we take P1's assumption (@rem:sim-ideal): the program draws independent numbers $U_1, U_2, \dots$, uniform on $(0, 1)$. @sec:rvgn-next comes back to it. The first way to turn $U$ into a sample is the inverse transform of P1 (@thm:inverse-transform). If $F$ is a [[distribution-function|distribution function]] and $F^{-1}(u) = \inf \{ x : F(x) \ge u \}$ is its [[quantile-function|quantile function]] (@def:quantile-function), then $F^{-1}(U)$ has the distribution function $F$. P3 proves the same fact in the language of measures: every law on $\mathbb{R}$ is the image of Lebesgue measure on $(0, 1)$ under its quantile function (@prop:pspace-quantile-sample).

## Two closed forms

Inversion is the method of choice when $F^{-1}$ has a closed form. For the Cauchy law we need the number

$$ \psi = \int_{-\infty}^{\infty} \frac{dx}{1 + x^2} = 3.14159\ldots , $$

the same number as the $\pi$ in @eq:rvgn-normal-density. We call it $\psi$ because $\pi$ names the target law.

::: example ex:rvgn-inversion (The exponential and Cauchy laws)
The law $\operatorname{Exp}(1)$ has $F(x) = 1 - e^{-x}$ for $x \ge 0$, so $F^{-1}(u) = -\log(1 - u)$ and $F^{-1}(0.5) = \log 2 = 0.6931$. The [[cauchy-distribution|Cauchy law]] (P1, @def:cauchy-law) has the density $\psi^{-1} (1 + x^2)^{-1}$, so
$$ F(x) = \frac12 + \frac{\arctan x}{\psi} , \qquad F^{-1}(u) = \tan\big( \psi (u - \tfrac12) \big) , $$
and $F^{-1}(0.9) = 3.0777$. P1 found the same map in @prop:cl-cauchy-tangent. The code writes math.Pi for $\psi$.
:::

```go file=examples/C13/rng/inverse.go region=inversion
// Exponential returns -log(1 - U), a sample of the exponential law with
// mean 1. Since 1 - U >= 2^-53, the value is at most 53 log 2 < 36.74.
func Exponential(s Source) float64 {
    return -math.Log(1 - Uniform(s))
}

// Cauchy returns tan(pi (U - 1/2)), a sample of the standard Cauchy law.
func Cauchy(s Source) float64 {
    return math.Tan(math.Pi * (Uniform(s) - 0.5))
}
```

## Discrete laws and the cost of a search

Let $X$ take the values $0, 1, 2, \dots$ with the probabilities $p_0, p_1, \dots$, and let $F(k) = p_0 + \dots + p_k$. Inversion returns the least $k$ with $U \le F(k)$. Then $X = k$ exactly when $F(k - 1) < U \le F(k)$, an event of probability $p_k$. The simplest way to find $k$ is to compare $U$ with $F(0)$, $F(1)$, and so on. A guide table starts the search at a better place. Fix $m \ge 1$, let $X$ take only the values $0, \dots, n - 1$, and let $g_j$ be the least $k$ with $F(k) \ge j/m$, for $j = 0, \dots, m - 1$. Given $U$, put $J = \lfloor m U \rfloor$ and search upward from $g_J$.

::: proposition prop:rvgn-sequential-search (The cost of a search) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
1. The sequential search returns $X$ with the law $(p_k)$, and it makes $X + 1$ comparisons. Their mean is $1 + \mathbb{E} X$.
2. The search from the guide table returns the same $X$. Its mean number of comparisons is
$$ 1 + \mathbb{E} X - \frac{1}{m} \sum_{j=0}^{m-1} g_j \le 1 + \frac{n - 1}{m} . $$
:::

::: proof
1. The search compares $U$ with $F(0), F(1), \dots, F(X)$ and stops at the first success, so it makes $X + 1$ comparisons. Take the mean.
2. Every $k < g_J$ has $F(k) \le F(g_J - 1) < J/m \le U$. So the least $k$ with $U \le F(k)$ is at least $g_J$, and the search from $g_J$ finds the same $X$ with $X - g_J + 1$ comparisons. The variable $J$ is uniform on $\{0, \dots, m - 1\}$, so the mean is $1 + \mathbb{E} X - \frac1m \sum_j g_j$. For the bound put $g_m = n - 1$. Since $F(n - 1) = 1$, we get $F(g_{j+1}) \ge (j + 1)/m > U$ on $\{J = j\}$, so $X \le g_{J+1}$. The number of comparisons is at most $g_{J+1} - g_J + 1$, and the mean of this is $1 + (g_m - g_0)/m \le 1 + (n - 1)/m$.
:::

For the [[poisson-distribution|Poisson law]] with the mean $100$ the sequential search makes $101$ comparisons on average. Our program found $100.9896 \pm 0.0100$ with $10^6$ draws from the seed $32$; here and below, $\pm$ gives one standard error. We cut the law at $n = 250$ values and put $F(249) = 1$. This changes the law by the mass beyond $249$, which is $1.9 \cdot 10^{-36}$. A guide table with $m = 100$ cells needs exactly $2.000000$ comparisons on average, against the bound $3.49$ of part 2. With $m = 250$ cells the mean is $1.404000$, against the bound $1.996$. The program measured $1.9926 \pm 0.0074$ and $1.4014 \pm 0.0045$ from the seed $31$. The cost of the table is $m$ numbers of memory, built once. P1 builds the alias table for the same purpose (@sec:sim-discrete).

```go file=examples/C13/rng/inverse.go region=search
// SequentialSearch returns the least k >= 0 with u <= p(0) + ... + p(k),
// and the number of comparisons of u with a partial sum, which is k + 1.
func SequentialSearch(u float64, p func(int) float64) (k, comparisons int) {
    sum := p(0)
    comparisons = 1
    for u > sum {
        k++
        sum += p(k)
        comparisons++
    }
    return k, comparisons
}
```

## Inversion by a numerical solver

The normal distribution function $\Phi$ has no inverse in closed form. A program can still invert it: solve $\Phi(x) = u$ by bisection on $[-40, 40]$. After $s$ steps the interval has the length $80 \cdot 2^{-s}$, so $47$ steps reach the tolerance $10^{-12}$. For $u = 0.975$ the program returns $x = 1.95996398454042$. The output is not exact, but its error has a simple bound. Suppose that the computed value $\tilde x(u)$ always satisfies $\lvert \tilde x(u) - F^{-1}(u) \rvert \le \delta$. Then

$$ \{ F^{-1}(U) \le t - \delta \} \subseteq \{ \tilde x(U) \le t \} \subseteq \{ F^{-1}(U) \le t + \delta \} , $$

so the distribution function $\tilde F$ of $\tilde x(U)$ satisfies $F(t - \delta) \le \tilde F(t) \le F(t + \delta)$ for every $t$. The rounding error of the computed $\Phi$ adds to $\delta$. The price is the time: @sec:rvgn-opening measured $1700$ ns per value, against $25$ ns for the ziggurat. The uniform double adds a second limit. Its smallest positive value is $2^{-53}$ (@prop:rvgn-float-uniform), and $\Phi^{-1}(2^{-53}) = -8.2095$. So inversion of $1 - U$ never returns a value below $-8.2095$, while an exact normal value does so with the probability $2^{-53}$.

::: check chk:rvgn-inverse

1. Find the map $F^{-1}$ for the density $2x$ on $[0, 1]$.
2. In part 2 of @prop:rvgn-sequential-search, why is $J$ uniform on $\{0, \dots, m - 1\}$?
3. How many steps of bisection on $[-40, 40]$ reach the tolerance $10^{-6}$?
:::
