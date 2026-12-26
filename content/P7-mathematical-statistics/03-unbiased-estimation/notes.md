---
title: Notes
---

## History

C. R. Rao published the bound for the variance and the improvement by a sufficient statistic in 1945 [@rao1945]. Harald Cramér has the bound in his book of 1946 [@cramer1946]. Erich Lehmann and Henry Scheffé made completeness the tool for the best unbiased estimator [@lehmann1950]. Wassily Hoeffding introduced U-statistics in 1948 [@hoeffding1948]. The bounds without derivatives are from papers of John Hammersley in 1950 [@hammersley1950] and of Douglas Chapman and Herbert Robbins in 1951 [@chapmanrobbins1951]. Harry van Trees gave his inequality in a book of 1968 on signals and noise [@vantrees1968]. Richard Gill and Boris Levit applied it to problems of statistics in 1995 [@gilllevit1995].

## Where it goes

Chapter 4 tests the batch variance. Chapter 6 has the limit law of U-statistics. Chapter 10 replaces the information conditions by one derivative in $L^2$, and Chapter 12 proves the bounds for all estimators near one point.

## Other books

Lehmann and Casella treat the subject in Chapter 2 [@lehmann1998]. Van der Vaart has the efficient score and U-statistics [@vandervaart1998].

## Lean

Mathlib has conditional means, `ProbabilityTheory.condVar` and projections in Hilbert spaces [@mathlib2026]. The information matrix, complete statistics and the bounds of this chapter are not there.
