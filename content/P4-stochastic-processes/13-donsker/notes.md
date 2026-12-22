---
title: Notes
---

## History

Paul Erdős and Mark Kac (1946) studied limit laws for functionals of sums of independent variables, such as the maximum [@erdoskac1946]. In this chapter we follow the plan that carries the name "invariance principle": show that the limit is the same for all steps, and compute it for one kind of step. Monroe Donsker (1951) proved a limit theorem for paths [@donsker1951]. Yuri Prokhorov (1956) connected weak convergence on metric spaces with compactness [@prokhorov1956], and in the same year Anatoliy Skorokhod treated paths with jumps [@skorokhod1956].

The law of the iterated logarithm for i.i.d. steps with a finite variance is due to Philip Hartman and Aurel Wintner (1941) [@hartmanwintner1941]. Volker Strassen (1964) proved an invariance principle for it [@strassen1964]. The proof in @sec:dnsk-lil by an embedding is of this kind.

## Where it goes

P7 uses the convergence of the empirical process for tests and for confidence bands. P6 needs limits of paths for discrete approximations of diffusions. There the limit is the solution of a stochastic differential equation, and the plan of the proof is the same: tightness, and then the finite-dimensional laws or another description of the limit.

## Further reading

The book of Patrick Billingsley is the standard text on weak convergence in $C[0, 1]$ and in the space $D[0, 1]$ of paths with jumps [@billingsley1999]. The book of Peter Mörters and Yuval Peres has several proofs of the embedding theorem, and more laws of the arcsine kind [@morters2010].

## Lean

Mathlib has tight sets of measures (`MeasureTheory.IsTightMeasureSet`), and Prokhorov's theorem in both directions: `isCompact_closure_of_isTightMeasureSet` and `MeasureTheory.isTightMeasureSet_of_isCompact_closure`. Weak convergence of probability measures is described by `MeasureTheory.ProbabilityMeasure.tendsto_iff_forall_integral_tendsto`, and compact sets of functions by `BoundedContinuousFunction.arzela_ascoli`. We know of no version in Mathlib of Donsker's theorem, the Skorokhod embedding or the law of the iterated logarithm [@mathlib2026].
