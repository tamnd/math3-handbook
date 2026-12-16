---
title: Notes
---

## History

The Möbius band is older than general topology. Johann Benedict Listing described a band with one side in a paper of 1862 on the census of spatial complexes [@listing1862]. August Ferdinand Möbius described the same surface in a paper of 1865 on the volume of polyhedra [@mobius1865]. Both found it by gluing the ends of a strip with a half turn, the gluing of @fig:spq-gluing-words (d).

Products of infinitely many spaces came later. In 1930 Andrey Tychonoff took the product of any family of copies of the closed interval $[0, 1]$. He gave it the topology in which a basic open set restricts finitely many coordinates, and proved that such a product is compact [@tychonoff1930]. He used these cubes to show that each completely regular space embeds in a compact space. This is the product topology of @def:spq-product, and @exr:spq-tychonoff shows why the box topology would not serve. Chapter 9 proves his theorem for any product of compact spaces.

## Where it goes

Chapters 4 and 5 ask which properties pass to subspaces, products and quotients. Connectedness passes to products and quotients, and compactness to closed subspaces, products and quotients. The Hausdorff property passes to subspaces and products but not to quotients, as the line with two origins shows. Chapter 6 compares these properties for the Sorgenfrey plane, a product of two Sorgenfrey lines. Chapter 7 embeds spaces in cubes $[0, 1]^S$, as Tychonoff did, and Chapter 9 proves that the cubes are compact. Chapter 10 decides which products of metric spaces are metrizable.

## Other books

[@munkres2000, Chapters 2 and 3] treats the subspace, product, box and quotient topologies at the level of this chapter, with many examples of quotient maps and topological groups. Mathlib gives a subtype the subspace topology, `instTopologicalSpaceSubtype`, and a product type `∀ i, X i` the product topology, with `continuous_pi_iff` for its universal property and `isOpenMap_eval` for the projections. A quotient `Quot r` or `Quotient s` has the quotient topology, with `continuous_quot_mk`, and quotient maps are `Topology.IsQuotientMap`. Topological groups are `IsTopologicalGroup`, and the orbit space of an action is `MulAction.orbitRel.Quotient` [@mathlib2026].
