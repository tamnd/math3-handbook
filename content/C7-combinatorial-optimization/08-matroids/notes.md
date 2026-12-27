---
title: Notes
---

## History

Whitney introduced matroids in 1935 [@whitney1935]. His examples were the columns of a matrix and the edges of a graph, and he gave the axioms for independent sets, bases, circuits and the rank. Rado proved his theorem on independent representatives in 1942 [@rado1942]. In 1961 Tutte and Nash-Williams found the theorem on disjoint spanning trees, independently and in the same volume of a journal [@tutte1961a; @nashwilliams1961]. The formula for the number of forests followed in 1964 [@nashwilliams1964].

Edmonds saw that these results belong together. His paper of 1970 studies polyhedra with submodular right sides and the intersection of two of them. We cite the reprint of 2003 [@edmonds1970]. In 1971 he described the matroid polytope and the greedy algorithm [@edmonds1971], and a paper of 1979 is about the intersection of two matroids [@edmonds1979]. Lawler gave algorithms for largest and for heaviest common independent sets in 1975 [@lawler1975]. The splitting of the weights is from Frank's paper of 1981 [@frank1981].

The game in @exr:mati-shannon is named after Shannon. Lehman decided in 1964 who wins it, and he did it for matroids [@lehman1964]. Lovász studied matroid parity in 1980 [@lovasz1980].

## Where it goes

Chapter 9 of this volume studies all functions with the third property of @thm:mati-rank-axioms. The rank function is one case, and the theorem on two matroids becomes a theorem on two submodular functions. The structure of matroids is a subject of D13. For example, it asks which matroids come from graphs or from vectors over a given field.

## Other books

[@schrijver2003, Chapters 39 to 42] covers matroids, their intersection and their union, and Chapter 51 is about packing and covering with trees and forests. [@kortevygen2018, Chapter 13] has the same results in a shorter form, with the algorithms. The standard book on matroids themselves is [@oxley2011]. Its Chapters 1 to 3 cover rank, circuits, duality and minors, and Chapter 11 has the theorems on intersection and union.

Mathlib has matroids on finite and infinite sets as `Matroid` [@mathlib2026]. It has the exchange of bases as `Matroid.IsBase.exchange`, the rank of a set as `Matroid.eRk`, the circuit of @lem:mati-unique-circuit as `Matroid.fundCircuit`, and duals and contractions as `Matroid.dual` and `Matroid.contract`. It does not have the theorems on the intersection and the union of matroids, as far as we found.
