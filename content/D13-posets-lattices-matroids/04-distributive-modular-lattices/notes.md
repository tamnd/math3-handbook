---
title: Notes
---

## History

R. Dedekind was the first to state the modular law [@eommodular2026]. For two submodules of a module, the sum and the intersection are again submodules, and they obey the law of @sec:dml-modular but not always the distributive law. In 1900 he published a paper on the lattice that three modules generate [@dedekind1900], the lattice with 28 elements of @sec:dml-free. The title of the paper has the word *Dualgruppe* for a lattice. The textbook of S. Burris and H. P. Sankappanavar gives the criterion of @thm:dml-pentagon his name [@burrissankappanavar1981, Theorem I.3.5].

The subject grew in the 1930s, mostly through the work of G. Birkhoff and O. Ore. The criterion of @thm:dml-diamond has the name of Birkhoff [@burrissankappanavar1981, Theorem I.3.6]. In 1935 he linked lattices with abstract linear dependence [@birkhoff1935], the subject of Chapters 8 and 9 of this volume. His book *Lattice Theory* appeared in 1940. The theorem on decompositions, @thm:dml-kurosh-ore, has the names of A. G. Kurosh and Ore.

R. P. Dilworth proved in 1954 that in a finite modular lattice, for each $k$, as many elements cover exactly $k$ elements as are covered by exactly $k$ elements [@dilworth1954]. The case $k = 1$ is @exr:dml-dilworth.

## Where it goes

Chapter 5 proves Birkhoff's theorem: each finite distributive lattice is the lattice of the down-sets of the poset of its join-irreducible elements. Chapter 6 computes the Möbius functions of lattices, with the theorems of Weisner and Crapo. Chapter 8 defines matroids, and Chapter 9 shows that their lattices of flats are exactly the finite semimodular lattices that are atomistic. The partition lattice $\Pi_n$ and the subspaces of $\mathbb{F}_q^n$ are the main examples there.

The volume A14 treats lattices as algebras: congruences, varieties, free lattices and the dualities of Stone and Priestley for infinite distributive lattices.

## Other books

[@burrissankappanavar1981] is free to read on the page of its first author. Its Chapter I is a short course on lattices, with the criteria of @thm:dml-pentagon and @thm:dml-diamond. The book writes $M_5$ for the diamond $M_3$. [@gratzer2011] is a large book on lattice theory. Its Chapter 2 treats distributive lattices, and its Chapter 5 modular and semimodular lattices. [@daveypriestley2002, Chapter 4] treats modular, distributive and Boolean lattices. [@stanley2012, Chapter 3] treats lattices from the side of counting, with the semimodular and the distributive lattices that Chapters 5, 6 and 9 of this volume use.

In Mathlib [@mathlib2026], `DistribLattice` and `IsModularLattice` are the two laws of this chapter. The class `IsUpperModularLattice` is the condition on covers of @def:dml-semimodular, and `infIccOrderIsoIccSup` is the isomorphism of @thm:dml-transposition. The criteria with $N_5$ and $M_3$ and the rank inequality are not in Mathlib at the commit that this edition uses.
