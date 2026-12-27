---
title: Notes
---

## History

Samuel Wilks published his theorem on the likelihood ratio in 1938 [@wilks1938]. Abraham Wald's paper of 1943 [@wald1943] and C. R. Rao's paper of 1948 [@rao1948] have the two other tests. In the same year Wassily Hoeffding treated $U$-statistics [@hoeffding1948]. Jaroslav Hájek used projections for rank statistics in 1968 [@hajek1968]. Herman Chernoff studied hypotheses on a boundary in 1954 [@chernoff1954]. Bradley Efron introduced the bootstrap in 1979 [@efron1979], and Peter Bickel and David Freedman proved its consistency in many cases [@bickel1981].

## Where it goes

Section 7.6 extends the delta method to functions of a whole distribution function. Section 10.7 compares the power of these tests.

## Another book

The book of Van der Vaart [@vandervaart1998] has chapters on the delta method, $U$-statistics, rank statistics, likelihood ratio tests, chi-square tests, quantiles and the bootstrap.

## Lean

Mathlib has convergence in distribution `MeasureTheory.TendstoInDistribution`, the mapping theorem `TendstoInDistribution.continuous_comp` and the central limit theorem `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub` [@mathlib2026]. The delta method and Wilks's theorem are not there.
