---
title: Computing averages and exponents
---

A program that computes $A_N f(x)$ makes three errors. The orbit is wrong, the sum is rounded, and $N$ is finite. Chapter 1 deals with the first error by exact orbits (@alg:mps-exact-orbit). @sec:bkh-speed shows that no general bound exists for the third. The second one is easy to remove.

If the sum $s$ is much larger than the next value $v$, then $s + v$ loses the last bits of $v$, each time and often in the same direction. The compensated sum of @alg:erg-average keeps the lost bits in a second number $c$ and adds them at the end.

```go file=examples/N16/averages/averages.go region=average
// Average returns the mean of f over the first n points of the orbit of x
// under step. The number c collects the rounding errors of the sum s.
func Average[T any](step func(T) T, f func(T) float64, x T, n int) float64 {
    s, c := 0.0, 0.0
    for i := 0; i < n; i++ {
        v := f(x)
        t := s + v
        if math.Abs(s) >= math.Abs(v) {
            c += (s - t) + v
        } else {
            c += (v - t) + s
        }
        s, x = t, step(x)
    }
    return (s + c) / float64(n)
}
```

Take $f(x) = 0.1$ at each point and $N = 10^8$. The plain sum gives an average with the error $-1.9 \cdot 10^{-10}$, and the compensated sum gives the number $0.1$ without an error in the last bit.

## The top Lyapunov exponent

By @cor:bkh-furstenberg-kesten the top exponent of an ergodic product is the limit of $\frac1n \log \lVert M^{(n)}(x) \rVert$ for almost every $x$. We cannot multiply the matrices and take the logarithm at the end. For the matrices of @ex:bkh-fibonacci with the seed $1$ an entry of the product is larger than the largest floating point number at the step $5432$. The remedy is to divide by the norm at each step and to add up the logarithms of the divisors.

::: algorithm alg:bkh-top-exponent (Top Lyapunov exponent)
Input: matrices $M_1, \dots, M_N$ of size $d \times d$, and a norm for matrices.

1. Let $W$ be the identity matrix and $s = 0$.
2. For $n = 1, \dots, N$ replace $W$ by $M_n W$ and let $r = \lVert W \rVert$. If $r = 0$, output $-\infty$ and stop. If not, replace $s$ by $s + \log r$ and $W$ by $\frac1r W$.
3. Output $\frac sN$.
:::

In exact arithmetic the output is $\frac1N \log \lVert M_N \cdots M_1 \rVert$. After step $n$ we have $M_n \cdots M_1 = r_1 \cdots r_n W$ with $\lVert W \rVert = 1$. So $\log \lVert M_n \cdots M_1 \rVert = \log r_1 + \dots + \log r_n$. Each step costs one product of matrices, and the entries of $W$ never leave the range $[-1, 1]$ if the norm is the largest absolute value of an entry.

```go file=examples/N16/averages/averages.go region=top-exponent
// TopExponent returns (1/n) log |M_n ... M_1| for the matrices that next
// gives one after the other.
func TopExponent(next func() Matrix, n int) float64 {
    w, sum := Matrix{1, 0, 0, 1}, 0.0
    for i := 0; i < n; i++ {
        w = Mul(next(), w)
        r := Norm(w)
        if r == 0 {
            return math.Inf(-1)
        }
        sum += math.Log(r)
        for j := range w {
            w[j] /= r
        }
    }
    return sum / float64(n)
}
```

The table shows the output for the random Fibonacci matrices with three seeds. The number to compare with is $\lambda = 0.12397\ldots$.

| $N$ | seed $1$ | seed $2$ | seed $3$ |
| --- | --- | --- | --- |
| $10^2$ | $0.14205$ | $0.14498$ | $0.11279$ |
| $10^4$ | $0.12920$ | $0.12064$ | $0.12893$ |
| $10^6$ | $0.12447$ | $0.12402$ | $0.12387$ |

How good is such a number if we do not know $\lambda$? Cut a long run into blocks and treat the results of the blocks as independent measurements. Here $100$ blocks of $10^5$ steps give the mean $0.12372$ for the seed $1$ and $0.12399$ for the seed $2$. The [[standard-error|standard errors]] are $0.000105$ and $0.000108$. The first mean is $2.5$ standard errors below $\lambda$. By the normal law a distance of this size or more occurs in about one of $80$ runs. The second mean is only $0.1$ standard errors above $\lambda$. So one run does not fix the fourth digit.

::: pitfall pit:bkh-vector (A vector in place of the matrix)
Many programs multiply a vector $v$ and compute $\frac1N \log \lVert M^{(N)} v \rVert$. This is at most $\frac1N \log \lVert M^{(N)} \rVert + \frac1N \log \lVert v \rVert$, and it can stay smaller for ever. For the constant matrix with the rows $(2, 0)$ and $(0, \frac12)$ and $v = (0, 1)$ the result is $- \log 2$, but $\lambda = \log 2$. With a random start vector this has the probability $0$ here.
:::

::: check chk:bkh-computing
1. The function $f$ has the values $\pm 1$. Does the plain sum of its values make a rounding error for $N \le 10^{15}$?
2. What does @alg:bkh-top-exponent do if all matrices are orthogonal and the norm is the operator norm?
3. Why does the choice of the norm not change the limit of the output?
:::
