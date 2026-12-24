---
title: Notes
---

## History

Norbert Wiener (1923) built the measure on continuous paths that we now call Brownian motion [@wiener1923]. Paul Lévy found that the sums of the squared increments of a Brownian path over finer and finer partitions tend to the length of the time interval. His book of 1948 contains this result together with much else about the paths [@levy1948]. Joseph Doob (1953) split a discrete-time submartingale into a martingale and a predictable increasing process [@doob1953].

Paul-André Meyer (1962, 1963) proved the continuous-time form of this splitting for supermartingales of class D, and its uniqueness [@meyer1962; @meyer1963]. For a square-integrable martingale $M$ it gives the increasing process $\langle M \rangle$ with $M^2 - \langle M \rangle$ a martingale. Kiyosi Itô and Shinzo Watanabe (1965) introduced local martingales, which become martingales after stopping [@itowatanabe1965]. Hiroshi Kunita and Shinzo Watanabe (1967) built the covariation $\langle M, N \rangle$, proved the inequality of @thm:qvs-kunita-watanabe, and used the space of square-integrable martingales and its norm to define the stochastic integral [@kunitawatanabe1967].

The proof of @thm:qvs-bracket in this chapter avoids the general decomposition of Meyer. For continuous paths, a bound on the fourth moments of the sums of squares and Doob's inequality are enough.

## Where it goes

Chapter 2 builds the stochastic integral $\int H \, dM$ on $\mathbb{H}^2$, with the bracket as its measure of size, and extends it to continuous local martingales and continuous semimartingales by localization. Chapter 3 proves Itô's formula, in which the bracket gives the second-order term. Chapter 4 runs a continuous local martingale with the clock $\langle M \rangle$ and finds a Brownian motion. This volume does not treat martingales with jumps, where the two brackets of @sec:qvs-poisson differ. The theory of P4 Chapter 12, with its stopping times and its optional stopping theorem, is the ground of every proof here.

## Further reading

The book of Ioannis Karatzas and Steven Shreve proves the Doob-Meyer decomposition first and obtains the bracket from it [@karatzasshreve1991, Chapter 1]. The book of Daniel Revuz and Marc Yor treats continuous local martingales and their brackets in depth, with many exercises [@revuzyor1999, Chapter IV]. The book of Jean-François Le Gall follows a route close to the one here, with the bracket from the sums of squares [@legall2016, Chapter 4].

## Lean

Mathlib has Brownian motion as a predicate, `ProbabilityTheory.IsBrownianReal`, stopping times (`MeasureTheory.IsStoppingTime`), stopped processes (`MeasureTheory.stoppedProcess`) and martingales (`MeasureTheory.Martingale`). It has localizing sequences and the local version of a property of processes (`ProbabilityTheory.IsLocalizingSequence`, `ProbabilityTheory.Locally`), and predictable processes (`MeasureTheory.IsStronglyPredictable`). We know of no version in Mathlib of the class of continuous local martingales, of the bracket $\langle M \rangle$, of the space $\mathbb{H}^2$ or of continuous semimartingales [@mathlib2026].
