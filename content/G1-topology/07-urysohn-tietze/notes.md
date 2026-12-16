---
title: Notes
---

## History

Pavel Urysohn proved his lemma in a long memoir on the power of connected sets [@urysohn1925]. He drowned in August 1924, at the age of 26, while swimming off the coast of Brittany, and the memoir appeared in 1925, after his death. He used the lemma to show that a connected normal space with two points has at least $\mathfrak{c}$ points, as in @exr:ury-urysohn-paper. He also gave a countable connected Hausdorff space to show that the Hausdorff property cannot take the place of normality. The lemma also carries his metrization theorem of Chapter 10.

Heinrich Tietze proved the extension theorem for closed sets of metric spaces in 1915 [@tietze1915]. Brouwer and Lebesgue had proved special cases in Euclidean space. Urysohn's lemma made the proof work in normal spaces, and @exr:ury-tietze-normal shows that the theorem needs normality. Andrey Tychonoff named the completely regular spaces in 1930 and embedded them in products of intervals [@tychonoff1930], the content of @thm:ury-cube-embedding. Edwin Hewitt answered one of Urysohn's questions in 1946 with a regular space on which each continuous real function is constant [@hewitt1946], and so showed that regular spaces need not be completely regular.

## Where it goes

Chapter 9 proves that the cube $[0, 1]^J$ is compact, so the completely regular spaces are the subspaces of compact Hausdorff spaces, and it builds the Stone-Čech compactification from the map $e$ of @thm:ury-cube-embedding. Chapter 10 embeds a regular second countable space in the Hilbert cube and so proves the Urysohn metrization theorem, and it extends partitions of unity to infinite covers on paracompact spaces. In G4, partitions of unity glue local objects on manifolds, such as metrics and integrals, and the embedding of @thm:ury-manifold-embedding becomes the Whitney embedding theorem. In N6, the Urysohn lemma on a locally compact Hausdorff space gives the functions that the Riesz representation theorem needs to build a measure from a positive linear functional.

## Other books

[@munkres2000, Chapter 4] treats the Urysohn lemma, the Tietze theorem, partitions of unity and the embedding of compact manifolds, and Chapter 5 treats completely regular spaces. [@engelking1989, Chapters 1 and 2] gives the lemma, the theorem and Tychonoff spaces with their embedding in cubes. [@steen1978] has Hewitt's space and many other regular spaces that are not completely regular. In Mathlib the Urysohn lemma is `exists_continuous_zero_one_of_isClosed`, the Tietze theorem is `ContinuousMap.exists_restrict_eq` with the class `TietzeExtension`, and completely regular spaces are `CompletelyRegularSpace` and, with $T_1$, `T35Space` [@mathlib2026]. The support of a function is `tsupport`, finite and locally finite partitions of unity are `PartitionOfUnity`, and their existence for a cover of a closed set of a normal paracompact space is `PartitionOfUnity.exists_isSubordinate`. Mathlib builds manifolds on `ChartedSpace`, and its smooth form of @thm:ury-manifold-embedding is `exists_embedding_euclidean_of_compact`.
