---
title: Notes
---

## History

N3 tells how the covering property of closed bounded intervals grew out of the work of Heine and Borel. Maurice Fréchet coined the word compact in his thesis of 1906, for the property that each infinite subset has a limit point [@frechet1906], which is limit point compactness in the language of @sec:tcpt-variants. For metric spaces this property agrees with the cover form, so the two meanings lived side by side for some years.

Paul Alexandroff and Paul Urysohn wrote a paper on the theory of topological spaces in 1924 [@alexandroffurysohn1924]. In it they called a space bicompact when each open cover has a finite subcover. This is our compactness, and @exr:tcpt-bicompact compares it with Fréchet's form. The word bicompact lasted for decades, mainly in Russian texts, and the plain word compact took over its meaning later. In the same volume of the Mathematische Annalen, Alexandroff studied the metrization of locally compact spaces [@alexandroff1924]. The one-point compactification carries his name after this paper, and it is often called the Alexandroff compactification.

Felix Hausdorff put the separation property of @def:tcpt-hausdorff among his axioms for a space in 1914 [@hausdorff1914]. So the spaces that carry his name were, for him, all spaces.

## Where it goes

Chapter 6 shows that each compact Hausdorff space is normal, and Chapter 7 builds continuous functions on it with the Urysohn lemma. Chapter 8 tests compactness by nets and by ultrafilters, and Chapter 9 proves that each product of compact spaces is compact. Proper maps return in G4, where they are the maps of manifolds that behave well at infinity, and the one-point compactification of the plane is the Riemann sphere of N5.

## Other books

[@munkres2000, Chapter 3] treats compact spaces, limit point compactness and local compactness with the one-point compactification. [@engelking1989, Chapter 3] treats compact spaces in depth, with proper maps under the name perfect maps, and countable compactness. In Mathlib a compact space is `CompactSpace` and a compact set is `IsCompact`, with the cover form `isCompact_iff_finite_subcover` and the closed set form `isCompact_iff_finite_subfamily_closed`. Hausdorff spaces are `T2Space`. The facts of @sec:tcpt-hausdorff are `IsClosed.isCompact`, `IsCompact.isClosed`, `IsCompact.image` and `Continuous.homeoOfEquivCompactToT2`, and finite products use `IsCompact.prod`. Mathlib has `SeqCompactSpace` and `LocallyCompactSpace`, and the one-point compactification is `OnePoint`. Its proper maps are `IsProperMap`. Mathlib defines them as continuous maps that stay closed after a product with each space, and `isProperMap_iff_isClosedMap_and_compact_fibers` and `isProperMap_iff_isCompact_preimage` connect this with our definition [@mathlib2026].
