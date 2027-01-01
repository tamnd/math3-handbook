---
title: Notes
---

## History

Borsuk defined the absolute retracts and the absolute neighbourhood retracts for compact metric spaces in 1932. He proved that polyhedra are ANRs and that ANRs are locally contractible [@borsuk1932]. Kuratowski embedded each metric space isometrically in a space of bounded functions in 1935 [@kuratowski1935], and Wojdysławski used such embeddings for retracts in 1939 [@wojdyslawski1939]. Dugundji proved his extension theorem in 1951 for maps into locally convex spaces [@dugundji1951]. In the same year Hanner proved that local ANRs are ANRs [@hanner1951]. Borsuk's book of 1967 [@borsuk1967] and Hu's book of 1965 [@hu1965] collect the theory. West proved in 1977 that each compact ANR has the homotopy type of a finite CW complex, which settled a question of Borsuk [@west1977]. Higman studied unrestricted free products of groups in 1952 [@higman1952a], and Cannon and Conner described the group of the Hawaiian earring by infinite words in 2000 [@cannonconner2000].

## Where it goes

The chapter on the Hilbert cube proves that $X \times Q$ is homeomorphic to $Q$ for each compact AR $X$, and it characterizes $Q$ among the compact ARs by Toruńczyk's theorem. The chapter on covering dimension shows that a space has covering dimension at most $n$ exactly when each map of a closed set into $S^n$ extends. So the question of @sec:anrs-opening for the target $S^n$ measures dimension.

In Mathlib [@mathlib2026], the file `Mathlib/Topology/TietzeExtension.lean` has the class `TietzeExtension` of the spaces $Y$ such that maps from closed sets of normal spaces into $Y$ extend. A comment there says that absolute retracts are not yet defined. The file `Mathlib/Topology/Homotopy/LocallyContractible.lean` defines `LocallyContractibleSpace` as in @prop:anrs-locally-contractible. The ties of this chapter are `ContinuousMap`, `ContractibleSpace`, `Path.Homotopy` and `FundamentalGroup`.

## Other books

Hu [@hu1965] and Borsuk [@borsuk1967] are the classical books on retracts. Sakai [@sakai2020] is a recent account of infinite-dimensional manifolds, and it proves West's theorem on the homotopy type of compact ANRs with Hilbert cube manifolds. Hatcher [@hatcher2002] works with CW complexes in place of ANRs.
