---
title: Notes
---

## History

J. Neyman gave the theory of stratified random sampling, with the allocation of @prop:vred-neyman, in a paper of 1934 [@neyman1934]. J. M. Hammersley and K. W. Morton introduced antithetic variates in 1956 [@hammersleymorton1956]. T. E. Harris proved the inequality of @lem:vred-monotone-correlation for percolation in 1960 [@harris1960]. Esary, Proschan and Walkup proved in 1967 that independent variables are associated, which gives the lemma for any laws [@esary1967]. McKay, Beckman and Conover compared Latin hypercube sampling with random and stratified sampling in 1979 [@mckay1979]. Owen's bound of @thm:vred-latin-owen comes from his study of scrambled nets of 1997 [@owen1997].

## Where it goes

Chapter 4 changes the law of the samples, and Chapter 5 replaces the strata by points of low discrepancy. Owen's scrambled nets join the two: they are random, as here, and they spread out like the points of Chapter 5. Chapter 11 uses the coarse levels of a multilevel estimator as control variates for the fine ones.

## Other books

[@owen2013, Chapters 8 and 10] treats variance reduction and Latin hypercubes with many examples. [@glasserman2003, Chapter 4] covers the same methods for the prices of options.

Mathlib has the variance of a sum as `ProbabilityTheory.variance_add` and `ProbabilityTheory.IndepFun.variance_add`, the bound `ProbabilityTheory.variance_le_expectation_sq`, the conditional expectation `MeasureTheory.condExp` and the strong law `ProbabilityTheory.strong_law_ae` [@mathlib2026]. Harris's inequality and the theorems of this chapter are not in Mathlib.
