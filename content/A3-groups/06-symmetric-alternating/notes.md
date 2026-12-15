---
title: Notes
---

## History

The simplicity of the alternating group goes back to the beginning of group theory. [Évariste Galois]{.idx} wrote his last letter to Auguste Chevalier in May 1832. In it he remarked that a group that cannot be decomposed in his sense has at least $5 \cdot 4 \cdot 3 = 60$ permutations, when their number is not a prime. [Camille Jordan]{.idx} proved in his *Traité des substitutions* of 1870 that the alternating group of $n \geq 5$ letters is simple [@jordan1870].

Noyes Chapman, a postmaster in New York State, made the fifteen puzzle around 1874. In 1880 it became a craze in the United States and in Europe. The year before, William Woolsey Johnson and William Edward Story had published two notes in the American Journal of Mathematics [@johnson1879]. Johnson proved by the argument of @prop:alt-fifteen-puzzle that half of the arrangements cannot be reached. Story proved that the other half can. From 1891 on, Sam Loyd claimed that he had invented the puzzle and had offered a prize for the position with 14 and 15 exchanged. The record does not support his claim to the invention.

Ernő Rubik built his cube in 1974. The order of @sec:alt-puzzles follows from the invariants and a proof that nothing else is fixed. The GAP system computes the order from the six generators with a stabilizer chain [@gap-rubik], as our package does. In July 2010 Tomas Rokicki, Herbert Kociemba, Morley Davidson and John Dethridge proved with a large computation that every position can be solved in 20 face turns, and that some position needs 20 [@rokicki2013].

Otto Schreier proved the lemma of @lem:alt-schreier in 1927, in a paper on the subgroups of free groups [@schreier1927]. Charles Sims used it with chains of stabilizers to compute with permutation groups by machine [@sims1970]. Today the method carries the name Schreier-Sims algorithm, and its faster forms, with random elements and bounds on the work, are in the book of Seress [@seress2003].

## Where it goes

Chapter 7 builds the cube group from its parts, as a product of a group of twists and a group of permutations, using wreath products, a kind of semidirect product. Chapter 9 shows that every finite group is built from simple groups, and the simple groups $A_n$ of this chapter appear in the composition series of $S_n$. Chapter 10 shows that $S_n$ is not solvable for $n \geq 5$, because $A_n$ is simple and not abelian. The volume on Galois theory turns this into the theorem that the general equation of degree 5 is not solvable by radicals.

## Other books

[@dummitfoote2004, Sections 3.5, 4.3 and 4.6] treat the sign, the classes of $S_n$ and the simplicity of $A_n$. [@rotman1995, Chapter 3] treats the symmetric groups together with actions. [@seress2003] is a modern account of algorithms for permutation groups.
