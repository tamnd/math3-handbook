---
title: Exercises
---

::: exercise exr:clf-bayes-1d {level=1}
Class 0 is normal with mean $a$ and class 1 normal with mean $b > a$, both with variance $s^2$, and the priors are equal. Find the Bayes classifier and show that $R^* = \Phi(-(b - a) / (2 s))$.
:::

::: exercise exr:clf-logit {level=1}
Find the logit $\log (p / (1 - p))$ of $p = 0.1$, $0.5$ and $0.99$. Show that the logit is the inverse of the logistic function $\sigma$, and that $\sigma(-t) = 1 - \sigma(t)$.
:::

::: exercise exr:clf-sens-spec {level=1}
From the confusion matrix of @sec:clf-opening, find the sensitivity, the specificity and the error rate of the threshold rule. Which number would a patient with a benign tumour care about most?
:::

::: exercise exr:clf-penguins-two {level=1 compute=true}
Keep the Adelie and Chinstrap penguins and their bill length and bill depth. Fit LDA and the logistic model, draw both boundaries over the points, and count the training errors of each.
:::

::: exercise exr:clf-cost-matrix {level=2}
Let a point of class $k$ called class $l$ cost $C_{kl} \ge 0$, with $C_{kk} = 0$. Show that the least expected cost is reached by calling $x$ a class $l$ that minimizes $\sum_k C_{kl} \, p_k(x)$. Show that this gives @prop:clf-cost-threshold for $K = 2$.
:::

::: exercise exr:clf-concave {level=2}
Prove the converse in @prop:clf-concave: if $X$ does not have full column rank, then $\ell$ is not strictly concave. What do the maximizers look like then, if there is one?
:::

::: exercise exr:clf-softmax-hessian {level=2}
Prove @prop:clf-softmax-hessian. For the semidefiniteness, show that for one point the matrix $\operatorname{diag}(p) - p p^T$ is the covariance matrix of a random unit vector $e_Y$ with $P(Y = k) = p_k$.
:::

::: exercise exr:clf-first-step-midpoint {level=2}
In @prop:clf-first-step, let the two classes have equal sizes, $n_0 = n_1$. Show that the rule of the first IRLS step from $\beta = 0$ calls $x$ class 1 exactly when LDA does.
:::

::: exercise exr:clf-auc-small {level=2}
Five positives have the scores 0.9, 0.8, 0.6, 0.6, 0.3 and four negatives have 0.7, 0.6, 0.2, 0.1. Draw the ROC curve, and find the AUC both by @alg:clf-roc and by counting pairs.
:::

::: exercise exr:clf-digits-k {level=2 compute=true}
On the digits with the split of @sec:clf-irls, find the test errors of k-NN for $k = 1, \dots, 15$. Then standardize each pixel by the training means and standard deviations, leaving out the pixels that are constant, and repeat. Why does standardizing not help here?
:::

::: exercise exr:clf-ridge-path {level=2 compute=true}
Fit the penalized logistic model @eq:clf-ridge on all 30 measurements of the training tumours for $\lambda = 10^{-3}, 10^{-2}, \dots, 10^{2}$. Plot $|\beta|$, the number of IRLS steps and the test errors against $\lambda$.
:::

::: exercise exr:clf-lean-sigmoid {level=2 lean=true}
In Lean with Mathlib, prove that the logistic function satisfies $\sigma(-x) = 1 - \sigma(x)$. Mathlib defines `Real.sigmoid x = (1 + exp (-x))⁻¹`.

```lean
import Mathlib.Analysis.SpecialFunctions.Sigmoid

theorem clf_sigmoid_neg (x : ℝ) : Real.sigmoid (-x) = 1 - Real.sigmoid x := by
  sorry
```
:::

::: lean exr:clf-lean-sigmoid
:::

::: exercise exr:clf-tumour-four {level=2 compute=true}
With the 10 mean measurements and the split of @sec:clf-opening, compute the test errors of LDA, QDA, the logistic model and 5-NN. Then repeat with all 30 measurements, with the logistic model penalized by $\lambda = 1$.
:::

::: exercise exr:clf-excess-risk {level=3}
For two classes, show that every classifier $g$ has $R(g) - R^* = E\big[ |2 p(X) - 1| \, \mathbf{1}\{g(X) \ne g^*(X)\} \big]$. Deduce that if $\hat p$ estimates $p$ and $g$ calls class 1 when $\hat p > 1/2$, then $R(g) - R^* \le 2 E |\hat p(X) - p(X)|$.
:::

::: exercise exr:clf-fisher-nearest-mean {level=3}
Scale the directions of @thm:clf-fisher so that $w_j^T S_W w_j = 1$. Show that $S_W^{-1} = \sum_j w_j w_j^T$, and that $w_j^T \hat\mu_k$ is the same for all $k$ when $\lambda_j = 0$. Deduce that LDA with equal priors calls $x$ the class whose mean is nearest in the first $K - 1$ discriminant coordinates.
:::

::: exercise exr:clf-separation-limits {level=3}
Four points on a line, with an intercept, are $x = -1$ and $x = 0$ in class 0, and $x = 0$ and $x = 1$ in class 1. Show that the separation is quasi-complete, and that $\sup \ell = -2 \log 2$ is not attained. Under complete separation, show that $\sup \ell = 0$.
:::

::: exercise exr:clf-auc-ranks {level=3}
Rank all $n$ scores from smallest to largest, giving tied scores the mean of their ranks, and let $S_1$ be the sum of the ranks of the positives. Show that the AUC equals $\big( S_1 - n_1 (n_1 + 1) / 2 \big) / (n_0 n_1)$.
:::

::: exercise exr:clf-cover-hart {level=4 source=cover1967}
Assume the limit $R_{\mathrm{NN}} = E[2 p(X)(1 - p(X))]$ of @prop:clf-cover-hart. Prove the bounds $R^* \le R_{\mathrm{NN}} \le 2 R^* (1 - R^*)$ by Jensen's inequality. For $K$ classes the limit is $E[1 - \sum_k p_k(X)^2]$; prove $R_{\mathrm{NN}} \le R^* (2 - K R^* / (K - 1))$.
:::

::: exercise exr:clf-albert-anderson {level=4 source=albert1984}
Drop the rank condition of @thm:clf-logistic-existence. Show that $\ell$ has a maximizer exactly when no $b$ with $X b \ne 0$ separates the classes, and that the maximizers then form a set $\hat\beta + \ker X$.
:::

## Talk about it

- A classifier for tumours makes 9 errors in 169. Would you want to know which kind of error it makes before you trust it?
- The logistic model gives a probability. How should a doctor explain a probability of 0.3 of malignancy to a patient?
- The tumours come from one hospital in the 1990s. What could change if the classifier is used on tumours from another hospital today?
