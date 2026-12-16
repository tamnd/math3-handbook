---
title: Notes
---

## History

Pavel Urysohn proved in 1924 that a normal space with a countable basis embeds in the Hilbert cube, and the paper appeared in 1925, after his death [@urysohn1925a]. Andrey Tychonoff remarked in 1926 that a regular space with a countable basis is normal, so regularity is enough [@tychonoff1926]. Jean Dieudonné defined the paracompact spaces in 1944 and proved that paracompact Hausdorff spaces are normal [@dieudonne1944]. A. H. Stone proved in 1948 that each metric space is paracompact [@stone1948para]. His proof was long, and Mary Ellen Rudin gave the short proof of Section 4 in a note of one page in 1969 [@rudin1969].

Three mathematicians solved the general metrization problem in a short period. Jun-iti Nagata in 1950 [@nagata1950] and Yuri Smirnov in 1951 [@smirnov1951dokl] each proved the theorem with σ-locally finite bases, and R. H. Bing proved his theorem with σ-discrete bases in 1951 [@bing1951]. Bing's paper also defined the collectionwise normal spaces of @exr:metz-bing-paper. Smirnov proved the local theorem in a survey of the metrization problem in 1951 [@smirnov1951].

## Where it goes

The metric of @thm:metz-countable-product makes $\mathbb{N}^{\mathbb{N}}$ a complete metric space, the Baire space of descriptive set theory, and Chapter 11 studies complete metrics. In G4 Manifolds a manifold is metrizable by @exr:metz-manifold, and partitions of unity on paracompact spaces glue local constructions on a manifold into global ones, such as a Riemannian metric. The long line shows that second countability in the definition of a manifold is not a formality. In functional analysis, the weak topology of an infinite-dimensional Banach space is not metrizable. On the unit ball of the dual of a separable space the weak-$*$ topology is metrizable, by an embedding of the kind used in Section 2.

## Other books

[@munkres2000, Chapters 4 and 6] proves the Urysohn metrization theorem, the Nagata-Smirnov theorem, Stone's theorem and the Smirnov theorem, with the same definitions of regular and paracompact spaces as here. [@engelking1989, Sections 4.4 and 5.1] has the metrization theorems of this chapter, with full proofs, and the theory of paracompact spaces; there a paracompact space is Hausdorff by definition. In Mathlib a metrizable space is `TopologicalSpace.MetrizableSpace`, the Urysohn metrization theorem is `TopologicalSpace.metrizableSpace_of_t3_secondCountable`, which embeds the space in a space of bounded sequences, and paracompactness is `ParacompactSpace` [@mathlib2026]. Stone's theorem is the instance `Metric.instParacompactSpace`, local finiteness is `LocallyFinite`, and @lem:metz-closure-union is `LocallyFinite.closure_iUnion`.
