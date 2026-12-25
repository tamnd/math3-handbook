---
title: Notes
---

## History

Ronald Fisher named sufficiency in 1922: no other statistic from the same sample gives more information on the parameter [@fisher1922]. Georges Darmois, Edwin Pitman and Bernard Koopman asked which families have a short sufficient statistic for every sample size [@darmois1935; @pitman1936; @koopman1936]. Paul Halmos and Leonard Savage brought measure theory to the subject [@halmossavage1949]. Erich Lehmann and Henry Scheffé introduced completeness [@lehmann1950]. The theorems that carry the names of Debabrata Basu and Raghu Raj Bahadur are linked with papers from 1955 and 1957 [@basu1955; @bahadur1957].

## Where it goes

Chapter 2 shows that a sufficient statistic loses nothing in any decision problem. Chapter 3 finds best unbiased estimators from complete statistics. Chapter 4 makes tests from the conditional laws of @sec:smod-conditional.

## Other books

Lehmann and Casella treat the same subjects with a view to estimators [@lehmann1998], and Lehmann and Romano with a view to tests [@lehmannromano2022].

## Lean

Mathlib has regular conditional laws as `ProbabilityTheory.condDistrib` and the log-normalizer for one parameter as `ProbabilityTheory.cgf` [@mathlib2026]. It has no sufficient, complete or ancillary statistics.
