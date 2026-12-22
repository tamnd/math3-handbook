---
title: Notes
---

## History

Louis Bachelier used independent normal increments for prices in 1900 [@bachelier1900], and Albert Einstein used them for particles in a liquid in 1905 [@einstein1905]. Norbert Wiener built the measure on the continuous paths in 1923 [@wiener1923]. The paper of Raymond Paley, Wiener and Antoni Zygmund of 1933 studies random Fourier series [@paley1933b], and Section 10.6 stands in this line. Paul Lévy's book of 1948 looks at the paths themselves [@levy1948].

The theorem of Section 10.3 carries the names of Andrey Kolmogorov and Nikolai Chentsov. Chentsov's paper of 1956 is on the convergence of processes in law [@chentsov1956], and @exr:bmc-chentsov1956 has a criterion of this kind.

## Where it goes

The next chapter studies the zeros, the maxima and the exact size of the steps of these paths. Section 10.7 prepares the limit of random walks as a statement on path space. The volumes on stochastic analysis need continuous modifications for integrals and for solutions of equations.

## Further reading

Peter Mörters and Yuval Peres (2010) start from Lévy's construction and go far into the paths [@morters2010]. Patrick Billingsley (1999) treats weak convergence on path spaces [@billingsley1999]. Rick Durrett (2019) has the construction by moments [@durrett2019].

## Lean

Mathlib has `ProbabilityTheory.IsPreBrownianReal` for the finite-dimensional laws and `ProbabilityTheory.IsBrownianReal` for almost surely continuous paths. The moment condition is `ProbabilityTheory.IsKolmogorovProcess`. In the version of @exr:bmc-lean we found no continuity theorem and no proof that a Brownian motion exists [@mathlib2026].
