---
title: Notes
---

## History

David Slepian compared two Gaussian vectors with equal variances in 1962, in a paper on the time that a noise stays below a level [@slepian1962]. Vladimir Sudakov used the distances in $L^2$ in place of the covariances, and he bounded the supremum from below by the number of separated points [@sudakov1971]. Xavier Fernique's lectures of 1974 contain the comparison of the means without a hypothesis on the variances [@fernique1975].

Simone Chevet studied random operators between two Banach spaces [@chevet1978]. Yehoram Gordon proved the inequality for minima of maxima in 1985 and derived Dvoretzky's theorem from it [@gordon1985]. The theorem on random subspaces that miss a set is in Gordon's paper of 1988 [@gordon1988]. The path $\sqrt u \, X + \sqrt{1-u} \; Y$ gives one short proof for the inequalities of Slepian and of Gordon, by Jean-Pierre Kahane [@kahane1986]. @lem:gcp-maurey is due to Bernard Maurey, and Gilles Pisier wrote it down [@pisier1981].

## Where it goes

Chapter 10 bounds suprema from above with covering numbers at all scales, and it compares the result with @thm:gcp-sudakov. Chapters 11 and 12 use the width for sparse signals and for random matrices on a set.

## Other books

Chapter 7 of Vershynin's book has the same order of subjects [@vershynin2018]. Chapter 3 of the book of Michel Ledoux and Michel Talagrand treats comparison for Gaussian variables in Banach spaces [@ledouxtalagrand1991]. Chapter 2 of the book of Robert Adler and Jonathan Taylor has Gaussian processes on general sets [@adlertaylor2007].

## Lean

Mathlib has Gaussian processes as `ProbabilityTheory.IsGaussianProcess` [@mathlib2026]. It has none of the comparison inequalities. The bounds for the smooth maximum are in @exr:gcp-lean-smooth, and they are planned as a new tie.
