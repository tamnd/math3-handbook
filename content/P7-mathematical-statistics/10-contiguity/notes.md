---
title: Notes
---

## History

This history follows Aad van der Vaart's survey of Le Cam's work [@vandervaart2002]. Lucien Le Cam introduced local asymptotic normality and contiguity in a paper of 1960 [@lecam1960a]. It contains the first and the third lemma, but not as separate lemmas. They became well known by the book of Jaroslav Hájek and Zbyněk Šidák of 1967 [@hajeksidak1967], who used them for the power of rank tests. Limits of experiments are the subject of Le Cam's paper of 1972 [@lecam1972]. Van der Vaart stated its main result with randomized estimators in 1991 [@vandervaart1991], as he tells in [@vandervaart1997].

## Where it goes

Chapter 11 uses contiguity for posterior laws, and Chapter 12 the limit experiment for bounds on estimators.

## Another book

The book of Van der Vaart [@vandervaart1998] has chapters on contiguity, local asymptotic normality, limits of experiments and the efficiency of tests. The book of Le Cam [@lecam1986] treats experiments in a much more general form [@vandervaart2002].

## Lean

Mathlib has the density `MeasureTheory.Measure.rnDeriv`, uniform integrability `MeasureTheory.UniformIntegrable` and convergence in probability `MeasureTheory.TendstoInMeasure` [@mathlib2026]. Contiguity, Le Cam's lemmas and local asymptotic normality are not there.
