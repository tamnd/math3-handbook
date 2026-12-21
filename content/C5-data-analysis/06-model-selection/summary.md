---
title: Summary
---

- The training error of a fit is its mean loss on its own data (@def:msel-training-error), and the test error is its mean loss on a new draw (@def:msel-test-error). On 50 training cars the training error of the polynomials falls from 25.4 to 17.2 with the degree, and the test error on 342 cars is least at degree 2, 19.1, and then grows without bound. A fit that follows the noise shows overfitting.
- At a point, the expected test error is the noise plus the squared bias plus the variance (@thm:msel-bias-variance). For a linear smoother both terms have closed forms (@eq:msel-smoother-bv), and the k-nearest neighbour fit has the variance $\sigma^2/k$ (@prop:msel-knn-bias-variance). On simulated data the sum is least at degree 5 and at $k = 9$.
- For a fixed design, the expected optimism of the training error is $\frac2n \sum_i \operatorname{Cov}(\hat y_i, y_i)$ (@thm:msel-optimism), and $2\sigma^2 \operatorname{tr}(S)/n$ for a linear smoother $\hat y = Sy$ (@prop:msel-smoother-optimism). Mallows's Cp adds this to the training error (@def:msel-cp) and is unbiased for the in-sample error (@thm:msel-cp-unbiased). On the wines it chooses the ridge weight 35.5.
- AIC adds $2p$ to $-2\ell(\hat\theta)$ and estimates the expected Kullback-Leibler loss (@def:msel-aic, @thm:msel-aic). BIC adds $p \log n$ and approximates the log marginal likelihood (@def:msel-bic). In a nested family BIC finds the true model with probability tending to 1, and AIC does not (@thm:msel-bic-consistent). On the cars AIC chooses degree 7 and BIC degree 2.
- k-fold cross-validation fits $k$ times, each time without one fold (@def:msel-kfold, @alg:msel-kfold). For least squares with a quadratic penalty, the leave-one-out residual is $(y_i - \hat y_i)/(1 - S_{ii})$ (@thm:msel-smoother-loocv, @alg:msel-loocv-smoother), but not for nearest neighbours. GCV replaces each $S_{ii}$ by their mean (@def:msel-gcv, @alg:msel-gcv). On the cars all three choose degree 2.
- The one standard error rule chooses the simplest model within one standard error of the least cross-validated error. For the lasso of the wines it keeps seven measurements, with the test error 0.434.
- Choices made with all rows before cross-validation make its estimate dishonest: on pure noise with 1000 features the estimate falls to 0.010 while the true error is 1/2. Nested cross-validation estimates the error of a procedure that includes the choice. Time order and groups need folds that respect them.
- A bootstrap sample contains a given row with the probability $1 - (1 - 1/n)^n \to 0.632$ (@prop:msel-bootstrap-distinct), so the plain bootstrap estimate of prediction error is too small. The leave-one-out bootstrap and the .632 estimator correct it, and on the wines they agree with cross-validation.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\overline{\operatorname{err}}$ | the training error | @sec:msel-opening |
| $\operatorname{Err}_{\mathcal T}$, $\operatorname{Err}$ | the test error given the training data $\mathcal T$, and its mean | @sec:msel-opening |
| $N_k(x_0)$ | the $k$ design points nearest to $x_0$ | @sec:msel-bias-variance |
| $\operatorname{Err}_{\text{in}}$ | the in-sample error | @sec:msel-optimism |
| $\omega$ | the expected optimism of the training error | @sec:msel-optimism |
| $S$ | the smoother matrix with $\hat y = Sy$ | @sec:msel-optimism |
| $C_p$ | Mallows's Cp | @sec:msel-optimism |
| $\operatorname{AIC}$, $\operatorname{BIC}$ | the Akaike and the Bayesian information criterion | @sec:msel-criteria |
| $\kappa(i)$ | the fold of row $i$ | @sec:msel-cv |
| $\operatorname{CV}$, $\operatorname{GCV}$ | the cross-validated and the generalized cross-validated error | @sec:msel-cv |
| $\widehat{\operatorname{Err}}^{(1)}$, $\widehat{\operatorname{Err}}^{(.632)}$ | the leave-one-out bootstrap and the .632 estimate | @sec:msel-bootstrap |
