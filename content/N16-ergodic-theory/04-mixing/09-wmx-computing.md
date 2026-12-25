---
title: Computing correlations
---

Some correlations are exact finite sums: powers of a matrix in @eq:wmx-markov-correlation, waves in @ex:wmx-cat. For Chacon's map and each time $n$ a finite word gives the correlation of $B = [0, \frac23)$ exactly.

Let $n \ge 1$ and choose a tower $k$ with $h_k \ge n$. Let $x$ be in the level $i$ of this tower. If $i + n < h_k$, then $T^n x$ is in the level $i + n$. If not, $x$ passes the top once. By @ex:wmx-chacon one half of the level meets no spacer there and comes to the level $i + n - h_k$, and the other half meets one and comes to the place below.

::: algorithm alg:wmx-correlation (Correlations, exact and by samples)
Input: a time $n \ge 1$. For the sample also a map $T$ that is exact on a finite set of points, a set $A$, a number $N$ and random numbers.

1. Exact, for Chacon's map: build the words $B_0, B_1, \dots$ up to the first $B_k$ of length $h_k \ge n$. Set $p = 0$.
2. For each $i$ with $B_k(i) = 0$ look at the place $i + n$. If it is inside $B_k$ and has the symbol $0$, add $2$ to $p$. If it is outside, add $1$ for each symbol $0$ at the places $i + n - h_k$ and $i + n - h_k - 1$ of $B_k$; a place $-1$ counts as a spacer.
3. Output the fraction $p / 3^{k+1}$.
4. Sample, for any system: choose $N$ random points $x$ and output the share $\hat p$ of those with $x \in A$ and $T^n x \in A$, with the standard error $\sqrt{\hat p (1 - \hat p) / N}$.
:::

The denominator comes from $w_k = 2 / 3^{k+1}$.

```go file=examples/N16/mixing/mixing.go region=chacon-correlation
// Correlation returns p and q such that the set of the x with x and T^n x in
// [0, 2/3) has the measure p/q, where T is Chacon's map.
func Correlation(n int) (p, q int) {
    k := 0
    for len(Word(k)) < n {
        k++
    }
    w := Word(k)
    h := len(w)
    for i, s := range w {
        j := i + n
        switch {
        case s == 1:
        case j < h:
            p += 2 * int(1-w[j])
        case j == h:
            p += int(1 - w[0])
        default:
            p += int(1-w[j-h]) + int(1-w[j-h-1])
        }
    }
    return p, int(math.Round(math.Pow(3, float64(k+1))))
}
```

The result is exact for each $n$ (@fig:wmx-correlations, right). At the heights the distance to $\frac49 = 0.4444$ tends to $\frac1{18}$. At the powers $9, 27, 81, 243, 729$ of $3$ it is larger than at the heights $13, 40, 121, 364, 1093$:

| $n$ | $1$ | $3$ | $4$ | $9$ | $13$ | $27$ | $40$ | $729$ | $1093$ | $1095$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $m(B \cap T^{-n}B)$ | 0.3333 | 0.4444 | 0.4444 | 0.5185 | 0.4815 | 0.5432 | 0.4938 | 0.5551 | 0.4998 | 0.3890 |

The largest value for $1 \le n \le 2000$ is $\frac{1214}{2187}$ at $n = 729$. But the times with a large distance are rare. The mean of the distance to $\frac49$ over $n < N$ is $0.0519$, $0.0257$ and $0.0164$ for $N = 10$, $100$ and $1000$. By @eq:wmx-weak it tends to $0$.

For the cat map and a disc $A$ we take a sample of random points. The points have coordinates $a / 2^{64}$. The program computes with the integers $a$ modulo $2^{64}$, so the orbit is exact. For the disc with the center $(\frac12, \frac12)$ and the radius $0.3$ and $N = 10^6$ points we get:

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $6$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\hat p$ | 0.2826 | 0.0000 | 0.0893 | 0.0743 | 0.0786 | 0.0798 | 0.0801 |
| standard error | 0.0005 | 0.0000 | 0.0003 | 0.0003 | 0.0003 | 0.0003 | 0.0003 |

The product is $m(A)^2 = 0.0799$. After one step no point of the disc is in the disc, and from $n = 6$ on the values are within one standard error of the product.

A sample cannot prove that a limit exists.

## The systems so far

| System | Ergodic | Weakly mixing | Mixing |
| --- | --- | --- | --- |
| rotation by an irrational $\alpha$ | yes, @thm:mps-rotation | no, @ex:wmx-rotation-square | no |
| doubling map | yes | yes | yes, @thm:wmx-mixing-examples |
| Bernoulli shift | yes | yes | yes, @thm:wmx-mixing-examples |
| cat map | yes, @thm:wmx-toral | yes | yes, @thm:wmx-mixing-examples |
| Chacon's map | yes | yes, @thm:wmx-chacon | no |

::: check chk:wmx-computing
1. Compute $m(B \cap T^{-2}B)$ for Chacon's map with @alg:wmx-correlation and $k = 1$.
2. How many points does a sample need so that the standard error is at most $10^{-4}$, for any $\hat p$?
:::
