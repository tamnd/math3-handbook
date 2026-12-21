---
title: Eleven measurements of a wine
---

The 1599 red wines of Chapter 1 come with eleven chemical measurements and a quality score, the middle value of the marks of at least three tasters [@cortez2009]. The scores in the file run from 3 to 8. Can the measurements predict the score?

## A test set

We hold back 400 wines as a test set and fit on the other 1199. The generator SplitMix64 of `examples/C5/cluster` with the seed 4 draws one uniform number for each wine, in the order of the file. The 400 wines with the smallest numbers form the test set. Counting the wines from 1, the first test wines are the rows 9, 18, 20, 22 and 24 of the file.

Let $n = 1199$ and $p = 11$. From each training column we subtract its mean, and we divide it by its scale $s_j$, the square root of the mean of the squared deviations. The divisor is $n$, not the $n - 1$ of @def:dmx-standardized. So each column $x_j$ of the training matrix $X$ has the mean 0 and $\lVert x_j \rVert^2 = n$, and $X^{\mathsf T} X / n$ is the correlation matrix. The response $y_i$ is the quality minus its training mean $\bar y = 5.641$.

The test wines are standardized with the training means and scales. A vector $b$ of coefficients predicts $\bar y + z^{\mathsf T} b$ for a wine with the standardized measurements $z$. Let $T$ be the test set and $q_i$ the quality of wine $i$. The test error of $b$ is
$$ \frac{1}{400} \sum_{i \in T} \big( q_i - \bar y - z_i^{\mathsf T} b \big)^2 . $$ {#eq:rgl-test-error}
Every claim about prediction in this chapter is a test error, and no fit sees the test wines.

## Least squares

@fig:rgl-opening shows the least squares coefficients $\hat\beta$ of the training wines, with two standard errors to each side. The standard errors use $\hat\sigma = 0.645$, with the divisor $n - 12$ for the eleven measurements and the intercept $\bar y$.

::: figure fig:rgl-opening {fig=c5-rgl-opening width=0.85}
Least squares on the 1199 standardized training wines. Each row is a measurement: the dot is its coefficient, and the bar runs two standard errors to each side. The rows are sorted by the coefficient.
:::

Alcohol has the largest coefficient, 0.317: a wine with one scale unit more alcohol scores 0.317 points more, when the other measurements stay fixed. Sulphates follow with 0.167, and volatile acidity has $-0.196$. Five bars cross 0: fixed acidity, citric acid, residual sugar, free sulfur dioxide and density.

The widest bars are those of fixed acidity, with the standard error 0.052, and density, with 0.047. These two columns have the largest variance inflation factors, 7.78 and 6.24 (@prop:ols-vif). Fixed acidity has the correlation 0.663 with density and 0.675 with citric acid. This is [[multicollinearity|multicollinearity]] of a mild kind: the condition number of $X$ is 7.18, and no factor is near 10.

On the test wines, least squares has the error 0.436. The prediction $\bar y$, with $b = 0$, has the error 0.635. So the measurements help, but some of the eleven coefficients may only add variance. This chapter tries two remedies: shrink all the coefficients towards 0 (@sec:rgl-ridge), or set some of them exactly to 0 (@sec:rgl-lasso). Each has a weight $\lambda$, and @sec:rgl-choose chooses it.

::: check chk:rgl-opening
1. Why does the intercept not appear in $b$ after the centring?
2. A measurement is given in grams per litre. Does its standardized coefficient change if we give it in milligrams per litre?
3. Why must the test wines use the training means and scales, and not their own?
:::
