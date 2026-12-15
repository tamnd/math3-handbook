---
title: Summary
---

1. A Bernoulli trial has two results, success with the probability $p$ and failure with the probability $q = 1 - p$. Bernoulli trials are $n$ independent repetitions with the same $p$, for a fixed $n$.
2. In $n$ Bernoulli trials, each sequence of results with $k$ successes has the probability $p^k q^{n-k}$, wherever the successes are.
3. The number $X$ of successes has the binomial distribution $\operatorname{Bin}(n, p)$: $P(X = k) = \binom{n}{k} p^k q^{n-k}$ for $k = 0, \dots, n$. The coefficient $\binom{n}{k}$ counts the sequences with $k$ successes.
4. By the binomial theorem, the probabilities are the terms of $(q + p)^n = 1$, so they add up to 1.
5. The ratio of two neighbouring bars is $\frac{P(X = k + 1)}{P(X = k)} = \frac{n - k}{k + 1} \cdot \frac{p}{q}$. The bars rise and then fall. The most likely value is $\lfloor (n + 1)p \rfloor$, and there are two most likely values when $(n + 1)p$ is a whole number.
6. The chart of $\operatorname{Bin}(n, \frac{1}{2})$ is symmetric. The chart of $\operatorname{Bin}(n, q)$ is the mirror image of the chart of $\operatorname{Bin}(n, p)$.
7. As a sum of $n$ independent indicators, $X$ has $E(X) = np$, $\operatorname{Var}(X) = np(1 - p)$ and $\sigma = \sqrt{np(1 - p)}$. The proportion $\frac{X}{n}$ has the mean $p$ and the standard deviation $\sqrt{\frac{p(1 - p)}{n}}$, which becomes small as $n$ grows.
8. To judge a claim such as "the coin is fair", compute the probability, under the claim, of a result at least as far from the mean as the observed result. A small probability gives a reason to doubt the claim. It is not the probability that the claim is true.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\binom{.}{.}$ | the binomial coefficient, the number of sequences with $k$ successes | @sec:bdi-formula |
| $\operatorname{Bin}(.)$ | the binomial distribution $\operatorname{Bin}(n, p)$ | @sec:bdi-formula |
| $\lfloor . \rfloor$ | the largest whole number at most a number | @sec:bdi-shape |
| $\operatorname{Var}(.)$ | the variance, here $np(1 - p)$ | @sec:bdi-mean |
