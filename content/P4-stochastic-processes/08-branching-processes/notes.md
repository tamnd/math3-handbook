---
title: Notes
---

## History

The notes of P1 tell how Galton and Watson asked about family names, and how Watson took the wrong root [@watson1875]. Kendall's history follows the subject up to 1966 [@kendall1966]. Lotka gave the question real numbers in 1931, with the table of @sec:brp-opening [@lotka1931]. The limit theorems for critical lines carry the names of Andrey Kolmogorov and Akiva Yaglom.

Harry Kesten and Bernt Stigum published their theorem in 1966, for several types from the start [@kestenstigum1966]. Russell Lyons, Robin Pemantle and Yuval Peres gave the proof with the spine in 1995 [@lyonspemantleperes1995]. Meyer Dwass (1969) wrote on the total progeny and its random walk [@dwass1969].

William Kermack and Anderson McKendrick published their theory of epidemics in 1927 [@kermack1927]. The chain model with generations is named after Lowell Reed and Wade Hampton Frost.

## Where it goes

The next chapters of this volume turn to Gaussian processes and Brownian motion. D18 explores a random graph from one vertex. This exploration is a list with a walk, as in @sec:brp-progeny, and the giant component appears at the mean 1. C23 uses branching processes and the number $R_0$ for epidemics in populations with a structure. D2 looks at the same trees by counting, and the last section of this chapter compares the two views.

## Further reading

Theodore Harris (1963) wrote an early book on the subject [@harris1963]. The book of Krishna Athreya and Peter Ney (1972) treats the limit theorems [@athreyaney1972]. Håkan Andersson and Tom Britton (2000) treat random epidemics and their final size [@anderssonbritton2000].

## Lean

The convergence of the martingale $W_n$ is `MeasureTheory.Submartingale.ae_tendsto_limitProcess` in Mathlib. Convexity on an interval is `ConvexOn`, used in @exr:brp-lean-chord. We know of no branching process, extinction probability or total progeny in Mathlib [@mathlib2026].
