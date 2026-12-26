---
title: Notes
---

## History

Jerzy Neyman and Egon Pearson published their lemma in 1933 [@neyman1933]. Neyman's paper on confidence intervals followed in 1937 [@neyman1937]. Ronald Fisher described his exact test in the 1930s, and the second chapter of his book on experiments opens with the lady who tastes tea [@fisher1935]. The long dispute between the two sides is the subject of an article by Erich Lehmann [@lehmann1993]. Lehmann and Henry Scheffé named complete statistics and used them for similar tests [@lehmann1950]. Gilbert Hunt and Charles Stein found their theorem in the 1940s, in some of Stein's earliest work [@eatongeorge2021]. They never published it, and it was first printed in Lehmann's book of 1959 [@lehmann2009]. Jack Kiefer gave conditions for general decision problems in 1957 [@kiefer1957]. Ernst Hellinger used integrals of the type $\int \sqrt{pq}$ in a paper on quadratic forms [@hellinger1909].

## Where it goes

Section 8.4 uses the least sum of errors of a test for lower bounds on the error of estimates. Section 10.2 uses the affinity to compare the laws of large samples whose parameters are near. Section 9.7 uses the lemma as a rule for many tests at once.

## Other books

Lehmann and Romano treat all tests of this chapter, with more models [@lehmannromano2022]. Van der Vaart has the affinity and the comparison of tests in large samples [@vandervaart1998].

## Lean

Mathlib has the relative entropy `InformationTheory.klDiv`, the inequality `InformationTheory.klDiv_map_le` and the log-likelihood ratio `MeasureTheory.llr` [@mathlib2026]. Tests, unbiased tests and the Hellinger distance are not there.
