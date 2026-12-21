---
title: "Link: SGD and the expectations of P1"
---

The chapter computes its means as finite sums over the sequences of indices. This section restates its arguments in the language of P1. The later chapters do not depend on it.

## Conditional means and the laws of large numbers {#sec:sgd-link-expectation link=P1}

*The last index.* The iterate $x_k$ is a function of the indices $i_0, \dots, i_{k-1}$, and the index $i_k$ is independent of them. So the [[conditional-expectation|conditional expectation]] (@def:conditional-expectation) of the stochastic gradient given $x_k$ is the full gradient:
$$ \mathbb{E} \big[ \nabla f_{i_k}(x_k) \,\big|\, i_0, \dots, i_{k-1} \big] = \nabla f(x_k) . $$ {#eq:sgd-conditional}
The sum over the last index in @eq:sgd-last-index is this conditional mean, and the mean over the other indices that follows is the tower rule (@thm:tower-rule): the mean of a conditional mean is the mean. Every proof of a rate uses these two steps.

*The mean example and the laws of large numbers.* With the steps $1/(k + 1)$, the iterate $x_k$ on the mean example is the [[sample-mean|sample mean]] of $k$ [[independent-random-variables|independent random variables]] $a_{i_0}, \dots, a_{i_{k-1}}$. Each has the mean $\bar a$ and the [[variance]] $\sigma^2$ (@def:variance). The formula $\sigma^2/k$ of @prop:sgd-mean-example is the variance of a sum (@thm:variance-of-sum) for independent terms, where the covariances are $0$. Chebyshev's inequality (@thm:chebyshev-inequality) then gives
$$ \mathbb{P} \big( \lvert x_k - \bar a \rvert \ge t \big) \le \frac{\sigma^2}{k t^2} \qquad \text{for each } t > 0 , $$
which is the proof of the weak law of large numbers (@thm:weak-law) in this case. The strong law (@thm:strong-law) says more: $x_k \to \bar a$ with probability $1$. So SGD with the steps $1/(k + 1)$ converges on the mean example for almost every run, and not only in the mean. A constant step does not converge in this sense: by @eq:sgd-mean-floor the mean error tends to $F > 0$, and the iterate keeps moving.

*Mini-batches and sampling.* The mini-batch gradient @eq:sgd-minibatch is the sample mean of $b$ stochastic gradients. With replacement they are independent, and the variance $\sigma^2/b$ of @eq:sgd-minibatch-variance is again the variance of a sum. Without replacement they are dependent, with a negative covariance $-\sigma^2/(n - 1)$ for each pair. The factor $(n - b)/(n - 1)$ of @eq:sgd-minibatch-without is the correction for a finite population of the theory of sampling. In the words of P2, these gradients are unbiased estimators of $\nabla f(x)$ with different variances.

*Almost sure convergence.* For a general convex $f$, the bounds of @sec:sgd-rates hold in the mean. The almost sure form needs martingales, which P3 treats. Let $E_k = \lVert x_k - x^* \rVert^2$. Assume the conditional form $\mathbb{E} [ \lVert g_k \rVert^2 \mid i_0, \dots, i_{k-1} ] \le G^2$ of @eq:sgd-bounded. Then the proof of @eq:sgd-one-step, with the conditional mean in the place of the mean, gives
$$ \mathbb{E} \big[ E_{k+1} \,\big|\, i_0, \dots, i_{k-1} \big] \le E_k - 2\alpha_k \big( f(x_k) - f^* \big) + \alpha_k^2 G^2 . $$
A sequence of this kind is called an almost supermartingale. A theorem of H. Robbins and D. Siegmund (1971) says: if $\sum \alpha_k^2 < \infty$, then with probability $1$ the number $E_k$ has a limit and $\sum_k \alpha_k (f(x_k) - f^*) < \infty$. With $\sum \alpha_k = \infty$, this forces $f(x_k) - f^*$ to have the lower limit $0$. These are the two Robbins-Monro conditions of @def:sgd-robbins-monro, and with more work one shows that $x_k$ converges to a minimizer with probability $1$.
