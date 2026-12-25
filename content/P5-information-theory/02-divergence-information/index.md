---
title: Relative entropy, mutual information and data processing
---

A fair bit is copied ten times, each time from the copy before. Each copy flips the bit with the probability $0.1$. How much does the last copy still say about the first bit? @fig:mutu-processing gives the answer for each step. One copy keeps $0.531$ bits, two copies keep $0.320$ bits, and the tenth copy keeps $0.008$ bits.

::: figure fig:mutu-processing {fig=p5-mutu-processing width=1.0}
The information about the first bit $X_0$ that is left in the copy $X_k$, for $k = 0, \ldots, 10$. Each copy is wrong with the probability $0.1$. The bars are the exact values. The line is the bound $0.64^k$ of this chapter.
:::

The bars can only fall, because no copy can know more about the first bit than the copy before it. That is the data processing inequality. In this example each step also loses a fixed part: at least $36$ percent of what was left.

One quantity stands behind all this, the divergence $D(p \,\Vert\, q)$ of two laws. It is the cost of the belief $q$ when $p$ is true. Mutual information is the divergence of the law of a pair from the law of two independent variables. Inequalities for the divergence then become inequalities for information, for tests of two hypotheses, and for the laws that have the largest entropy.

## Goals

After this chapter you can:

- compute the divergence of two laws and the information between two variables, and say what the numbers mean for a player and for a test;
- expand divergence and information by their chain rules, and avoid wrong pictures of three variables;
- prove the log sum inequality and deduce convexity and data processing from it;
- bound the information that is left after noise on one bit and on many independent bits;
- turn a divergence into a bound for all events with Pinsker's inequality;
- find the exponent of the best test between two laws, with explicit bounds for a finite number of samples;
- find the law of largest entropy for given means, and the law of a convex set that is nearest to a given law.

## Prerequisites

Chapter 1: @def:entr-entropy, @lem:entr-gibbs, @thm:entr-bounds, @def:entr-conditional, @thm:entr-chain-rule, @thm:entr-conditioning. The exercises also use @thm:entr-concave and @cor:entr-subadditivity. P1: @def:jd-joint-pmf, @def:conditional-pmf, @def:independent-random-variables, @thm:chebyshev-inequality, @thm:variance-of-sum, @def:total-variation, @prop:markov-tv-formula, and @def:stationary-distribution for two exercises. N1: @thm:taylor-lagrange, @thm:intermediate-value, @prop:derivative-sign-monotone, @prop:convex-second-derivative, and @prop:jensen-finite for one exercise. N3: @thm:cpt-heine-borel, @thm:mcont-extreme-value.

As in Chapter 1, all sets $\mathcal{X}, \mathcal{Y}, \mathcal{Z}, \mathcal{U}$ are finite and not empty, a law on $\mathcal{X}$ is a function $p \ge 0$ with $\sum_x p(x) = 1$, and $\log$ is the logarithm to the base $2$. We write $\ln$ for the natural logarithm. The support of $p$ is the set of all $x$ with $p(x) > 0$. The joint law of $(X, Y)$ is $P_{XY}$, and $P_X$ and $P_Y$ are its marginals. The word $(x_1, \ldots, x_n)$ is $x^n$, and $p^n$ is the law of $n$ independent samples of $p$.

A channel $W$ from $\mathcal{X}$ to $\mathcal{Y}$ gives for each input $x$ a law $W_x$ on $\mathcal{Y}$, with $W_x(y) = W(y \mid x)$. If the input has the law $p$, the output has the law $pW$ with $(pW)(y) = \sum_x p(x) W_x(y)$. The binary symmetric channel with the noise $p$ flips a bit with the probability $p$. For two chances $a$ and $b$ we write $a * b = a(1 - b) + b(1 - a)$. This is the chance that exactly one of two independent events with these chances occurs.

The programs are in `examples/P5/divergence/`.
