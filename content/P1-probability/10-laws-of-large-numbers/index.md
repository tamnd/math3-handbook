---
title: Inequalities and the laws of large numbers
---

Toss a fair coin and keep a record of the fraction of heads. After 10 tosses the fraction may be 0.3 or 0.7. After 100 tosses it is rarely outside $[0.4, 0.6]$, and after 10000 tosses it is rarely outside $[0.49, 0.51]$. @fig:lln-running-mean shows four such records. Each one wanders at the start, and each one settles near $\frac12$. People knew this from experience long before there was a theory of probability. Gamblers used it to set the prices of games, and insurers used it to set the prices of policies.

::: figure fig:lln-running-mean {fig=p1-running-mean width=1}
The fraction of heads in the first $n$ tosses of a fair coin, for four runs of 10000 tosses. The horizontal axis is on a log scale. The grey band is $\frac12 \pm 0.02$. Each run wanders at the start and then stays near $\frac12$.
:::

The model of Chapter 2 gives a precise form to this experience. Let $X_i$ be 1 if toss $i$ is a head and 0 if it is a tail. The fraction of heads after $n$ tosses is the mean $\overline{X}_n = \frac1n (X_1 + \cdots + X_n)$, a random variable. The statement "the mean settles near $\frac12$" can mean two things. It can mean that for each large $n$, the mean is close to $\frac12$ with a probability close to 1. Or it can mean that the whole sequence $\overline{X}_1, \overline{X}_2, \ldots$ converges to $\frac12$, with the probability 1. The first statement is the weak law of large numbers. Jakob Bernoulli proved it for coin tossing in his book of 1713, after twenty years of work [@bernoulli1713]. The second statement is the strong law. For coin tossing, Émile Borel proved it in 1909 [@borel1909]. Andrey Kolmogorov proved it in 1930 for all independent copies of a variable with a mean. He put it in his book of 1933 [@kolmogorov1933].

This chapter makes these statements precise and proves them. It first defines three kinds of convergence for random variables and shows how they differ. Then it proves the weak law from Chebyshev's inequality of Chapter 4. Chebyshev's bound decreases like $\frac1n$, but the true probability of a large deviation decreases exponentially in $n$. The bounds of Chernoff and Hoeffding show this, and they give good error bars for a mean. With a fourth moment and the lemma of Borel and Cantelli, the chapter proves the strong law. At the end come three uses: the frequency meaning of probability, Monte Carlo integration, and a proof of the Weierstrass approximation theorem by coin tossing.

## Goals

After this chapter you can:

- define convergence in probability, almost surely and in distribution, prove that each one implies the next, and give examples that show the converses fail;
- prove the weak law of large numbers from Chebyshev's inequality, and compute a sample size from it;
- prove and use the bounds of Chernoff and Hoeffding, and compare them with Chebyshev's bound;
- prove the strong law for variables with a fourth moment, and explain what "almost surely" adds to the weak law;
- estimate an integral by Monte Carlo with an error bar, in Go;
- prove the Weierstrass approximation theorem with Bernstein polynomials and the weak law.

## Prerequisites

From Chapter 1 you need $\sigma$-algebras, the continuity of probability and the union bound (@def:sigma-algebra, @thm:continuity-of-probability, @thm:union-bound). From Chapter 4 you need the expectation, the variance and the inequalities of Markov and Chebyshev (@thm:markov-inequality, @thm:chebyshev-inequality). From Chapter 2 you need independence and the first lemma of Borel and Cantelli (@thm:borel-cantelli-first). From Chapter 7 you need independent random variables (@def:independent-random-variables) and the facts that the mean of a product of independent variables is the product of the means and that their variances add (@thm:expectation-product-independent, @thm:variance-of-sum). The examples and exercises use the binomial and Poisson laws of Chapter 5 (@def:binomial, @def:poisson). @sec:lln-exponential-bounds uses the moment generating function of Chapter 9 (@def:mgf). From the calculus course you need limits of sequences, Taylor's theorem (@thm:taylor-lagrange) and uniform continuity (@def:uniformly-continuous).
