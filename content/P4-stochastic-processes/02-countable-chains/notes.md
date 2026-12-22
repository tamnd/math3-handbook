---
title: Notes
---

## History

Andrei Markov introduced chains in 1906, to show that the law of large numbers does not need independence [@markov1906]. Paul and Tatiana Ehrenfest proposed their urn model in 1907, to explain how a system that returns to each state can still look irreversible [@ehrenfest1907]. George Pólya proved in 1921 that the simple random walk returns to its start in one and two dimensions, and not in three [@polya1921]. Wolfgang Doeblin's paper of 1938 is the paper usually credited with the first coupling argument, which proves the convergence of finite chains by running two copies until they meet [@doeblin1938]. The formula for the mean return time to a set of a stationary sequence, the reciprocal of its probability, is due to Mark Kac [@kac1947]. K. R. Gabriel and J. Neumann fitted a chain with two states to the daily rain at Tel Aviv in 1962 [@gabrielneumann1962]. This chapter uses their model with the record of the NOAA daily network for Los Angeles [@noaaghcnd2026; @menne2012].

## Where it goes

Chapter 3 decides recurrence and positive recurrence by harmonic functions and drift conditions, without the excursion measure. Chapter 4 asks how fast the convergence of @thm:cmc-convergence is, and measures it by the mixing time. Chapter 7 proves the renewal theorem, which gives the convergence of $P^n(x, x)$ from the law of the return time and nothing more. N10 treats the stationary chain as a dynamical system, and the Link section at the end of this chapter compares the two views.

## Further reading

James Norris (1997) proves the results of this chapter by the same excursion arguments, with many examples [@norris1997, Chapter 1]. Rick Durrett (2016) gives a short course with many exercises on chains [@durrett2016]. Rick Durrett (2019) treats chains in Chapter 5, with general state spaces in Section 5.8, and ergodic theorems in Chapter 6 [@durrett2019].

## Lean

Mathlib has Markov kernels as `ProbabilityTheory.IsMarkovKernel`, and a chain on a countable set is a kernel on a discrete space. Invariance is `ProbabilityTheory.Kernel.Invariant`, and detailed balance is `ProbabilityTheory.Kernel.IsReversible`, with `ProbabilityTheory.Kernel.IsReversible.invariant` for P1, @prop:detailed-balance-stationary. @exr:cmc-lean-reversible uses them. The first time at or after $n$ that a process enters a set is `MeasureTheory.hittingAfter`, with the value $\top$ when the process never enters it, as $\tau_A = \infty$ here. The strong law is `ProbabilityTheory.strong_law_ae_real`. Mathlib has no recurrence, excursions, positive recurrence or ergodic theorem for chains [@mathlib2026].
