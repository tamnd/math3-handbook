---
title: Notes
---

## History

Abel and Jacobi turned the elliptic integrals of Legendre upside down. Abel inverted the integral in 1827 and found functions with two independent periods [@abel1827b], the step of @exr:ctor-abel1827b. Jacobi built the same theory with his theta functions in the *Fundamenta nova* [@jacobi1829]. Eisenstein constructed elliptic functions from the lattice sums that now carry his name [@eisenstein1847]. Weierstrass gave the function $\wp$ in his Berlin lectures. That every cubic over $\mathbb{C}$ comes from a lattice, @thm:ell-uniformization, rests on the modular function $j$.

Gauss had met the AGM and the lemniscate in 1799, when he noticed that $M(\sqrt2, 1)$ is $\pi$ divided by the lemniscate constant $\varpi$. The algorithm of @sec:ctor-periods is his.

## Where it goes

Chapter 9 studies the maps of @thm:ctor-maps as rational maps of curves, the isogenies, over any field. Chapter 10 studies the lattices with extra maps, where $\tau$ is imaginary quadratic and $j(\tau)$ is an algebraic integer. Chapter 12 uses the real period $\Omega_E$ in the conjecture of Birch and Swinnerton-Dyer, next to the regulator of Chapter 4.

The Galois action of @prop:ctor-galois-torsion leads to the open image theorem of Serre (1972): for a curve over $\mathbb{Q}$ without complex multiplication, $\rho_\ell$ is onto for all but finitely many primes $\ell$.

## Other books

[@silverman2009, Chapter VI] covers this chapter in more depth. [@mckeanmoll1997] builds the theory from the function side, with the AGM and the modular group. [@cremona1997, Chapter 3] gives the AGM algorithms for the periods and the elliptic logarithm.

In Mathlib [@mathlib2026], `PeriodPair` is a lattice given by a basis, and `PeriodPair.weierstrassP` and `PeriodPair.derivWeierstrassP` are $\wp$ and $\wp'$. The differential equation of @eq:ell-differential-equation is `PeriodPair.derivWeierstrassP_sq`.

## Links

N5, Chapter 13 builds $\wp$ and the torus as a curve (@prop:ell-torus-curve). N2, Chapter 14 parametrizes the torus of revolution (@eq:surf-torus). G3, Chapter 10 defines the genus (@def:ggb-genus), used in @sec:ctor-genus-surface.
