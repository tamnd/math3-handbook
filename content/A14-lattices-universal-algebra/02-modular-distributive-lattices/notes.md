---
title: Notes
---

## History

Dedekind studied the lattice that three modules generate in a paper of 1900 [@dedekind1900]. Burris and Sankappanavar name the criterion of @sec:mdi-dedekind after him [@burrissankappanavar1981, Theorem I.3.5]. They also describe the free modular lattice on three generators, with its $28$ elements, as his [@burrissankappanavar1981, Recent Developments and Open Problems, Section 3]. They name the criterion of @sec:mdi-birkhoff-criterion after Birkhoff [@burrissankappanavar1981, Theorem I.3.6].

Stone writes that Birkhoff discovered and published the representation of each distributive lattice by sets in 1933 [@stone1938, pp. 1-2]. His footnote there cites Theorem 25.2 of Birkhoff's paper [@birkhoff1933]. Stone also writes that his first proof of the prime ideal theorem is due to Birkhoff in its main lines [@stone1938, Theorem 6]. His footnote there cites Theorem 21.1 of the same paper. We did not open Birkhoff's paper, and we give its theorem numbers as Stone cites them. In a footnote Stone also says that the name "distributive lattice" comes from MacNeille, while Birkhoff and Ore used other names. Stone's paper proves the prime ideal theorem and the representation in the form of @sec:mdi-prime-ideals and @sec:mdi-representation [@stone1938, Theorems 6 and 13]. Then it adds a topology on the set of the prime ideals. Stanley calls the finite form, @prop:mdi-finite-birkhoff, the structure theorem of Birkhoff [@stanley1972, p. 198].

We did not open Whitman's paper of 1941. We read it through the review by G. Köthe in the Jahrbuch über die Fortschritte der Mathematik, as zbMATH Open shows it. The recursive rule and the shortest terms of @sec:mdi-next follow that review [@whitman1941].

The ninth Dedekind number was found in 2023 by two independent computations [@jakel2023; @vanhirtum2023].

## Where it goes

Chapter 3 studies Boolean algebras, the complemented distributive lattices of @exr:mdi-boolean. Chapter 4 gives the set $\operatorname{PF}(L)$ of @thm:mdi-representation a topology and an order, and it recovers $L$ from them with @thm:mdi-prime-ideal. Chapter 5 uses @prop:mdi-cancellation to show that the lattice of a lattice-ordered group is distributive. Chapter 9 uses @thm:mdi-birkhoff-criterion and the lattices $N_5$ and $M_3$ to find the varieties of lattices that lie directly above the variety of distributive lattices. Chapter 12 returns to monotone Boolean functions in Post's lattice.

Outside this volume, the volume on posets, lattices and matroids (D13) treats modular, semimodular and distributive lattices of finite length with the tools of combinatorics. It proves the finite representation as a theorem of its own.

## Other books

Burris and Sankappanavar prove the criteria of Dedekind and Birkhoff in Section I.3. Their exercises there ask for the finite representation and for the modular lattices of normal subgroups, ideals and submodules [@burrissankappanavar1981, Section I.3 and its exercises]. In Mathlib the classes are `IsModularLattice` and `DistribLattice`, and the finite representation is `exists_birkhoff_representation` [@mathlib2026].
