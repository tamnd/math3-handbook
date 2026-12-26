---
title: Notes
---

## History

Mac Lane spoke for the study of enriched categories in lectures in 1963, which appeared in 1965. Linton and Kelly made early attempts, Bénabou went further, and in 1966 Eilenberg and Kelly published a long article with the basic notions and the change of base [@eilenbergkelly1966]. This is the account that Kelly gives in the introduction of his book [@kelly1982].

Lawvere wrote in 2002 that he saw the analogy between the triangle inequality and composition in 1967, during a lecture of Swan. His paper of 1973 has the metric spaces as enriched categories and completeness by adjoint pairs [@lawvere1973].

Weighted limits were found independently by Street, by Auderset, and by Borceux and Kelly [@kelly1982]. Kelly's book calls them "indexed limits".

## Where it goes

Chapter 8 writes the object of transformations as an end. Its Section 8.6 has the proof for sets that belongs to @sec:enrc-cauchy. The later volumes on simplicial sets and on derived categories use categories enriched over simplicial sets and over complexes.

## Mathlib

Mathlib [@mathlib2026] has enriched categories over a monoidal category as `EnrichedCategory`, functors as `EnrichedFunctor`, the change of base as `TransportEnrichment`, the underlying category as `ForgetEnrichment`, and closed categories as `MonoidalClosed`. A category that already has morphisms and is enriched as well is an `EnrichedOrdinaryCategory`. Weighted limits are there for ordinary categories only, as `HasWeightedLimit`.

## Other books

[@kelly1982, Chapters 1 to 3] is the standard account. [@riehl2016] has the case of sets with many examples. [@lawvere1973] is short and can be read after this chapter.
