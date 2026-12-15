---
title: Notes
---

## History

Probability began with games of chance, and for two centuries it lived on finite sample spaces and on the geometry of areas. Buffon's needle, from 1777, is one of the first problems of geometric probability, where the chance of an event is a ratio of areas [@buffon1777]. The classic text of William Feller (1968) tells much of this early story with discrete examples [@feller1968].

Around 1900, problems with infinitely many outcomes showed that "equally likely" was not a safe guide. Henri Lebesgue built in 1902 a length for far more sets than intervals, with countable additivity [@lebesgue1902]. Three years later, Giuseppe Vitali showed that no such length can measure all subsets of the line, with the set of @sec:ps-vitali [@vitali1905].

Andrey Kolmogorov joined the two streams in 1933 [@kolmogorov1933]. His short book defines a probability space as a measure space of total mass 1, as in @def:probability-space, and it builds the theory of random variables and of infinite sequences of trials on this ground. Patrick Billingsley (1995) gives the measure theory behind the frame together with the probability [@billingsley1995].

## Further reading

Charles Grinstead and Laurie Snell (1997) start from simulation and finite models, with many programs [@grinstead1997]. Joseph Blitzstein and Jessica Hwang (2019) give many worked problems and stories at the level of this chapter [@blitzstein2019]. Geoffrey Grimmett and David Stirzaker (2020) state the axioms as here and use them in a wide range of examples [@grimmett2020]. For the construction of the uniform probability on an interval, wait for the analysis course N6 or read the first chapters of Billingsley (1995) [@billingsley1995].

## Lean

Mathlib follows the frame of Kolmogorov. A probability space is a type `Ω` with an instance `MeasurableSpace Ω`, which is the σ-algebra, and a measure `P : Measure Ω` with `IsProbabilityMeasure P`, which says that `P univ = 1`. The rules of @sec:ps-rules are theorems such as `MeasureTheory.measure_union`, `MeasureTheory.measure_mono` and `MeasureTheory.measure_iUnion_le`, and @exr:ps-lean-union-bound uses the last one. One difference matters: a Mathlib measure gives a value in $[0, \infty]$ to every subset, through its outer measure, and countable additivity holds for measurable sets.
