---
title: How many components
---

Principal components replace $p$ variables by $k$ scores. The choice of $k$ is a trade: a small $k$ gives a simple picture, and a large $k$ keeps more of the data. No theorem fixes $k$, but four rules are in common use. Each looks at the eigenvalues $\lambda_1 \ge \dots \ge \lambda_p$ of $S$ in its own way.

## The share of variance and the scree plot

The first rule keeps the least $k$ whose components hold a given share of the total variance, often 80, 90 or 95 percent. By @def:explained-variance this share is $(\lambda_1 + \dots + \lambda_k) / \operatorname{tr} S$. The digits need 13 components for 80 percent, 21 for 90 percent and 29 for 95 percent. At $k = 13$ the share is 80.29 percent. The test `TestDigitCounts` checks the three counts with the function `CountFor`.

::: definition def:eym-scree (Scree plot)
The **scree plot** of a data matrix is the plot of the variances $\lambda_j$ of its principal components against $j = 1, 2, \dots$.
:::

::: lean def:eym-scree
:::

R. Cattell named the plot after the scree, the loose stones at the foot of a cliff [@cattell1966]. The large eigenvalues form the cliff, and the small ones lie in a flat slope of rubble. His rule keeps the components before the slope begins, at the bend or elbow of the plot. The elbow is easy to see in a clean example and hard to see in real data. The digits in @fig:eym-scree fall fast over the first six components and then slowly, with no sharp bend.

::: figure fig:eym-scree {fig=c5-eym-scree width=0.9}
The scree plot of the digits: the variances $\lambda_1, \dots, \lambda_{30}$ of the components (accent dots), with Kaiser's line at their mean 18.78 (grey line) and the curve of parallel analysis (grey dashes). The curve gives the mean eigenvalues of the sample covariance of 50 simulated matrices of size $1797 \times 64$, with independent normal columns of the same variances as the pixels (seed 20260301). Kaiser's rule keeps 14 components and parallel analysis keeps 9, with $\lambda_9 = 40.31$ above the curve (38.31) and $\lambda_{10} = 37.01$ below it (37.35).
:::

## Kaiser's rule

H. Kaiser proposed to keep the components whose variance is above the mean variance $\operatorname{tr} S / p$ [@kaiser1960]. Such a component holds more variance than one average variable. He stated the rule for standardized data, where $S$ is the correlation matrix and the mean is 1. So for standardized data the rule keeps the components with $\lambda_j > 1$. For the digits the mean is 18.78, and 14 eigenvalues lie above it.

The rule is simple and often keeps too many components when $p$ is large. Even data with no structure at all have sample eigenvalues above the mean. The next rule measures how far above.

## Parallel analysis

Let the columns of $X$ be independent normal variables. The true covariance is diagonal, and every direction carries only the variance of the variables. The sample covariance still has unequal eigenvalues, because sampling spreads them out. The largest eigenvalue of such a sample lies well above the largest variance of a column, the more so when $p / n$ is large.

J. Horn proposed to compare the data with this spread [@horn1965]. **Parallel analysis** simulates many data matrices of the same size as $X$ with independent normal columns, and computes the mean $\mu_j$ of the $j$-th eigenvalue of their sample covariance. It keeps the components that come before the first $j$ with $\lambda_j \le \mu_j$. Horn worked with the correlation matrix. We use the covariance matrix and give each simulated column the variance of the column of $X$.

::: algorithm alg:eym-parallel (Parallel analysis)
1. $s_l \leftarrow$ the standard deviation of column $l$ of $X$, for $l = 1, \dots, p$
2. $\mu_j \leftarrow 0$ for $j = 1, \dots, \min(n, p)$
3. repeat $R$ times:
4. | $Y \leftarrow$ the $n \times p$ matrix with $y_{il} = s_l g_{il}$, each $g_{il}$ standard normal
5. | $t_1 \ge t_2 \ge \dots \leftarrow$ the singular values of the centred $Y_c$
6. | $\mu_j \leftarrow \mu_j + t_j^2 / \bigl( (n - 1) R \bigr)$ for each $j$
7. $k \leftarrow$ the largest $j$ with $\lambda_i > \mu_i$ for all $i \le j$, or 0 if $\lambda_1 \le \mu_1$
8. return $\mu$ and $k$
:::

The function `Parallel` of the package `pca` does lines 1 to 6 with a fixed seed, and `Retained` does line 7. Each repetition costs one thin SVD, $O(np \min(n, p))$ operations. Line 5 uses the SVD for the reasons of @sec:eym-svd.

```go file=examples/C5/pca/pca.go region=eym-parallel
for r := 0; r < reps; r++ {
    Y := mat.New(n, p)
    for i := 0; i < n; i++ {
        for j := 0; j < p; j++ {
            Y.Set(i, j, sd[j]*rng.NormFloat64())
        }
    }
    Yc, _ := Centre(Y)
    s, err := svd.Values(Yc)
    if err != nil {
        return nil, err
    }
    for j := range mean {
        mean[j] += s[j] * s[j] / float64(n-1) / float64(reps)
    }
}
```

For the digits, parallel analysis keeps 9 components. In @fig:eym-scree the ninth eigenvalue 40.31 lies above the curve value 38.31, and the tenth eigenvalue 37.01 lies below 37.35. The test `TestParallelDigits` finds the same count with another seed. The simulated curve starts near 47 and falls slowly, far above the mean variance 18.78 of a pixel. So Kaiser's line lies below most of the noise, and his rule keeps components that random data would also produce.

## Two data sets

The penguins of Chapter 1 of this volume have four body measurements in different units, so we standardize them first [@gorman2014]. For the 342 birds with all four measurements, the correlation matrix has the eigenvalues 2.754, 0.773, 0.365 and 0.108. Their sum is 4, the number of variables. The shares are 68.84, 19.31, 9.13 and 2.71 percent. So two components hold 88.16 percent of the variance and three hold 97.29 percent.

Kaiser's rule keeps one component for the penguins, since only $2.754$ is above 1. Parallel analysis also keeps one, and `TestPenguinShares` checks the shares and this count. A picture in the plane still needs two components, and the second one separates a species, as @sec:eym-beyond shows. For the digits the rules give 9, 13, 14 and 21 components. The purpose decides among them: two for a picture, a share of the variance for compression, and parallel analysis to separate structure from noise.

## A benign nonconvex problem

The maximum in @eq:eym-trace-max runs over the matrices $W$ with orthonormal columns. This set is not convex, and neither is the problem, so the methods of convex optimization do not apply. Yet the problem is easy. Let $\lambda_k > \lambda_{k+1}$. The critical points of $\operatorname{tr}(W^{\mathsf T} S W)$ on this set are the $W$ whose columns span the same subspace as some $k$ orthonormal eigenvectors of $S$. Only the span of $V_k$ gives a local maximum. At every other critical point the function still increases in some direction. So a method that climbs the function and does not stop at such points finds the principal subspace. Chapter 12 of C4 Optimization studies such benign nonconvex problems.

::: check chk:eym-choose
1. Why do the eigenvalues of a correlation matrix of $p$ variables always sum to $p$?
2. The iris flowers have the covariance eigenvalues 4.2282, 0.2427, 0.0782 and 0.0238. How many components does Kaiser's rule keep?
3. In parallel analysis, why is the mean of the largest simulated eigenvalue larger than the largest variance of a column?
:::
