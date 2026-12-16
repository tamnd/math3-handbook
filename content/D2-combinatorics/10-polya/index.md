---
title: "Counting up to symmetry: Burnside's lemma and Pólya's theorem"
---

Paint each face of a cube black or white. There are $2^6 = 64$ ways to do this, but many of them are the same cube turned in your hand. Up to rotation there are only 10, and @fig:pol-opening shows them all. The counts by the number of black faces are $1, 1, 2, 2, 2, 1, 1$. Division does not find them: $64/24$ is not even an integer, because some cubes look the same after a rotation and others do not.

::: figure fig:pol-opening {fig=d2-pol-opening width=1.0}
The 10 colourings of the faces of a cube with two colours, up to rotation, each drawn as an unfolded cube. They are sorted by the number of black faces, from 0 to 6. The colourings with 2, 3 and 4 black faces come in two kinds each, and the coloured frames mark them. For 2 black faces the faces are opposite or adjacent. For 3 black faces they meet at a corner or form a band.
:::

This chapter counts objects up to a group of symmetries. The first tool is Burnside's lemma: the number of classes is the mean number of objects that a symmetry fixes. A rotation of the cube fixes a colouring exactly when the colouring is constant on each cycle of the rotation on the faces. So the count needs only the cycle structure of each rotation, and Pólya's cycle index collects this structure in one polynomial. Pólya's theorem then counts the classes by their numbers of each colour, as in the row of @fig:pol-opening.

The same method counts necklaces and bracelets, the graphs on $n$ vertices up to isomorphism and the isomers of the alkanes. Chapter 7 met two cases of it, in the cycle construction and in the count of rooted trees. Here the group is arbitrary, and the multiset construction of Chapter 7 turns out to be the cycle index of the symmetric group.

## Goals

After this chapter you can:

- work with a group of permutations, its orbits and its stabilizers, and use the orbit-stabilizer theorem;
- count the classes of a set under a group with Burnside's lemma, and count necklaces and bracelets;
- compute the cycle index of the cyclic, dihedral and symmetric groups and of the rotations of a cube;
- count colourings up to a group by the numbers of each colour with Pólya's theorem;
- count the graphs on $n$ vertices up to isomorphism, by the number of edges;
- count rooted trees, alkanes and alcohols with the cycle index of the symmetric group.

## Prerequisites

From D1 you need [[permutation|permutations]] (Chapter 2), their [[cycle-decomposition|cycle decomposition]] (Chapter 8), [[graph-isomorphism|isomorphic graphs]] (Chapter 9) and [[rooted-tree|rooted trees]] (Chapter 11). From F1 you need [[euler-phi|Euler's function]] and [[fermat-little-theorem|Fermat's little theorem]]. From this book you need the [[multiset-construction|multiset]] and [[cycle-construction|cycle constructions]] of Chapter 7, the exponential formula of Chapter 8 and the [[lyndon-word|Lyndon words]] of Chapter 9. No group theory is assumed: the chapter proves the few facts on groups of permutations that it uses.
