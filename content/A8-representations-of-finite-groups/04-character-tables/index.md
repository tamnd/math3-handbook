---
title: Character tables
---

The $24$ rotations of a cube permute its four body diagonals, and in this way they are the group $S_4$. @fig:ctab-opening shows the cube beside a square array of $25$ numbers. The rows are the five irreducible characters of $S_4$, and the columns are its five conjugacy classes. The last row holds the traces of the rotations as $3 \times 3$ matrices. How much of a group does one such table hold?

::: figure fig:ctab-opening {fig=a8-ctab-opening width=0.95}
Left: a cube with its four body diagonals, numbered $1$ to $4$. Its rotations permute the diagonals, and this gives all of $S_4$. Right: the character table of $S_4$. The row of the class sizes $1, 6, 3, 8, 6$ stands under the classes. Positive entries are shaded in one color and negative entries in another. The row $\chi_3'$ holds the traces of the rotations on $\mathbb{R}^3$.
:::

This chapter shows how much the table holds. The rows are orthonormal by Chapter 3, and the columns are orthogonal as well, with the orders of the centralizers as their norms. The kernels of the rows give every normal subgroup, so the table tells whether the group is simple or solvable. With the class sizes it also gives the constants of the class algebra, and so the number of ways to write an element as a product from two classes. We build the tables of cyclic and dihedral groups, of $A_4$ and of $A_5$, where the golden ratio appears. An algorithm of Burnside and Dixon computes the table from the multiplication of the group, and a Go package runs it for groups up to order $120$. The table does not hold everything. The groups $D_4$ and $Q_8$ are not isomorphic, and they have the same table.

## Goals

After this chapter you can:

- build the character table of a small group row by row, from linear characters, permutation characters and the orthogonality relations;
- read the centralizer orders from the columns, and complete a table with one missing row;
- read the normal subgroups, the center and the derived subgroup from the table, and decide whether the group is simple;
- write the tables of cyclic, dihedral and direct product groups, of $A_4$, and of $A_5$ with the golden ratio;
- compute class algebra constants and count commuting pairs from the table;
- compute a table with the Burnside and Dixon algorithm, by hand for $S_3$ and by program for larger groups;
- say what the table cannot tell, with $D_4$ and $Q_8$ as the example.

## Prerequisites

From Chapter 3 you need the characters (@def:chor-character), the inner product (@def:chor-inner-product), the orthogonality relations (@thm:chor-orthogonality), the basis theorem (@thm:chor-basis), the sum of squares (@cor:chor-sum-squares), and the central characters (@def:chor-central-character). From Chapter 1 you need the linear characters (@def:rgal-linear-character) and their link to the abelianization (@prop:rgal-linear-abelianization). From A3 you need [[normal-subgroup|normal subgroups]] and [[quotient-group|quotient groups]] (Chapter 3), [[conjugacy-class|conjugacy classes]] and [[centralizer|centralizers]] (Chapter 4), the classes of $S_n$ and $A_n$ (Chapter 6), and [[solvable-group|solvable groups]] (Chapter 10). Section 4.7 also uses the finite fields $\mathbb{F}_p$ and the irreducible cyclotomic polynomials of A5, Chapters 5 and 7. A reader who has not met them can accept these two facts and go on.
