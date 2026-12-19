---
title: Notes
---

## History

The word martingale first named the doubling strategy of @sec:mart-fair-games. Paul Lévy studied sums of dependent terms with conditional mean zero given the past in 1937 [@levy1937]. Jean Ville gave the word its present meaning in his thesis of 1939 [@ville1939]. There he proved the maximal inequality for nonnegative martingales, and he showed that betting systems test randomness better than the selection rules of von Mises.

Joseph Doob proved the first convergence theorems in 1940 [@doob1940]. His book of 1953 [@doob1953] gave the theory its form, with optional stopping, the decomposition, the maximal and $L^p$ inequalities, and the convergence theorems of Chapter 11. Abraham Wald found his identity in 1944 for sequential tests, which stop when the data are clear enough [@wald1944].

Wassily Hoeffding proved his bounds for independent sums in 1963 and noted that the proof works for martingales [@hoeffding1963]. Kazuoki Azuma published the martingale form in 1967 [@azuma1967]. Eli Shamir and Joel Spencer used it in 1987 for the chromatic number of a random graph [@shamirspencer1987]. Bob Li found the casino of gamblers for the waiting time of a word in 1980 [@li1980], and Leo Guibas and Andrew Odlyzko found the generating functions of the same problem in 1981 [@guibasodlyzko1981].

## Where it goes

Chapter 11 proves that martingales bounded in $L^1$ converge almost surely, and that uniform integrability is the exact condition for optional stopping. Pólya's urn then has a uniform limit. Chapter 12 builds martingales $f(X_n)$ from harmonic functions of a Markov chain. Chapter 13 shows that $B_t$ and $B_t^2 - t$ are martingales for Brownian motion. In continuous time the martingale transform becomes the stochastic integral of Itô.

## Further reading

David Williams (1991) builds the theory from the betting interpretation, with many exercises [@williams1991, Chapters 10 to 14]. Rick Durrett (2019) gives the theory with many applications [@durrett2019, Chapter 4]. Noga Alon and Joel Spencer (2016) use bounded differences in combinatorics [@alon2016, Chapter 7].

## Lean

Mathlib defines `MeasureTheory.Filtration`, `MeasureTheory.Martingale`, `MeasureTheory.Submartingale` and `MeasureTheory.Supermartingale` with conditional expectations. A stopping time is `MeasureTheory.IsStoppingTime`, with values in `WithTop ℕ`. Its σ-algebra is `MeasureTheory.IsStoppingTime.measurableSpace`, and `MeasureTheory.stoppedProcess` is the stopped process. Part 1 of @thm:mart-optional-stopping is `MeasureTheory.Submartingale.expected_stoppedValue_mono`, which @exr:mart-lean-optional uses. The Doob decomposition is `MeasureTheory.martingalePart` plus `MeasureTheory.predictablePart`. Doob's maximal inequality for nonnegative submartingales is `MeasureTheory.maximal_ineq`. Azuma's inequality is `ProbabilityTheory.measure_sum_ge_le_of_hasCondSubgaussianMGF` [@mathlib2026].
