---
title: Notes
---

## History

Bradley Efron and Charles Stein proved the inequality for symmetric functions in 1981, in a paper on the jackknife [@efronstein1981]. Michael Steele gave the form for general functions in 1986 [@steele1986].

Leonard Gross proved the logarithmic Sobolev inequality in 1975 [@gross1975]. His proof begins with two points and goes through the cube and the central limit theorem, as in @sec:lsi-gross. He also showed that such an inequality is equivalent to bounds like the one of @exr:lsi-hypercontractive. Aline Bonami had proved bounds of this kind for the cube in 1970 [@bonami1970].

Ira Herbst's argument was in a letter to Gross. It first appeared in print in a paper of Brian Davies and Barry Simon from 1984 [@daviessimon1984]. Michel Ledoux used it with the entropy of products to prove some of Talagrand's inequalities [@ledoux1997].

Katalin Marton used couplings and relative entropy for concentration in 1986 [@marton1986; @marton1996]. The variance of the maximum of Gaussian variables is an example of superconcentration, the subject of the book [@chatterjee2014].

## Where it goes

Chapter 8 uses @thm:lsi-herbst for suprema of Gaussian processes. P5 uses the inequality of @exr:lsi-subadditivity for the entropy of sources. Logarithmic Sobolev inequalities also bound the mixing times of Markov chains, the subject of P14. N21 treats transportation cost.

## Other books

Stéphane Boucheron, Gábor Lugosi and Pascal Massart develop the entropy method in full [@boucheron2013]. Our proofs in @sec:lsi-self-bounding follow their Chapter 6. Michel Ledoux connects entropy, transport and isoperimetry [@ledoux2001]. Dominique Bakry, Ivan Gentil and Ledoux study the inequalities for diffusions [@bakrygentilledoux2014].

## Lean

Mathlib has the relative entropy as `InformationTheory.klDiv`, with the theorem `InformationTheory.klDiv_eq_zero_iff` [@mathlib2026]. The entropy functional and the inequalities of this chapter were not found there. @lem:lsi-two-points and @thm:lsi-efron-stein for two variables are planned as new ties.
