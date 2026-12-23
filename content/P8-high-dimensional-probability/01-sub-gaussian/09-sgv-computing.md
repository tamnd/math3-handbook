---
title: Computing
---

A bound is useful if it is not far from the truth, and for sums of coins we can compute the truth. The package `examples/P8/tails` has the exact tails, the bounds of this chapter and the norms of finite laws. Later chapters use it to test their own bounds.

## Tails in logarithms

The probability of 600 heads is $\binom{1000}{600}\,2^{-1000}$. The binomial coefficient is about $10^{290}$, close to the largest floating-point number, and for 2,000 tosses it overflows. The factor $2^{-1000}$ underflows soon as well. Their logarithms are ordinary numbers. So the program computes the logarithm of each term with the logarithm of the gamma function. To add the terms, it takes out the largest one:
$$ \log\sum_j e^{l_j} = L + \log\sum_j e^{l_j - L} , \qquad L = \max_j l_j . $$ {#eq:sgv-logsumexp}
Then each term of the sum is between 0 and 1, and one of them is 1.

::: algorithm alg:sgv-binomial-tail (The logarithm of a binomial tail)
```go file=examples/P8/tails/tails.go region=logtail
// logSumExp returns log(sum of exp(l_j)) without overflow or underflow.
func logSumExp(l []float64) float64 {
    top := math.Inf(-1)
    for _, v := range l {
        top = math.Max(top, v)
    }
    if math.IsInf(top, -1) {
        return top
    }
    s := 0.0
    for _, v := range l {
        s += math.Exp(v - top)
    }
    return top + math.Log(s)
}

// logBinomial returns log P(S = k) for S with the law Bin(n, p), 0 < p < 1.
func logBinomial(n, k int, p float64) float64 {
    a, _ := math.Lgamma(float64(n + 1))
    b, _ := math.Lgamma(float64(k + 1))
    c, _ := math.Lgamma(float64(n - k + 1))
    return a - b - c + float64(k)*math.Log(p) + float64(n-k)*math.Log1p(-p)
}

// LogBinomialTail returns log P(S >= k) for S with the law Bin(n, p).
func LogBinomialTail(n, k int, p float64) float64 {
    if k <= 0 {
        return 0
    }
    var l []float64
    for j := k; j <= n; j++ {
        l = append(l, logBinomial(n, j, p))
    }
    return logSumExp(l)
}
```
:::

The program takes $n - k + 1$ steps. The rounding error is governed by the size of the logarithms: an error of $10^{-13}$ in $l_j$ is a relative error of $10^{-13}$ in the probability. The test compares the result $1.3642 \cdot 10^{-10}$ for 600 heads with a sum of exact integers. The Poisson tail uses the same function, and its infinite sum stops when the terms are smaller than $e^{-45}$ times the largest one. The tail of the chi-squared law for an even number $n$ of degrees of freedom is a finite Poisson sum, because half of that variable is a sum of $\frac{n}{2}$ independent exponential variables with mean 1.

| law and event | exact | Bennett | Bernstein | Hoeffding |
| --- | --- | --- | --- | --- |
| 1,000 fair coins, at least 600 heads | $1.4 \cdot 10^{-10}$ | $6.9 \cdot 10^{-9}$ | $7.2 \cdot 10^{-9}$ | $2.1 \cdot 10^{-9}$ |
| 600 dice, at least 140 sixes | $1.7 \cdot 10^{-5}$ | $2.0 \cdot 10^{-4}$ | $2.1 \cdot 10^{-4}$ | $4.8 \cdot 10^{-3}$ |
| Poisson with mean 100, at least 150 | $1.9 \cdot 10^{-6}$ | $2.0 \cdot 10^{-5}$ | $2.2 \cdot 10^{-5}$ | none |

For fair coins Hoeffding's inequality is the best of the three. For dice the variance $\frac{5}{36}$ is smaller than the largest possible value $\frac{1}{4}$, and the bounds that use it win by a factor of about 20.

## A norm by bisection

For a law on finitely many points, $F(s) = \mathbb{E}\exp(X^2/s^2)$ is a finite sum, and it decreases in $s$. If $m$ is the largest value of $|X|$, then $F(2m) \le e^{1/4} < 2$, so the norm is in $(0, 2m]$. The program halves this interval 60 times. It keeps $F > 2$ at the left end and $F \le 2$ at the right end.

::: algorithm alg:sgv-psi2 (The norm of a finite law by bisection)
```go file=examples/P8/tails/tails.go region=psi2
// Psi2 returns the psi_2 norm of the law with the probability p[i] at x[i].
// It keeps lo below the norm and hi at or above it, and halves the interval.
func Psi2(x, p []float64) float64 {
    return orlicz(x, p, func(u float64) float64 { return u * u })
}

// Psi1 returns the psi_1 norm of the same law.
func Psi1(x, p []float64) float64 {
    return orlicz(x, p, func(u float64) float64 { return u })
}

// orlicz returns the least s with E exp(e(|X|/s)) <= 2.
func orlicz(x, p []float64, e func(float64) float64) float64 {
    m := 0.0
    for i := range x {
        if p[i] > 0 {
            m = math.Max(m, math.Abs(x[i]))
        }
    }
    if m == 0 {
        return 0
    }
    lo, hi := 0.0, 2*m // exp(e(1/2)) <= exp(1/2) < 2, so hi is large enough
    for range 60 {
        s := (lo + hi) / 2
        mean := 0.0
        for i := range x {
            if p[i] > 0 {
                mean += p[i] * math.Exp(e(math.Abs(x[i])/s))
            }
        }
        if mean <= 2 {
            hi = s
        } else {
            lo = s
        }
    }
    return hi
}
```
:::

For small $s$ the exponential overflows to infinity. This does no harm, because infinity is larger than 2. The error after 60 steps is $2m \cdot 2^{-60}$, which is below the rounding error. For a random sign the program returns $1/\sqrt{\log 2}$, and for the three-point law it agrees with @eq:sgv-three-points. A law with a density can be replaced by a law on many points: 2,000 points give the norm $0.7727$ of the uniform law on $[-1, 1]$.

::: check chk:sgv-computing
1. Why does the program not compute $1 - \mathbb{P}(H \le 599)$ with floating-point numbers?
2. Find the norm $\lVert \cdot \rVert_{\psi_2}$ of a variable with the values $-1, 0, 1$, each with probability $\frac{1}{3}$, by hand.
3. How many steps of bisection give six correct decimals for a law on $[-1, 1]$?
:::
