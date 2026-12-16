---
title: Choosing a model
---

A larger model always fits the data at hand better. A polynomial of degree $n - 1$ passes through all $n$ points and has no residuals at all. But a model is for new data, and a model that follows the noise of the old data predicts new data badly. This section measures that error without new data.

## The training error falls

Adding a column to $X$ enlarges the column space, and the projection onto a larger space is at least as close to $\mathbf{Y}$. So the RSS never rises when a column is added (@exr:ols-add-column), and $R^2$ never falls. The average squared residual $\frac{\operatorname{RSS}}{n}$ is called the training error, and it is a poor guide to the size of a model.

@fig:ols-overfit shows 15 simulated points from the curve $\sin(\pi x)$ with noise of the standard deviation $0.3$, fitted by polynomials of the degrees 0 to 9. The training error falls from $0.48$ at degree 0 to $0.011$ at degree 9. The polynomial of degree 9 bends to follow single points, and between them it swings far from the curve. Fitting the noise in this way is called overfitting.

::: figure fig:ols-overfit {fig=p2-ols-overfit width=1}
Fifteen simulated points with $y = \sin(\pi x) + 0.3z$. (a) The least squares polynomials of degrees 1, 3 and 9. (b) The training error $\frac{\operatorname{RSS}}{n}$ and the leave-one-out error CV against the degree. The training error falls; CV is smallest at degree 3.
:::

## Adjusted R squared

One correction divides each sum of squares by its degrees of freedom. The **adjusted R squared** is
$$ \bar R^2 = 1 - \frac{\operatorname{RSS}/(n - p)}{\operatorname{TSS}/(n - 1)} = 1 - (1 - R^2)\frac{n - 1}{n - p} . $$
The numerator is $s^2$, an unbiased estimator of $\sigma^2$ when the model holds, and the denominator is the sample variance of the $Y_i$. A new column raises $\bar R^2$ only if it lowers $s^2$. For the data of @fig:ols-overfit, $\bar R^2$ is $0.744$ at degree 1 and $0.937$ at degree 3. But it reaches $0.948$ at degree 8, so it does not protect against overfitting here. The penalty $\frac{n-1}{n-p}$ is too weak when a model can follow single points.

## Leave-one-out cross-validation

A direct way to test a model on new data is to hold some data back. Leave out one point, fit the model to the other $n - 1$, and predict the point that was left out. Do this for every point.

::: definition def:ols-loocv (Leave-one-out cross-validation)
Let $\hat y_{(i)} = \mathbf{x}_i^{\mathsf T}\hat{\boldsymbol{\beta}}_{(i)}$ be the prediction of $Y_i$ from the fit without observation $i$. The leave-one-out **cross-validation** error of the model is
$$ \operatorname{CV} = \frac1n\sum_{i=1}^n \big(Y_i - \hat y_{(i)}\big)^2 . $$
:::

Each prediction error is honest: the point $i$ took no part in its own prediction. Mervyn Stone studied cross-validation in 1974, both to choose a predictor and to assess it [@stone1974]. The definition asks for $n$ fits, but for least squares one fit is enough.

::: theorem thm:ols-loocv-shortcut (The shortcut for leave-one-out cross-validation)
If each design matrix without one row still has rank $p$, then
$$ Y_i - \hat y_{(i)} = \frac{e_i}{1 - h_{ii}} , \qquad \operatorname{CV} = \frac1n\sum_{i=1}^n \Big(\frac{e_i}{1 - h_{ii}}\Big)^2 . $$
:::

::: proof
The first formula is the second part of @lem:ols-delete-one. Square it, add over $i$ and divide by $n$.
:::

The shortcut shows how cross-validation punishes overfitting. The residual $e_i$ is small for a point with a large hat value, because the fit follows it, and the factor $\frac{1}{1 - h_{ii}}$ undoes that. In a polynomial of a high degree, the hat values at the ends approach 1; in @fig:ols-overfit the largest hat value is $0.55$ at degree 3 and $0.999$ at degree 9.

::: algorithm alg:ols-loocv (Leave-one-out cross-validation by the shortcut)
Input: a design matrix $X$ of rank $p$ and a response $\mathbf{y}$. Output: the error CV.

1. Factor $X = Q_1R$ by Householder QR (@alg:ols-qr), and solve $R\hat{\boldsymbol{\beta}} = Q_1^{\mathsf T}\mathbf{y}$.
2. Compute the residuals $e_i = y_i - \mathbf{x}_i^{\mathsf T}\hat{\boldsymbol{\beta}}$ and the hat values $h_{ii}$, the squared lengths of the rows of $Q_1$.
3. Return $\frac1n\sum_i \big(\frac{e_i}{1 - h_{ii}}\big)^2$.
:::

In the package `examples/P2/regress`, `Fit` does the first two steps, and the method `LOOCV` of the fitted model does the third:

```go file=examples/P2/regress/regress.go region=loocv
sum := 0.0
for i, e := range m.Resid {
    d := e / (1 - m.Hat[i]) // the error of the fit without point i
    sum += d * d
}
return sum / float64(m.N)
```

The test of the package compares this with `BruteLOOCV`, which refits the model $n$ times, on five random designs. The two agree to rounding error, and the shortcut costs one fit instead of $n$.

::: example ex:ols-spring-cv (Cross-validation for the spring)
For the spring, the residuals are $-0.2, -0.1, 1.0, -0.9, 0.2$ and the hat values are $0.6, 0.3, 0.2, 0.3, 0.6$. The prediction errors without each point are $-0.5, -0.143, 1.25, -1.286, 0.5$, and $\operatorname{CV} = 0.747$. The training error is $\frac{1.9}{5} = 0.38$, about half as large. The end points have small residuals but large prediction errors, because the line follows them.
:::

In @fig:ols-overfit, CV falls to its smallest value $0.045$ at degree 3 and rises to $0.87$ at degree 9. It does not rise steadily: at degree 8 it is $0.107$, a reminder that CV is itself a noisy estimate. A common practice picks the smallest model whose CV is close to the minimum. Cross-validation also chooses the $\lambda$ of ridge regression, with the hat matrix $X(X^{\mathsf T}X + \lambda I)^{-1}X^{\mathsf T}$ in place of $H$.

## Resampling

When the errors are not normal, or the statistic is not linear, the laws of @sec:ols-inference may not hold. Resampling estimates the law of $\hat{\boldsymbol{\beta}}$ from the data. In the bootstrap of pairs, draw $n$ rows of $(X, \mathbf{y})$ at random with replacement, refit, and repeat many times; the spread of the refitted coefficients estimates their standard errors. In the bootstrap of residuals, keep $X$ fixed and form new responses $\hat{\mathbf{y}} + \mathbf{e}^*$, where $\mathbf{e}^*$ draws $n$ residuals with replacement. The first method is valid when the variances are unequal. The second uses the model more fully, and needs equal variances. Chapter 9 treats the bootstrap in general.

::: pitfall pit:ols-select-then-test (Intervals after choosing a model are too short)
Suppose we choose the columns of a model by looking at the data. If we then compute the intervals of @sec:ols-inference as if the model had been fixed in advance, the intervals are too short. The search has already favoured columns whose coefficients look large by chance. Report how the model was chosen, or test it on data that the choice did not use.
:::

::: check chk:ols-model-choice
1. A model has $n = 40$, $p = 5$ and $R^2 = 0.60$. Find $\bar R^2$.
2. A point has the residual $0.3$ and the hat value $0.9$. What is its prediction error when it is left out?
3. Why is CV always at least the training error $\frac{\operatorname{RSS}}{n}$?
:::
