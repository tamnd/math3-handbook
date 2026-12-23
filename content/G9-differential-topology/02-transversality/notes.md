---
title: Notes
---

## History

Whitney's paper of 1936 [@whitney1936] made embeddings and approximation by smooth maps into tools for all manifolds. Thom's paper of 1954 [@thom1954] uses maps transverse to a submanifold to study which homology classes are represented by submanifolds, and to compute cobordism groups. This is why the theorem of @sec:trnv-theorem often carries his name. Pontryagin had used preimages of regular values in homotopy theory before, and his book [@pontryagin1959] is an account of this method. Chapter 8 comes back to both.

Whitney's paper of 1955 [@whitney1955] treats maps of the plane into the plane and finds the folds and the cusps. Thom's paper of 1956 [@thom1956] looks at the singularities of maps in all dimensions by means of jets.

## Where it goes

Chapter 3 counts the points of transverse intersections modulo 2, and Chapter 4 counts them with signs. Chapter 5 proves the uniqueness of the tubes of @lem:trnv-compact-tube. Chapter 6 starts from the functions of @cor:trnv-generic. Chapter 9 needs @prop:trnv-discs in its relative form. Chapters 8 and 9 use @prop:trnv-complement for fundamental groups. This chapter also proves what G4 stated without a proof in @prop:pou-approximation.

In N10 the word generic will have the same meaning for dynamical systems: a property that holds on a residual set of systems.

Mathlib [@mathlib2026] has the case of equal dimensions of Sard's theorem, partitions of unity, submersions at a point as `Manifold.IsSubmersionAt`, and the approximation of @lem:trnv-euclidean as `Continuous.exists_contMDiff_approx_and_eqOn`. It has no transversality of maps to a submanifold and no manifold of jets.

## Other books

Guillemin and Pollack [@guillemin1974, Chapters 1 and 2] work with submanifolds of $\mathbb{R}^K$ and many pictures. Hirsch [@hirsch1976, Chapters 2 and 3] proves the density theorems for noncompact manifolds. Lee [@lee2013, Chapter 6] has the approximation and homotopy theorems with full proofs. Kosinski [@kosinski1993, Chapter IV] prepares handles and surgery. Golubitsky and Guillemin [@golubitsky1973] go from jets to stable maps and the preparation theorem.
