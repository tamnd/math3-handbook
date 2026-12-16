---
title: Summary
---

- The least squares line minimizes the sum of the squared vertical errors. Its slope is $\frac{S_{xy}}{S_{xx}} = r\frac{s_y}{s_x}$, so the predicted $y$ moves fewer standard deviations than $x$: the regression effect (@eq:ols-line, @pit:ols-regression-fallacy).
- The linear regression model is $\mathbf{Y} = X\boldsymbol{\beta} + \boldsymbol{\varepsilon}$ with a known design matrix of rank $p$ and uncorrelated errors of variance $\sigma^2$ (@def:ols-linear-model, @def:ols-design-matrix). Indicators and products of regressors bring groups and interactions into the same frame (@ex:ols-indicator, @pit:ols-dummy-trap).
- The least squares estimator is $\hat{\boldsymbol{\beta}} = (X^{\mathsf T}X)^{-1}X^{\mathsf T}\mathbf{Y}$, and the fitted values $H\mathbf{Y}$ are the orthogonal projection of the data onto the column space (@thm:ols-estimator-formula, @prop:ols-hat-properties).
- $\hat{\boldsymbol{\beta}}$ is unbiased with the covariance $\sigma^2(X^{\mathsf T}X)^{-1}$, and $s^2 = \frac{\operatorname{RSS}}{n - p}$ is unbiased for $\sigma^2$ (@thm:ols-moments, @prop:ols-rss-expectation).
- With normal errors, $\frac{\hat\beta_j - \beta_j}{\operatorname{se}_j}$ has the law $t(n - p)$. This gives intervals for the coefficients, for the mean response and for a new response (@thm:ols-normal-inference, @prop:ols-mean-response, @prop:ols-prediction-interval). The intervals assume the model (@pit:ols-extrapolation).
- The hat value $h_{ii}$ lies in $[0, 1]$ and measures how far row $i$ is from the others. Cook's distance combines it with the residual, and equals the shift of the fit when the point is deleted (@def:ols-hat-value, @def:ols-cooks-distance, @lem:ols-delete-one). Plot the data: equal summaries can hide different pictures (@fig:ols-anscombe).
- Nearly dependent columns inflate the variances by $\operatorname{VIF}_j = \frac{1}{1 - R_j^2}$ (@prop:ols-vif). Ridge regression shrinks the estimate, adds bias, and for a suitable $\lambda$ has a smaller mean squared error than least squares (@def:ols-ridge, @thm:ols-ridge-mse).
- The training error always falls as columns are added. Leave-one-out cross-validation estimates the prediction error, at the cost of one fit, by the shortcut $\frac1n\sum_i\big(\frac{e_i}{1 - h_{ii}}\big)^2$ (@def:ols-loocv, @thm:ols-loocv-shortcut).
- Compute the fit by Householder QR, not by the normal equations, since $\kappa(X^{\mathsf T}X) = \kappa(X)^2$ (@alg:ols-qr, @ex:ols-ill-conditioned).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S_{xx}$ | the sum of the squared deviations of the x values from their mean | @sec:ols-line |
| $\hat{\boldsymbol{\beta}}$ | the least squares estimator of the coefficient vector of a linear regression model | @sec:ols-estimator |
| $H$ | the hat matrix X(X^T X)^{-1}X^T | @sec:ols-estimator |
| $\operatorname{RSS}$ | the residual sum of squares, the sum of the squared residuals | @sec:ols-estimator |
| $s^2$ | the residual variance RSS/(n - p), an unbiased estimator of the error variance | @sec:ols-moments |
| $h_{ii}$ | the hat value of observation i, the diagonal entry (i, i) of the hat matrix | @sec:ols-diagnostics |
| $r_i$ | the standardized residual of observation i | @sec:ols-diagnostics |
| $\hat{\boldsymbol{\beta}}_{(i)}$ | the least squares estimate from the data without observation i | @sec:ols-diagnostics |
| $D_i$ | the Cook's distance of observation i | @sec:ols-diagnostics |
| $\operatorname{TSS}$ | the total sum of squares, the sum of the squared deviations of the responses from their mean | @sec:ols-diagnostics |
| $R^2$ | the coefficient of determination 1 - RSS/TSS | @sec:ols-diagnostics |
| $\operatorname{VIF}_j$ | the variance inflation factor of regressor j | @sec:ols-ridge |
| $\hat{\boldsymbol{\beta}}_\lambda$ | the ridge regression estimator with the penalty lambda | @sec:ols-ridge |
| $\bar R^2$ | the adjusted R squared, 1 - (RSS/(n - p))/(TSS/(n - 1)) | @sec:ols-model-choice |
| $\operatorname{CV}$ | the leave-one-out cross-validation error of a model | @sec:ols-model-choice |
