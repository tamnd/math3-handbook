---
title: Generating random variables
---

A Monte Carlo method needs samples from a law. A computer gives words of 64 bits. This chapter turns the words into uniform numbers, the uniform numbers into numbers with a given law, and these numbers into vectors, points on a sphere, permutations and point processes. For each method we prove that the output has the right law if the input words are independent and uniform, and we count the work.

::: figure fig:rvgn-opening {fig=c13-rvgn-opening width=1.0 panels=2}
(a) The chain of @sec:rvgn-opening for the seed $2026$. A word $B_1$ becomes the uniform $U$, then the exponential $E$. The word $B_2$ decides the rejection test, and the word $B_3$ gives the sign of $Z$. (b) Histograms of $10^5$ normal values from three methods of this chapter, each from SplitMix64 with the seed $2026$. The methods are rejection from the exponential law, the method of Box and Muller, and the ratio of uniforms. The three histograms almost coincide. The curve is the normal density.
:::

## Goals

After this chapter you can:

- make uniform numbers from words, bound their error, and prove that the points of a multiplicative linear congruential generator lie on fewer than $(d! \, m)^{1/d}$ hyperplanes;
- sample by inversion, with a sequential search or a guide table for a discrete law, and by rejection with a squeeze, and count the work of each;
- prove that the ratio of uniforms and the ziggurat are exact, and compute their rates of acceptance for the normal law;
- sample gamma laws by the method of Marsaglia and Tsang, Gaussian vectors by the factorization of Cholesky, and uniform points on a sphere;
- sample permutations, subsets of a stream and Poisson processes, and prove that each sampler is exact;
- test a generator with chi-squared tests, and say what such tests can show and what they cannot.

## Prerequisites

You need Chapter 13 of P1: [[pseudorandom-generator|pseudorandom generators]] and RANDU (@def:pseudorandom-generator, @alg:randu), the inverse transform (@thm:inverse-transform), the [[rejection-sampler|rejection sampler]] (@def:rejection-sampler, @thm:rejection-correct) and the [[chi-squared-statistic|chi-squared statistic]] (@def:sim-chi-squared). You need the [[exponential-distribution|exponential]], [[normal-distribution|normal]] and [[gamma-distribution|gamma]] laws (@def:exponential-law, @def:normal-law, @def:gamma-law), and the standard error of a [[monte-carlo-estimator|Monte Carlo estimator]] (@thm:monte-carlo-error). From P3 you need [[gaussian-random-vector|Gaussian vectors]] (@def:lind-gaussian-vector, @prop:lind-gaussian-linear) and the [[poisson-process|Poisson process]] (@def:mkv-poisson-process, @thm:mkv-poisson-increments, @prop:mkv-order-statistics). From N6 you need the change of variables (@thm:cvar-change-of-variables), the theorem of Tonelli (@thm:fub-tonelli) and the [[image-measure|image measure]] (@def:mfn-image). @sec:rvgn-gamma-vectors uses the [[cholesky-factorization|factorization of Cholesky]] (A1, @thm:cholesky).
