---
title: Notes
---

## History

Kolmogorov gave the limit law of the largest distance in 1933 [@kolmogorov1933b], and Smirnov printed a table of it in 1948 [@smirnov1948]. Donsker's paper of 1952 has the theorem for the empirical distribution function [@donsker1952]. Dudley treated general classes of sets in 1978 [@dudley1978]. Gill's paper of 1989 is on the delta method with derivatives along converging directions [@gill1989].

## Where it goes

Section 8.8 treats the largest of many errors of a curve estimate. The volumes P15 to P17 use these classes.

## Other books

Chapters 18 to 21 of Van der Vaart's book are close to this chapter [@vandervaart1998]. The book of Van der Vaart and Wellner treats the theory at length [@vandervaartwellner1996], and Pollard's lecture notes treat the same subject [@pollard1990].

## Lean

Mathlib has `ProbabilityTheory.cdf`, covering numbers (`Metric.coveringNumber`) and the VC dimension of a finite family (`Finset.vcDim`) [@mathlib2026]. Symmetrization and both kinds of classes are not there.
