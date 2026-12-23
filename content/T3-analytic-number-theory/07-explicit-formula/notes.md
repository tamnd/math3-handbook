---
title: Notes
---

## History

Riemann stated the formula for the number of primes in 1859, with a sketch of a proof, and he also stated the number of zeros up to the height $T$ [@riemann1859]. H. von Mangoldt proved the explicit formulas in 1895, and among them the formula for $\psi(x)$ [@vonmangoldt1895]. In 1905 he gave the proof of the formula for $N(T)$ with the error $O(\log T)$ [@vonmangoldt1905]. The short proof with Jensen's formula follows R. Backlund [@backlund1918]. O. Perron proved his formula for general Dirichlet series in 1908 [@perron1908].

Ch.-J. de la Vallée Poussin proved the error term with $\sqrt{\log x}$ in 1899 [@vallee1899]. H. von Koch showed in 1901 what the Riemann hypothesis gives [@vonkoch1901], and L. Schoenfeld found good constants in 1976 [@schoenfeld1976]. J. E. Littlewood proved in 1914 that $\pi(x) - \operatorname{li}(x)$ changes its sign infinitely often [@littlewood1914].

## Where it goes

Chapter 8 uses @thm:anxf-explicit-l with an exceptional zero. Chapter 11 proves without a hypothesis that the error is small on average over the moduli up to nearly $\sqrt x$. Chapter 12 takes $x$ in a short interval, where the number of zeros with large $\beta_\rho$ decides.

@thm:anxf-smooth pairs a sum over prime powers with a sum over zeros. This is similar to Poisson's formula, which pairs a sum over $\mathbb{Z}$ with a sum over the dual group. A. P. Guinand [@guinand1948] and A. Weil [@weil1952b] put the explicit formula into this form. The volume N8 develops the duality of Fourier analysis, and T18 studies the correlation of the zeros of $\zeta(s)$ with it.

## Other books

[@davenport2000, Chapters 15 to 19] is the model for the proofs with constants that do not depend on $q$. [@montgomeryvaughan2007, Chapters 5, 12, 13 and 15] has Perron's formula in more forms, the smooth formula and the theorems on oscillation. [@ingham1932, Chapters 4 and 5] proves Littlewood's theorem. [@titchmarsh1986, Chapter 9] has more about $N(T)$ and $S(T)$. [@edwards1974] follows Riemann and von Mangoldt closely.

Mathlib [@mathlib2026] has the set of zeros as `riemannZetaZeros`, the theorem `IsCompact.inter_riemannZetaZeros_finite`, and the functional equation of $\frac{\zeta'}{\zeta}$ as `logDeriv_riemannZeta_one_sub`. We found neither Perron's formula nor the count of the zeros nor the explicit formula there. A Lean module for this chapter would be `Math3/T3/Ch07ExplicitFormula.lean`.
