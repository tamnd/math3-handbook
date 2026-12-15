---
title: Expectation
---

A friend offers you a game. You roll a fair die, and the friend pays you as many euros as the die shows. How much should you pay to play once? If you play many times, each face comes up about one time in six. So in 600 rounds you win about $100 \cdot (1 + 2 + 3 + 4 + 5 + 6) = 2100$ euros, or 3.5 euros for each round. A price of 3.5 euros is fair: neither side wins in the long run. Christiaan Huygens computed such fair prices in 1657, in the first printed book on probability [@huygens1657].

The number 3.5 is the expectation of the payoff. It is a weighted mean of the possible values, with the probabilities as the weights. @fig:exp-balance shows it as a point of balance. Put a weight $p(x)$ at each value $x$ on a light rod. The rod balances on a support at the expectation, and nowhere else.

::: figure fig:exp-balance {fig=p1-expectation-balance width=1}
The mean as a point of balance. (a) A fair die: six equal weights balance at 3.5. (b) A loaded die with the weights 0.05, 0.05, 0.1, 0.1, 0.2, 0.5 on the faces 1 to 6 balances at 4.85. The triangle marks the support.
:::

The die has six values, and the mean is a finite sum. Most random quantities of interest are not so simple. The number of tosses until the first head can be any whole number, so its expectation is a series. The waiting time for a bus has a density, so its expectation is an integral. Some random quantities have no expectation at all: the series or the integral diverges. A game from 1738, the St Petersburg game, has an infinite expectation, and it puzzled the best mathematicians of its time [@bernoulli1738].

This chapter defines the expectation in the two cases that we can compute: as a sum for discrete random variables and as an integral for random variables with a density. It names the general definition, which covers all random variables, and states that it agrees with both. Then it proves the rules that make expectations useful. The expectation is linear, and the expectation of $g(X)$ can be computed from the distribution of $X$. The variance measures the spread around the mean. The inequalities of Markov and Chebyshev turn a mean and a variance into bounds for probabilities. Jensen's inequality compares $g(\mathbb{E}[X])$ with $\mathbb{E}[g(X)]$ for a convex function $g$. At the end, the tail formula computes an expectation from the distribution function, and it explains the St Petersburg game.

## Goals

After this chapter you can:

- compute the expectation of a discrete random variable as a sum, and decide whether it exists by absolute convergence;
- compute the expectation of a random variable with a density as an integral, and show that the Cauchy law has no mean;
- explain the general definition of the expectation by approximation from below, and what "integrable" means;
- use linearity and the law of the unconscious statistician, also with indicators;
- compute variances, standard deviations and moments, and use $\operatorname{Var}(X) = \mathbb{E}[X^2] - \mathbb{E}[X]^2$;
- prove and use the inequalities of Markov, Chebyshev and Jensen;
- compute expectations of nonnegative variables from their tails, and explain the St Petersburg game.

## Prerequisites

From Chapter 3 you need random variables, their distributions, distribution functions, probability mass functions and densities (@def:random-variable, @def:distribution-function, @def:pmf, @def:density). From Chapter 1 you need the axioms and the continuity of probability (@thm:continuity-of-probability). From the calculus course you need series and absolute convergence (@def:absolute-convergence, @prop:ser-rearrange-absolute), the Riemann integral and improper integrals (N1, Chapters 10 to 12), and convex functions (@def:convex-function).
