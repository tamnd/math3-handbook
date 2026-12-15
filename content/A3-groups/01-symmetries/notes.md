---
title: Notes
---

## History

Groups were used long before they were defined. Kleiner's survey [@kleiner1986] traces the idea to four sources. They are the theory of equations, with the permutations of the roots; number theory, with the residues modulo $n$; geometry, with motions and symmetries; and analysis. In each of these areas groups were sets of concrete objects: permutations, residues or transformations. The axioms of this chapter came later, when mathematicians saw that the same rules hold in all four places.

Arthur Cayley gave the first abstract definition of a group in 1854 [@cayley1854]. His group is a set of symbols with a product, in which the product of any two symbols is again a symbol of the set. He wrote the products in a square table, the first Cayley tables. He found that there are two groups of order 4 and showed that there are exactly two of order 6, the results of @exr:grp-cayley-1854.

The adjective abelian honours the Norwegian mathematician Niels Henrik Abel. Felix Klein called the group of order 4 with three elements of order 2 the Vierergruppe, the four-group, in his lectures on the icosahedron of 1884 [@klein1884]. The letter $V$ in $V_4$ comes from that name.

## Where it goes

Chapter 2 studies the subsets of a group that are groups themselves, and proves Lagrange's theorem: the order of an element divides the order of the group. Chapter 3 widens isomorphisms to homomorphisms, maps with the rule @eq:grp-hom-rule that need not be bijections, and builds the quotient group $\mathbb{Z}/n$ from $\mathbb{Z}$. Chapter 4 lets groups act on sets, counts orbits, and counts the rotations of the cube from one face. Chapter 6 returns to the symmetric groups and the Rubik cube, and Chapter 12 lists all groups of order at most 15. The packages `perm` and `cayley` of this chapter come back in Chapters 2, 4, 6, 10 and 12. Outside this volume, the volume on rings starts from $\mathbb{Z}/n$ with both operations, and the volume on classical geometry studies the symmetry groups of the plane and of space.

## Other books

[@armstrong1988, Chapters 1 to 7] starts, as we do, from the symmetries of solids and polygons, and treats the axioms, the dihedral groups, permutations and isomorphisms with many pictures. [@rotman1995, Chapter 1] gives a concise treatment of the axioms, permutations, isomorphisms and the first examples, at a faster pace.
