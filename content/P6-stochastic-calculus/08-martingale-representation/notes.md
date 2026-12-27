---
title: Notes
---

## History

Wiener introduced the homogeneous chaos, the closed spans of the polynomials of a fixed degree in a Gaussian noise, and showed that they fill the square integrable functionals [@wiener1938]. Itô defined the multiple integrals with the diagonals removed, proved that the chaoses of different orders are orthogonal, and wrote each square integrable functional of Brownian motion as a sum of multiple integrals [@ito1951c]. The representation by one stochastic integral, @thm:mrep-ito, follows from this expansion, as in the remark after @thm:mrep-chaos. Clark found the integrand for functionals that are differentiable along the path [@clark1970]. Malliavin built a calculus of variations on the Wiener space to study the densities of diffusions and the hypoellipticity of their generators [@malliavin1978]. Ocone wrote the integrand of Clark as the conditional mean of the Malliavin derivative, the formula of @thm:mrep-clark-ocone [@ocone1984].

## Where it goes

Chapter 11 applies @thm:mrep-martingale under a new measure to show that every square integrable claim in the model of Black and Scholes can be hedged. Volume P8 High-Dimensional Probability develops the bounds on chaos named in Section 8.4. The products of chaoses, the Wick products, belong to the planned volume P11 Stochastic PDE. Section 9.7 returns to Tanaka's equation, where no solution is adapted to the completed filtration of $B$. The filtration of the solution is larger than that of the Brownian motion it drives, as in Section 8.6.

## Other books

[@karatzasshreve1991, Section 3.4] represents continuous martingales by Brownian motions, through time changes and the representation theorem for the Brownian filtration. [@revuzyor1999, Chapter V] treats the same subjects, with the Brownian martingales and their integrands. [@nualart2006, Chapter 1] develops the chaos, the Malliavin derivative on its full domain, and the formula of Clark and Ocone. [@oksendal2003, Chapter 4] gives the Itô representation theorem and the martingale representation theorem with short proofs.

Mathlib has `Polynomial.hermite`, the Hermite polynomials $\mathrm{He}_n$ of @prop:mrep-hermite, and `Polynomial.hermite_eq_deriv_gaussian`, their formula as derivatives of the Gaussian density; @exr:mrep-hermite-lean computes $\mathrm{He}_3$. It has `MeasureTheory.Martingale.ae_eq_condExp_limitProcess`, which writes a uniformly integrable martingale in discrete time as the conditional means $M_n = \mathbb{E}[F \mid \mathcal{F}_n]$ of its limit $F$, the form of the martingales in Section 8.3. Mathlib has no stochastic integral, no representation theorem, no Wiener chaos and no formula of Clark and Ocone at the commit used for this volume [@mathlib2026].
