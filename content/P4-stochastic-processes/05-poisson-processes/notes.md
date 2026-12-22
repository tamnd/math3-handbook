---
title: Notes
---

## History

Ladislaus von Bortkiewicz fitted the Poisson law to counts of rare events, among them the horse kicks, in his book of 1898 [@bortkiewicz1898]. Filip Lundberg modelled the surplus of an insurer in 1903, before the general theory of processes [@lundberg1903]. Agner Krarup Erlang showed in 1909 that telephone calls arrive as a Poisson stream [@erlang1909]. Paul Lévy's book of 1937 treats sums of random variables [@levy1937]. R. D. Clarke published his count of the flying bombs in 1946, on one page [@clarke1946]. R. G. Jarrett corrected and extended the list of the mining disasters in 1979 [@jarrett1979]. J. F. C. Kingman's short book of 1993 treats Poisson processes on general spaces [@kingman1993].

## Where it goes

Chapter 6 lets a Markov chain wait for exponential times between its jumps, and Chapter 7 replaces the exponential gaps by gaps of any law.

## Further reading

Günter Last and Mathew Penrose (2017) give the theory on measurable spaces [@lastpenrose2017, Chapters 2, 3, 5 and 6]. David Applebaum (2009) treats Lévy processes [@applebaum2009].

## Lean

Mathlib has the Poisson law as `ProbabilityTheory.poissonMeasure`. @lem:ppp-poisson-sum for two variables is `ProbabilityTheory.poissonMeasure_conv_poissonMeasure` and `ProbabilityTheory.IndepFun.hasLaw_add_poissonMeasure`, and @exr:ppp-lean-sum uses the first. The characteristic function is `ProbabilityTheory.charFun_map_cast_poissonMeasure`. The Poisson limit of binomial laws is `tendsto_choose_mul_pow_of_tendsto_mul_atTop`. The exponential and gamma laws are `ProbabilityTheory.expMeasure`, with the density `ProbabilityTheory.exponentialPDF`, and `ProbabilityTheory.gammaMeasure`. Independent increments are `ProbabilityTheory.HasIndepIncrements`. Mathlib does not have @def:ppp-point-process, @thm:ppp-existence, @thm:ppp-mapping, @thm:ppp-marking or @thm:ppp-campbell.
