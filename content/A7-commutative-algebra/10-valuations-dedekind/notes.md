---
title: Notes
---

## History

In 1847 Kummer factored the integers built from roots of unity of prime order, and brought in ideal prime factors where actual ones are missing [@kummer1847]. Dedekind replaced Kummer's ideal factors by sets of numbers, the ideals, in Supplement X to Dirichlet's lectures in 1871 [@dedekind1871]. He returned to the theory in Supplement XI of the edition of 1894 [@dedekind1894]. Noether's paper of 1927 starts from axioms, among them the chain condition and integral closure, and derives the unique factorization of ideals [@noether1927]. The rings of her paper are the Dedekind domains of today.

Steinitz found the structure of the finitely generated modules over a ring of integers in 1911 [@steinitz1911]. @thm:dede-steinitz is his theorem for all Dedekind domains.

Krull's paper of 1932 on general valuations allowed values in any ordered abelian group [@krull1932]. Before that, the values were real numbers. In the same year Prüfer studied divisibility in fields, with domains whose finitely generated ideals are invertible [@prufer1932]. The second volume of Zariski and Samuel devotes a long chapter to valuations [@zariskisamuel1960].

## Where it goes

Chapter 11 completes a ring at an ideal, and the completion of a DVR is again a DVR. Chapter 12 generalizes the DVRs to regular local rings, whose maximal ideal has as few generators as the dimension allows. T2 Algebraic Number Theory starts from @prop:dede-closure and @thm:dede-factorization, proves that the class group of a number field is finite, and studies the primes over a prime number. In G7 Algebraic Curves the DVRs are the local rings at the smooth points of a curve, and the class group becomes the group of divisor classes. G25 and A13 return to valuations and to modules over Dedekind domains.

In Mathlib [@mathlib2026] a valuation ring is `ValuationRing`, or `ValuationSubring` as a subring of a field, and a valuation is `Valuation`, with multiplicative notation for the values. @thm:dede-existence is `LocalSubring.exists_le_valuationSubring`, and @cor:dede-intersection is `Subring.eq_iInf_of_isIntegrallyClosedIn`. A DVR is `IsDiscreteValuationRing`, and @thm:dede-dvr is `IsDiscreteValuationRing.TFAE`. A Dedekind domain is `IsDedekindDomain`, with the dimension condition `Ring.DimensionLEOne`, so fields are included there too. @prop:dede-local is `IsLocalization.AtPrime.isDiscreteValuationRing_of_dedekind_domain` in one direction, and @prop:dede-closure is `integralClosure.isDedekindDomain`. A fractional ideal is `FractionalIdeal`, and @thm:dede-invertible is `isDedekindDomain_iff_mul_inv_cancel`. For the factorization there are `Ideal.uniqueFactorizationMonoid` and `Ideal.prod_normalizedFactors_eq_self`. A nonzero prime is an `IsDedekindDomain.HeightOneSpectrum`, @prop:dede-crt is `IsDedekindDomain.exists_forall_sub_mem_ideal`, and @prop:dede-two-generators is `IsDedekindDomain.exists_eq_span_pair`. The class group is `ClassGroup`, and `card_classGroup_eq_one_iff` is part of @prop:dede-class-trivial. The proofs of @prop:dede-sum, @thm:dede-steinitz and @prop:dede-class-z-sqrt-5 are new to the library.

## Other books

[@atiyahmacdonald1969, Chapter 9] treats discrete valuation rings and Dedekind domains in a few pages, and its Chapter 5 has the valuation rings. [@matsumura1986] and [@eisenbud1995] place both in the general theory. [@swansonhuneke2006] covers valuations and integral closure in detail. [@zariskisamuel1958] gives the classical ideal theory of Dedekind domains.
