---
title: Summary
---

- A classifier names a class from the measurements. Its errors on a test set, sorted in a confusion matrix, measure it (@sec:clf-opening).
- The Bayes classifier picks the class with the largest posterior and has the least error rate, the Bayes error (@thm:clf-bayes-optimal). Unequal costs move the threshold to $c_0 / (c_0 + c_1)$ (@prop:clf-cost-threshold).
- Gaussian classes with a common covariance give linear boundaries (@thm:clf-lda-linear). LDA and QDA put estimates into the Bayes formula (@def:clf-lda, @alg:clf-lda).
- Fisher's directions solve $B w = \lambda S_W w$, with at most $K - 1$ positive eigenvalues (@thm:clf-fisher). For two classes they give the LDA normal (@prop:clf-fisher-lda).
- The logistic regression model makes the log odds linear (@def:clf-logistic-model). Its log-likelihood is concave with Hessian $-X^T W X$ (@prop:clf-concave), and its maximizer exists exactly when the classes are not separated (@thm:clf-logistic-existence).
- Newton's method for the logistic model is IRLS and converges quadratically (@thm:clf-irls-newton, @alg:clf-irls). Its first step from $\beta = 0$ already points along LDA (@prop:clf-first-step). A ridge penalty gives a unique estimate for separated classes. The multinomial model uses the softmax function and its Hessian (@def:clf-softmax, @prop:clf-softmax-hessian, @alg:clf-softmax-newton).
- The k-NN classifier votes among the nearest training points (@def:clf-knn, @alg:clf-knn). In the limit, the 1-NN error is at most twice the Bayes error (@prop:clf-cover-hart). Scaling changes its distances.
- The ROC curve shows sensitivity against the false positive rate for all thresholds, and its area is the probability that a positive scores above a negative (@def:clf-roc, @thm:clf-auc).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\pi_k$ | the prior probability of class $k$ | @sec:clf-bayes |
| $p_k(x)$ | the posterior probability of class $k$ at $x$ | @sec:clf-bayes |
| $R^*$ | the Bayes error, the error rate of the Bayes classifier | @sec:clf-bayes |
| $\sigma(t)$ | the logistic function $1 / (1 + e^{-t})$ | @sec:clf-logistic |
| $\operatorname{softmax}(\eta)$ | the softmax function of a vector, with the entries $e^{\eta_k}$ divided by their sum | @sec:clf-irls |
