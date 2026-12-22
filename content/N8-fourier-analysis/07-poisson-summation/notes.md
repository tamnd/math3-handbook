---
title: Notes
---

## History

Poisson's memoir of 1823 has the formula for the Gaussian, which is the law of the theta function. He found it while he estimated the remainder in the summation formula of Euler and Maclaurin [@poisson1823; @kosmann2022, Section 2.5]. Jacobi's book of 1829 expresses the elliptic functions by theta functions [@jacobi1829], and his later lectures start from the theta series. Riemann took the law from Jacobi for his second proof of the functional equation [@riemann1859], and [@edwards1974] explains both proofs.

Gauss conjectured the sign of his sum in 1801 and proved it in 1805. The proof, published in 1811, is algebraic and uses polynomials now called $q$-binomial coefficients [@gauss1811].

E. T. Whittaker studied in 1915 the series @eq:psum-sampling, which he called the cardinal function [@whittaker1915]. Kotelnikov proved sampling theorems for communication in a paper for a Soviet congress of 1933 [@kotelnikov1933]. Shannon's paper of 1949 made the theorem widely known. He called the fact common knowledge in the communication art, and named the interval $\frac{1}{2F}$ after Nyquist [@shannon1949b].

## Where it goes

Chapter 8 reads @eq:psum-poisson-zero as the statement that the Dirac comb is its own transform. Chapter 9 treats finite abelian groups and the fast Fourier transform. Chapter 11 returns to band-limited functions and asks how far a function and its transform can both be concentrated.

## Other books

[@steinshakarchi2003a, Chapter 5] proves the formula for Schwartz functions, with the theta and zeta functions as applications. [@katznelson2004, Chapter VI] treats it with weaker hypotheses.

Mathlib has part 2 of @prop:psum-periodization-coefficients as `Real.fourierCoeff_tsum_comp_add`, for continuous $f$ whose shifts have, on each compact set, maxima with a finite sum. It does not cover all of $L^1$. It has @thm:psum-poisson as `Real.tsum_eq_tsum_fourier_of_rpow_decay` and `SchwartzMap.tsum_eq_tsum_fourier` [@mathlib2026]. The theta function is `jacobiTheta`, with the law `jacobiTheta_S_smul`. The function of two variables is `jacobiTheta₂`, with `jacobiTheta₂_functional_equation`. We found no sampling theorem in Mathlib, no formula for a general lattice and no value of $G(N)$. A Lean module for this chapter would be `Math3/N8/Ch07PoissonSummation.lean`.
