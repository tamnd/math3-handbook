---
title: Notes
---

## History

Maurice Fréchet, in his thesis of 1906, studied limits in abstract sets: sets of functions, of curves or of points, with a distance or with a rule for limits of sequences [@frechet1906]. Felix Hausdorff in 1914 took the step to a space given by neighbourhoods [@hausdorff1914]. His axioms (A), (B) and (C) are those of @exr:tsp-hausdorff-axioms, and his axiom (D) separates two points by disjoint neighbourhoods. Chapter 6 studies that axiom.

Casimir Kuratowski in 1922 took the closure as the basic notion [@kuratowski1922a]. The paper is the first part of his thesis of 1920, and its setting is the sets of points of Euclidean space. He took four properties of the closure as axioms, those of @def:tsp-kuratowski, and derived the rest of the theory of closed and open sets from them. In the same paper he proved that closure and complement give at most fourteen sets, and gave a set of the line with fourteen, as in @thm:tsp-fourteen.

The half-open intervals as a basis appear in a short note of Robert Sorgenfrey from 1947 [@sorgenfrey1947]. He used the line $\mathbb{R}_{\ell}$ to show that the product of two paracompact spaces need not be paracompact. The square $\mathbb{R}_{\ell} \times \mathbb{R}_{\ell}$ fails a separation axiom of Chapter 6.

## Where it goes

Chapter 2 defines continuous maps by open sets, and Chapter 3 builds new spaces from old ones, as subspaces, products and quotients. Chapter 4 studies connected spaces, and Chapter 6 the axioms of separation, with $\mathbb{R}_{\ell}$ and $[0, \omega_1)$ as test cases. Chapter 8 replaces sequences by nets and filters, which find the closure in each space, unlike sequences in @prop:tsp-cocountable-sequences.

## Other books

[@munkres2000, Chapter 2] treats bases, subbases, the order topology and closure in the same order as this chapter, with many exercises. Mathlib defines a space by the class `TopologicalSpace`, with `IsOpen`, `IsClosed`, `closure`, `interior`, `frontier`, `nhds`, `TopologicalSpace.IsTopologicalBasis` and `TopologicalSpace.generateFrom` [@mathlib2026].
