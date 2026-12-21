---
title: Choosing the weight
---

Both methods have a weight that the data must choose. This section compares the test errors along both paths, and says what the comparison can and cannot show.

## Test error along the paths

@fig:rgl-test-error gives the test error @eq:rgl-test-error of ridge regression at the 161 weights $10^{k/20}$ with $k = -40, \dots, 120$, and of the lasso at the 100 weights of @sec:rgl-coordinate.

::: figure fig:rgl-test-error {fig=c5-rgl-test-error width=1}
The test error on the 400 test wines against the weight, on logarithmic scales that fall to the right. Left: ridge regression, least at $\lambda = 224$. Right: the lasso, least at $\lambda = 0.0298$. The dotted lines mark least squares, 0.436.
:::

Ridge regression has its least test error, 0.430, at $\lambda = 10^{2.35} = 224$, with $\operatorname{df}(\lambda) = 8.07$. The lasso has its least test error, 0.432, at $\lambda = 0.0298$, with six nonzero coefficients: volatile acidity, chlorides, total sulfur dioxide, pH, sulphates and alcohol. The five measurements it drops are exactly the five whose bars cross 0 in @fig:rgl-opening. Least squares has 0.436, and the prediction $\bar y$ has 0.635.

## What the comparison shows

Are these gains real? For each test wine, take the squared error of least squares minus the squared error of the other method. The mean of the 400 differences is 0.0062 for ridge regression, with the standard error 0.0060, and 0.0037 for the lasso, with the standard error 0.0074. Both gains are within about one standard error of 0. The test set cannot tell the three methods apart.

This is what we should expect here. With 1199 wines and eleven measurements of modest correlation, least squares has a small variance, and there is little to gain by shrinking. Shrinkage pays when the number of columns is large compared with the number of rows, as in @sec:rgl-recovery. The lasso still gives something on the wines: a model with six measurements that predicts as well as the model with eleven.

The two errors 0.430 and 0.432 are also too good. Each is the least of many test errors, so it is the test error of a weight chosen on the test set. An honest procedure chooses $\lambda$ with the training wines only, for example by [[cross-validation|cross-validation]], and then measures the chosen fit once on the test set. Chapter 6 develops cross-validation. @exr:rgl-wine-seed repeats the choice with another split, and the lasso then keeps ten measurements.

## Degrees of freedom of the lasso

For any fitting rule that turns $y$ into $\hat y$, with $y$ of the covariance $\sigma^2 I$, the degrees of freedom are $\sum_i \operatorname{Cov}(\hat y_i, y_i) / \sigma^2$. For a fixed hat matrix, $\hat y = H y$ and the sum is $\operatorname{tr} H$, so for ridge regression it is $\operatorname{df}(\lambda)$ of @def:rgl-effective-df. The lasso is not linear in $y$, because its active set depends on $y$. Still, H. Zou, T. Hastie and R. Tibshirani showed that, for normal noise, the number of nonzero coefficients is an unbiased estimate of the degrees of freedom of the lasso [@zou2007]. So the lasso with six nonzero coefficients spends about six parameters, even though it searched over all eleven measurements to choose them. Such an estimate lets the criterion $C_p$ of C. Mallows choose $\lambda$ without a test set. It adds a charge for the parameters to the training error:
$$ C_p(\lambda) = \frac{1}{n} \lVert y - X\hat\beta_\lambda \rVert^2 + \frac{2\hat\sigma^2}{n} \operatorname{df}(\lambda) . $$
For the lasso, $\operatorname{df}(\lambda)$ here is the number of nonzero coefficients. On the training wines, with $\hat\sigma^2 = 0.416$ from least squares, $C_p$ picks $\lambda = 0.00148$ for the lasso, with ten nonzero coefficients and the test error 0.436. For ridge regression it picks $\lambda = 10^{1.55} = 35.5$, with $\operatorname{df}(\lambda) = 10.2$ and the test error 0.433. Both choices stay close to least squares, as the paired differences suggest.

::: check chk:rgl-choose
1. Why is the least test error along a path an optimistic estimate of the error of the chosen fit?
2. A method gains 0.004 in mean squared error over 400 test cases, with the standard error 0.007. Would you report that it predicts better?
3. What are the degrees of freedom of the fit $\hat y = \bar y \mathbf{1}$?
:::
