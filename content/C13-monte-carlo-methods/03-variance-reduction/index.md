---
title: Variance reduction
---

The error of Monte Carlo is $\sigma/\sqrt{n}$. Chapter 1 showed that the rate $n^{-1/2}$ is hard to beat, but the constant $\sigma$ is ours to change. This chapter changes it. We pair points with their mirror images, subtract a function with a known mean, cut the space into strata, spread the points over each coordinate, and compute a part of the randomness exactly. For each method we prove when it helps, and we measure how much.

## Goals

After this chapter you can:

- prove that antithetic pairs never hurt a function that is monotone in each coordinate, by Harris's inequality;
- find the best control coefficient, and prove that the coefficient from the sample gives the same limit law;
- choose a stratification and its allocation, and prove the rate $n^{-1/2 - 1/d}$ for one point per cube;
- use a Latin hypercube sample, and prove its variance for additive functions;
- use conditioning and common random numbers, and choose among the methods for a given integrand.

## Prerequisites

You need Chapter 1: the crude [[monte-carlo-estimator|Monte Carlo estimator]], the work-normalized variance (@def:mcin-work-normalized-variance) and the randomized rules of @def:mcin-randomized-rule. From P1 you need the [[variance|variance]] and [[covariance|covariance]] rules (@prop:jd-covariance-rules, @thm:variance-of-sum), antithetic pairs in one variable (@prop:sim-antithetic) and Chebyshev's inequality (@thm:chebyshev-inequality). From N6 you need Fubini's theorem (@thm:fub-fubini). From P3 you need the product law of independent variables (@prop:indep-product-law), the strong law (@prop:slaw-iid-truncation), the central limit theorem (@thm:chf-clt), Slutsky's lemma (@thm:wconv-slutsky) and the [[conditional-expectation|conditional expectation]] as the best predictor (@prop:cexp-best-predictor).
