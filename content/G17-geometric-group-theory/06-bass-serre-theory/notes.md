---
title: Notes
---

## History

Schreier proved that subgroups of free groups are free [@schreier1927], and Kurosh found the subgroups of free products [@kurosh1934]. Higman, Neumann and Neumann introduced the extensions that carry their initials, to embed groups in groups with a prescribed property [@higmanneumann1949]. The lemma of Britton comes from his work on the word problem [@britton1963]. Stallings proved his theorem on ends first for torsion-free groups [@stallings1968] and then in general [@stallings1971].

Serre gave a course on trees and amalgams at the Collège de France in 1968/69, and the book *Trees* grew out of it [@serre1980]. Sections 6.4 and 6.5 treat the general case. In the introduction of the French edition of 1977 Serre writes that its definitions and theorems in their final form, and the proofs, are due to Bass. The book also studies property FA. A later paper of Bass gives the theory with coverings of graphs of groups [@bass1993].

## Where it goes

Chapter 7 studies groups that contain no free group for another reason, the amenable groups. Chapter 8 has a property for unitary representations that implies property FA. G25 treats buildings, in which trees are the case of dimension $1$. N5 has the action of $SL(2, \mathbb{Z})$ on the upper half-plane, and the tree of Section 6.6 lies in it. G18 cuts $3$-manifolds along surfaces and gets splittings of their groups.

## Other books

Serre's book treats most of this chapter. Bridson and Haefliger treat amalgams and trees in [@bridsonhaefliger1999, Chapters II.12 and III.Γ], and Druţu and Kapovich prove the theorem of Stallings in [@drutukapovich2018, Chapter 20].

Mathlib has normal forms for amalgams as `Monoid.PushoutI.NormalWord` and for HNN extensions as `HNNExtension.NormalWord` [@mathlib2026]. Britton's lemma is `HNNExtension.ReducedWord.toList_eq_nil_of_mem_of_range`. We found no actions of groups on trees there.
