---
title: Notes
---

## History

Lévy introduced the local time of Brownian motion in his book of 1948, as the limit of the time spent near a point [@levy1948]. He proved there that $\lvert B \rvert$ with the local time of $B$ at $0$ has the law of $S - B$ with $S$. Trotter proved in 1958 that the local time has a version continuous in both variables [@trotter1958]. Skorokhod posed and solved the reflection problem of @lem:ltim-skorokhod in 1961, to build diffusions in a region with a boundary [@skorokhod1961b]. Tanaka wrote $\lvert B \rvert$ as a stochastic integral plus the local time in 1963 [@tanaka1963]. In the same year Ray [@ray1963] and Knight [@knight1963] found the law of the profile $a \mapsto L^a_{T_1}$. Knight worked with random walks and passed to the limit, and @alg:ltim-rayknight follows him. Meyer extended local time and the formula of Itô and Tanaka to all continuous semimartingales, and in fact to all semimartingales, in his course of 1976 [@meyer1976].

## Where it goes

Chapter 6 asked whether the solutions of Tanaka's equation are functions of $B$; @thm:ltim-no-strong answers no. Chapter 10 meets functions that are not $C^2$: the value function of an optimal stopping problem is often only $C^1$ across the boundary of the stopping region. There the formula of Itô and Tanaka applies, and Itô's formula does not. P4 Chapter 12 proved the reflection principle and the law of $S_t$; @thm:ltim-levy turns these into facts about local time.

## Other books

Karatzas and Shreve [@karatzasshreve1991, Section 3.6] prove Tanaka's formula, the occupation times formula and Trotter's theorem for Brownian motion, with Lévy's theorem. Revuz and Yor [@revuzyor1999, Chapter VI] treat local times of continuous semimartingales in full generality, with the regularity in the level that we only stated, and their Chapter XI proves the Ray-Knight theorems with squared Bessel processes. Le Gall [@legall2016, Chapter 9] gives a short route to Tanaka's formula and the occupation times formula. Mörters and Peres [@morters2010, Chapter 6] build Brownian local time from random walks and from the zero set, and prove the Ray-Knight theorem.

Mathlib has hitting times of adapted processes, `MeasureTheory.hittingBtwn` and `MeasureTheory.hittingAfter`, the kind of time that $T_1$ in Section 9.8 is. It has no local time, no stochastic integral and no Tanaka formula at the commit used for this volume [@mathlib2026]. Outside Mathlib, Degenne, Ledvinka, Marion and Pfaffelhuber build Brownian motion in Lean [@degenneledvinkamarionpfaffelhuber2025], and Coelho builds the Itô integral against Brownian motion on top of their work [@coelho2026]. Both were preprints, not refereed, on 2026-12-24. @exr:ltim-lean proves the three properties of the map of Skorokhod in discrete time in Lean.
