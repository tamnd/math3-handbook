---
title: Notes
---

## History

The book of Joseph Doob (1953) treats martingales in discrete and in continuous time, with their paths and with optional stopping [@doob1953]. Paul Lévy studied the maximum, the passage times and the zeros of Brownian motion through its paths. His book of 1948 contains the arcsine laws [@levy1948].

The Markov property at special random times had been used since the 1930s. Gilbert Hunt (1956) and, independently, Eugene Dynkin gave rigorous proofs [@hunt1956; @morters2010]. Robert Blumenthal (1957) published a paper on it [@blumenthal1957]. Shizuo Kakutani (1944) connected planar Brownian motion with harmonic functions [@kakutani1944]. The formula of @thm:ctm-dynkin carries the name of Eugene Dynkin, whose book of 1959 on Markov processes appeared in English in 1961 [@dynkin1961].

## Where it goes

Chapter 13 shows that walks converge to Brownian motion as whole paths. Then the laws of the maximum and of the last zero pass to walks with general steps. P6 replaces $\frac12 \Delta$ by other operators, and the integral in Dynkin's formula by a stochastic integral. The martingales of this chapter with càdlàg paths are the integrators there.

## Further reading

The book of Peter Mörters and Yuval Peres treats the strong Markov property, the zeros and the Dirichlet problem in several dimensions [@morters2010]. The book of Rick Durrett has the same results with many exercises [@durrett2019].

## Lean

Mathlib has filtrations and stopping times for general index sets (`MeasureTheory.Filtration`, `MeasureTheory.IsStoppingTime`), right-continuous filtrations (`MeasureTheory.Filtration.IsRightContinuous`) and càdlàg functions (`IsCadlag`). Optional stopping is there for countable index sets (`MeasureTheory.Martingale.stoppedValue_ae_eq_condExp_of_le`), and Doob's maximal inequality for discrete time (`MeasureTheory.maximal_ineq`). Brownian motion is a predicate, `ProbabilityTheory.IsBrownianReal`, with the invariance rules. We know of no version in Mathlib of the càdlàg modification, the strong Markov property, the reflection principle or Dynkin's formula [@mathlib2026].
