---
title: Computing
---

The series of @eq:dnkc-kolmogorov converges fast for large $x$ and slowly near $0$. A second series is fast near $0$.

::: algorithm alg:dnkc-kolmogorov (Kolmogorov's distribution function)
Input: $x > 0$. Output: $K(x)$ with an error below $10^{-20}$, apart from rounding.

1. For $x \ge 1$ take $1 - 2 \sum_{j=1}^4 (-1)^{j+1} e^{-2 j^2 x^2}$.
2. For $x < 1$ take $\frac{\sqrt{2\pi}}{x} \sum_{j=1}^4 e^{-(2j-1)^2 \pi^2 / (8 x^2)}$.
:::

::: proof
The full sum in step 1 is $\sum_{j \in \mathbb{Z}} (-1)^j e^{-2 j^2 x^2}$. By the [[poisson-summation-formula]] of N8 it is equal to the sum over all whole $m$ of the Fourier transform of $t \mapsto e^{-2 t^2 x^2}$ at the frequencies $m + \frac12$. That transform is $\xi \mapsto \sqrt{\pi/2} \, x^{-1} e^{-\pi^2 \xi^2 / (2 x^2)}$. The terms for $m$ and $-m - 1$ are equal, and this is the full sum in step 2. For $x \ge 1$ the first term left out in step 1 is at most $2 e^{-50}$ in absolute value, and the terms fall and change their signs. For $x < 1$ the terms left out in step 2 are together less than $10^{-40}$.
:::

The exact tail for two samples of the size $n$ needs whole numbers with about $2n$ binary digits.

```go file=examples/P7/empproc/empproc.go region=two-samples
sum := new(big.Int)
for j := int64(1); j*k <= n; j++ {
    c := new(big.Int).Binomial(2*n, n+j*k)
    if j%2 == 0 {
        c.Neg(c)
    }
    sum.Add(sum, c)
}
sum.Lsh(sum, 1)
return new(big.Rat).SetFrac(sum, new(big.Int).Binomial(2*n, n))
```

::: example ex:dnkc-band (A band for a distribution function)
For $n = 100$ the inequality of Dvoretzky, Kiefer and Wolfowitz [@dvoretzky1956] with Massart's constant [@massart1990] (@thm:desc-dkw) gives $P(\sup_t \lvert F_n(t) - F(t) \rvert > \varepsilon) \le 2 e^{-200 \varepsilon^2}$ for every $F$. This is $0.05$ for $\varepsilon = \sqrt{\ln 40 / 200} = 0.1358$. So $F_n \pm 0.1358$ contains $F$ with a chance of at least $0.95$. The limit law gives $1.3581/10$, the same to four digits, since the first term of the series is $2 e^{-2x^2}$. The inequality holds for each $n$, and the limit law does not say how large $n$ must be.
:::

::: example ex:dnkc-normality (A test with estimated parameters)
Do $20$ values come from some normal law? Let $\hat D$ be the largest distance of $F_n$ from the normal distribution function with the mean and the standard deviation of the data. The fitted curve follows the data, so $\hat D$ is smaller than the distance from the true curve, and the table of $K$ is wrong (@pit:perm-ks-estimated). The law of $\hat D$ does not depend on the mean and the variance, so we can simulate it with $N(0, 1)$. In $100{,}000$ simulated samples (seed $20$, $7$) the 5 percent point of $\hat D$ is $0.1918$, with the standard error $0.0003$. A published table has $0.1920$ [@abdimolin2007]. For a known mean and variance the point is $0.2946$ in the same samples. Whoever uses this one with estimated parameters rejects a normal law in about $1$ of $10{,}000$ cases, not in $5$ of $100$. Lilliefors [@lilliefors1967] made the first such table by simulation.
:::

::: check chk:dnkc-computing
1. Compute $K(0.5)$ to four digits with one term of the second series.
2. Why does the law of $\hat D$ not depend on the mean and the variance?
3. Which half width does the inequality give for $n = 400$ and $95$ percent?
:::
