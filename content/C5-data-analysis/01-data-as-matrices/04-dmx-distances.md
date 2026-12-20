---
title: Distances and similarities
---

Many methods of this volume ask how near two items are. Clustering puts near items in one group, a nearest neighbour classifier copies the label of the nearest item, and multidimensional scaling draws items so that the distances on paper match the given ones. Each of these needs a distance between rows of $X$, and the choice of the distance is part of the model.

## Three distances

Let $x$ and $y$ be two rows of $X$, written as vectors in $\mathbb{R}^p$. The Euclidean distance is the [[euclidean-norm|Euclidean norm]] $\lVert x - y \rVert_2$, and the Manhattan distance is $\lVert x - y \rVert_1 = \sum_j \lvert x_j - y_j \rvert$. For nonzero $x$ and $y$, the **cosine similarity** is
$$ \cos(x, y) = \frac{x^{\mathsf T} y}{\lVert x \rVert_2 \lVert y \rVert_2} . $$
It is the cosine of the angle between the two vectors, so it lies in $[-1, 1]$ and does not change when we multiply $x$ or $y$ by a positive number. Text data, where a row counts the words of a document, often uses it, because a long document and a short one on the same subject point in the same direction.

The first two penguins of the file are $x = (39.1, 18.7, 181, 3750)$ and $y = (39.5, 17.4, 186, 3800)$. Their Euclidean distance is 50.27 and their Manhattan distance is 56.7, and in both the 50 g of mass give almost all of it. Their cosine similarity is $0.9999997$, because both vectors point almost along the mass axis, as all penguins do. After standardization the Euclidean distance is 0.754, and all four measurements contribute. As in @sec:dmx-scaling, a distance on raw columns measures the column with the largest numbers.

## The Mahalanobis distance

Standardization divides each column by its spread, but it ignores the correlations. Two correlated columns measure partly the same thing, and a distance that adds both counts that part twice. The fix uses the whole covariance matrix.

::: definition def:dmx-mahalanobis (Mahalanobis distance)
Let $S \in \mathbb{R}^{p \times p}$ be symmetric and positive definite. The **Mahalanobis distance** of $x, y \in \mathbb{R}^p$ for $S$ is
$$ d_M(x, y) = \sqrt{(x - y)^{\mathsf T} S^{-1} (x - y)} . $$
When $S$ is the sample covariance matrix of $X$, we call $d_M$ the Mahalanobis distance of the data.
:::

If $S$ is the sample covariance and we keep only its diagonal $D_s^2$, then $d_M$ is the Euclidean distance of the standardized data. If $S = I$, it is the Euclidean distance. The set of points $x$ with $d_M(x, \bar{x}) = r$ is an ellipsoid around the mean, with axes along the eigenvectors of $S$ and half axes $r \sqrt{\lambda_k}$. For data from a [[multivariate-normal-distribution|multivariate normal distribution]] with covariance $S$, these ellipsoids are the contours of the density (@prop:sdist-mvn-density).

The 221 eruptions of Old Faithful with a measured duration give a $221 \times 2$ matrix of the wait before an eruption and the duration of the eruption, both in minutes. The mean is $\bar{x} = (72.16, 3.49)$, and
$$ S = \begin{bmatrix} 211.51 & -12.19 \\ -12.19 & 1.489 \end{bmatrix} , \qquad r_{12} = -0.687 . $$
A long eruption tends to follow a short wait. @fig:dmx-mahalanobis draws the data in z-scores, with the circles of Euclidean distance 1 and 2 and the ellipses of Mahalanobis distance 1 and 2 around the mean.

::: figure fig:dmx-mahalanobis {fig=c5-dmx-mahalanobis width=0.85}
The 221 measured eruptions of Old Faithful in z-scores of the wait and the duration. The dashed circles have Euclidean distance 1 and 2 from the mean, and the ellipses have Mahalanobis distance 1 and 2. The points A and B have the same Euclidean distance 2 from the mean. A goes against the correlation and has Mahalanobis distance 3.57, and B goes along it and has 1.54.
:::

In z-scores the two points $A = (\sqrt 2, \sqrt 2)$ and $B = (\sqrt 2, -\sqrt 2)$ both lie at Euclidean distance 2 from the mean. A long wait followed by a long eruption is unusual in this data, and a long wait followed by a short eruption is common. The Mahalanobis distance sees this: $d_M(A, \bar{x}) = 3.57$ and $d_M(B, \bar{x}) = 1.54$. The eruption farthest from the mean in $d_M$ is a wait of 94 minutes followed by a duration of 4.42 minutes, at $d_M = 2.89$.

Of the 221 eruptions, 47 lie within Mahalanobis distance 1 of the mean and 205 within distance 2. For normal data in the plane, the fraction within distance $r$ is $1 - e^{-r^2/2}$, which gives 39 and 86 percent. The data has 21 and 93 percent. The eruptions form two clusters, and few of them lie near the mean between the clusters. Chapter 8 fits a mixture of two normal laws to these data.

The Mahalanobis distance does not depend on the units or on any other invertible linear change of the variables.

::: theorem thm:dmx-mahalanobis-invariance (Affine invariance of the Mahalanobis distance)
Let $X \in \mathbb{R}^{n \times p}$ have a positive definite sample covariance matrix $S_X$. Let $A \in \mathbb{R}^{p \times p}$ be invertible, let $b \in \mathbb{R}^p$, and let $Y$ have the rows $y_i = A x_i + b$. Then $S_Y = A S_X A^{\mathsf T}$ is positive definite, and for all $x, x' \in \mathbb{R}^p$
$$ d_{M,Y}(A x + b, A x' + b) = d_{M,X}(x, x') . $$
:::

::: proof
The mean of $Y$ is $A \bar{x} + b$, so $y_i - \bar{y} = A (x_i - \bar{x})$ and
$$ S_Y = \frac{1}{n - 1} \sum_i A (x_i - \bar{x})(x_i - \bar{x})^{\mathsf T} A^{\mathsf T} = A S_X A^{\mathsf T} . $$
For $v \ne 0$ we have $v^{\mathsf T} S_Y v = (A^{\mathsf T} v)^{\mathsf T} S_X (A^{\mathsf T} v) > 0$, because $A^{\mathsf T} v \ne 0$. So $S_Y$ is positive definite and invertible, with $S_Y^{-1} = A^{-\mathsf T} S_X^{-1} A^{-1}$. Let $u = x - x'$. The difference of the two images is $A u$, and
$$ (A u)^{\mathsf T} S_Y^{-1} (A u) = u^{\mathsf T} A^{\mathsf T} A^{-\mathsf T} S_X^{-1} A^{-1} A u = u^{\mathsf T} S_X^{-1} u . $$
Take square roots.
:::

The theorem covers the change of units, where $A$ is diagonal, and also rotations and mixtures of the variables. The Euclidean distance is invariant only under orthogonal $A$, and the distance of the standardized data only under diagonal $A$ and permutations.

## Whitening

A [[cholesky-factorization|Cholesky factorization]] $S = L L^{\mathsf T}$ turns the Mahalanobis distance into a Euclidean one (@thm:cholesky).

::: proposition prop:dmx-whitening (Whitening)
Let $X$ have mean $\bar{x}$ and a positive definite sample covariance matrix $S = L L^{\mathsf T}$, with $L$ lower triangular. Let $w_i = L^{-1}(x_i - \bar{x})$, and let $W$ have rows $w_i^{\mathsf T}$. Then $W$ has mean 0 and sample covariance $I$, and
$$ d_M(x_i, x_j) = \lVert w_i - w_j \rVert_2 \quad \text{for all } i, j . $$
For each orthogonal $Q$, the rows $Q w_i$ have the same two properties.
:::

The map from $X$ to $W$ is called **whitening**, because the result has the covariance of white noise. The proof is a case of @thm:dmx-mahalanobis-invariance with $A = L^{-1}$, and @exr:dmx-whitening asks for it. For Old Faithful,
$$ L = \begin{bmatrix} 14.543 & 0 \\ -0.838 & 0.887 \end{bmatrix} . $$
The first whitened coordinate is the z-score of the wait. The second is what remains of the duration after the part that the wait predicts is removed, scaled to variance 1. @fig:dmx-whitening shows the data before and after.

::: figure fig:dmx-whitening {fig=c5-dmx-whitening width=0.85}
Left, the measured eruptions of Old Faithful in minutes, with the ellipse of Mahalanobis distance 2. Right, the same eruptions after whitening by the Cholesky factor of $S$. The ellipse becomes the circle of radius 2, and the sample covariance becomes the identity.
:::

Whitening is not unique, since any $Q w_i$ also works. The choice $Q = I$ with the Cholesky factor is cheap. PCA whitening uses $S = V \Lambda V^{\mathsf T}$ and maps $x_i - \bar{x}$ to $\Lambda^{-1/2} V^{\mathsf T}(x_i - \bar{x})$, which gives the principal component scores scaled to variance 1.

::: algorithm alg:dmx-mahalanobis (Mahalanobis distance by Cholesky)
**Input:** a symmetric positive definite $S \in \mathbb{R}^{p \times p}$ and points $x, y \in \mathbb{R}^p$.

1. Factor $S = L L^{\mathsf T}$ by Cholesky. If a pivot is not positive, stop: $S$ is not positive definite.
2. Solve $L u = x - y$ by forward substitution.
3. Return $\lVert u \rVert_2$.

**Output:** $d_M(x, y)$. The factorization costs $O(p^3)$ once, and each distance then costs $O(p^2)$.
:::

The algorithm never forms $S^{-1}$. Since $u^{\mathsf T} u = (x - y)^{\mathsf T} L^{-\mathsf T} L^{-1} (x - y) = (x - y)^{\mathsf T} S^{-1} (x - y)$, the norm of $u$ is the distance.

```go file=examples/C5/describe/describe.go region=mahalanobis
d := make([]float64, len(x))
for j := range x {
    d[j] = x[j] - y[j]
}
z := forward(L, d) // L z = x - y, so z^T z = (x - y)^T S^-1 (x - y)
s := 0.0
for _, v := range z {
    s += v * v
}
return math.Sqrt(s)
```

The tests of the package check the theorem on Old Faithful. They map the data by a fixed invertible matrix that changes the wait to hours and mixes the two columns, compare the distances before and after, and check that the whitened data has covariance $I$.

## The Gram matrix and the matrix of distances

Some methods use only the inner products or the distances between items, and never the coordinates.

::: definition def:dmx-gram (Gram matrix and matrix of squared distances)
Let $X \in \mathbb{R}^{n \times p}$ have rows $x_1^{\mathsf T}, \ldots, x_n^{\mathsf T}$. The Gram matrix of the rows is $G = X X^{\mathsf T} \in \mathbb{R}^{n \times n}$, with $g_{ij} = x_i^{\mathsf T} x_j$. The matrix of squared distances is $D \in \mathbb{R}^{n \times n}$ with $d_{ij} = \lVert x_i - x_j \rVert_2^2$. More generally, a symmetric matrix with nonnegative entries and zero diagonal is a **dissimilarity matrix**.
:::

The Gram matrix is positive semidefinite, since $v^{\mathsf T} G v = \lVert X^{\mathsf T} v \rVert_2^2 \ge 0$. A dissimilarity matrix can come from anywhere: the travel times between cities, or the number of steps between members of a club in a graph of friendships. Chapter 3 asks when such a matrix holds the squared distances of points.

::: theorem thm:dmx-gram-distance (Distances from the Gram matrix)
Let $G = X X^{\mathsf T}$, let $g \in \mathbb{R}^n$ be the diagonal of $G$, and let $D$ be the matrix of squared distances of the rows of $X$. Then
$$ D = g \mathbf{1}^{\mathsf T} + \mathbf{1} g^{\mathsf T} - 2 G . $$ {#eq:dmx-gram-distance}
:::

::: proof
Expand the square: $d_{ij} = (x_i - x_j)^{\mathsf T}(x_i - x_j) = x_i^{\mathsf T} x_i + x_j^{\mathsf T} x_j - 2 x_i^{\mathsf T} x_j = g_i + g_j - 2 g_{ij}$. The matrix $g \mathbf{1}^{\mathsf T}$ has entry $g_i$ in row $i$ and column $j$, and $\mathbf{1} g^{\mathsf T}$ has entry $g_j$.
:::

The equation can be read the other way. Let $J = I - \frac1n \mathbf{1} \mathbf{1}^{\mathsf T}$, the matrix that centres a vector. Then $-\frac12 J D J = X_c X_c^{\mathsf T}$, the Gram matrix of the centred rows (@exr:dmx-gram-distance). So the distances fix the inner products of the centred points, and hence the points up to an orthogonal map (a rotation or a reflection) and a shift.

::: algorithm alg:dmx-gram-distance (Squared distances through the Gram matrix)
**Input:** a matrix $X \in \mathbb{R}^{n \times p}$.

1. Compute $G = X X^{\mathsf T}$, the entries with $j \le i$, and copy them across the diagonal.
2. Set $d_{ij} = g_{ii} + g_{jj} - 2 g_{ij}$ for all $i, j$.
3. Set $d_{ii} = 0$.

**Output:** the matrix $D$. The cost is $O(n^2 p)$, and step 1 is one matrix product.
:::

```go file=examples/C5/describe/describe.go region=gram
n := len(X)
G := make([][]float64, n)
for i := range G {
    G[i] = make([]float64, n)
    for j := 0; j <= i; j++ {
        for k := range X[i] {
            G[i][j] += X[i][k] * X[j][k]
        }
        G[j][i] = G[i][j]
    }
}
D := make([][]float64, n)
for i := range D {
    D[i] = make([]float64, n)
    for j := range D[i] {
        D[i][j] = G[i][i] + G[j][j] - 2*G[i][j]
    }
    D[i][i] = 0 // exact on the diagonal
}
```

The product $X X^{\mathsf T}$ runs fast on modern machines, which is why libraries compute distances this way. The price is cancellation. If the points lie far from the origin, then $g_{ii}$, $g_{jj}$ and $2 g_{ij}$ are large, and their difference is small. Centring $X$ first removes most of this loss. On the iris data the tests compare the result with the direct sums $\sum_k (x_{ik} - x_{jk})^2$, and the largest difference is $5.5 \times 10^{-14}$.

## A dissimilarity matrix with no points

Take the star with one centre and three leaves, and let the dissimilarity of two vertices be the number of edges on the path between them. The centre is at distance 1 from each leaf, and two leaves are at distance 2. This is a metric, but no four points in any Euclidean space have these distances. @exr:dmx-star proves it by the triangle inequality. Another test uses the squares: for the matrix $D$ of squared path lengths, the matrix $-\frac12 J D J$ has the eigenvalues $2$, $2$, $0$ and $-\frac14$. A Gram matrix has no negative eigenvalue, so $D$ is not a matrix of squared distances of points. The theorem of Schoenberg says that this test is exact (@exr:dmx-schoenberg). Chapter 3 proves it and uses it to draw the 20 cities from their distances.

::: check chk:dmx-distances
1. Find the Euclidean, Manhattan and cosine values for $x = (1, 2, 2)$ and $y = (2, 0, 1)$.
2. For $S = \operatorname{diag}(4, 9)$, what is $d_M((2, 3), (0, 0))$?
3. Three points have $g = (1, 1, 2)$ and $g_{12} = 0$. What is $d_{12}$?
:::
