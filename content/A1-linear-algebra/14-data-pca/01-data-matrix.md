---
title: Data as a matrix
---

A data set in this chapter is a table. Each row describes one object, a [sample]{.idx}, and each column gives one measured quantity, a [feature]{.idx}. Here are three rows of the iris table, the first flower of each species:

| flower | sepal length | sepal width | petal length | petal width | species |
| --- | --- | --- | --- | --- | --- |
| 1 | 5.1 | 3.5 | 1.4 | 0.2 | setosa |
| 51 | 7.0 | 3.2 | 4.7 | 1.4 | versicolor |
| 101 | 6.3 | 3.3 | 6.0 | 2.5 | virginica |

The four numbers of a row form a vector $\mathbf{x}_i$ in $\mathbb{R}^4$, a point in a space of four dimensions. The 150 points form a cloud, and @fig:pca-opening shows its shadow on the plane of two features. The species is a label, not a number, and PCA does not use it.

With $N$ samples and $d$ features, the **data matrix** is the $N \times d$ matrix $X$ whose row $i$ is $\mathbf{x}_i^{\mathsf T}$. So the entry $x_{ij}$ is feature $j$ of sample $i$. For the iris data $N = 150$ and $d = 4$. In the applications of PCA, $N$ is often much larger than $d$, but not always: a set of 100 pictures of $64 \times 64$ pixels has $N = 100$ and $d = 4096$.

## Centring

The [mean]{.idx} of the data is the point $\mathbf{m} = (\mathbf{x}_1 + \dots + \mathbf{x}_N)/N$. Its entry $m_j$ is the mean of column $j$. For the iris data,
$$ \mathbf{m} = (5.843,\ 3.057,\ 3.758,\ 1.199) . $$
PCA studies how the points spread around their mean, not where the mean is. So the first step moves the mean to the origin.

::: definition def:centred-data (Centred data)
Let $X$ be an $N \times d$ data matrix with the rows $\mathbf{x}_1^{\mathsf T}, \dots, \mathbf{x}_N^{\mathsf T}$ and the mean $\mathbf{m}$. The **centred data** is the $N \times d$ matrix $X_c$ whose row $i$ is $(\mathbf{x}_i - \mathbf{m})^{\mathsf T}$. In matrix form,
$$ X_c = X - \mathbf{1}\mathbf{m}^{\mathsf T} , $$ {#eq:pca-centre}
where $\mathbf{1}$ is the vector in $\mathbb{R}^N$ with all entries 1.
:::

::: lean def:centred-data
:::

Each column of $X_c$ adds up to 0, because the deviations from a mean add up to 0. In symbols, $\mathbf{1}^{\mathsf T}X_c = \mathbf{0}^{\mathsf T}$.

::: example ex:pca-five-points (Five points)
We use the five points $(1, 2)$, $(3, 4)$, $(4, 5)$, $(5, 8)$, $(7, 6)$ in the plane through the whole chapter. Their mean is $\mathbf{m} = (20/5, 25/5) = (4, 5)$, and
$$ X = \begin{bmatrix} 1 & 2 \\ 3 & 4 \\ 4 & 5 \\ 5 & 8 \\ 7 & 6 \end{bmatrix}, \qquad X_c = \begin{bmatrix} -3 & -3 \\ -1 & -1 \\ 0 & 0 \\ 1 & 3 \\ 3 & 1 \end{bmatrix} . $$
Each column of $X_c$ adds up to 0. The third point is the mean, so it moves to the origin.
:::

@fig:centring shows the centring of the iris data in the plane of two features. The cloud moves, but its shape does not change.

::: figure fig:centring {fig=a1-centring width=0.95}
(a) The 150 flowers with the petal length and the sepal length in cm, and their mean point $(3.758, 5.843)$ as a hollow dot. (b) The same flowers after centring: the mean is at the origin, and the cloud has the same shape.
:::

Centring is a projection. Each column $\mathbf{c}$ of $X$ loses its mean times $\mathbf{1}$, and the mean of $\mathbf{c}$ is $(\mathbf{1} \cdot \mathbf{c})/N$. So the new column is $\mathbf{c} - \frac{\mathbf{1} \cdot \mathbf{c}}{\mathbf{1} \cdot \mathbf{1}}\mathbf{1}$, the part of $\mathbf{c}$ perpendicular to $\mathbf{1}$. With the projection matrix of @prop:orth-projection-matrix,
$$ X_c = \Bigl(I - \tfrac1N\mathbf{1}\mathbf{1}^{\mathsf T}\Bigr)X . $$
The matrix in brackets is the [centring matrix]{.idx}. It projects $\mathbb{R}^N$ onto the subspace of vectors with sum 0, so centring twice gives the same result as centring once.

In Go, the function `Centre` of the package `examples/A1/pca` computes the mean and the centred data in two passes over the rows:

```go file=examples/A1/pca/pca.go region=centre
n, d := len(x), len(x[0])
mean = make([]float64, d)
for _, row := range x {
    for j, v := range row {
        mean[j] += v
    }
}
for j := range mean {
    mean[j] /= float64(n)
}
xc = make(Matrix, n)
for i, row := range x {
    xc[i] = make([]float64, d)
    for j, v := range row {
        xc[i][j] = v - mean[j]
    }
}
return mean, xc
```

## Spread and scaling

The spread of one feature is its variance. The [variance]{.idx} of column $j$ is
$$ s_j^2 = \frac{1}{N - 1}\sum_{i=1}^{N} (x_{ij} - m_j)^2 = \frac{\lVert \text{column } j \text{ of } X_c \rVert^2}{N - 1} , $$ {#eq:pca-variance}
and its square root $s_j$ is the [standard deviation]{.idx}. For the five points both columns of $X_c$ have the squared length $9 + 1 + 0 + 1 + 9 = 20$, so $s_1^2 = s_2^2 = 20/4 = 5$. The standard deviations of the four iris features are $0.828$, $0.436$, $1.765$ and $0.762$ cm. The petal length varies most.

The division by $N - 1$ and not by $N$ has a reason in statistics. The deviations $x_{ij} - m_j$ are measured from the mean of the same data, which is a little nearer to them than the true centre of the population. Dividing by $N - 1$ corrects this on average. For linear algebra the factor does not matter: it scales all variances by the same number and changes no direction.

The variance depends on the unit. A length in millimetres has 10 times the size and 100 times the variance of the same length in centimetres. When the features have different units, or units of different sizes, we often [standardize]{.idx} the data: we divide each column of $X_c$ by its standard deviation. Each column of the standardized data has mean 0 and variance 1, and it has no unit. @sec:iris shows how much this choice changes the result of PCA.

::: pitfall pit:pca-units
The result of PCA depends on the units of the features. If one column is in grams and another in kilograms, the first has $10^6$ times the variance of the second, and PCA will report that the first feature is the most important. Before you run PCA, decide whether the units are comparable. If they are not, standardize.
:::

::: check chk:pca-data-matrix
1. Centre the data $(2, 0)$, $(4, 1)$, $(6, 5)$, and check that each column of $X_c$ adds up to 0.
2. Find the variances of the two features of these three points.
3. A feature has the variance $4\ \text{cm}^2$. What is its variance in millimetres?
:::
