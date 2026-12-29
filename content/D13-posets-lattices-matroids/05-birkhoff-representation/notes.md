---
title: Notes
---

## History

The notes of [@stanley2012, Chapter 3] say that G. Birkhoff proved the theorem of @sec:brk-theorem, as Theorem 17.3 of his paper of 1933 on the combination of subalgebras [@birkhoff1933]. The same notes name later forms of the theorem for infinite distributive lattices, by M. H. Stone and by H. A. Priestley. They also say that Stanley first stated the link between the chains of $J(P)$ and the order-preserving maps of $P$, in his thesis of 1971. The zeta polynomial is also due to him.

The equality of @thm:brk-dimension goes back to R. P. Dilworth, as an application of his theorem on chains [@dilworth1950, Theorem 1.2]. Let $k$ be the largest number of elements that cover one element of a finite distributive lattice $L$. He proved that $L$ is a sublattice of a product of $k$ chains, and that $k$ is the smallest number with this property. For $L = J(P)$ this $k$ is $w(P)$. Indeed, the down-sets that cover $D$ add one minimal element of $P \setminus D$, and these minimal elements form an antichain. Conversely, for an antichain $A$, the elements of $A$ are minimal in $P \setminus D$ for $D = \mathord{\downarrow} A \setminus A$.

The title of a paper of C. Blair from 1984 says that every finite distributive lattice is a set of stable matchings [@blair1984]. We did not use the paper itself, and the construction in @exr:brk-blair is ours.

@sec:brk-dedekind lists the known values of $D(n)$ with their years and sources.

## Where it goes

Chapter 6 computes the Möbius functions of lattices. For a distributive lattice the answer follows from @thm:brk-birkhoff and @exr:brk-interval: the interval $[x, y]$ is a lattice $J(Q)$, and its Möbius function is $0$ unless $Q$ is an antichain. Chapter 6 also explains the values of $\Omega(P, m)$ at negative $m$, which @exr:brk-zeta-chains meets for the zigzag. The volume A14 treats the forms of the theorem for infinite distributive lattices.

## Other books

[@stanley2012, Sections 3.4 and 3.12] treats the theorem and the zeta polynomial, with the same notation $J(P)$.

In Mathlib [@mathlib2026], `LowerSet` is the type of the down-sets of an order, and `LowerSet.completelyDistribLattice` makes it a distributive lattice. The isomorphism of @thm:brk-birkhoff is `OrderIso.lowerSetSupIrred`, and `LatticeHom.birkhoffFinset` embeds a finite distributive lattice into a lattice of finite sets. Mathlib has no zeta polynomial, no order dimension and no stable matchings at the commit that this edition uses.
