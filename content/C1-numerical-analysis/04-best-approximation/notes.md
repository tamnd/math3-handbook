---
title: Notes
---

## History

P. L. Chebyshev posed the problem of best uniform approximation in 1854, in a study of the linkages of steam engines [@chebyshev1854]. He found the polynomials that now carry his name as the monic polynomials of least size, and he stated the alternation property. Complete proofs of the equioscillation theorem came later, from P. Kirchberger in 1902 and É. Borel in 1905. C.-J. de la Vallée Poussin gave the lower bound of @prop:bap-de-la-vallee-poussin. A. Haar found in 1918 the condition on a subspace that makes best uniform approximations unique [@haar1918].

A.-M. Legendre introduced his polynomials in 1785, in a study of the attraction of spheroids. D. Hilbert studied the matrix of @def:bap-hilbert in 1894 [@hilbert1894], in a paper on the Legendre polynomials. E. Remez published his exchange algorithm in 1934 [@remez1934]. S. Bernstein proved in 1914 that $n E_n(\lvert x \rvert)$ tends to a constant near $0.2802$, and his ellipses describe the rates of @thm:bap-analytic-decay. C. Clenshaw gave his summation method in 1955 [@clenshaw1955], at a time when tables of Chebyshev coefficients were the main tool of the National Physical Laboratory.

## Where it goes

Chapter 5 computes the Chebyshev coefficients of @eq:bap-coeff-sum with the fast Fourier transform. Chapter 6 uses the zeros of the Legendre polynomials as the nodes of Gauss quadrature, and the Chebyshev series as the base of Clenshaw-Curtis quadrature. Chapter 8 uses the minimal property of @thm:bap-chebyshev-minimal to bound the rate of the conjugate gradient method. Chapter 9 finds the roots of a Chebyshev series as the eigenvalues of the colleague matrix.

## Other books

Trefethen [@trefethen2019] treats Chebyshev series, the decay of coefficients, best approximation and the Remez algorithm in short chapters with programs; @sec:bap-series and @sec:bap-near-best follow his account. Süli and Mayers [@suli2003] give the classical theory of best approximation in the max norm and in the 2-norm, with orthogonal polynomials and full proofs.
