---
title: Summary
---

1. A random variable $X$ is a rule that gives a number $X(\omega)$ to each outcome $\omega$ of a sample space. It is a fixed function; only the outcome is random. Each value gives an event $X = x$, the set of the outcomes with $X(\omega) = x$.
2. The probability distribution of $X$ is the list of its values with their probabilities $P(X = x)$. The probabilities are at least 0 and add up to 1. Different random variables can have the same distribution.
3. The expected value of $X$ is $E(X) = \sum_i x_i P(X = x_i)$, the balance point of the bar chart. It is also $\sum_\omega X(\omega)\, p(\omega)$, a sum over the outcomes. It need not be a value of $X$.
4. $E(aX + b) = aE(X) + b$, but in general $E(X^2) \ne E(X)^2$ and $E(XY) \ne E(X)E(Y)$.
5. The linearity of expectation: $E(X + Y) = E(X) + E(Y)$ for all random variables on the same sample space, with no condition.
6. The indicator variable $I_A$ is 1 when $A$ happens and 0 otherwise, and $E(I_A) = P(A)$. A count of events is a sum of indicators, so its mean is the sum of the probabilities of the events.
7. In a random deal of $n$ cards to their $n$ owners, the expected number of owners with their own card is 1, for every $n$.
8. The variance $\operatorname{Var}(X) = E\big((X - E(X))^2\big) = E(X^2) - E(X)^2$ and the standard deviation $\sigma = \sqrt{\operatorname{Var}(X)}$ measure the spread of $X$ about its mean. $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$, and $\operatorname{Var}(I_A) = p(1 - p)$ with $p = P(A)$.
9. For independent random variables, $E(XY) = E(X)E(Y)$ and $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$. Without independence the rule for the variance can fail: $\operatorname{Var}(X + X) = 4\operatorname{Var}(X)$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $P(.)$ | the probability of an event, as $P(X = 2)$ | @sec:rvr-numbers |
| $E(.)$ | the expected value of a random variable | @sec:rvr-expected |
| $\operatorname{Var}(.)$ | the variance of a random variable | @sec:rvr-spread |
| $\sigma$ | the standard deviation of a random variable | @sec:rvr-spread |
