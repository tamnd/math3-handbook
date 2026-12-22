---
title: Notes
---

## History

Krull proved the principal ideal theorem in 1928, in a paper on chains of prime ideals [@krull1928b]. His proof used symbolic powers, as the proof in @sec:kpit-principal does. Ten years later he introduced local rings under the name Stellenringe and studied their dimension [@krull1938]. Beachy and Weakley follow Krull's argument in rings that need not be Noetherian [@beachyweakley1984], as @exr:kpit-krull-argument does. The Noetherian ring of infinite dimension in @sec:kpit-examples is due to Nagata [@nagata1962].

## Where it goes

Chapter 9 proves that the dimension of a Noetherian local ring is the least number of generators of an ideal of definition. It calls the elements of @thm:kpit-converse, part 2, a system of parameters. Chapter 11 studies the local rings with equality in @eq:kpit-embedding-bound, the regular local rings. Chapter 12 proves equality in @prop:kpit-fibre-dimension for flat maps.

In Mathlib [@mathlib2026] the height of an ideal is `Ideal.height`, with values in `ℕ∞`. The height of a prime is the same function, as the definition of the height of a prime itself is private. `Ideal.finiteHeight_of_isNoetherianRing` gives finite heights in a Noetherian ring. @prop:kpit-avoidance is `Ideal.subset_union_prime`, in the stronger form of @exr:kpit-avoidance. @thm:kpit-principal is `Ideal.height_le_one_of_isPrincipal_of_mem_minimalPrimes`, and @exr:kpit-nonzerodivisor is `Ideal.height_span_singleton_eq_one_of_mem_nonZeroDivisors`. @thm:kpit-height is `Ideal.height_le_card_of_mem_minimalPrimes_span_finset`, with `Ideal.height_le_spanFinrank` and `Ideal.height_le_spanRank` for the number of generators `Submodule.spanFinrank`. @cor:kpit-local-finite is `ringKrullDim_le_spanFinrank_maximalIdeal`, with `IsLocalRing.maximalIdeal_height_eq_ringKrullDim`. The case $i = n$ of @exr:kpit-converse-ideals is `Ideal.exists_spanRank_eq_and_height_eq`. @thm:kpit-polynomial is `Polynomial.ringKrullDim_of_isNoetherianRing`, and a principal ideal domain that is not a field has dimension $1$ by `IsPrincipalIdealRing.ringKrullDim_eq_one`. The inequality of @prop:kpit-fibre-dimension is `Ideal.height_le_height_add_of_liesOver`, and equality under going down is `Ideal.height_eq_height_add_of_liesOver_of_hasGoingDown`. @prop:kpit-ufd is `UniqueFactorizationMonoid.iff_forall_isPrincipal_of_height_eq_one`. We found no statement of @prop:kpit-height-dim for ideals in Mathlib.

## Other books

[@atiyahmacdonald1969] treats the theorem as part of the dimension theory of Noetherian local rings. [@eisenbud1995] has a chapter on the principal ideal theorem and systems of parameters. [@matsumura1986] has a chapter on dimension theory.
