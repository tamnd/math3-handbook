---
title: Simulation
---

Throw 1000 points at random into the unit square and count the points inside the quarter disk $x^2 + y^2 < 1$. The fraction estimates the area $\frac\pi4$. In @fig:darts, 799 of the 1000 points land inside, and the estimate of $\pi$ is $3.196$. This is the Monte Carlo method. It needs one thing that the theorems take for granted: a long sequence of independent uniform numbers, and from them, samples of other laws.

::: figure fig:darts {fig=p1-darts width=1}
(a) 1000 random points in the unit square; 799 lie inside the quarter disk. (b) The estimate $4 k_n / n$ of $\pi$ after $n$ points, where $k_n$ counts the points inside. The band $\pi \pm 1.96 \sqrt{\pi (4 - \pi) / n}$ of the central limit theorem narrows like $1 / \sqrt n$, and the dashed line is $\pi$.
:::

This chapter makes random numbers on a computer, turns them into samples of other laws, and puts error bars on the Monte Carlo estimates made from them. Every method has a Go implementation in `examples/P1/sampling` with a test, and the tests report the numbers that the text quotes.

## Goals

After this chapter you can:

- explain what a pseudorandom generator is, find the period of a small linear congruential generator, and use the generators of Go with fixed seeds;
- sample a law on the line by the inverse transform, and prove that the method is correct;
- sample a finite law by a table search or by the alias method, and build an alias table;
- design a rejection sampler, find its best constant, and prove that its output has the right law;
- make normal samples by the Box-Muller transform and the polar method, and correlated normal pairs from them;
- compute a Monte Carlo estimate with a confidence interval, choose the sample size, and reduce the variance with antithetic pairs and control variates;
- run the Metropolis algorithm, prove that its target is stationary, and give honest error bars by batch means;
- test a sampler with the chi-squared statistic and the Kolmogorov-Smirnov distance, read a quantile-quantile plot, and recognize a bad generator.

## Prerequisites

From Chapter 3 you need distribution functions, densities and the quantile function (@def:distribution-function, @def:density, @def:quantile-function, @thm:quantile-transform). From Chapter 4 you need expectation and variance (@thm:linearity-expectation, @def:variance). From Chapter 5 you need the binomial and the geometric laws (@thm:binomial-mean-variance, @def:geometric). From Chapter 6 you need the uniform, exponential, normal and beta laws and the chi-squared law (@def:uniform-law, @def:exponential-law, @def:normal-law, @def:beta-law, @def:cl-chi-squared). From Chapter 7 you need independence and the bivariate normal law (@def:independent-random-variables, @def:bivariate-normal).

From Chapter 10 you need the strong law (@thm:strong-law), and from Chapter 11 the central limit theorem and confidence intervals (@thm:clt, @def:confidence-interval). @sec:sim-metropolis uses the convergence theorem and the ergodic theorem for Markov chains, and detailed balance, from Chapter 12 (@thm:markov-convergence, @thm:markov-ergodic, @prop:detailed-balance-stationary). Only @sec:sim-normal uses the change of variables in the plane from Chapter 7 (@thm:jd-change-of-variables). Its proof rests on N2, Chapter 11, and the section says what the theorem states.
