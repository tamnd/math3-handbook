---
title: The central limit theorem
---

Roll one die. Each face from 1 to 6 has the probability $\frac16$, and the bar chart of the law is flat. Roll two dice and add them. The sum 7 is the most probable, and the chart is a tent. Roll five dice, then twenty, and the chart takes a shape that does not depend on the die: the bell of the normal density. @fig:clt-dice shows this after a change of scale that puts each chart at the mean 0 with the spread 1.

::: figure fig:clt-dice {fig=p1-clt-dice width=1}
The law of the sum of $n$ dice for $n = 1, 2, 5, 20$, standardized. Each possible sum $k$ is a bar at $z = \frac{k - 3.5n}{s_n}$, where $s_n = \sqrt{35n/12}$ is the standard deviation of the sum. The height of the bar is $s_n$ times the probability of $k$, so that the bars have the total area 1. The curve is the standard normal density. The largest gap between a bar and the curve is 0.148, 0.033, 0.0125 and 0.0032.
:::

The same thing happens for coins, for waiting times, for errors of measurement and for almost every sum of many small independent parts. Chapter 10 proved that the mean $\frac{S_n}{n}$ of $n$ independent copies of a variable settles at the expected value $\mu$. That law says nothing about the size and the shape of the error. The error $S_n - n\mu$ has the standard deviation $\sigma\sqrt n$, so it grows, while the error of the mean shrinks like $\frac{\sigma}{\sqrt n}$. The central limit theorem gives the shape: after division by $\sigma\sqrt n$, the error has nearly the standard normal law, whatever the law of one part.

Abraham de Moivre found this for coin tossing in 1733, as an approximation of binomial probabilities, and printed it in English in 1738 [@demoivre1738]. Pierre-Simon Laplace extended it in 1812 to sums of errors with any law [@laplace1812]. Proofs that met the standards of modern analysis came from Aleksandr Lyapunov in 1901 [@lyapunov1901] and Jarl Waldemar Lindeberg in 1922 [@lindeberg1922]. George Pólya gave the theorem its name in 1920: it is central because so much of probability and statistics rests on it [@polya1920].

This chapter first states the theorem and makes the mode of convergence precise. It proves the case of de Moivre and Laplace from Stirling's formula. It then proves the theorem for variables with a moment generating function near 0, from the continuity theorem for these functions. The general theorem, with only a finite variance, is stated and connected with its proof in Lean. The chapter ends with uses (normal approximations, confidence intervals and the error of Monte Carlo) and with the speed of the convergence.

## Goals

After this chapter you can:

- standardize a sum and state the central limit theorem, with its conditions;
- explain convergence in distribution with distribution functions, and why only the points of continuity count;
- prove the theorem of de Moivre and Laplace from Stirling's formula, and simulate a Galton board in Go;
- prove the central limit theorem for variables with a moment generating function, by a Taylor expansion;
- approximate binomial and Poisson probabilities with the continuity correction, and form a confidence interval for a mean;
- estimate the error of the normal approximation with the Berry-Esseen bound, and know when the approximation is poor.

## Prerequisites

From Chapter 4 you need the formula for the variance and the inequalities of Chebyshev and Jensen (@prop:variance-formula, @thm:chebyshev-inequality, @thm:jensen). From Chapter 5 you need the binomial, geometric and Poisson laws and the Poisson limit theorem (@def:binomial, @def:geometric, @def:poisson, @thm:poisson-limit). From Chapter 10 you need convergence in distribution (@def:convergence-in-distribution), the weak law (@thm:weak-law) and Monte Carlo integration (@alg:monte-carlo). From Chapter 6 you need the normal law and its distribution function $\Phi$ (@def:normal-law, @def:standard-normal-cdf). From Chapter 7 you need independence of random variables (@def:independent-random-variables) and the rule that variances of independent variables add (@thm:variance-of-sum). From Chapter 9 you need the moment generating function, its derivatives at 0 and the rule for sums (@def:mgf, @thm:mgf-moments, @thm:mgf-sum-independent), and the mgf of the normal law (@prop:mgf-normal). From the calculus course you need Stirling's formula (@thm:stirling), Taylor's theorem (@thm:taylor-peano) and the limit $(1 + \frac{x}{n})^n \to e^x$ (@prop:elem-exp-limit).
