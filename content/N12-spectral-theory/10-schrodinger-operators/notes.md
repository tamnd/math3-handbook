---
title: Notes
---

## History

Balmer fitted the four visible lines of hydrogen with one formula in 1885 [@balmer1885], and for forty years the formula had no derivation from mechanics. Heisenberg replaced orbits by arrays of amplitudes in 1925 [@heisenberg1925], and in this matrix mechanics Pauli found the levels of hydrogen from the vector of Runge and Lenz [@pauli1926], the computation of @exr:schr-pauli1926. Schrödinger wrote his equation as a variational problem in early 1926 and solved the radial equation of hydrogen in the same paper [@schrodinger1926a], the route of @exr:schr-schrodinger1926a. The fourth part of his paper added the time [@schrodinger1926]. Von Neumann proved in 1931 that Weyl's form of the commutation relations determines position and momentum up to unitary equivalence [@vonneumann1931]. Mehler had found the bilinear generating function of the Hermite polynomials in 1866 [@mehler1866]. Lieb and Thirring proved their inequality in 1975 and with it a short proof of the stability of matter [@liebthirring1975].

## Where it goes

Chapter 11 treats trace ideals, with $e^{-t\bar H}$ of @prop:schr-mehler-trace as an example, and the Weyl law, of which @eq:schr-oscillator-multiplicity is an explicit case. Chapter 12 treats scattering, which studies the part of the spectrum in $[0, \infty)$ that this chapter leaves aside. N9 Chapter 7 has the spherical harmonics of $S^2$ with the Legendre polynomials, the addition theorem and Laplace's series. The planned volume C39 Quantum Many-Body Systems takes up the stability of matter, with the inequality of Lieb and Thirring stated in @sec:schr-stability.

## Other books

[@reedsimon1975, Section X.2] proves Kato's theorem for atoms, and [@reedsimon1978, Section XIII.13] Kato's theorem on positive eigenvalues. [@teschl2014, Chapters 7, 8 and 10] treats the free Schrödinger operator, the oscillator by algebraic methods and the hydrogen atom by radial reduction. [@hall2013, Chapters 9, 11, 14 and 18] gives the oscillator by ladder operators, the theorem of Stone and von Neumann, and hydrogen with the vector of Runge and Lenz. [@liebseiringer2010, Chapters 2 and 4] goes from the uncertainty principle to the Lieb-Thirring inequality.

Mathlib has the Hermite polynomials `Polynomial.hermite` in the probabilists' convention, with `Polynomial.hermite_succ` and the explicit coefficients; the polynomials $H_n$ of @sec:schr-ladder are $H_n(x) = 2^{n/2} He_n(\sqrt 2 \, x)$. It has no Hermite functions, no oscillator, no spherical harmonics and nothing on the hydrogen atom [@mathlib2026]. @exr:schr-lean-hermite computes $He_3$.
