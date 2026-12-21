---
title: Notes
---

## History

Krull built the theory of dimension on the Noetherian rings with one maximal ideal, which he called Stellenringe, rings of a place [@krull1938]. Chevalley took the English name local ring for them and studied the topology that the powers of the maximal ideal define [@chevalley1943]. Zariski and Samuel treated rings of quotients and the passage between the ideals of the two rings [@zariskisamuel1958]. The condition $u(at - bs) = 0$ of @eq:lclz-equivalence is what makes the construction work with zero divisors.

## Where it goes

Chapter 4 uses localization to separate the primary components of an ideal. Chapter 5 proves that being integrally closed is local for domains, and Chapter 7 bounds $\dim A_{\mathfrak{p}}$ by the number of generators of an ideal. Chapters 8 to 11 study local rings: their completions, their dimension and the regular ones. Chapter 10 proves that the ideals of a Dedekind domain are locally free, and Chapter 12 proves that flatness is local.

In Mathlib [@mathlib2026], the localization is `Localization`, with the predicate `IsLocalization` and the map `IsLocalization.lift` of @thm:lclz-universal. The cases of @sec:lclz-examples are `Localization.Away` and `Localization.AtPrime`, and @prop:lclz-local is `Localization.AtPrime.isLocalRing`. @thm:lclz-prime-correspondence is `IsLocalization.orderIsoOfPrime` with `IsLocalization.isPrime_iff_isPrime_disjoint`. @prop:lclz-height is `IsLocalization.AtPrime.ringKrullDim_eq_height`, and @prop:lclz-noetherian is `IsLocalization.isNoetherianRing`. The modules are `LocalizedModule` and `IsLocalizedModule`. @prop:lclz-exact-local is `Module.eq_zero_of_localization_maximal` with `injective_of_localized_maximal`, `surjective_of_localized_maximal` and `exact_of_localized_maximal`. The annihilator is `Module.annihilator`, the support is `Module.support`, and @thm:lclz-support is `Module.support_eq_zeroLocus`. @prop:lclz-fitting-generators is not in Mathlib in this form.

## Other books

[@atiyahmacdonald1969, Chapter 3] treats rings and modules of fractions, local properties and the primes of a localization, with the support in its exercises. [@eisenbud1995, Chapter 2] develops localization with the geometry of the spectrum in view. [@matsumura1986, Section 4] treats localization together with the support and the spectrum.
