---
title: Notes
---

## History

Karl Löwner described the operator monotone functions in 1934 [@loewner1934]. Sidney Golden and Colin Thompson found their inequality independently in 1965, both for statistical mechanics [@golden1965; @thompson1965].

Elliott Lieb proved his concavity theorem in 1973 in a paper on a conjecture of Wigner, Yanase and Dyson [@lieb1973]. In 1974 Göran Lindblad derived the joint convexity of the relative entropy from Lieb's results [@lindblad1974]. Edward Effros gave a short proof of it in 2009, with convex functions of a matrix [@effros2009]. The way from the joint convexity to Lieb's theorem in @sec:mci-lieb is due to Joel Tropp [@tropp2012b], after an argument of Eric Carlen and Lieb.

Rudolf Ahlswede and Andreas Winter brought the exponential method to matrices in 2002, in information theory [@ahlswedewinter2002]. Roberto Oliveira refined their method [@oliveira2010]. Joel Tropp saw that Lieb's theorem gives the right variance, and proved the master inequality and the bounds of @sec:mci-bernstein in this form [@tropp2012].

The inequality for signs is older. Françoise Lust-Piquard proved it for the Schatten norms in 1986 [@lustpiquard1986], and Artur Buchholz found the best constants for even exponents [@buchholz2001; @buchholz2005]. Mark Rudelson used it in 1999 to sample vectors [@rudelson1999]. Afonso Bandeira, March Boedihardjo and Ramon van Handel proved @eq:mci-free with free probability [@bandeira2023].

## Where it goes

Chapter 11 uses the effective rank to estimate a covariance matrix from a sample. C26 uses sampled products to compute with large matrices, and P9 finds the limit laws of the eigenvalues.

## Other books

Tropp's monograph has many more bounds and uses [@tropp2015]. Section 5.4 of Vershynin's book is a short account [@vershynin2018]. For functions of matrices and the Golden-Thompson inequality see Chapters V and IX of Rajendra Bhatia's book [@bhatia1997].

## Lean

Mathlib has the order of @def:mci-loewner in the scope `MatrixOrder`, and `CFC.log_le_log` is the logarithm part of @thm:mci-log-monotone [@mathlib2026]. The Golden-Thompson inequality and Lieb's theorem were not found there. The rule of @exr:mci-lean-congruence is planned as a new tie.
