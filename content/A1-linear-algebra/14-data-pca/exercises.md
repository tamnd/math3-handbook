---
title: Exercises
---

::: exercise exr:pca-covariance-small {level=1}
Take the three points $(1, 1)$, $(2, 3)$, $(3, 2)$.

1. Find the mean, the centred data $X_c$ and the covariance matrix $S$.
2. Find the principal directions, the variances along them and the share of the first.
3. Find the scores $\mathbf{z}_1$ and $\mathbf{z}_2$, and check that $\mathbf{z}_1 \cdot \mathbf{z}_2 = 0$.
:::

::: exercise exr:pca-centring {level=1}
Let $X = \begin{bmatrix} 2 & 10 \\ 4 & 14 \\ 6 & 12 \\ 8 & 16 \end{bmatrix}$.

1. Find $\mathbf{m}$ and $X_c$, and check that the columns of $X_c$ add up to 0.
2. Write out the centring matrix $I - \frac14\mathbf{1}\mathbf{1}^{\mathsf T}$, and check that it maps $X$ to $X_c$ and $X_c$ to itself.
3. Find the variances of the two features and the covariance matrix.
:::

::: exercise exr:pca-two-by-two {level=1}
Find the principal directions, the variances along them and the share of the first direction for each covariance matrix.

1. $\begin{bmatrix} 4 & 0 \\ 0 & 9 \end{bmatrix}$
2. $\begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}$
3. $\begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix}$
:::

::: exercise exr:pca-correlation {level=1}
1. Find the matrix of the correlations of the five points of @ex:pca-five-points.
2. Find the correlation of the points $(1, 2)$, $(2, 4)$, $(3, 6)$, and of the points $(1, 3)$, $(2, 2)$, $(3, 1)$.
3. Show that the correlation of two features does not change when you measure one of them in millimetres in place of centimetres.
:::

::: exercise exr:pca-units {level=1}
Multiply feature $j$ of a data matrix by the number $c_j > 0$, for each $j$, so that the new data is $XD$ with $D = \operatorname{diag}(c_1, \dots, c_d)$.

1. Show that the new covariance matrix is $DSD$. How do the variances and the covariances change?
2. Measure the first coordinate of the five points in mm, with the second in cm: $D = \operatorname{diag}(10, 1)$. Find the new $S$, its first principal direction and the share of that direction.
:::

::: exercise exr:pca-read-shares {level=1}
The covariance matrix of a data set with four features has the eigenvalues $6$, $3$, $0.6$ and $0.4$.

1. Find the total variance and the share of each direction.
2. How many directions do you keep for 90% of the variance? For 95%?
3. Suppose that the last eigenvalue were 0 in place of $0.4$. What would this say about the data?
:::

::: exercise exr:pca-plane-cloud {level=2 compute=true}
Take the four points $(5, 7, 5)$, $(1, 5, 9)$, $(1, -1, -3)$, $(-3, -3, 1)$ in $\mathbb{R}^3$.

1. Find the mean and $X_c$, and show that $X_c^{\mathsf T}X_c = \begin{bmatrix} 32 & 40 & 16 \\ 40 & 68 & 56 \\ 16 & 56 & 80 \end{bmatrix}$.
2. Show that $(2, -2, 1)$ is in the null space of $X_c$. Which plane holds the four points?
3. Check that $(1, 2, 2)$ and $(2, 1, -2)$ are eigenvectors of $X_c^{\mathsf T}X_c$. Give the principal directions, the variances and the scores.
4. Run the function `PCA` of the Go package on the four points, and compare.
:::

::: exercise exr:pca-standardized {level=2}
Two features have the variances 100 and 1 and the covariance 6.

1. Find the correlation, and the covariance matrix of the standardized data.
2. Find the first principal direction and its share for the raw data and for the standardized data.
3. Which answer would you report if the first feature is a mass in grams and the second a length in metres? If both are lengths in cm?
:::

::: exercise exr:pca-scores-svd {level=2}
Let $X_c = U\Sigma W^{\mathsf T}$ be a thin SVD of centred data.

1. Show that the score vectors $\mathbf{z}_1, \dots, \mathbf{z}_d$ are orthogonal, that $\lVert \mathbf{z}_k \rVert = \sigma_k$, and that the entries of each $\mathbf{z}_k$ add up to 0.
2. For the three points of @exr:pca-covariance-small, find $\sigma_1$, $\sigma_2$, $\mathbf{u}_1$ and $\mathbf{u}_2$.
:::

::: exercise exr:pca-two-points {level=2}
Let the data be two points $\mathbf{p} \ne \mathbf{q}$ in $\mathbb{R}^d$.

1. Find $X_c$ and show that $S = \frac12(\mathbf{p} - \mathbf{q})(\mathbf{p} - \mathbf{q})^{\mathsf T}$.
2. Find the principal direction with a positive variance, and that variance.
3. What is the best line of @thm:best-subspace and @prop:pca-through-mean?
:::

::: exercise exr:pca-best-line-small {level=2}
Take the four points $(0, 0)$, $(1, 2)$, $(2, 1)$, $(3, 3)$.

1. Find the best line of PCA and the sum of the squared distances to it.
2. Find the regression line of $y$ on $x$ and the sum of the squared vertical gaps.
3. Find the sum of the squared vertical gaps to the line of PCA, and the sum of the squared perpendicular distances to the regression line.
:::

::: exercise exr:pca-reconstruct {level=2}
Keep one direction for the five points of @ex:pca-five-points.

1. Replace each centred point by $z_{i1}\mathbf{w}_1$, add the mean back, and list the five new points.
2. Find the sum of the squared distances between the old and the new points, and compare it with @eq:pca-best-sum.
3. Which old points do not move? Why?
:::

::: exercise exr:pca-covariance-psd {level=3 lean=true}
Let $X$ be an $N \times d$ data matrix with the covariance matrix $S$.

1. Prove that $S$ is symmetric and positive semidefinite.
2. Prove that $S$ is invertible if and only if $\operatorname{rank} X_c = d$, and that $S$ is singular when $N \le d$.
3. Prove that $S\mathbf{w} = \mathbf{0}$ if and only if all the points lie in the affine hyperplane $\{\mathbf{x} : \mathbf{w} \cdot (\mathbf{x} - \mathbf{m}) = 0\}$, for $\mathbf{w} \ne \mathbf{0}$.
:::

::: exercise exr:pca-trace {level=3 lean=true}
1. Prove that the total variance satisfies $\operatorname{tr} S = \lVert X_c \rVert_F^2/(N - 1) = \lambda_1 + \dots + \lambda_d$.
2. Let $Q$ be an orthogonal $d \times d$ matrix. The data $XQ$ has the rows $Q^{\mathsf T}\mathbf{x}_i$: the same points in new orthonormal axes. Prove that its covariance matrix is $Q^{\mathsf T}SQ$, and that its total variance is $\operatorname{tr} S$.
:::

::: exercise exr:pca-regression-slopes {level=3}
Let two features have the covariance matrix $S = \begin{bmatrix} a & b \\ b & c \end{bmatrix}$ with $b > 0$.

1. Show that the slope $\mu$ of the best line of PCA solves $b\mu^2 + (a - c)\mu - b = 0$.
2. Show that $b/a \le \mu \le c/b$: the slope lies between the slope of the regression line of $y$ on $x$ and the slope, in the same plane, of the regression line of $x$ on $y$.
3. When are the three slopes equal?
:::

::: exercise exr:pca-uncorrelated {level=3}
Let $Q = [\mathbf{q}_1 \cdots \mathbf{q}_d]$ be an orthogonal matrix, and suppose that the new features $X_c\mathbf{q}_1, \dots, X_c\mathbf{q}_d$ are uncorrelated.

1. Prove that each $\mathbf{q}_j$ is an eigenvector of $S$.
2. Prove that if the eigenvalues of $S$ are distinct, the $\mathbf{q}_j$ are the principal directions, up to sign and order.
3. Give an example with equal eigenvalues where uncorrelated features come from axes that are not the ones a program returns.
:::

::: exercise exr:pca-eigenfaces {level=4 compute=true source=turk1991}
Turk and Pentland applied PCA to pictures of faces. Each picture is a row of $X$, with one feature for each pixel, so $d$ is much larger than $N$.

1. Let $\mathbf{u}$ be a unit eigenvector of the $N \times N$ matrix $X_cX_c^{\mathsf T}$ with the eigenvalue $\mu > 0$. Show that $\mathbf{w} = X_c^{\mathsf T}\mathbf{u}/\sqrt{\mu}$ is a unit eigenvector of $X_c^{\mathsf T}X_c$ with the same eigenvalue. Why is this route cheaper when $d \gg N$?
2. In Go, make $N = 40$ pictures of $32 \times 32$ pixels: picture $i$ is $a_iF + b_iG + E_i$, where $F$ is a bright disc, $G$ a horizontal bar, $a_i$ and $b_i$ are random numbers, and $E_i$ is small random noise. Run `PCA`. How many variances stand out? Draw $\mathbf{w}_1$ and $\mathbf{w}_2$ as pictures.
3. Read how Turk and Pentland recognize a face by the scores on the first directions, and describe the method in a paragraph.
:::

::: exercise exr:pca-history {level=4 source=pearson1901}
Read the paper of Pearson [@pearson1901] and the first sections of the paper of Hotelling [@hotelling1933].

1. Pearson found the best line and the best plane in $\mathbb{R}^3$ from the axes of an ellipsoid. Which matrix of this chapter gives this ellipsoid? Show with @thm:best-subspace that the best plane is perpendicular to $\mathbf{w}_3$.
2. Hotelling looked for the combination of the variables with the largest variance. Explain with @eq:pca-distance why the two problems have the same answer.
3. Hotelling worked with the correlations, Pearson with the coordinates themselves. Use @sec:iris to explain when the difference matters.
:::

## Talk about it

- Explain to a partner, with the five points and a drawing, why the direction of largest variance and the line nearest to the points are the same. Then let your partner explain why the regression line is a different line.
- Take a data set you know, such as the marks of a class in several subjects. Guess the first principal direction before you compute it. What would its score mean?
- Discuss when you would standardize before PCA and when you would not. Find an example where standardizing hides something that matters.
- A small project: collect the heights and arm spans of ten people, run `PCA` from Go, and compare the best line with the regression line. Which line would you use to predict the arm span from the height?
