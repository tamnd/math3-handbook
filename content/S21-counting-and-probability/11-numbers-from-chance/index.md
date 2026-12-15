---
title: "Random variables and expected value"
---

A class of 30 pupils plays a game. Each pupil writes their name on a card. The teacher shuffles the 30 cards and gives one card to each pupil. How many pupils get their own card? The answer changes from one deal to the next. Sometimes nobody gets their own card, sometimes one pupil does, and once in a long while five pupils do. But how many pupils get their own card on average? The answer is exactly 1, and it is also 1 for a class of 5 pupils or of 500 pupils.

::: figure fig:rvr-opening {fig=s21-rvr-opening width=0.85}
The probability that exactly $k$ of 30 pupils get their own card, for $k = 0$ to 6. The bars for $k = 0$ and $k = 1$ are both about 0.368. The mean of the number of pupils, weighted by these probabilities, is exactly 1.
:::

@fig:rvr-opening shows the probabilities for each number of pupils. To find them, you need the derangements of Chapter 6 and a long sum. To find the mean, you need only a short argument, and this chapter gives it in @sec:rvr-linearity. The number of pupils with their own card is a number that comes from chance. We call such a number a random variable. Its expected value, which you met in S13 as the mean win of a game, tells where its values lie on average. Its standard deviation tells how far they spread.

::: note {for=teachers}
@sec:rvr-numbers defines a random variable as a rule that gives a number to each outcome of a finite sample space. Students often think that a random variable is a number that changes; stress that the rule is fixed and only the outcome is random. @sec:rvr-distribution collects the probabilities $P(X = x)$ in the distribution of $X$. @sec:rvr-expected recalls the expected value of S13 and computes it in two ways: over the values and over the outcomes. @sec:rvr-linearity proves that the expected value of a sum is the sum of the expected values, with no condition, and uses indicator variables to find means without the distribution. @sec:rvr-spread measures the spread with the variance and the standard deviation. Chapter 12 uses all five sections for the binomial distribution.
:::

## Goals

After this chapter you can:

1. describe a random variable as a rule that gives a number to each outcome, and write events such as $X = 2$ or $X \ge 2$ as sets of outcomes;
2. make the table of the distribution of a random variable and check that its probabilities add up to 1;
3. find the expected value $E(X)$ from the distribution or from the outcomes, and use $E(aX + b) = aE(X) + b$;
4. use the linearity of expectation and indicator variables to find a mean without the distribution;
5. find the variance and the standard deviation of a random variable, and use them to compare the spread of two random variables.

## What you need

From S13, Chapter 10, you need the [[expected-value]] of a game. From Chapter 7 you need the [[sample-space-school|sample space]], the [[event-school|events]] and the probability models of @sec:eql-model. From Chapter 6 you need the [[derangement-school|derangements]] for one example, and from Chapter 9 the [[independent-events-school>|independent events]] for one rule in @sec:rvr-spread.
