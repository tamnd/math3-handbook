---
title: Summary
---

- A formalization (@def:fla-formalization) holds definitions, formal statements and proofs that the checker accepts. The checker finds wrong proofs, but only a human reader finds a wrong definition or a wrong statement, so each formal statement stands next to the statement of A1 that it formalizes.
- Plan first: list the statements, draw the graph of which proof uses which statement, and choose what to build and what to take from Mathlib. A missing hypothesis such as `[FiniteDimensional K V]` makes a statement false, and a `sorry` lets you check a statement before its proof.
- An own structure `LinMap` (@def:fla-linmap) holds a function and the two laws. It is equivalent to `V →ₗ[K] W` of Mathlib by an `Equiv` whose proofs are `rfl`.
- The kernel and the image (@def:fla-kernel, @def:fla-image) are subspaces (@thm:fla-kernel-image-subspaces), and they agree with `LinearMap.ker` and `LinearMap.range`. A map is injective exactly when its kernel is zero (@thm:fla-kernel-injective).
- A `Matrix` is a function of two indices, and `#eval` computes with small matrices. Each linear map of `Fin n → K` to `Fin m → K` is a matrix times a vector (@thm:fla-matrix-of-map), and the matrix of a composition is the product.
- The dimension theory of A1, Chapter 5 comes from Mathlib: `Module.finrank`, bases, and complements of subspaces. `finrank` is `0` for a space of infinite dimension.
- The rank-nullity theorem (@thm:fla-rank-nullity) has a proof that follows A1, with a complement of the kernel, and a proof of five lines with a quotient. It uses only the axioms `propext`, `Classical.choice` and `Quot.sound`.
- The corollaries follow in few lines: an operator of a space of finite dimension is injective exactly when it is surjective (@cor:fla-injective-iff-surjective), and two spaces are isomorphic exactly when they have the same dimension (@thm:fla-isomorphic-iff-dimension).
