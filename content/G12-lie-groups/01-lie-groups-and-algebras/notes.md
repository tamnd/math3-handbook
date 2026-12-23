---
title: Notes
---

## History

Lie studied groups of transformations near the identity, through their infinitesimal transformations [@lie1888]. Killing began the classification of the simple Lie algebras over $\mathbb{C}$ in the same year [@killing1888]. The groups $GL(n)$, $SL(n)$, $O(n)$ and $Sp(2n)$ have the name of classical groups from the title of Weyl's book [@weyl1939]. Chevalley's book [@chevalley1946] treats a Lie group as a manifold as a whole, and so questions about components and centers have their place there. Hawkins describes the early years [@hawkins2000].

Schur found the largest commutative algebras of matrices in 1905 [@schur1905b]. The short proof of @exr:gliea-schur-commuting is due to Mirzakhani [@mirzakhani1998]. Bianchi listed the Lie algebras of dimension 3 in nine types, because he looked for the spaces of dimension 3 with a group of motions [@bianchi1898].

## Where it goes

Chapter 2 finds the product near $e$ from the bracket. Chapter 3 treats subgroups and subalgebras, and Chapter 4 the groups with a given Lie algebra. The circle $S^1$ and the sphere $S^3$ are Lie groups, and so is the set $S^0$ of two points. These are the only spheres with this property. An exercise of Chapter 5 proves it. Chapter 10 uses compact real forms.

## Other books

[@hall2015, Chapters 1 and 3] has the classical groups and their Lie algebras for groups of matrices. [@lee2013, Chapters 7 and 8] treats general Lie groups. [@knapp2023, Chapter I] has semidirect products and real forms. [@broeckertomdieck1985, Sections I.1 to I.3] is a short start that aims at compact groups.

Mathlib has the bracket of the left-invariant fields as `GroupLieAlgebra.bracket_def` [@mathlib2026]. For topological groups it has `Subgroup.isOpen_of_mem_nhds`: a subgroup that is a neighborhood of one of its points is open. Semidirect sums of Lie algebras are in the file `Algebra/Lie/SemiDirect.lean`.
