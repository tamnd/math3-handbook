---
title: Notes
---

## History

Newcomb's times were measured in 1882, and Stigler used them in 1977 to compare robust estimates on real data [@stigler1977]. Abraham Wald proved his theorem on consistency in 1949 [@wald1949]. Peter Huber's paper of 1964 has the estimator, the neighbourhood and the minimax theorem [@huber1964]. In 1967 he treated maximum likelihood in wrong models [@huber1967], and his book of 1981 collects the theory [@huber1981]. Frank Hampel's papers of 1971 and 1974 brought the breakdown point and the influence function [@hampel1971; @hampel1974]. The question of means with a small $\delta$ is younger: Olivier Catoni's paper is from 2012 [@catoni2012].

## Where it goes

Chapter 6 develops the calculus of $o_P$ and $O_P$. Sections 7.7 and 7.8 treat criteria that are neither smooth nor convex, and rates other than $1/\sqrt n$. Section 11.6 returns to wrong models with a prior.

## Other books

Chapter 5 of Van der Vaart's book is the closest to this one, with weaker conditions [@vandervaart1998]. Huber's book has the theory of robust estimates [@huber1981].

## Lean

Mathlib has the strong law `ProbabilityTheory.strong_law_ae`, convergence in measure `MeasureTheory.TendstoInMeasure` and the continuity of convex functions `ConvexOn.continuousOn` [@mathlib2026]. M-estimators, influence functions and breakdown points are not there.
