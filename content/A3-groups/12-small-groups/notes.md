---
title: Notes
---

## History

[Arthur Cayley]{.idx} started the classification of small groups in the same paper of 1854 in which he defined a group [@cayley1854]. He found the two groups of order 4 and showed that there are exactly two of order 6, by writing out their multiplication tables.

[Otto Hölder]{.idx} determined in 1893 all groups whose orders have the forms $p^3$, $p q^2$, $p q r$ and $p^4$ for primes $p$, $q$ and $r$ [@holder1893]. His lists contain the five groups of order $p^3$ of @prop:cls-p-cubed and the fourteen groups of order 16. The method is the method of this chapter: Sylow subgroups, and semidirect products built from cyclic groups.

[Hans Ulrich Besche]{.idx}, [Bettina Eick]{.idx} and [E. A. O'Brien]{.idx} constructed the groups of every order up to 2000 by computer [@besche2002]. Their lists are the small groups library of the systems GAP and Magma, and the counts are the sequence A000001 of the On-Line Encyclopedia of Integer Sequences.

## Where it goes

In the volume on rings, the groups $U(n)$ of this chapter are the groups of units of the rings $\mathbb{Z}/n$. The volume on classical geometry finds the finite subgroups of the rotation group $\mathrm{SO}(3)$ with the Platonic solids. Besides the cyclic and dihedral groups, they are the rotation groups of the tetrahedron, the cube and the icosahedron, and the first is $A_4$ of @fig:cls-tetrahedron-a4. The Lean library Mathlib defines the dihedral groups as `DihedralGroup` and the dicyclic groups $\mathrm{Dic}_n$, with $Q_8$ as the case $n = 2$, as `QuaternionGroup`.

## Other books

[@dummitfoote2004, Section 5.3] gives a table of the groups of small order, with presentations. [@rotman1995, Chapter 4] has a section on the groups of small order, and classifies the groups of order 8 and of order 12 with the Sylow theorems.
