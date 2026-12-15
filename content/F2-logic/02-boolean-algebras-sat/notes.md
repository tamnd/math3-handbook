---
title: Notes
---

## History

G. Boole's *Laws of Thought* of 1854 treated logic as an algebra of classes, with 1 for the whole class and 0 for the empty class [@boole1854]. E. V. Huntington gave in 1904 several sets of independent postulates for this algebra, and proved for each that no postulate follows from the others [@huntington1904]. Associativity is not among the postulates of his first set (@exr:bool-huntington). M. H. Stone proved in 1936 that each Boolean algebra is isomorphic to an algebra of sets, with maximal ideals in the role of the points [@stone1936] (@exr:bool-stone-ideals).

In 1938 C. E. Shannon applied Boolean algebra to circuits of relays and switches, and used it to simplify and design circuits (@exr:bool-shannon) [@shannon1938]. W. V. Quine studied the problem of the shortest normal form in 1952, with prime implicants (@exr:bool-quine) [@quine1952].

M. Davis and H. Putnam gave their procedure for sets of clauses in 1960, as part of a method for first-order logic [@davis1960]. Its rule of variable elimination used too much memory, and in 1962 M. Davis, G. Logemann and D. Loveland replaced it by splitting [@davis1962]; the result is the DPLL algorithm of @sec:bool-dpll. S. Cook proved in 1971 that each problem that a nondeterministic machine decides in polynomial time reduces to SAT [@cook1971], and A. Haken proved in 1985 that the pigeonhole formulas have no short refutations by resolution [@haken1985].

## Where it goes

Chapter 3 gives a second method to show that a formula is a tautology: a derivation, which can be much shorter than a table. Chapter 4 proves that the two methods agree, and its proof of compactness uses an enumeration like the one in @lem:bool-ultrafilter-exists. Chapter 8 builds ultraproducts from the ultrafilters of a power set. F5 defines machines and the class NP, and proves Cook's theorem.

## Other books

S. Givant and P. Halmos, *Introduction to Boolean Algebras* [@givant2009], develops the theory of this chapter much further, with the topology of the Stone space. H. Enderton's *A Mathematical Introduction to Logic* [@enderton2001, Sections 1.5 and 1.6] treats complete sets of connectives and switching circuits.
