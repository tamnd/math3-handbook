---
title: Notes
---

## History

Giulio Ascoli in 1884 and Cesare Arzelà in 1895 studied families of curves on an interval, and found the condition that became equicontinuity [@ascoli1884; @arzela1895]. Their theorem was a statement on sequences, and the topologies of this chapter came later. René Baire's thesis of 1899 studied the pointwise limits of continuous functions [@baire1899], the first hint that pointwise convergence needs more than sequences.

Ralph Fox introduced the compact-open topology in a short paper of 1945 [@fox1945]. He asked for a topology on a space of maps in which homotopies are the same as paths, as in @prop:fsp-homotopy-paths. The compact-open topology works for a locally compact domain, and Witold Hurewicz had asked him about other domains. Fox showed that for a separable metric domain no topology works unless the domain is locally compact. Richard Arens studied the same topology in 1946 under the name $k$-topology [@arens1946]. He proved that for a locally compact space it is the coarsest topology for which evaluation is continuous (@exr:fsp-arens-paper). The word "curry" comes from the logician Haskell Curry, who used maps of one variable at a time in combinatory logic.

## Where it goes

G5 builds the fundamental group from homotopy classes of loops, and @prop:fsp-homotopy-paths lets it read a homotopy of loops as a path in a space of loops. The exponential law fails for some spaces that are not locally compact. So algebraic topology often works with compactly generated spaces, for which a modified product and a modified compact-open topology make the law hold for all spaces. N7 uses $C(K)$ with the sup norm as the first example of a Banach space, and the Ascoli theorem gives its compact sets and the compact operators of integral equations. F6 reads the exponential law $C(X \times Y, Z) \cong C(X, C(Y, Z))$ as an adjunction, and a category in which this law holds for all objects is cartesian closed.

## Other books

Munkres treats pointwise and compact convergence, the compact-open topology and the Ascoli theorem in Sections 45 to 47 of Chapter 7 [@munkres2000]. Engelking treats the topology of pointwise convergence in Section 2.6 and the compact-open topology in Section 3.4, with the exponential law and Ascoli's theorem [@engelking1989]. In Mathlib the type `C(X, Y)` has the compact-open topology `ContinuousMap.compactOpen`, and for a metric target the topology of compact convergence is `ContinuousMap.compactConvergenceUniformSpace` [@mathlib2026]. Evaluation is `continuous_eval`, the two halves of the exponential law are `ContinuousMap.curry` and `ContinuousMap.uncurry`, and `Homeomorph.curry` is the homeomorphism of the law when $X$ and $Y$ are both locally compact. Homotopies are `ContinuousMap.Homotopy`, and the theorem of Section 5 appears as `ArzelaAscoli.isCompact_closure_of_isClosedEmbedding` and `BoundedContinuousFunction.arzela_ascoli`.
