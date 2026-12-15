---
title: Simulation
---

Throw 1000 points at random into the unit square and count the points inside the quarter disk $x^2 + y^2 < 1$. The fraction estimates the area $\frac\pi4$. In @fig:darts, 799 of the 1000 points land inside, and the estimate of $\pi$ is $3.196$. The strong law of Chapter 10 says that the estimate converges to $\pi$, and the central limit theorem of Chapter 11 says how far it is after $n$ points. This is the Monte Carlo method. It needs one thing that the theorems take for granted: a long sequence of independent uniform numbers, and from them, samples of other laws.

::: figure fig:darts {fig=p1-darts width=1}
(a) 1000 random points in the unit square; 799 lie inside the quarter disk. (b) The estimate $4 k_n / n$ of $\pi$ after $n$ points, where $k_n$ counts the points inside. The band $\pi \pm 1.96 \sqrt{\pi (4 - \pi) / n}$ of the central limit theorem narrows like $1 / \sqrt n$, and the dashed line is $\pi$.
:::

This chapter makes random numbers on a computer and turns them into samples. A computer cannot make random numbers. It runs a fixed program, a pseudorandom generator, whose output only looks random. The first section asks what "looks random" means, and how Go's generators meet it. The inverse transform turns a uniform number into a sample of any law on the line. For a discrete law the alias method does it in constant time. Rejection sampling handles a density that has no usable inverse, and the Box-Muller transform makes normal numbers. Each method comes with a proof that it is correct, and each proof uses a theorem of the earlier chapters.

With samples in hand, the chapter returns to Monte Carlo estimates. It puts error bars on them, and it makes them more accurate with antithetic pairs and control variates. When a law is too complex for any direct sampler, the Metropolis algorithm builds a Markov chain with the law as its stationary law, and Chapter 12 supplies the proof. The last section tests samplers and generators. It meets RANDU, a generator whose triples lie on 15 planes. Every method has a Go implementation in `examples/P1/sampling` with a test, and the tests report the numbers that the text quotes.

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

From Chapter 3 you need distribution functions, densities and the quantile function (@def:distribution-function, @def:density, @def:quantile-function, @thm:quantile-transform). From Chapter 4 you need expectation and variance (@thm:linearity-expectation, @def:variance). From Chapter 5 you need the binomial and the geometric laws (@thm:binomial-mean-variance, @def:geometric). From Chapter 6 you need the uniform, exponential, normal and beta laws and the chi-squared law (@def:uniform-law, @def:exponential-law, @def:normal-law, @def:beta-law, @def:cl-chi-squared). From Chapter 7 you need independence, the change of variables and the bivariate normal law (@def:independent-random-variables, @thm:jd-change-of-variables, @def:bivariate-normal).

From Chapter 10 you need the strong law (@thm:strong-law), and from Chapter 11 the central limit theorem and confidence intervals (@thm:clt, @def:confidence-interval). @sec:sim-metropolis uses the convergence theorem and the ergodic theorem for Markov chains, and detailed balance, from Chapter 12 (@thm:markov-convergence, @thm:markov-ergodic, @prop:detailed-balance-stationary). From N2 the chapter uses the Jacobian of a map of the plane, through Chapter 7. One example uses the Cholesky factorization of A1 (@def:cholesky-factorization), but you can skip it.
