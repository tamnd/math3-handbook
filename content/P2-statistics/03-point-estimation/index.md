---
title: "Point estimation: bias, variance and consistency"
---

Ana tosses a bent coin 10 times and gets 3 heads. What is her best guess of the probability $p$ of a head? The fraction $\frac{3}{10}$ is the first answer. Laplace's rule adds one head and one tail and gives $\frac{4}{12}$. A third rule gives $\frac{3 + \sqrt{10}/2}{10 + \sqrt{10}} \approx 0.348$. Each rule is a function of the data, and each one makes errors, because the data are random. @fig:pest-opening shows the mean squared error of each rule as a function of the true $p$. The fraction is best when $p$ is near 0 or 1. The third rule is best when $p$ is near $\frac12$. No rule is best for every $p$.

::: figure fig:pest-opening {fig=p2-pest-opening width=1}
The mean squared errors of three estimators of $p$ from $X$ heads in $n = 10$ tosses, against the true $p$. The vertical axis shows 100 times the error. The curves cross: each estimator is the best one for some values of $p$.
:::

This chapter makes the question "how good is an estimator?" precise. It starts with statistical models: a family of laws, one for each value of a parameter. An estimator is a function of the data that we use to guess the parameter. Its bias is its mean error, and its mean squared error is the bias squared plus its variance. The two terms often pull in opposite directions. A consistent estimator converges to the true value as the sample grows, and the method of moments gives such estimators in many models.

The second half of the chapter asks which parts of the data matter. A sufficient statistic keeps all the information about the parameter, and the factorization theorem finds one. The theorem of Rao and Blackwell improves an estimator by conditioning it on a sufficient statistic, and the theorem of Lehmann and Scheffé shows when the result is the best unbiased estimator. The last section compares estimators whose error curves cross, such as the mean and the median.

## Goals

After this chapter you can:

- write a statistical model for a sampling scheme, and decide if it is identifiable;
- compute the bias, the variance and the mean squared error of an estimator, and compare $S^2$ with the variance with the divisor $n$;
- prove that an estimator is consistent from its mean squared error or from the law of large numbers;
- find estimators by the method of moments, and prove that they are consistent;
- find a sufficient statistic with the factorization theorem, and write a model as an exponential family;
- improve an unbiased estimator with the theorem of Rao and Blackwell, and find a minimum variance unbiased estimator with a complete sufficient statistic;
- estimate the bias, the variance and the mean squared error of an estimator by simulation, in Go.

## Prerequisites

From P1, Chapter 4 you need the expectation and the variance (@thm:linearity-expectation, @prop:variance-formula), Chebyshev's inequality (@thm:chebyshev-inequality) and Jensen's inequality (@thm:jensen). From P1, Chapters 5 and 6 you need the classic laws (@def:bernoulli, @def:poisson, @def:hypergeometric, @def:normal-law, @def:exponential-law, @def:uniform-law, @def:gamma-law, @thm:gamma-mean-variance). From P1, Chapter 7 you need independence and the variance of a sum (@def:independent-random-variables, @thm:variance-of-sum). From P1, Chapter 8 you need conditional expectation, the tower rule and the conditional variance formula (@def:conditional-expectation, @thm:tower-rule, @thm:total-variance). From P1, Chapters 9 to 11 you need the moment generating function (@thm:mgf-moments), the laws of large numbers (@thm:weak-law, @thm:strong-law) and the Berry-Esseen bound (@prop:berry-esseen). From Chapter 1 you need i.i.d. samples and the sample variance $S^2$ (@def:desc-iid-sample, @def:desc-sample-variance), and from Chapter 2 the idea of a statistic and its sampling distribution.
