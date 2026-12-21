---
title: A thousand pixels into fewer
---

Chapter 1 used the digits as 64 counts, one for each block of 4 by 4 pixels. This chapter uses the bitmaps themselves: 1797 rows of 1024 pixels, each pixel 0 or 1. For two bitmaps $x$ and $y$, the squared distance $\lVert x - y \rVert^2$ is the number of pixels where they differ. Over all 1613706 pairs of bitmaps it lies between 20 and 492.

k-means in Chapter 7, the similarity graphs of Chapter 9 and classification by nearest neighbours in Chapter 5 need all these distances. Each costs 1024 multiplications. A map to $k$ coordinates that keeps the distances would make each cost $k$.

## Random maps

::: definition def:jll-random-projection (Random projection)
Let $k$ and $d$ be positive integers, and let $G$ be a $k \times d$ matrix whose $kd$ entries are independent standard normal random variables. The linear map $f : \mathbb{R}^d \to \mathbb{R}^k$, $f(x) = Gx/\sqrt{k}$, is a Gaussian **random projection**. When the entries of $G$ are independent signs, $+1$ or $-1$ with probability $\frac12$ each, $f$ is a sign projection.
:::

The name is old and not exact: $f$ is not a projection in the sense of A1. But for large $d$ the rows of $G$ are nearly orthogonal, since their inner product has the standard deviation $\sqrt{d}$ and each squared length has the mean $d$.

@sec:jll-norm shows that each entry of $Gx$ is normal with the mean 0 and the variance $\lVert x \rVert^2$. So $\operatorname{E} \lVert f(x) \rVert^2 = \lVert x \rVert^2$. Since $f(x) - f(y) = f(x - y)$, $f$ keeps each squared distance on average. The question is how far one ratio, and the worst of many ratios, can move from the mean.

::: algorithm alg:jll-gaussian (Gaussian random projection)
1. draw a $k \times d$ matrix $G$ with independent standard normal entries
2. for $i = 1, \dots, n$: $z_i \leftarrow G x_i / \sqrt{k}$
3. return $z_1, \dots, z_n$
:::

Line 2 costs $nkd$ multiplications, and then all the squared distances cost about $n^2 k / 2$ in place of $n^2 d / 2$. The function `Gaussian` draws $G$ with the random number generator of Chapter 7. The function `Project` leaves out the factor $1/\sqrt{k}$.

```go file=examples/C5/sketch/sketch.go region=jll-gaussian
// Gaussian returns a k by d matrix of independent standard normal numbers, drawn row by row.
func Gaussian(r *cluster.Rng, k, d int) [][]float64 {
    G := make([][]float64, k)
    for i := range G {
        G[i] = make([]float64, d)
        for j := range G[i] {
            G[i][j] = r.Normal()
        }
    }
    return G
}

// Project returns the rows of X G^T, the images G x of the points x without the factor 1/sqrt(k).
func Project(X, G [][]float64) [][]float64 {
    Z := make([][]float64, len(X))
    for i, x := range X {
        Z[i] = make([]float64, len(G))
        for r, g := range G {
            s := 0.0
            for j, v := range x {
                s += g[j] * v
            }
            Z[i][r] = s
        }
    }
    return Z
}
```

## How far the distances move

For points $x_1, \dots, x_n$ and a map $f$, let $r_{ij}$ be the ratio of $\lVert f(x_i) - f(x_j) \rVert^2$ to $\lVert x_i - x_j \rVert^2$ when $x_i \ne x_j$. The distortion of $f$ is the largest of the numbers $\lvert r_{ij} - 1 \rvert$. A distortion of at most $\varepsilon$ means
$$ (1 - \varepsilon) \lVert x_i - x_j \rVert^2 \le \lVert f(x_i) - f(x_j) \rVert^2 \le (1 + \varepsilon) \lVert x_i - x_j \rVert^2 \quad \text{for all } i, j . $$ {#eq:jll-keep}

In @fig:jll-opening, with $k = 10$, the 2000 ratios range from 0.071 to 3.201. @fig:jll-distortion uses all 1613706 pairs and forty values of $k$.

::: figure fig:jll-distortion {fig=c5-jll-distortion width=1}
The distortion of the bitmaps over all 1613706 pairs against $k$, on a logarithmic scale. The solid line uses the first $k$ rows of one Gaussian matrix (seed 10), and the dashed and dotted line the first $k$ rows of one sign matrix (seed 11). The dashed curve is the $\varepsilon$ that the Johnson-Lindenstrauss lemma gives for $k$ rows (@thm:jll-lemma). It starts at $\varepsilon = 1$ for $k = 180$. The dotted line marks the distortion 0.5, and the vertical line marks $k = 360$.
:::

At $k = 10$ the Gaussian distortion is 2.729. At $k = 360$ all the ratios lie between 0.677 and 1.388, so the distortion is 0.388, and the sign matrix gives 0.360. @sec:jll-lemma shows that 360 rows give the distortion 0.5 with a positive probability. Both draws stay below the dashed curve of the lemma.

The Gaussian draw keeps every ratio between 0.5 and 1.5 from $k = 310$ on, and the sign draw from $k = 230$ on. The curves are not monotone: the Gaussian distortion is 0.496 at $k = 290$ and 0.501 at $k = 300$. At $k = 400$ it is 0.347.

## Principal components against a random map

Chapter 3 gives another map to $\mathbb{R}^k$: the scores on the first $k$ principal directions (@def:eym-scores, @alg:eym-pca). It subtracts the mean and projects orthogonally, so every ratio is at most 1. @fig:jll-pca-vs-random compares the two maps.

::: figure fig:jll-pca-vs-random {fig=c5-jll-pca-vs-random width=1}
The least and the largest ratio over all pairs of bitmaps against $k$. The solid lines use the scores on the first $k$ principal directions, and the dashed lines the first $k$ rows of the Gaussian matrix of @fig:jll-distortion. The principal scores never lengthen a distance. The random map lengthens some distances and shortens others.
:::

At $k = 40$ the ratios of the principal scores lie between 0.112 and 0.888, and the first 40 directions hold the share 0.748 of the variance. The Gaussian map gives ratios between 0.295 and 2.425. At $k = 360$ the principal scores give ratios between 0.673 and 0.982, against 0.677 and 1.388. So the least ratios are almost equal, and the principal components keep the distances of the bitmaps better.

The principal components look at the data. They need the $1024 \times 1024$ scatter matrix and its eigenvectors, and they are best for the sum of the squared errors (@thm:eym-mirsky-approximation), not for each pair.

The random map is drawn before the data arrive, so a new point uses the same $G$. Its guarantee in @sec:jll-lemma holds for every set of $n$ points in any dimension. The bitmaps lie close to a subspace of low dimension, which the principal components find and the random map does not use.

::: check chk:jll-opening
1. Why is $\lVert x - y \rVert^2$ the number of pixels where the bitmaps $x$ and $y$ differ?
2. A linear map keeps the squared length of each vector on average. Why does it keep each squared distance on average?
3. Why is each ratio of the principal scores at most 1, and why does the subtraction of the mean not change the ratios?
:::
