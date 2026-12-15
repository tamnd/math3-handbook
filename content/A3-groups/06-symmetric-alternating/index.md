---
title: Symmetric and alternating groups
---

The fifteen puzzle has fifteen numbered tiles in a 4 by 4 box and one empty cell. A move slides a tile into the empty cell. The left board of @fig:alt-opening can be reached from the board in order. The right board differs from the board in order only by the exchange of 14 and 15, and no sequence of moves reaches it. The reason is the sign of a permutation: every sequence of moves that brings the empty cell home makes an even permutation of the tiles, and an exchange of two tiles is odd.

::: figure fig:alt-opening {fig=a3-alt-opening width=0.8}
Two boards of the fifteen puzzle with the empty cell at home. The left board can be reached from the board in order. The right board, with the tiles 14 and 15 exchanged, cannot.
:::

The even permutations of $n$ points form the alternating group $A_n$, a subgroup of index 2 in $S_n$. This chapter studies $S_n$ and $A_n$ through the cycles of their elements. The cycles decide the conjugacy classes, the sign and the order, and they give a proof that $A_n$ has no normal subgroups except $\{e\}$ and itself for $n \geq 5$. These simple groups are the first infinite family of building blocks of finite groups. The chapter ends with the Schreier-Sims algorithm, which computes the order of a group of permutations from its generators. A short program finds the order of the group of Rubik's cube, about $4.3 \cdot 10^{19}$, in a second.

## Goals

After this chapter you can:

- write a permutation as a product of disjoint cycles and read off its order and sign;
- decide whether two permutations are conjugate, and count the elements of a class of $S_n$;
- write a permutation as a product of transpositions or of adjacent transpositions;
- find the classes of $A_n$, and decide which classes of $S_n$ split;
- use the sign to show that a position of a puzzle cannot be reached;
- prove that $A_5$ and $A_n$ for $n \geq 5$ are simple, and find the normal subgroups of $S_n$;
- build a stabilizer chain with the Schreier-Sims algorithm, and use it to find the order of a group and to test membership.

## Prerequisites

From A1 you need [[permutation-sign|the sign of a permutation]] and its inversions (Chapter 7). From Chapters 1 to 4 you need [[symmetric-group|symmetric groups]], the [[order-of-element|order of an element]], [[normal-subgroup|normal subgroups]], [[group-kernel|kernels]], the first isomorphism theorem, [[conjugate-element|conjugation]] and [[centralizer|centralizers]], [[orbit|orbits]] and [[stabilizer|stabilizers]], and the orbit-stabilizer theorem.
