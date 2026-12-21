---
title: Cross-validation
---

Cross-validation holds back part of the training data, fits on the rest, and measures the fit on the part held back. P2 did this with one row at a time (@def:ols-loocv). This section holds back larger parts, extends the leave-one-out shortcut of @thm:ols-loocv-shortcut to penalized fits, and uses the result to choose the weight of the lasso.

## k-fold cross-validation

::: definition def:msel-kfold (k-fold cross-validation)
Split the rows $1, \dots, n$ into $k$ folds of nearly equal size, and let $\kappa(i)$ be the fold of row $i$. Let $\hat f^{-j}$ be the fit to the rows outside the fold $j$. The **k-fold cross-validation** error is
$$ \operatorname{CV} = \frac{1}{n} \sum_{i=1}^n L\big(y_i, \hat f^{-\kappa(i)}(x_i)\big) . $$ {#eq:msel-kfold}
:::

With $k = n$ each fold is one row, and CV is the leave-one-out error of P2. Each fit uses $n(k-1)/k$ rows, so CV estimates the test error of a fit to fewer rows than we have. With $k = 5$ or $k = 10$ this bias is small, and $k$ fits cost less than $n$.

::: algorithm alg:msel-kfold (k-fold cross-validation)
Input: the data, the number of folds $k$, a seed, and a fitting rule.
1. draw one uniform number per row from the generator with the seed
2. give the row of rank $r$, counted from 0, the fold $(r \bmod k) + 1$
3. for $j = 1, \dots, k$:
4. | fit the rule to the rows outside the fold $j$
5. | add the loss of the fit at each row of the fold $j$ to a total, and keep the mean loss $e_j$ of the fold
6. return the total divided by $n$, and $e_1, \dots, e_k$
:::

The function `KFold` of `examples/C5/selection/selection.go` does lines 3 to 6. It takes the fitting rule as a function that gets the training rows and returns the loss at a held-out row:

```go file=examples/C5/selection/selection.go region=kfold
n := len(fold)
total, errs := 0.0, make([]float64, k)
for j := range k {
    var train, held []int
    for i, f := range fold {
        if f == j {
            held = append(held, i)
        } else {
            train = append(train, i)
        }
    }
    loss := fit(train) // fit on the other folds
    for _, i := range held {
        l := loss(i)
        total += l
        errs[j] += l / float64(len(held))
    }
}
```

For the 50 training cars of @sec:msel-opening we use $k = 10$ and the seed 6, so each fold has five cars (@fig:msel-folds). The first fold holds the training cars 2, 6, 17, 30 and 48, counted in the order of the file.

::: figure fig:msel-folds {fig=c5-msel-folds width=0.85}
The ten folds of 10-fold cross-validation of the 50 training cars. Each row is one round and each column one car, in the order of the file. The five dark squares of a row are the cars held out in that round, and each car is held out exactly once.
:::

The cross-validated error of the polynomials is 28.0 at degree 1 and least at degree 2, 26.6. It then rises, unevenly, to $5.5 \cdot 10^{7}$ at degree 12. So cross-validation chooses degree 2, as the test set did, without using a test car. Its value 26.6 is not close to the test error 19.1, though. The 50 training cars scatter more about the curve than the test cars do: even the training error of degree 2 is 22.8. Five cars per fold give a noisy estimate, and @exr:msel-cars-folds repeats the choice with other seeds.

## The shortcut for penalized least squares

Leave-one-out cross-validation needs $n$ fits. For least squares one fit is enough, by @thm:ols-loocv-shortcut. The same holds for least squares with a quadratic penalty, which covers ridge regression and smoothing splines.

Let $X$ be an $n \times p$ matrix with the rows $x_i^{\mathsf T}$, let $\Omega$ be a symmetric positive semidefinite $p \times p$ matrix, and let $\lambda \ge 0$. The fit minimizes
$$ Q(b) = \sum_{i=1}^n (y_i - x_i^{\mathsf T} b)^2 + \lambda\, b^{\mathsf T} \Omega b . $$ {#eq:msel-penalized}
If $A = X^{\mathsf T} X + \lambda\Omega$ is invertible, the minimizer is $\hat b = A^{-1} X^{\mathsf T} y$, and $\hat y = S y$ with $S = X A^{-1} X^{\mathsf T}$. Ridge regression has $\Omega = I$, or $I$ with a 0 for the intercept.

::: theorem thm:msel-smoother-loocv (The leave-one-out shortcut for a quadratic penalty)
Let $A$ be invertible, and for each $i$ let $A_{-i} = A - x_i x_i^{\mathsf T}$ be invertible. Let $\hat b_{-i}$ minimize @eq:msel-penalized without the term of row $i$, and let $\hat y_{-i} = x_i^{\mathsf T} \hat b_{-i}$. Then $S_{ii} < 1$ and
$$ y_i - \hat y_{-i} = \frac{y_i - \hat y_i}{1 - S_{ii}} . $$ {#eq:msel-loocv-shortcut}
:::

::: proof
The matrices $A$ and $A_{-i}$ are positive semidefinite and invertible, so they are positive definite. By the matrix determinant lemma, $\det A_{-i} = \det A \,(1 - x_i^{\mathsf T} A^{-1} x_i)$. Both determinants are positive, so $S_{ii} = x_i^{\mathsf T} A^{-1} x_i < 1$.

Let $Q_{-i}$ be @eq:msel-penalized without the term of row $i$. Its Hessian is $2A_{-i}$, so $\hat b_{-i}$ is its only minimizer. Let $z$ be $y$ with $y_i$ replaced by $\hat y_{-i}$, and let $Q_z$ be @eq:msel-penalized with $z$ in place of $y$. For every $b$,
$$ Q_z(b) = Q_{-i}(b) + (\hat y_{-i} - x_i^{\mathsf T} b)^2 \ge Q_{-i}(b) \ge Q_{-i}(\hat b_{-i}) = Q_z(\hat b_{-i}) . $$
So $\hat b_{-i}$ minimizes $Q_z$, and $\hat b_{-i} = A^{-1} X^{\mathsf T} z$. Row $i$ of $Sz$ is then
$$ \hat y_{-i} = \sum_{j \ne i} S_{ij} y_j + S_{ii} \hat y_{-i} = \hat y_i - S_{ii} y_i + S_{ii} \hat y_{-i} . $$
So $\hat y_i - \hat y_{-i} = S_{ii}(y_i - \hat y_{-i})$. Subtract both sides from $y_i - \hat y_{-i}$: $y_i - \hat y_i = (1 - S_{ii})(y_i - \hat y_{-i})$. Divide by $1 - S_{ii} > 0$.
:::

::: algorithm alg:msel-loocv-smoother (Leave-one-out error of a penalized fit)
Input: $X$, $y$, $\Omega$ and $\lambda$ with $A = X^{\mathsf T} X + \lambda\Omega$ invertible.
1. factor $A$, and solve $A\hat b = X^{\mathsf T} y$
2. for $i = 1, \dots, n$:
3. | $\hat y_i \leftarrow x_i^{\mathsf T} \hat b$, solve $Aw = x_i$, and $S_{ii} \leftarrow x_i^{\mathsf T} w$
4. | $r_i \leftarrow (y_i - \hat y_i)/(1 - S_{ii})$
5. return $\frac{1}{n} \sum_i r_i^2$
:::

The functions `FitPenalized` and `LOOShortcut` do lines 1 to 3 and lines 4 and 5. The test `TestLOOShortcut` fits ridge regression of degree 10 to all 392 cars, with $\lambda = 1$ and the intercept not penalized. The 392 residuals of the shortcut agree with 392 explicit refits to $10^{-9}$.

::: pitfall pit:msel-knn-shortcut (The shortcut fails for nearest neighbours)
The k-nearest neighbour fit at the design points is a linear smoother. Row $i$ is its own nearest neighbour, so $S_{ii} = 1/k$. But the fit does not minimize a criterion like @eq:msel-penalized, and the neighbour sets change when row $i$ is left out. The right side of @eq:msel-loocv-shortcut is then the residual of the mean of the $k - 1$ nearest other rows, not of the $k$ nearest (@exr:msel-knn-shortcut).
:::

## Generalized cross-validation

The shortcut needs every $S_{ii}$. Generalized cross-validation needs only their sum.

::: definition def:msel-gcv (Generalized cross-validation)
For a linear smoother $\hat y = Sy$ with $\operatorname{tr} S < n$, the **generalized cross-validation** error is
$$ \operatorname{GCV} = \frac{1}{n} \sum_{i=1}^n \Big(\frac{y_i - \hat y_i}{1 - \operatorname{tr}(S)/n}\Big)^2 . $$
:::

It replaces each $S_{ii}$ in @eq:msel-loocv-shortcut by their mean. Golub, Heath and Wahba showed that GCV is the leave-one-out error after a rotation of the data that makes all diagonal entries of $S$ equal [@golub1979] (@exr:msel-gcv-rotation). For ridge regression the trace is $1 + \operatorname{df}(\lambda)$, which the SVD gives for every $\lambda$ at once. For small $\operatorname{tr}(S)/n$ it is close to Cp (@exr:msel-gcv-ls).

::: algorithm alg:msel-gcv (Generalized cross-validation)
Input: $y$, the fitted values $\hat y = Sy$ and $\operatorname{tr} S$.
1. $\operatorname{RSS} \leftarrow \sum_i (y_i - \hat y_i)^2$
2. return $(\operatorname{RSS}/n) / (1 - \operatorname{tr}(S)/n)^2$
:::

On the 50 training cars, the leave-one-out error is least at degree 2, 26.4, and GCV is least at degree 2, 25.8. All three estimates choose degree 2.

## The one standard error rule

A cross-validated error is a mean of $k$ fold errors $e_j$, and their spread gives a standard error
$$ \operatorname{se} = \frac{s_e}{\sqrt k} , $$
where $s_e$ is the sample standard deviation of $e_1, \dots, e_k$. This ignores that the folds share training rows, so it is a rough guide. The one standard error rule takes the least cross-validated error and its standard error, and chooses the simplest model whose error is at most their sum. It prefers a simple model when the data cannot tell it from the best.

We choose the weight of the lasso of the wines in this way (@fig:msel-cv-curve). The grid has the 100 weights of Chapter 4, from $\lambda_{\max} = 0.39$ down to $\lambda_{\max}/1000$. The folds come from the seed 6. Each fold standardizes the measurements with the means and scales of its own training rows, so that the held-out rows take no part in the fit.

::: figure fig:msel-cv-curve {fig=c5-msel-cv-curve width=0.85}
The 10-fold cross-validated error of the lasso of the 1199 training wines against the weight, on a logarithmic scale that falls to the right, with bars of one standard error at every fourth weight. The horizontal dotted line is the least error plus its standard error. The vertical dotted lines mark the least error, at $\lambda = 0.0042$, and the choice of the one standard error rule, at $\lambda = 0.045$, where the curve first meets the horizontal line.
:::

The error is 0.66 at $\lambda_{\max}$, where all coefficients are 0. It is least at $\lambda = 0.00422$: 0.422, with the standard error 0.013 and ten nonzero coefficients. The one standard error rule moves to $\lambda = 0.0453$, with seven nonzero coefficients: fixed acidity, volatile acidity, chlorides, total sulfur dioxide, pH, sulphates and alcohol. On the 400 test wines the two choices have the test errors 0.435 and 0.434. The simpler model predicts as well, as the choice on the test set in @sec:rgl-choose suggested, but now the test set has taken no part in the choice.

::: check chk:msel-cv
1. With $n = 1000$ rows, how many rows does each fit of 10-fold cross-validation use?
2. For least squares with $p$ columns, what is the mean of the $S_{ii}$?
3. Why must each fold standardize the measurements with its own training rows?
:::
