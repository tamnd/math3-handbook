---
title: Computing
---

## The seminorm of a table

In this section the dimension is $1$, and $n$ is the number of cells. A program knows a function on $[0, 1)$ from its means over $n = 2^m$ equal cells. So it sees the step function $f_m$ with these values.

::: algorithm alg:hbm-seminorm (Dyadic seminorm of a table)
Input: the means $f_0, \dots, f_{n-1}$ of $f$ over $n = 2^m$ equal cells of $[0, 1)$.

1. For the size $s = 2, 4, \dots, n$ divide the cells into $\frac ns$ blocks of $s$ neighbors.
2. The mean over a block is half the sum of the means over its two halves. These are known from the size $\frac s2$.
3. Add $|f_i - \text{mean}|$ over the block, and divide by $s$. The result is the largest of these numbers.
:::

```go file=examples/N13/bmo/bmo.go region=seminorm
best := 0.0
mean := append([]float64(nil), f...)
for size := 2; size <= n; size *= 2 {
    for i := 0; i < n/size; i++ {
        mean[i] = (mean[2*i] + mean[2*i+1]) / 2
        sum := 0.0
        for _, v := range f[i*size : (i+1)*size] {
            sum += math.Abs(v - mean[i])
        }
        best = math.Max(best, sum/float64(size))
    }
}
return best
```

The cost is $O(n \log n)$. The result is the exact seminorm $A_m$ of $f_m$ on $\mathcal{D}([0, 1))$, up to rounding. Each value of $f_m$ is a mean of values of $f_{m+1}$, and such means do not make the mean oscillation over a block larger. So $A_m \le A_{m+1}$. As $f_m \to f$ in $L^1(0, 1)$, the limit is the number $A$ of $f$. For $f = \log x$ and $n = 4096$ the program finds $\frac2e$ with an error below $10^{-8}$.

No finite table shows that $f$ is in BMO, and the program sees dyadic intervals only. For $\log |x|$ on the line it misses the value $0.9306$ of Section 7.2.

The test of @thm:hbm-john-nirenberg uses random sums of Haar functions. In each of $12$ steps the two halves of an interval move by $c$ and $-c$, with a random $c \in [-1, 1]$. For $50$ such tables the program computes $A_m$ and the share of cells with $|f_m - f_Q| > \alpha$, for $\alpha = 0.1, 0.2, \dots$ up to $40 A_m$. All shares are below the bound @eq:hbm-john-nirenberg.

## The three parts of a product

For functions of period $1$ we use the pieces of @alg:hlp-pieces. There are $m$ pieces $\Delta_0 f, \dots, \Delta_{m-1} f$ and the mean $f_Q$, $Q = [0, 1)$. The mean takes the place of all pieces with $j < 0$, so $\Delta_{<j-2} f = f_Q + \sum_{k \le j-3} \Delta_k f$.

::: algorithm alg:hbm-paraproduct (Three parts of a product)
Input: the values of $b$ and $f$ at $n = 2^m$ equally spaced points.

1. Compute the means and the pieces of $b$ and $f$ by @alg:hlp-pieces.
2. At each point go through $j = 0, \dots, m - 1$ and keep the sums $\Delta_{<j-2} b$ and $\Delta_{<j-2} f$.
3. Add $\Delta_j b \cdot \Delta_{<j-2} f$ to $\Pi_b f$, and $\Delta_j f \cdot \Delta_{<j-2} b$ to $\Pi_f b$.
4. Add $\Delta_j b \cdot \Delta_k f$ for $|j - k| \le 2$ to $R(b, f)$. Add the product of the means to $R(b, f)$ too.
:::

Each product of a mean or piece of $b$ with one of $f$ stands in exactly one part. So the three parts add up to $bf$, and the test finds an error of at most $10^{-12}$ for $n = 4096$.

::: example ex:hbm-three-parts (Which part is large?)
Let $b(x) = -\log |2 \sin \pi x|$, which behaves like $\log \frac{1}{|x|}$ near $0$. Let $f = (2h)^{-1/2}$ at the points with a distance below $h$ from the integers, and $f = 0$ elsewhere, so $\lVert f \rVert_2 = 1$. For $n = 2^{14}$ points the norms in $L^2(0, 1)$ are

| $h$ | $\lVert bf \rVert_2$ | $\lVert \Pi_b f \rVert_2$ | $\lVert R(b, f) \rVert_2$ | $\lVert \Pi_f b \rVert_2$ |
|---|---|---|---|---|
| $2^{-2}$ | $1.14$ | $0.75$ | $0.60$ | $0.07$ |
| $2^{-4}$ | $2.18$ | $0.63$ | $1.79$ | $0.36$ |
| $2^{-6}$ | $3.46$ | $0.59$ | $2.42$ | $1.26$ |
| $2^{-8}$ | $4.80$ | $0.56$ | $2.61$ | $2.46$ |

The norm of $bf$ grows like $\log \frac1h$, because $b$ has this size where $f$ lives. The norm of $\Pi_b f$ does not grow, and that of $R(b, f)$ levels off. The growth is in $\Pi_f b = \sum_k \Delta_k f \cdot \Delta_{<k-2} b$, the one part that needs a bounded $b$.
:::

::: check chk:hbm-computing
1. Compute by hand the result of @alg:hbm-seminorm for the table $0, 0, 0, 1$.
2. Let $f(x) = x^{-1/2}$ on $(0, 1)$. How does $A_m$ behave for $m \to \infty$?
3. In which of the three parts of @alg:hbm-paraproduct does the mean of $b$ appear?
:::
