---
title: Notes
---

## History

Alexandroff defined the nerve of a finite cover in 1928, and he used nerves to approximate a compact metric space by polyhedra [@alexandroff1928]. Dieudonné defined the paracompact spaces in 1944 and proved that a paracompact Hausdorff space is normal [@dieudonne1944]. A. H. Stone proved in 1948 that each metric space is paracompact, and that a Hausdorff space is paracompact exactly when each open cover has an open star refinement [@stone1948para]. Michael gave the conditions of Section 2.3 in 1953 [@michael1953], and the selection theorem of Section 2.8 in 1956 [@michael1956]. Dowker studied countably paracompact spaces in 1951 and proved the theorem of @exr:pcpt-dowker [@dowker1951, Theorem 4].

## Where it goes

Chapter 4 defines the covering dimension by the order of finite open covers. For a paracompact space it uses locally finite refinements and shrinkings to pass to all open covers. Chapter 7 approximates a map of a compactum by a map through the nerve of a fine cover, and so embeds the compactum in a Euclidean space. Chapter 8 builds Čech cohomology from the nerves of finite covers. Chapter 9 uses infinite nerves with the metric topology of Section 2.6.

In Mathlib [@mathlib2026], the file `Mathlib/Topology/Compactness/Paracompact.lean` defines `ParacompactSpace` with no Hausdorff condition, as G1 does. It proves that a compact space is paracompact (`paracompact_of_compact`), that a closed subspace is paracompact (`Topology.IsClosedEmbedding.paracompactSpace`), that the product with a compact space is paracompact, and a form of Dieudonné's theorem for $R_1$ spaces (`NormalSpace.of_paracompactSpace_r1Space`). The file `Mathlib/Topology/PartitionOfUnity.lean` gives `PartitionOfUnity`, `BumpCovering` and `PartitionOfUnity.exists_isSubordinate`.

## Other books

Engelking [@engelking1989, Chapter 5] proves the theorems of Michael and Stone, with many more conditions, and treats countable paracompactness. Munkres [@munkres2000, Section 41] gives Michael's theorem and partitions of unity at the level of a first course. Hatcher [@hatcher2002, Section 4.G] uses nerves and partitions of unity to prove that a paracompact Hausdorff space is homotopy equivalent to the nerve of an open cover whose finite intersections are empty or contractible.
