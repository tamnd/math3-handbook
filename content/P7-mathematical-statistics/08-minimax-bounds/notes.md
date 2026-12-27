---
title: Notes
---

## History

Murray Rosenblatt studied estimates of a density in 1956 [@rosenblatt1956], and Emanuel Parzen treated kernel estimates in 1962 [@parzen1962]. Lucien Le Cam linked rates of estimates with tests and the Hellinger distance in 1973 [@lecam1973]. M. Stone's paper on cross-validation is from 1974 [@stone1974]. Charles Stone found the best rate at a point for classes of smooth functions in 1980 [@stone1980]. The book of Ibragimov and Has'minskii treats rates for classes of functions [@ibragimovhasminskii1981]. Patrice Assouad's note is from 1983 [@assouad1983]. David Donoho and Iain Johnstone proved the oracle inequality for thresholds in 1994 [@donohojohnstone1994].

## Where it goes

Section 9.8 has thresholds for few effects among many. Section 11.3 uses tests to find the rate of a posterior law. P5 proves Fano's inequality in a general form, and has the method with many hypotheses in the language of information. P15 treats models with many parameters of which few are not $0$, and P17 priors on functions.

## Another book

Tsybakov's book is devoted to the subject of this chapter [@tsybakov2009]. Bin Yu compares the three methods for lower bounds [@yu1997]. Van der Vaart's book has a chapter on the estimation of densities [@vandervaart1998].

## Lean

Mathlib has the minimax risk `ProbabilityTheory.minimaxRisk` and the inequality `ProbabilityTheory.bayesRisk_le_minimaxRisk`, which is the way from priors to lower bounds. It has data processing for the relative entropy, `InformationTheory.klDiv_map_le`, and the distance of words `hammingDist` [@mathlib2026]. The three methods of this chapter are not there.
