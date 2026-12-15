---
title: "The binomial distribution"
---

A basketball player makes 70% of her free throws. In a game she takes 10 free throws. The most likely number of baskets is 7, the same as 70% of 10. But how likely is exactly 7? Many people guess a number above one half. The true answer is about 0.27. In almost three games of four, she makes some other number of baskets.

::: figure fig:bdi-opening {fig=s21-bdi-opening width=0.85}
The probability of $k$ baskets in 10 free throws, when each throw goes in with the probability 0.7, for $k = 0$ to 10. The tallest bar, at $k = 7$, is about 0.27. The mean number of baskets is 7.
:::

@fig:bdi-opening shows the probability of each number of baskets. Each throw is a trial with two results, a basket or a miss. The throws repeat with the same chance, and one throw does not change the next. The number of successes in such trials has a distribution with a formula. It is the binomial distribution, and its formula uses the binomial coefficients of Chapter 3 and the binomial theorem of Chapter 5. This chapter finds the formula, studies the shape of its bar chart, and finds its mean and its variance with the tools of Chapter 11. The last section uses it for a first test: is a coin fair?

::: note {for=teachers}
@sec:bdi-trials defines a Bernoulli trial and repeated independent trials, and finds the probability of one sequence of results. @sec:bdi-formula counts the sequences with $k$ successes and proves that the probabilities add up to 1 with @thm:bnt-binomial. @sec:bdi-shape finds the most likely number of successes from the ratio of two neighbouring terms. @sec:bdi-mean gets the mean $np$ and the variance $np(1 - p)$ from indicator variables, with almost no computation. @sec:bdi-decide is a short first look at a statistical test; it uses words only from this book and leaves the formal language to S22. Students often think that the most likely value is likely. Point out with @fig:bdi-opening and @fig:bdi-grow that it is not.
:::

## Goals

After this chapter you can:

1. decide whether an experiment is a sequence of Bernoulli trials, and find the probability of one sequence of results;
2. use the formula $P(X = k) = \binom{n}{k} p^k (1 - p)^{n-k}$, and prove with the binomial theorem that these probabilities add up to 1;
3. find the most likely number of successes, and describe the shape of the bar chart;
4. use $E(X) = np$ and $\operatorname{Var}(X) = np(1 - p)$, and prove them with indicator variables;
5. compute the probability of a result at least as far from the mean as an observed result, and use it to judge whether a coin is fair.

## What you need

From Chapter 3 you need the [[binomial-coefficient-school|binomial coefficients]] $\binom{n}{k}$ of @def:cmb-combination, and from Chapter 5 the [[binomial-theorem-school|binomial theorem]] @thm:bnt-binomial and @prop:bnt-rise. From Chapter 9 you need [[independent-trials>|independent trials]]. From Chapter 11 you need the [[random-variable-school|random variables]], the [[indicator-of-event|indicator variables]], the [[linearity-of-expectation|linearity of expectation]] @thm:rvr-linearity and the [[variance-school|variance]].
