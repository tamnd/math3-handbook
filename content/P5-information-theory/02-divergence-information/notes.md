---
title: Notes
---

## History

Solomon Kullback and Richard Leibler introduced the divergence in 1951, as the mean information in a sample for telling two hypotheses apart [@kullback1951]. One year later Herman Chernoff found the exponent for the larger of two errors [@chernoff1952]. The lemma of @sec:mutu-testing has the name of Charles Stein.

Edwin Jaynes proposed in 1957 to choose the law of largest entropy when only some means are known, and he derived the Gibbs laws of physics in this way [@jaynes1957]. Imre Csiszár studied the nearest law in a convex set in 1975 and gave the inequality @eq:mutu-pythagoras its place [@csiszar1975].

Rudolf Ahlswede and Peter Gács studied in 1976 by which factor a channel contracts divergences [@ahlswedegacs1976]. William Evans and Leonard Schulman used such factors in 1999 for circuits with noisy parts [@evansschulman1999].

## Where it goes

Chapter 3 uses the chain rules for inequalities in combinatorics. Chapter 7 takes the maximum of $I(p, W)$ over $p$, which is the capacity of a channel. Chapter 8 proves the lower bounds for channels with data processing. Chapter 11 takes the least value of $I(p, W)$ over $W$, for a copy of the data with a limited number of errors. In P3, Sanov's theorem (Chapter 8) gives the probability that the relative numbers of a sample fall into a set of laws, and its exponent is the least divergence.

## Other books

Thomas Cover and Joy Thomas treat all topics of this chapter except the contraction [@coverthomas2006, Chapters 2, 11 and 12]. Yury Polyanskiy and Yihong Wu treat many divergences at once, and they have a chapter on strong data processing [@polyanskiywu2025, Chapters 2, 3, 7 and 33]. Imre Csiszár and János Körner give sharp forms for finite sets [@csiszarkorner2011, Chapters 1 and 3].

## Lean

Mathlib has the divergence of two finite measures as `InformationTheory.klDiv`, in nats and with values in $[0, \infty]$ [@mathlib2026]. It proves the case of equality, a chain rule and data processing for maps and kernels. Mutual information, the contraction by noise, Stein's lemma and the laws of largest entropy were not found there.
