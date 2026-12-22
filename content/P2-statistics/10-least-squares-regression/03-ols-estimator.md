---
title: The least squares estimator
---

The least squares line of @sec:ols-line minimizes a sum of squares. The same idea works for every design matrix. In matrix form the sum of squares is the squared length of a vector, and the minimum is an orthogonal projection, as in A1. This section writes the estimator, names the matrix of the projection, and lists its properties.

## The estimator

::: definition def:ols-estimator (Least squares estimator)
In the model of @def:ols-linear-model, the **least squares estimator** of $\boldsymbol{\beta}$ is the vector $\hat{\boldsymbol{\beta}}$ that minimizes
$$ S(\mathbf{b}) = \lVert \mathbf{Y} - X\mathbf{b} \rVert^2 = \sum_{i=1}^n (Y_i - \mathbf{x}_i^{\mathsf T}\mathbf{b})^2 , \qquad \mathbf{b} \in \mathbb{R}^p . $$
:::

::: lean def:ols-estimator
:::

The definition asks for a minimum. The theorem below says that it exists, that it is unique, and how to compute it.

::: theorem thm:ols-estimator-formula (The least squares estimator)
Let $X$ be an $n \times p$ matrix of rank $p$. For each $\mathbf{Y}$, the function $S$ has exactly one minimum, at
$$ \hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf{Y} . $$ {#eq:ols-estimator}
The vector $X\hat{\boldsymbol{\beta}}$ is the orthogonal projection of $\mathbf{Y}$ onto the column space $C(X)$, and $X^{\mathsf T}(\mathbf{Y} - X\hat{\boldsymbol{\beta}}) = \mathbf{0}$.
:::

::: proof
The matrix $X^{\mathsf T}X$ is invertible, by @thm:ata-invertible, so $\hat{\boldsymbol{\beta}}$ is defined. It solves the normal equations $X^{\mathsf T}X\hat{\boldsymbol{\beta}} = X^{\mathsf T}\mathbf{Y}$, so $X^{\mathsf T}(\mathbf{Y} - X\hat{\boldsymbol{\beta}}) = \mathbf{0}$. Let $\mathbf{b} \in \mathbb{R}^p$. Write $\mathbf{Y} - X\mathbf{b} = (\mathbf{Y} - X\hat{\boldsymbol{\beta}}) + X(\hat{\boldsymbol{\beta}} - \mathbf{b})$. The cross term of the squared length is
$$ 2(\hat{\boldsymbol{\beta}} - \mathbf{b})^{\mathsf T}X^{\mathsf T}(\mathbf{Y} - X\hat{\boldsymbol{\beta}}) = 0 , $$
so
$$ S(\mathbf{b}) = S(\hat{\boldsymbol{\beta}}) + \lVert X(\hat{\boldsymbol{\beta}} - \mathbf{b}) \rVert^2 \ge S(\hat{\boldsymbol{\beta}}) . $$
Equality holds exactly when $X(\hat{\boldsymbol{\beta}} - \mathbf{b}) = \mathbf{0}$. Since the columns of $X$ are independent, this means $\mathbf{b} = \hat{\boldsymbol{\beta}}$. The vector $\mathbf{Y} - X\hat{\boldsymbol{\beta}}$ is orthogonal to every column of $X$, so $X\hat{\boldsymbol{\beta}}$ is the orthogonal projection of $\mathbf{Y}$ onto $C(X)$ (@prop:lsq-projection).
:::

::: lean thm:ols-estimator-formula
:::

On the observed data $\mathbf{y}$, the estimate $\hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf{y}$ is the least squares solution of $X\mathbf{b} = \mathbf{y}$ in the sense of A1 (@thm:least-squares-unique). What is new here is the point of view. Before the data are seen, $\hat{\boldsymbol{\beta}}$ is a random vector, an [[estimator]] of $\boldsymbol{\beta}$, and we can ask for its law. The definition uses no probability: the least squares estimator is defined for any data. The model enters in @sec:ols-moments, where it gives the estimator its properties.

For the simple model, @eq:ols-estimator gives back @eq:ols-line. Chapter 12 shows that with normal errors the least squares estimator is also the maximum likelihood estimator of $\boldsymbol{\beta}$ (@def:mle-mle).

## The hat matrix

::: definition def:ols-hat-matrix (Hat matrix)
The **hat matrix** of a design matrix $X$ of rank $p$ is the $n \times n$ matrix
$$ H = X(X^{\mathsf T}X)^{-1}X^{\mathsf T} . $$
:::

::: lean def:ols-hat-matrix
:::

The name comes from the formula $\hat{\mathbf{Y}} = H\mathbf{Y}$: the matrix $H$ puts the hat on $\mathbf{Y}$. It is the matrix of the orthogonal projection onto $C(X)$, and depends only on that subspace (@prop:orth-projection-matrix).

::: definition def:ols-fitted-residual (Fitted values and residuals)
The **fitted values** are the entries of $\hat{\mathbf{Y}} = X\hat{\boldsymbol{\beta}} = H\mathbf{Y}$. The residuals are the entries of $\mathbf{e} = \mathbf{Y} - \hat{\mathbf{Y}} = (I - H)\mathbf{Y}$. The residual sum of squares is $\operatorname{RSS} = \lVert \mathbf{e} \rVert^2 = \sum_i e_i^2$.
:::

::: lean def:ols-fitted-residual
:::

The [[residual|residuals]] $e_i$ are not the errors $\varepsilon_i$. The errors are the distances to the true line and cannot be observed. The residuals are the distances to the fitted line and are computed from the data.

::: proposition prop:ols-hat-properties (Properties of the hat matrix)
Let $X$ be an $n \times p$ matrix of rank $p$, and let $H$ be its hat matrix. Then

1. $H^{\mathsf T} = H$ and $H^2 = H$;
2. $HX = X$ and $(I - H)X = 0$;
3. $\operatorname{tr} H = p$ and $\operatorname{tr}(I - H) = n - p$;
4. $X^{\mathsf T}\mathbf{e} = \mathbf{0}$ and $\hat{\mathbf{Y}}^{\mathsf T}\mathbf{e} = 0$; if $X$ has an intercept column, the residuals add up to 0.
:::

::: proof
The matrix $X^{\mathsf T}X$ is symmetric, so is its inverse, and $H^{\mathsf T} = X(X^{\mathsf T}X)^{-1}X^{\mathsf T} = H$. Next,
$$ H^2 = X(X^{\mathsf T}X)^{-1}(X^{\mathsf T}X)(X^{\mathsf T}X)^{-1}X^{\mathsf T} = H , \qquad HX = X(X^{\mathsf T}X)^{-1}X^{\mathsf T}X = X . $$
For the trace, $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ gives $\operatorname{tr} H = \operatorname{tr}\big((X^{\mathsf T}X)^{-1}X^{\mathsf T}X\big) = \operatorname{tr} I_p = p$, and $\operatorname{tr}(I - H) = n - p$. Finally $X^{\mathsf T}\mathbf{e} = X^{\mathsf T}(I - H)\mathbf{Y} = \big((I - H)X\big)^{\mathsf T}\mathbf{Y} = \mathbf{0}$, and $\hat{\mathbf{Y}}^{\mathsf T}\mathbf{e} = \hat{\boldsymbol{\beta}}^{\mathsf T}X^{\mathsf T}\mathbf{e} = 0$. If the first column of $X$ is $\mathbf{1}$, the first entry of $X^{\mathsf T}\mathbf{e}$ is $\sum_i e_i = 0$.
:::

::: lean prop:ols-hat-properties
:::

So the data vector splits into two orthogonal parts, $\mathbf{Y} = \hat{\mathbf{Y}} + \mathbf{e}$, with $\hat{\mathbf{Y}}$ in $C(X)$ and $\mathbf{e}$ orthogonal to it. By Pythagoras,
$$ \lVert \mathbf{Y} \rVert^2 = \lVert \hat{\mathbf{Y}} \rVert^2 + \lVert \mathbf{e} \rVert^2 . $$ {#eq:ols-pythagoras}
The rank of $H$ is $p$, the dimension of $C(X)$, and the rank of $I - H$ is $n - p$. These two numbers return as degrees of freedom in @sec:ols-inference.

::: example ex:ols-three-points (Three points in space)
Take $n = 3$, the columns $\mathbf{1} = (1, 1, 1)$ and $\mathbf{x} = (1, 2, 3)$, and $\mathbf{y} = (1, 3, 2)$. Then
$$ X^{\mathsf T}X = \begin{bmatrix} 3 & 6 \\ 6 & 14 \end{bmatrix} , \qquad (X^{\mathsf T}X)^{-1} = \frac16 \begin{bmatrix} 14 & -6 \\ -6 & 3 \end{bmatrix} , \qquad X^{\mathsf T}\mathbf{y} = \begin{bmatrix} 6 \\ 13 \end{bmatrix} , $$
so $\hat{\boldsymbol{\beta}} = \frac16 (84 - 78, \, -36 + 39) = (1, 0.5)$. The fitted values are $\hat{\mathbf{y}} = (1.5, 2, 2.5)$ and the residuals are $\mathbf{e} = (-0.5, 1, -0.5)$. The residuals add up to 0, and $\mathbf{e} \cdot \mathbf{x} = -0.5 + 2 - 1.5 = 0$. The squared lengths are $14 = 12.5 + 1.5$, as @eq:ols-pythagoras says. The diagonal of $H$ is $(\frac56, \frac13, \frac56)$, with the sum $2 = p$.
:::

@fig:ols-geometry draws this example in $\mathbb{R}^3$. The columns of $X$ span a plane. The fitted vector is the foot of the perpendicular from $\mathbf{y}$ to the plane, and the residual is the perpendicular.

::: figure fig:ols-geometry {fig=p2-ols-geometry width=0.8}
Least squares in $\mathbb{R}^3$ for @ex:ols-three-points. The plane is the column space of $X$, spanned by $\mathbf{1}$ and $\mathbf{x}$. The fitted vector $\hat{\mathbf{y}} = H\mathbf{y}$ lies in the plane, and the residual $\mathbf{e}$ is perpendicular to it.
:::

::: pitfall pit:ols-inverse (Do not compute the inverse)
The formula @eq:ols-estimator is for proofs. A program that forms $X^{\mathsf T}X$ and inverts it loses about twice as many digits as needed. @sec:ols-computing explains why and gives a better method.
:::

::: check chk:ols-estimator
1. For the spring of @ex:ols-spring, compute $X^{\mathsf T}X$ and $X^{\mathsf T}\mathbf{y}$, and check that @eq:ols-estimator gives $(1.3, 0.9)$.
2. Why is $(I - H)^2 = I - H$?
3. A design matrix has 20 rows and 4 columns. What are $\operatorname{tr} H$ and the mean of the diagonal entries of $H$?
:::
