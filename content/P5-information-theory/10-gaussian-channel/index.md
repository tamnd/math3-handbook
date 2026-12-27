---
title: Differential entropy and the Gaussian channel
---

A microphone, an antenna and a thermometer do not deliver letters. They deliver real numbers, and small random errors are added to each of them. So far our alphabets were finite. This chapter carries the theory over to real numbers.

@fig:gchn-channel shows what happens to a row of such numbers on the way.

::: figure fig:gchn-channel {fig=p5-gchn-channel width=1.0}
The channel at 40 places, one after the other. Top: the numbers that are sent. Middle: the noise. Bottom: their sum, which is all that the receiver sees. The signal is drawn from a normal law with the variance 4, the noise from a normal law with the variance 1.
:::

At first nothing seems to work. One real number has infinitely many digits, so one number without noise could carry a whole library. Two things rescue us. The noise hides all digits after the first few. And a sender has a limited power, so the first digits cannot be large either. Between these two limits a finite number of bits is left.

If the noise is normal, there is a short formula for this number: $C = \frac12 \log(1 + \frac PN)$ bits for each number that is sent. Here $P$ is the power of the signal and $N$ is the power of the noise. The formula comes from Shannon, and engineers compare radio links and modems with it.

The chapter goes in three steps. First we define an entropy for densities and find the law with the largest entropy. Then we prove the coding theorem and its converse for normal noise. At the end we share a power among several channels, pass from numbers to signals in a band of frequencies, and look at sums of independent variables.

## Goals

After this chapter you can:

- compute the differential entropy of a density, and say what it means for a rounded value;
- prove that the normal law has the largest entropy for a given second moment;
- compute the capacity of a channel with normal noise and a power limit, and prove both halves of the coding theorem for it;
- share a power among several channels by water-filling;
- find the largest number of bits in a second for a band of frequencies, and the least energy for one bit;
- bound the entropy of a sum of independent variables.

## Prerequisites

Chapter 1: @def:entr-entropy. Chapter 2: @def:mutu-divergence, @thm:mutu-nonnegative, @def:mutu-information, @eq:mutu-mean-divergence. Chapter 8: @def:cnvs-code, @def:cnvs-achievable, @thm:cnvs-weak-converse, @thm:cnvs-strong-converse. Chapter 9: @def:ccth-density, @cor:ccth-real-output. P1: @def:density, @prop:rv-density-facts, @thm:lotus, @def:joint-density, @prop:jd-marginal-density, @thm:jd-lotus, @thm:convolution-density, @ex:jd-normal-sum, @prop:jd-functions-independent, @def:normal-law, @prop:cl-standard-normal-moments, @thm:normal-affine, @def:exponential-law, @thm:expectation-product-independent, @thm:variance-of-sum, @prop:mgf-normal, @ex:gf-mgf-moments, @thm:mgf-uniqueness, @thm:markov-inequality, @thm:chebyshev-inequality, @thm:union-bound, @thm:clt-mgf. The exercises also use @def:bivariate-normal and @prop:jd-bivariate-normal. N1: @thm:intermediate-value.

The function $\log$ has the base 2, and $\ln$ is the natural logarithm, so $\log e = 1.443$. We write $h(X)$, with a random variable, for the entropy of a density. The binary entropy $h(p)$ of a number $p$ does not occur in this chapter. The letters $P$ and $N$ are powers, and $\mathbb{P}$ is a probability.

The programs are in `examples/P5/gaussian/`.
