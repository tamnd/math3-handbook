---
title: Notes
---

## History

Marcus, Peritz and K. R. Gabriel published the closure principle in 1976 [@marcus1976], and Holm his procedure in 1979 [@holm1979]. Benjamini and Yekutieli report that Seeger proved the equality of Simes already in 1968 [@benjaminiyekutieli2001]; Simes published it in 1986 [@simes1986]. In 1988 Hochberg and Hommel published rules for the single hypotheses that reject at least as much as Holm's, and sometimes more [@hochberg1988; @hommel1988]. Sarkar proved the inequality for a class of positively dependent variables [@sarkar1998]. Simes also mentioned the step-up rule with the numbers $\frac{q k}{m}$, as a way to explore data. Benjamini and Hochberg showed in 1995 that it controls the false discovery rate [@benjaminihochberg1995]. For tests on two sides Reiner-Benaim gave upper bounds of the rate in 2007 [@reinerbenaim2007].

## Where it goes

Section 10.7 returns to weak effects: it finds the power against effects that shrink as the sample grows. The volume P18 treats e-values, online tests and knockoffs, which control the rate with artificial variables [@barbercandes2015]. If the dependence of the tests is known, the critical numbers can be adapted to it [@fithianlei2022].

## Other books

Lehmann and Romano treat closed testing, Holm's procedure and the false discovery rate [@lehmannromano2022].

## Lean

Mathlib has `MeasureTheory.measure_mono` and the union bound `MeasureTheory.measure_iUnion_le` [@mathlib2026]. Rules for many tests and their error rates are not there.
