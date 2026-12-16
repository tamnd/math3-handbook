---
title: Notes
---

## History

Statements that a parameter lies in a range with some probability are much older than the name confidence interval. Anders Hald finds a Bayesian analysis of this kind in a memoir of Laplace from 1774, and one that is not Bayesian in a memoir of Lagrange from 1776 [@miller2026c]. Both concern the probability of success in Bernoulli trials. R. A. Fisher put forward the fiducial interval in a paper of 1930 titled "Inverse Probability" [@fisher1930].

Jerzy Neyman introduced the term in 1934, in a paper on the representative method of sampling. He proposed to call certain intervals "the confidence intervals", and called the chosen probability the "confidence coefficient" [@neyman1934; @miller2026c]. In 1937 he gave the general theory, in which the confidence level is a property of the method over all samples [@neyman1937]. That is the reading of @pit:cint-probability-of-mu.

The intervals for a proportion have their own history. Edwin Wilson found the interval of @def:cint-wilson in 1927, by solving a quadratic inequality in $p$ [@wilson1927]. C. J. Clopper and E. S. Pearson published the exact interval of @def:cint-clopper-pearson in 1934, in a paper on "confidence or fiducial limits" for the binomial [@clopper1934]. Alan Agresti and Brent Coull found in 1998 that the exact interval covers too often and the Wald interval too rarely. The score interval of Wilson covers close to the level, and so does the Wald interval after adding two successes and two failures [@agresti1998]. Lawrence Brown, Tony Cai and Anirban DasGupta showed in 2001 that the erratic coverage of the Wald interval is far more persistent than was appreciated. They recommended the Wilson interval or an interval based on Jeffreys's prior for small $n$, and the interval of Agresti and Coull for larger $n$ [@brown2001].

The two-sample problem with unequal variances goes back to Student's question. F. E. Satterthwaite published an approximate distribution of estimates of variance components in 1946 [@satterthwaite1946], and B. L. Welch treated the generalization of Student's problem to several different population variances in 1947 [@welch1947]. The formula for $\nu$ in @prop:cint-welch is often called the Welch-Satterthwaite formula. The sleep data of this chapter come from Student's paper of 1908 [@student1908], and the horse kicks from Bortkiewicz's book of 1898 [@bortkiewicz1898].

## Where it goes

Chapter 6 turns intervals into tests and back: a value of $\theta$ lies in a confidence set exactly when a test at the level $\alpha$ accepts it. It also gives Wilks's theorem, the source of the number 1.92 of the likelihood interval, proved for one parameter and stated for several. Chapter 7 gives Bayesian credible intervals, which are probability statements about $\theta$ given the data, the reading that @pit:cint-probability-of-mu forbids for confidence intervals. With a flat prior, its credible interval for a normal mean equals the $t$ interval of this chapter. Chapter 9 builds intervals by the bootstrap when no pivot is known. P7 treats asymptotic intervals in general.

## Further reading

Wasserman (2004) covers the intervals of this chapter in short sections, with the DKW band [@wasserman2004]. Brown, Cai and DasGupta (2001) compare the intervals for a proportion in detail [@brown2001]. Van der Vaart (1998) proves the asymptotic results of @sec:cint-wald and @sec:cint-likelihood in general [@vandervaart1998]. Efron and Hastie (2016) put confidence intervals beside their Bayesian and bootstrap alternatives [@efron2016]. Neyman's paper of 1937 is long, but its first sections explain the idea plainly [@neyman1937].

## Lean

Mathlib has the binomial law as `PMF.binomial` and as the measure `ProbabilityTheory.binomial`, the normal law as `ProbabilityTheory.gaussianReal`, the gamma law as `ProbabilityTheory.gammaMeasure` and the beta law as `ProbabilityTheory.betaMeasure`. The distribution function of a law on $\mathbb R$ is `ProbabilityTheory.cdf`. The union bound in the proof of @prop:cint-bonferroni is `MeasureTheory.measure_biUnion_finset_le`. Mathlib has no $t$, chi-squared or $F$ law, so @thm:cint-t-interval needs them first. A Lean module would define a confidence set as a function from samples to sets with a lower bound on the coverage, and prove @thm:cint-pivot-interval, @thm:cint-clopper-pearson-coverage and @prop:cint-bonferroni.
