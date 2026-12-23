---
title: Notes
---

## History

Lie worked with infinitesimal transformations and with groups near the neutral element [@lie1888]. Schreier studied abstract continuous groups and constructed the universal covering group [@schreier1925]. In the same year Weyl passed between a compact group and a complex one for the representations of the semisimple groups [@weyl1925]. Cartan's survey of 1930 treats Lie groups as global objects [@cartan1930]. Chevalley's book of 1946 has the correspondence for manifolds [@chevalley1946].

In 1936 Birkhoff showed that the quotient of the Heisenberg group by an infinite cyclic central subgroup is not isomorphic to a linear group [@birkhoff1936]. @exr:lcor-heisenberg-not-matrix proves this. @exr:lcor-solvable-subgroups is a part of Proposition 4.3 of an expository paper of Witte, which names a book of Hochschild for it [@witte2001]. The theorem of Ado is from the same years. We did not see his papers, and [@jacobson1962] has a proof.

## The physics

The group $SL(2, \mathbb{C})$ acts on the space of special relativity by part 5 of @thm:lcor-low-rank. The elements of $\mathbb{C}^2$ on which it acts are called spinors, and they change their sign after a full turn. C14 treats spin in quantum mechanics.

## Other books

[@lee2013, Chapters 19 to 21] uses the leaves of the distribution for @thm:lcor-subgroup. [@hall2015, Chapters 3 and 5] stays with groups of matrices. [@knapp2023, Chapter I] treats general Lie groups and coverings, and [@chevalley1946, Chapter IV] is the first account for manifolds.

Mathlib has covering maps in `Mathlib/Topology/Covering`, and the spin group of a quadratic form as `spinGroup` [@mathlib2026].
