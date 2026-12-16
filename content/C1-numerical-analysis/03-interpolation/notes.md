---
title: Notes
---

## History

I. Newton used divided differences for the interpolation of tables, and the form @eq:itp-newton carries his name. E. Waring published the Lagrange form in 1779 [@waring1779]; J.-L. Lagrange gave it again in his lectures of 1795, and it took his name. C. Hermite studied interpolation of values and derivatives in 1878. C. Runge found in 1901 that interpolation of $1/(1 + 25 x^2)$ in equally spaced points diverges, and he located the region of convergence by the potential argument of @sec:itp-error [@runge1901]. G. Faber proved in 1914 that no fixed family of nodes gives convergence for every continuous function, and S. Bernstein had shown in 1912 that the interpolants of $\lvert x \rvert$ on equally spaced points diverge.

I. Schoenberg introduced splines in 1946, in a paper on smoothing tables [@schoenberg1946]. J. Holladay proved the minimal curvature property in 1957 [@holladay1957], and C. de Boor's book [@deboor2001] made B-splines the standard tool. The barycentric formula is old, but J.-P. Berrut and L. N. Trefethen showed in 2004 that it should be the standard method of evaluation [@berrut2004], and N. Higham proved its stability in the same year [@higham2004].

## Where it goes

Chapter 4 proves that Chebyshev polynomials have the least size among monic polynomials, which explains the bound $2^{1 - n}$ of @prop:itp-weights-chebyshev, and proves the rate $\rho^{-n}$ of @fig:itp-convergence. Chapter 5 interpolates periodic functions by trigonometric polynomials and computes Chebyshev interpolants with the FFT. Chapter 6 integrates the interpolant: Newton-Cotes rules use equispaced nodes, and Gauss rules use the Hermite error formula @eq:itp-hermite-error. Chapter 7 solves the tridiagonal system of the spline. Chapter 11 builds the Adams methods for differential equations from interpolation of past values.

## Other books

Trefethen [@trefethen2019] treats Chebyshev interpolation, the barycentric formula, Lebesgue constants and the potential view in short chapters with programs; @sec:itp-error and @sec:itp-runge follow his account. Süli and Mayers [@suli2003] give the classical theory of interpolation and splines with full proofs. De Boor [@deboor2001] is the standard book on splines.
