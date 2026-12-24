---
title: Notes
---

## History

Liouville published his numbers in 1844 [@liouville1844]. Hermite proved the theorem on $e$ in 1873 [@hermite1873], and Lindemann the theorem on $\pi$ in 1882 [@lindemann1882]. Erdős wrote on sums and products of Liouville numbers in 1962 [@erdos1962c].

Apéry announced in 1978 that $\zeta(3)$ is irrational, and his paper is from 1979 [@apery1979]. Beukers published the integrals for $\zeta(2)$ and $\zeta(3)$ in 1979 [@beukers1979]. The bound of Chebyshev for the function $\psi$ is from 1852 [@chebyshev1852]. The first bound for $\mu(\pi)$, due to Mahler, was $42$ [@mahler1953]. The introduction of [@zeilbergerzudilin2020] names the authors of the bounds between it and $7.1033$.

Mahler's classes are from 1932 [@mahler1932]. Popken's paper on $e$ is older [@popken1929]. The introduction of [@ooto2019] collects the main facts about the classes.

## Where it goes

Chapter 4 proves the theorem of Lindemann and Weierstrass for arbitrary algebraic exponents. Chapters 5 to 9 need auxiliary functions that nobody can write down. The integral for $\zeta(3)$ belongs to T22, and N8 has other ways to $\zeta(2)$.

In Mathlib [@mathlib2026] the predicate is `Liouville`, with the theorem `Liouville.transcendental`. The two halves of @thm:dliu-residual-null are `eventually_residual_liouville` and `volume_setOfPred_liouville`. The analytic part of Hermite's proof is `LindemannWeierstrass.exp_polynomial_approx`. For $\pi$ there is `irrational_pi`. These names are from the version that this book uses. The version of December 24, 2026 also has `transcendental_e` and `Real.transcendental_pi`.

## Other books

[@baker1975b, Chapter 1] treats the origins of the theory in eight pages. [@bugeaud2004, Chapter 1] is about approximation by rational numbers, and its Chapter 3 is about the classes of Mahler and Koksma.
