---
title: Computing
---

The theorems give the order of the best bandwidth, but a program needs a number. Cross-validation takes it from the data, also for a density.

::: algorithm alg:mnlb-cross-validation (Cross-validation for a density)
Input: data $x_1, \ldots, x_n$, a kernel and bandwidths $h_1, \ldots, h_k$. Output: one of the bandwidths.

1. For each $h$ compute $\int \hat f_h^2 \, dx$. For the normal kernel it is $\frac{1}{n^2} \sum_{i, j} \varphi_{2h^2}(x_i - x_j)$, with the density $\varphi_a$ of $N(0, a)$.
2. Let $\hat f_{h, -i}$ be the estimate without $x_i$. Compute
$$ \mathrm{CV}(h) = \int \hat f_h^2 \, dx - \frac2n \sum_{i=1}^n \hat f_{h, -i}(x_i) . $$ {#eq:mnlb-cv}
3. Return the bandwidth with the least $\mathrm{CV}(h)$.
:::

The integrated squared error is $\int \hat f_h^2 - 2 \int \hat f_h f + \int f^2$. The last term does not depend on $h$. Given the other data, the mean of $\hat f_{h, -i}(X_i)$ is $\int \hat f_{h, -i} f$. And the mean of $\hat f_h(x)$ does not depend on $n$, so $E \int \hat f_{h, -i} f = E \int \hat f_h f$. Hence for square integrable $f$ and $K$
$$ E \, \mathrm{CV}(h) = E \int (\hat f_h - f)^2 \, dx - \int f^2 \, dx . $$ {#eq:mnlb-cv-mean}
So for each fixed $h$ the criterion is right in the mean, up to a constant. The integral of the square is a sum over pairs:

```go file=examples/P7/rates/rates.go region=cv
n := float64(len(x))
square, out := 0.0, 0.0 // sums over the pairs i < j
for i := range x {
    for j := i + 1; j < len(x); j++ {
        u := (x[i] - x[j]) / h
        square += Density(u/math.Sqrt2) / math.Sqrt2
        out += Density(u)
    }
}
integral := (n*Density(0)/math.Sqrt2 + 2*square) / (n * n * h)
return integral - 4*out/(n*(n-1)*h)
```

This takes $\frac{n(n-1)}{2}$ steps for each $h$. For large $n$ one counts the data in the cells of a fine grid first.

## The error of cross-validation

The chosen bandwidth depends on the data, so @eq:mnlb-cv-mean says nothing about its own error. We simulate it for $400$ normal samples with $n = 100$ and $15$ bandwidths between $0.1$ and $1.2$.

| Bandwidth | Mean integrated squared error | Standard error |
| --- | --- | --- |
| cross-validation | $0.0085$ | $0.0004$ |
| $1.06 \, S \, n^{-1/5}$, with the standard deviation $S$ of the sample | $0.0057$ | $0.0002$ |
| best fixed value $0.445$ | $0.0053$ | $0.0002$ |

The exact value for the last line is $0.00541$. The chosen bandwidths have the mean $0.42$ and the standard deviation $0.13$. So for normal data the rule with $1.06$ is better. But this rule has the shape of the normal law built in, and for a density with two peaks it takes a bandwidth that is too large. Cross-validation does not know the shape.

## The slope

On logarithmic axes an error $c \, n^{-r}$ is a line with the slope $-r$. The exact errors @eq:mnlb-normal-mise at the best bandwidths have the slopes $-0.721$, $-0.756$, $-0.774$ and $-0.785$ between $n = 10^2$, $10^3$, $10^4$, $10^5$ and $10^6$. They come near to $-0.8$ slowly.

::: check chk:mnlb-computing
1. Why does step 2 leave out $x_i$? What happens to $\frac1n \sum_i \hat f_h(x_i)$ for $h \to 0$?
2. Can $\mathrm{CV}(h)$ be negative?
3. Which slope do you expect for the error of @thm:mnlb-kernel-upper with $\beta = 1$?
:::
