---
title: An example and its limits
---

Ronald Fisher printed Anderson's measurements as a table in a paper of 1936 [@fisher1936], and the table has been a test case for methods of statistics since then. It lists 50 flowers of each of the species *Iris setosa*, *Iris versicolor* and *Iris virginica*, with four lengths in cm. The file `examples/A1/pca/testdata/iris.csv` holds the 150 rows. Copies of the data on the internet differ from Fisher's table in a few entries; our file follows the table [@bezdek1999].

| feature | mean | standard deviation |
| --- | --- | --- |
| sepal length | 5.843 | 0.828 |
| sepal width | 3.057 | 0.436 |
| petal length | 3.758 | 1.765 |
| petal width | 1.199 | 0.762 |

## The four components

This Go program, the example function of the test file, reads the file and prints the principal directions with their variances and shares:

```go file=examples/A1/pca/pca_test.go region=iris
f, err := os.Open("testdata/iris.csv")
if err != nil {
    panic(err)
}
defer f.Close()
_, x, _, err := ReadCSV(f)
if err != nil {
    panic(err)
}
r := PCA(x)
total := 0.0
for _, v := range r.Variances {
    total += v
}
for k, v := range r.Variances {
    fmt.Printf("w%d = (%6.3f %6.3f %6.3f %6.3f)  variance %.4f  share %4.1f%%\n", k+1,
        r.Directions[0][k], r.Directions[1][k], r.Directions[2][k], r.Directions[3][k],
        v, 100*v/total)
}
```

Run it in the folder `examples/A1/pca` with `go test -run Example -v`. It prints:

```text
w1 = ( 0.361 -0.085  0.857  0.358)  variance 4.2282  share 92.5%
w2 = ( 0.657  0.730 -0.173 -0.075)  variance 0.2427  share  5.3%
w3 = (-0.582  0.598  0.076  0.546)  variance 0.0782  share  1.7%
w4 = ( 0.315 -0.320 -0.480  0.754)  variance 0.0238  share  0.5%
```

The variances add up to $4.573$, the trace of the matrix $S$ of @eq:pca-iris-covariance. The first direction explains 92.5% of the total variance, and the first two explain 97.8%. By the rule of a set level, one direction is enough for 90% and two are enough for 95%. The left panel of @fig:scree-plot draws the shares. Such a drawing is a [scree plot]{.idx}, after the loose stones at the foot of a cliff: the first share is the cliff, and the small ones after it are the stones.

::: figure fig:scree-plot {fig=a1-scree-plot width=0.95}
The shares of the total variance of the four principal directions of the iris data, as bars, with the running total as a line. (a) The raw data in cm: 92.5%, 5.3%, 1.7%, 0.5%. (b) The standardized data: 73.0%, 22.9%, 3.7%, 0.5%.
:::

The first direction $\mathbf{w}_1 = (0.361, -0.085, 0.857, 0.358)$ has positive weights on the three features other than the sepal width, and the largest weight on the petal length. Its score is a kind of size of the flower, led by the petal. The second direction gives most weight to the two sepal measures. @fig:iris-pca plots the first two scores of each flower, $z_{i2}$ against $z_{i1}$. This is the best plane of @thm:best-subspace, seen face on, and it keeps 97.8% of the variance.

::: figure fig:iris-pca {fig=a1-iris-pca width=0.85}
The 150 flowers in the plane of the first two principal directions: the first score across, the second score up. The shapes mark the species: *setosa* (filled circles), *versicolor* (hollow circles) and *virginica* (crosses). PCA did not use the species; the first score on its own puts *setosa* apart.
:::

PCA never saw the species, but the plot separates them in part. The first scores of *setosa* lie between $-3.22$ and $-2.20$, and those of the other two species are above $-0.91$. *Versicolor* has the first scores from $-0.91$ to $1.56$ and *virginica* from $0.52$ to $3.80$, so these two overlap. PCA finds the directions of largest variance, and these need not be the directions that separate the groups best. In the same paper Fisher used the species labels and found the combination of the four features that separates two species best, the first linear discriminant.

## Scale

All four iris features are lengths in cm, so the raw data are a fair choice. But the petal length dominates the first direction partly because its variance, $3.116$, is the largest. Suppose that the sepal width were recorded in mm. Its variance grows from $0.190$ to $19.0$, and the first direction becomes $(-0.037, 0.976, -0.202, -0.076)$, almost only the sepal width, with 84.6% of the variance. The flowers did not change; only a unit did.

The standardized data remove the units. Their covariance matrix is the matrix of the correlations,
$$ R = \begin{bmatrix} 1 & -0.118 & 0.872 & 0.818 \\ -0.118 & 1 & -0.428 & -0.366 \\ 0.872 & -0.428 & 1 & 0.963 \\ 0.818 & -0.366 & 0.963 & 1 \end{bmatrix} , $$
with the eigenvalues $2.918$, $0.914$, $0.147$ and $0.021$. They add up to $4 = \operatorname{tr} R$. The first direction is $(0.521, -0.269, 0.580, 0.565)$, with almost equal weights on the three features other than the sepal width, and it explains 73.0%. The second is $(0.377, 0.923, 0.024, 0.067)$, nearly only the sepal width, and it explains 22.9%. The right panel of @fig:scree-plot shows the shares. Raw and standardized PCA answer different questions, and neither is the correct one in general. @exr:pca-standardized compares the two for two features.

## What PCA cannot see

PCA describes a cloud by its mean and its covariance matrix, that is, by an ellipsoid. Clouds that an ellipsoid describes badly give results that mislead. @fig:pca-fails shows three kinds.

::: figure fig:pca-fails {fig=a1-pca-fails width=0.98}
Three clouds where PCA misleads; the arrows are $2\sqrt{\lambda_1}\,\mathbf{w}_1$ and $2\sqrt{\lambda_2}\,\mathbf{w}_2$ from the mean. (a) Twelve points on a circle: $S = \tfrac{6}{11}I$, and every direction has the same variance. (b) Nineteen points on three quarters of a circle: the best line misses the curve, which one number (the place along the curve) describes. (c) The five points and one far point at $(10, 0)$: the first direction turns from $45°$ to $-31.5°$.
:::

- *No preferred direction.* For points evenly spread on a circle, $S$ is a multiple of $I$. Every unit vector is an eigenvector, so the principal directions are not defined, and a program returns some pair of perpendicular vectors that the rounding errors choose. A small change in the data can turn them by any angle.
- *Curved structure.* The points of panel (b) lie near a curve, so one number describes each of them. But no line lies near the curve: the first direction keeps only 64% of the variance, and the second is needed as well. PCA finds flat structure only.
- *Outliers.* The variance is a sum of squares, so one far point has a large weight. In panel (c) the sixth point turns the first direction of the five points by $76.5°$. A point far from the others deserves a look before PCA: it may be an error in the data.

::: check chk:pca-iris
1. What share of the variance of the iris data do the last two directions explain together?
2. Why do the eigenvalues of the standardized iris data add up to 4?
3. In panel (a) of @fig:pca-fails, the twelve points are $(\cos 30k°, \sin 30k°)$ for $k = 0, \dots, 11$. Check that $S = \tfrac{6}{11}I$.
:::
