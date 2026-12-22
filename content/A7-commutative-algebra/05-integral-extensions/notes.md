---
title: Notes
---

## History

Dedekind's Supplement X to Dirichlet's lectures, in the edition of 1871, defined the integers of a field of algebraic numbers as the roots of monic polynomials with integer coefficients [@dedekind1871]. He showed that they form a ring, and he replaced numbers by ideals to restore unique factorization in rings such as $\mathbb{Z}[\sqrt{-5}]$. Noether's paper of 1927 turned his theory into axioms [@noether1927]. Among them is the condition that the ring be integrally closed, and integral dependence over a ring became a notion of its own. Cohen and Seidenberg proved lying over and going up for every integral extension in 1946, and going down when the base is an integrally closed domain [@cohenseidenberg1946].

## Where it goes

Chapter 6 proves Zariski's lemma by integrality, and Noether normalization makes every affine algebra integral and finite over a polynomial ring. Chapter 7 compares dimensions with @cor:intx-dimension and @thm:intx-going-down. Chapter 10 studies Dedekind domains, the integrally closed Noetherian domains of dimension $1$. By @thm:intx-finite-closure, the ring of integers of a number field is one of them.

In Mathlib [@mathlib2026] an integral element is `IsIntegral`, and an integral extension is `Algebra.IsIntegral`. A finite algebra is `Module.Finite`, and @thm:intx-integral-criteria goes through `IsIntegral.of_finite`. Towers of integral extensions are `isIntegral_trans` and `Algebra.IsIntegral.trans`. The integral closure is `integralClosure`, with the predicate `IsIntegralClosure`. An integrally closed domain is `IsIntegrallyClosed`, with `IsIntegrallyClosed.isIntegral_iff`, and @prop:intx-ufd-normal is the instance `UniqueFactorizationMonoid.instIsIntegrallyClosed`. @prop:intx-field is `Algebra.IsIntegral.isField_iff_isField`, with `isField_of_isIntegral_of_isField` for one direction. @thm:intx-lying-over is `Ideal.exists_ideal_over_prime_of_isIntegral`, with `Ideal.exists_ideal_over_maximal_of_isIntegral` and `Ideal.isMaximal_comap_of_isIntegral_of_isMaximal` for maximal ideals. @prop:intx-incomparability is `Ideal.under_lt_under_of_integral_mem_sdiff`. A prime that lies over another is `Ideal.LiesOver`. @thm:intx-going-up is `Ideal.exists_ideal_lt_liesOver_of_lt`, and the class `Algebra.HasGoingUp` records it. @thm:intx-going-down is `Ideal.exists_ideal_comap_le_prime` and `Ideal.exists_ideal_le_liesOver_of_le`, with the class `Algebra.HasGoingDown`. @thm:intx-finite-closure is `IsIntegralClosure.finite`, with `IsIntegralClosure.isNoetherian`. The trace form is `Algebra.traceForm`, and @lem:intx-trace-form is `traceForm_nondegenerate`. @lem:intx-trace-integral is `Algebra.isIntegral_trace`, and the discriminant of @eq:intx-discriminant is `Algebra.discr`. @cor:intx-dimension is new to the library.

## Other books

[@atiyahmacdonald1969, Chapter 5] proves the theorems of this chapter and then turns to valuation rings. The chapter "Integral Dependence and the Nullstellensatz" of [@eisenbud1995] joins integrality to the Nullstellensatz. [@matsumura1986] treats integral extensions with going up and going down in a short section.
