---
title: Notes
---

## History

A. Young introduced the arrays that carry his name in the first paper of his series on substitutional analysis [@young1901]. He used them to build elements of the group algebra of $S_n$, as A8 does in its chapter on tableaux. The hook lengths and their product came half a century later, in a paper of J. S. Frame, G. de B. Robinson and R. M. Thrall of 1954 [@frame1954]. They state the formula for the degree of an irreducible representation of $S_n$. The proof in A8 is a probabilistic one. The proof of this chapter goes through the reverse plane partitions and the bijection of A. P. Hillman and R. M. Grassl of 1976 [@hillmangrassl1976].

The involution of @sec:ptab-skew goes back to a paper of E. A. Bender and D. E. Knuth on plane partitions [@benderknuth1972]. The operators $U$ and $D$ are the subject of R. P. Stanley's paper of 1988 on differential posets [@stanley1988]. These are the posets in which a relation $DU - UD = r$ holds for a positive integer $r$, under some finiteness conditions. Young's lattice is his first example, with $r = 1$. He notes that G. Kreweras was the first to study this lattice for its own sake.

H. Naruse announced his formula in 2014. A. H. Morales, I. Pak and G. Panova gave two proofs, one with factorial Schur functions and one with the Hillman-Grassl correspondence [@moralespakpanova2018]. By their account the excited diagrams are due to T. Ikeda and Naruse. V. Kreiman, and A. Knutson, E. Miller and A. Yong, found them independently in a slightly different form.

## Where it goes

Chapter 4 defines the Schur functions by skew tableaux and proves with the involution that they are symmetric. Chapter 6 replaces the count of @cor:ptab-sum-squares by a bijection, and Chapter 12 counts skew tableaux whose entries form a ballot sequence. The relation $DU - UD = 1$ is the defining relation of the [[weyl-algebra|Weyl algebra]], so the finite sums of partitions with coefficients in a field are a module over that ring.

## Other books

[@stanley1999, Chapter 7] is the standard account of symmetric functions and tableaux. It has a large set of exercises with references. [@sagan2001, Chapter 3] proves the hook length formula and the correspondence of Chapter 6 with few prerequisites. [@pak2006] surveys bijective proofs for partitions, the kind of proof that @sec:ptab-hillman-grassl gives for fillings. Mathlib has the Young diagrams as `YoungDiagram`, with the conjugate as `YoungDiagram.transpose`, and the semistandard tableaux as `SemistandardYoungTableau` [@mathlib2026]. It has no hook length formula.
