---
title: Summary
---

- A finite probability space is a finite set $\Omega$ with weights $p(\omega) \ge 0$ that add up to 1 (@def:finite-probability-space). An event is a subset $A$, and $\mathbb{P}(A)$ is the sum of its weights (@def:event). In the uniform space $\mathbb{P}(A) = \lvert A \rvert / \lvert \Omega \rvert$.
- The rules for complements, unions and the union bound follow from the additivity of finite sums (@prop:dp-rules).
- The conditional probability is $\mathbb{P}(A \mid B) = \mathbb{P}(A \cap B)/\mathbb{P}(B)$ (@def:conditional-probability-finite). The law of total probability (@thm:total-probability-finite) and Bayes's rule (@thm:bayes-finite) follow from it.
- Events are independent when the probabilities of their intersections are products (@def:independent-events). Events about different coordinates of a product space are independent (@prop:dp-product-independent).
- A random variable is a function on $\Omega$ (@def:random-variable-finite), and its expectation is the weighted sum of its values (@def:expectation-finite). Expectation is linear for all random variables (@thm:linearity-expectation-finite), and the indicator of an event has the mean $\mathbb{P}(A)$ (@def:indicator-variable).
- The variance is the mean square distance from the mean (@def:variance-finite). It adds up over independent random variables (@prop:dp-variance-rules). Chebyshev's inequality bounds $\mathbb{P}(\lvert X - \mu \rvert \ge t)$ by $\operatorname{Var}(X)/t^2$ (@thm:chebyshev-finite).
- The number of successes in $n$ independent trials is binomial, with the mean $nq$ and the variance $nq(1 - q)$ (@prop:dp-binomial). The wait for a success has the mean $1/q$.
- With $N$ equally likely birthdays, a shared birthday becomes likely after about $\sqrt{N}$ people, 23 for $N = 365$ (@prop:birthday). The coupon collector needs $n H_n$ draws on average (@prop:coupon-collector).
- The probabilistic method: a random variable takes a value at least its mean, and a count with the mean less than 1 is sometimes 0 (@prop:dp-first-moment). So every graph has a cut with half of its edges (@prop:large-cut), and some graph on $2^{k/2}$ vertices has no clique and no independent set of size $k$ (@prop:dp-random-graph).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Omega$ | the sample space, the set of all outcomes | @sec:finite-spaces |
| $\mathbb{P}(A)$ | the probability of the event $A$, the sum of the weights of its outcomes; with a bar, $\mathbb{P}(A \mid B)$ is the conditional probability of $A$ given $B$ | @sec:finite-spaces |
| $\chi_{A}$ | the indicator function of a subset, with the value 1 on the subset and 0 off it | @sec:expectation-finite |
| $\mathbb{E}[X]$ | the expectation of the random variable $X$ | @sec:expectation-finite |
| $\operatorname{Var}(X)$ | the variance of the random variable $X$ | @sec:variance-chebyshev |
| $H_{n}$ | the $n$-th harmonic number $1 + 1/2 + \dots + 1/n$ | @sec:birthdays-coupons |
