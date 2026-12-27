---
title: Notes
---

## History

Ruth Marcus, Eric Peritz and Ruben Gabriel published the closure principle in 1976 [@marcus1976], and Sture Holm his procedure in 1979 [@holm1979]. The equality of Simes was first proved by Paul Seeger in 1968 [@benjaminiyekutieli2001] and again by Simes in 1986 [@simes1986]. Hochberg used it for his procedure [@hochberg1988], and Gerhard Hommel for tests of the closure [@hommel1988]. Sanat Sarkar proved the inequality for a class of positively dependent variables [@sarkar1998]. Simes also mentioned the step-up rule with the numbers $\frac{q k}{m}$, as a way to explore data. Benjamini and Hochberg showed in 1995 what this rule controls, and gave the rate its name [@benjaminihochberg1995]. Six years later Benjamini and Yekutieli treated dependent tests [@benjaminiyekutieli2001].

## Where it goes

Section 10.3 returns to weak effects in the limit of large samples. The regression volumes use the false discovery rate to choose variables, also with artificial variables as controls [@barbercandes2015]. If the dependence of the tests is known, the critical numbers can be adapted to it [@fithianlei2022].

## Other books

Lehmann and Romano treat closed testing, Holm's procedure and the false discovery rate [@lehmannromano2022].

## Lean

Mathlib has `MeasureTheory.measure_mono` and the union bound `MeasureTheory.measure_iUnion_le` [@mathlib2026]. Rules for many tests and their error rates are not there.
