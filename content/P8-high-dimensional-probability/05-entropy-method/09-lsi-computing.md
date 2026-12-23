---
title: Computing
---

On the cube $\{-1, 1\}^n$ all quantities of this chapter are finite sums. A function is a table of $2^n$ numbers. Write the vertices as numbers with $n$ bits. Then a flip of a sign is a change of one bit.

::: algorithm alg:lsi-cube (Variance, entropy and differences on the cube)
Input: the values $f(x)$ for the $2^n$ vertices $x$ of the cube.

1. Compute the means $m_1$ of $f(x)$, $m_2$ of $f(x)^2$ and $q$ of $f(x)^2 \log f(x)^2$, with $0 \log 0 = 0$.
2. Compute the mean $\Delta$ over $x$ of $\sum_i (f(x) - f(x^{(i)}))^2$, where $x^{(i)}$ is $x$ with the bit $i$ changed.
3. Return $\operatorname{Var} f = m_2 - m_1^2$, $\operatorname{Ent}(f^2) = q - m_2 \log m_2$, and $\Delta$.
:::

The algorithm needs about $n 2^n$ operations. In Go the change of the bit $i$ is the operation `x^(1<<i)`.

```go file=examples/P8/entropy/entropy.go region=cube
// Cube takes the table of a function f on {-1, 1}^n. The bit i of an index x
// is 1 if the sign i is +1, so f has 2^n entries. It returns the variance of
// f, the entropy Ent(f^2), and the sum over i of the means of
// (f(x) - f(x with the sign i flipped))^2, all for the uniform law.
func Cube(f []float64) (variance, ent, energy float64) {
    size := float64(len(f))
    n := bits.Len(uint(len(f))) - 1
    var m1, m2, mlog float64
    for x, y := range f {
        m1 += y
        m2 += y * y
        mlog += XLogX(y * y)
        for i := 0; i < n; i++ {
            d := y - f[x^(1<<i)]
            energy += d * d
        }
    }
    m1, m2 = m1/size, m2/size
    return m2 - m1*m1, mlog/size - XLogX(m2), energy / size
}
```

The tests check @eq:lsi-cube-poincare and @eq:lsi-cube for $600$ random functions on $\{-1, 1\}^8$. The next table has $n = 10$. The last row is the indicator of one vertex, multiplied by $32$.

| $f(\varepsilon)$ | $\operatorname{Var} f$ | bound $\frac14 \Delta$ | $\operatorname{Ent}(f^2)$ | bound $\frac12 \Delta$ |
| --- | --- | --- | --- | --- |
| $(\varepsilon_1 + \cdots + \varepsilon_n)/\sqrt n$ | $1$ | $1$ | $0.708$ | $2$ |
| $\lvert \varepsilon_1 + \cdots + \varepsilon_n \rvert / \sqrt n$ | $0.394$ | $1$ | $0.708$ | $2$ |
| $\varepsilon_1 \varepsilon_2 \cdots \varepsilon_n$ | $1$ | $10$ | $0$ | $20$ |
| $32 \cdot \mathbf{1}_{\varepsilon = (1, \ldots, 1)}$ | $0.999$ | $5$ | $6.931$ | $10$ |

Linear functions are the good case for the variance. The indicator of a vertex is nearly as good for the entropy: the quotient $0.693$ is $\log 2$ for every $n$.

## The methods compared

Chapters 3 to 5 give four ways to a window that contains $f(X)$ with a probability of at least $0.95$. The next table has the half widths of these windows for four functions. The window lies around the mean or, for the convex distance, around the median.

| Function | Bounded differences | Rotation, @thm:cms-gauss | Convex distance | Entropy | Simulation |
| --- | --- | --- | --- | --- | --- |
| sum of $10^4$ signs, divided by $100$ | $2.72$ | | $8.37$ | $2.72$ | $1.96$ |
| largest of $1{,}000$ Gaussian variables | | $4.27$ | | $2.72$ | $0.7$ |
| longest chain of $10^4$ points | $136$ | | $67.5$ | $38.9$ | $8$ |
| $\lambda_1$ of a $100 \times 100$ matrix of signs | $193$ | | $11.8$ | $8.9$ | $1.0$ |

An empty place means that the method does not apply. The entries come from @thm:lsi-bounded-differences, @thm:cms-gauss, @thm:tcd-convex, @cor:tcd-increasing, @exr:tcd-eigenvalue, @thm:lsi-herbst and @thm:lsi-self-bounding. For the matrix, each entry of the symmetric matrix changes $\lambda_1$ by at most $2$. The entry $8.9$ is from Chebyshev's inequality. In @ex:lsi-eigenvalue with $K = 1$ a copy of a sign is equal to the sign with probability $\frac12$, so the bound for the variance is $4$ in place of $8$.

In no row is another bound smaller than the one by entropy, but in the last three rows all bounds are far from the simulation. For the matrix we used only the variance. For the probability $0.99$ in place of $0.95$, Chebyshev's inequality gives $20$ and the convex distance $13.8$.

::: check chk:lsi-computing
1. Compute $\operatorname{Ent}(f^2)$ and $\frac12 \Delta$ for the indicator of one vertex of $\{-1, 1\}^n$.
2. Why is $\operatorname{Ent}(f^2)$ the same number in the first two rows of the first table?
:::
