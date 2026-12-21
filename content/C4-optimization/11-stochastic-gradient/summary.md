---
title: Summary
---

- A finite sum $f = \frac1n \sum_i f_i$ has a gradient that costs $n$ gradients of terms. The gradient of one uniform random term is unbiased, with a variance $\sigma^2(x)$ that is positive at $x^*$ in general. Least squares and logistic regression are finite sums (@def:sgd-finite-sum, @def:sgd-stochastic-gradient, @prop:sgd-unbiased, @def:sgd-logistic-loss, @prop:sgd-logistic-gradient, @prop:sgd-logistic-convex).
- SGD steps along the gradient of one random term. On the mean of $n$ numbers, the steps $1/(k + 1)$ give the error $\sigma^2/k$, and a constant step $\alpha$ falls linearly to the floor $\alpha\sigma^2/(2 - \alpha)$. Steps that satisfy the Robbins-Monro conditions forget the start and the noise (@def:sgd-method, @alg:sgd-basic, @prop:sgd-mean-example, @def:sgd-robbins-monro).
- In the mean, one step satisfies the inequality of the subgradient method. This gives $RG/\sqrt{K}$ for a convex $f$, the rate $1/k$ for a strongly convex $f$, and a linear rate down to the floor $\alpha G^2/(2\mu)$ for a constant step (@prop:sgd-one-step, @thm:sgd-convex-rate, @thm:sgd-strong-rate, @thm:sgd-constant-step).
- A mini-batch of size $b$ divides the variance by $b$, or a little more without replacement. Averaging the iterates of a constant step reaches the error $\sigma^2/k$ on the mean example (@def:sgd-minibatch, @prop:sgd-minibatch-variance, @def:sgd-average).
- SVRG corrects the stochastic gradient with a snapshot and its full gradient. Its noise vanishes at $x^*$, so a constant step converges linearly, at the cost $O((n + \kappa) \log(1/\varepsilon))$ against $O(n\kappa \log(1/\varepsilon))$ for gradient descent (@def:sgd-svrg, @alg:sgd-svrg, @prop:sgd-svrg-variance, @thm:sgd-svrg-rate, @cor:sgd-total-cost).
- AdaGrad divides the step of each coordinate by the root of the sum of its squared gradients. Adam uses means with exponential weights of the gradients and their squares, and can fail on convex problems (@def:sgd-adagrad, @thm:sgd-adagrad-rate, @def:sgd-adam, @alg:sgd-adam).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f_i$ | the term $f_i$ of a finite sum $f = \frac1n \sum_i f_i$ | @sec:sgd-finite-sums |
| $\sigma^2(x)$ | the variance of the stochastic gradient at $x$, and $\sigma^2$ the variance of the numbers of the mean example | @sec:sgd-finite-sums |
| $\bar a$ | the mean of the numbers $a_1, \dots, a_n$ of the mean example | @sec:sgd-finite-sums |
| $\ell(m)$ | the logistic loss $\log(1 + e^{-m})$ of the margin $m$ | @sec:sgd-finite-sums |
| $L_{\max}$ | the constant of smoothness of all the terms $f_i$ of a finite sum | @sec:sgd-finite-sums |
| $i_k$ | the random index of SGD at step $k$ | @sec:sgd-method |
| $\alpha_k$ | the step of SGD at step $k$ | @sec:sgd-method |
| $e_0$ | the start error $(x_0 - \bar a)^2$ of SGD on the mean example | @sec:sgd-method |
| $F$ | the floor $\alpha\sigma^2/(2 - \alpha)$ of a constant step on the mean example | @sec:sgd-method |
| $G$ | a bound on the root mean square of the stochastic gradients | @sec:sgd-rates |
| $b$ | the size of a mini-batch | @sec:sgd-minibatch |
| $\bar x_k$ | the average of the iterates $x_1, \dots, x_k$ | @sec:sgd-minibatch |
| $\tilde x$ | the snapshot of SVRG | @sec:sgd-variance-reduction |
| $\eta$ | the step of SVRG and of AdaGrad | @sec:sgd-variance-reduction |
| $\rho$ | the factor of SVRG for one epoch | @sec:sgd-variance-reduction |
| $\kappa$ | the ratio $L/\mu$ with the constant $L$ of the terms | @sec:sgd-variance-reduction |
| $G_{k,j}$ | the sum of the squares of the entries $j$ of the first $k + 1$ stochastic gradients, in AdaGrad | @sec:sgd-adaptive |
| $m_k$, $v_k$ | the means with exponential weights of the gradients and their squares in Adam | @sec:sgd-adaptive |
| $\beta_1$, $\beta_2$ | the weights of the means of Adam | @sec:sgd-adaptive |
