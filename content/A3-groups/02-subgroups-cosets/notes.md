---
title: Notes
---

## History

Lagrange's theorem is older than groups. Roth's history [@roth2001] traces it to Lagrange's memoir of 1770 and 1771 on the solution of equations. Lagrange studied a function of the roots of an equation, and the different functions that the permutations of the roots give. He showed that their number divides $n!$, which is the case of a subgroup of $S_n$ in @exr:cos-lagrange-original. Fermat's little theorem and Euler's theorem, which @cor:cos-euler derives from Lagrange's theorem, are earlier special cases. The statement for abstract groups came only after the definition of a group.

Cayley drew a group as a graph in a short note of 1878 [@cayley1878]. The elements are points, and each generator gives a kind of line between them. These are the first Cayley graphs, and @sec:cos-cayley-graphs uses them in the same way.

Hamilton published the quaternions in 1844 [@hamilton1844], with the rules for the products of the units $i$, $j$ and $k$. The eight elements $\pm 1$, $\pm i$, $\pm j$, $\pm k$ form the quaternion group $Q_8$ of @def:cos-quaternion.

## Where it goes

Chapter 3 studies the subgroups $N$ with $gN = Ng$ for all $g$, the normal subgroups, and makes the cosets of such a subgroup into a group, the quotient $G/N$. Chapter 4 shows that the number of points in an orbit is the index of a stabilizer. Chapter 5 proves a partial converse of Lagrange's theorem: for a prime power $p^k$ that divides $|G|$ there is a subgroup of order $p^k$. Chapter 6 proves that $A_n$ has no normal subgroups other than $\{e\}$ and $A_n$ for $n \geq 5$. Chapter 12 uses the subgroups and their orders to list the groups of order at most 15. Chapter 9 uses the package `subgroups` of this chapter to find composition series.

## Other books

[@armstrong1988, Chapter 5] treats subgroups and generators in a short chapter, with the symmetries of solids as examples. [@dummitfoote2004, Chapter 2] treats subgroups, cyclic groups, generated subgroups and the lattice of subgroups, with many lattice diagrams, and its Section 3.2 treats cosets and Lagrange's theorem.
