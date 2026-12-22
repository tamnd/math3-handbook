---
title: Notes
---

## History

Euler found the product for $\zeta(s)$ and the divergence of $\sum \frac1p$ in 1737 [@euler1737]. Dirichlet found the mean value of $\tau(n)$ with the error $O(\sqrt x)$ in 1849 [@dirichlet1849]. Mertens proved his theorems on the sums and the product over primes in 1874 [@mertens1874]. The convergence in half-planes is due to J. L. W. V. Jensen in 1884 [@jensen1884], and E. Cahen developed the theory in 1894 [@cahen1894]. Landau proved his lemma in 1905 [@landau1905]. He used it for a claim of Chebyshev on the primes $4n + 1$ and $4n + 3$. The proof in @exr:ands-turan is due to P. Turán in 1934 [@turan1934].

## Where it goes

Chapter 2 continues $\zeta(s)$ into the critical strip. Chapter 3 reverses @prop:ands-integral-formula: a contour integral gives the main term of $A(x)$, and this proves the prime number theorem. Chapter 7 uses Landau's lemma for integrals, and Chapter 9 comes back to the divisor problem.

## Other books

[@montgomeryvaughan2007, Chapters 1 and 2] has the theory of this chapter and many more exercises. [@davenport2000, Chapter 7] has the sums over primes, [@titchmarsh1986, Chapter 1] the series made from $\zeta(s)$, and [@hardyriesz1915] the convergence of general Dirichlet series.

Mathlib has a large part of this chapter [@mathlib2026]. It has `sum_mul_eq_sub_integral_mul` for partial summation, `LSeries_eq_mul_integral` for @prop:ands-integral-formula and `LSeries_injOn` for @thm:ands-uniqueness. The series of $\mu$ and $\Lambda$ are `ArithmeticFunction.LSeries_zeta_mul_Lseries_moebius` and `ArithmeticFunction.LSeries_vonMangoldt_eq_deriv_riemannZeta_div`. A part of Landau's lemma is `LSeries.positive_of_differentiable_of_eqOn`. Its `LSeries` is a sum that converges absolutely. We found no abscissa $\sigma_c$ and no theorem of Mertens. A Lean module for this chapter would be `Math3/T3/Ch01DirichletSeries.lean`.
