---
title: Notes
---

## History

Kahn and Marshall described importance sampling in 1953 as one of several ways to reduce the sample size of Monte Carlo computations [@kahn1953]. Siegmund used the exponential tilt given by the root of the cumulant generating function to simulate the error probabilities of sequential tests [@siegmund1976]; @sec:imps-siegmund follows his idea for a random walk. Liu states the rule that $n$ weighted draws are worth $n/(1 + \operatorname{Var} w)$ draws from the target [@liu1996, p. 922]. This rule leads to the effective sample size, and Liu refers for it to the work of Kong, Liu and Wong on sequential imputation [@kong1994]. Hesterberg proposed defensive mixtures in 1995 [@hesterberg1995]. In the same year Veach and Guibas introduced multiple importance sampling and the balance heuristic for the rendering of images [@veach1995], and Veach's thesis proves the bound of @thm:imps-balance-heuristic [@veach1997, Theorem 9.2]. Chatterjee and Diaconis proved the sample size $e^L$ in 2018 [@chatterjee2018].

## Other books

[@owen2013] is a free book on Monte Carlo methods, with chapters on importance sampling. [@asmussen2007] is a graduate text on simulation, with chapters on variance reduction and on rare events.

Mathlib has the change of measure as `MeasureTheory.integral_toReal_rnDeriv_mul`, the Radon-Nikodym derivative as `MeasureTheory.Measure.rnDeriv`, the relative entropy as `InformationTheory.klDiv` and the strong law as `ProbabilityTheory.strong_law_ae` [@mathlib2026]. The theorems of this chapter, from the limit law of the self-normalized estimator to Veach's bound, are not in Mathlib.
