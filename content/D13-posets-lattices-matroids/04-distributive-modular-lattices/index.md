---
title: "Lattices: distributive, modular and semimodular"
---

In a lattice each two elements have a join and a meet. In the divisors of a number these are the least common multiple and the greatest common divisor, and they obey the same distributive law as union and intersection. In the subspaces of a vector space the law fails, but a weaker law holds, the modular law. In the partitions of a set even the modular law fails, but a law on ranks is left. This chapter studies the three laws, finds the small lattices that break the first two laws, and shows what each law gives. @fig:dml-five shows all lattices with five elements. Two of them carry the whole story.

::: figure fig:dml-five {fig=d13-dml-five width=0.9}
The five lattices with five elements, drawn as Hasse diagrams with $\hat{0}$ at the bottom. From left to right: the chain with five elements, a square with a new top, a square with a new bottom, the pentagon $N_5$ and the diamond $M_3$. The first three are distributive. The diamond is modular and not distributive, and the pentagon is not modular.
:::

## Goals

After this chapter you can:

- move between a lattice as an order and a lattice as a set with two operations, and build sublattices, products, duals and lattices of closed sets;
- test a finite lattice for the modular law with the pentagon $N_5$, and for the distributive law with $N_5$ and the diamond $M_3$, and prove both tests;
- use the isomorphism of the intervals $[a \wedge b, a]$ and $[b, a \vee b]$ in a modular lattice, and the rank inequality of a semimodular lattice;
- prove that the partition lattice $\Pi_n$ is semimodular and, for $n \ge 4$, not modular;
- write each element of a finite lattice as an irredundant join of join-irreducible elements, and prove what is fixed: the number of terms in a modular lattice, the terms in a distributive one;
- decide when a finite modular lattice has complements, and count the 18 elements that three elements generate in a distributive lattice.

## Prerequisites

You need partial orders, least upper bounds and greatest lower bounds from F1. You need [[lattice-order|lattices]] (@def:mob-lattice), [[poset-chain|chains]] and their lengths (@def:mob-chain), [[poset-interval|intervals]] (@def:mob-interval) and [[graded-poset|graded posets]] with their rank function (@def:mob-graded) from D2 Chapter 9. The four lattices of D2 Chapter 9 come back often. They are the [[boolean-lattice|Boolean lattice]] $B_n$, the [[divisor-lattice|divisor lattice]] $D_n$, the subspace lattice $L_n(p)$ of $\mathbb{F}_p^n$ and the [[partition-lattice|partition lattice]] $\Pi_n$ (@def:mob-partition-lattice). @sec:dml-modular uses [[subspace|subspaces]] of a vector space and their sums from A1, and one exercise uses the rank of a matrix. Chapter 1 of this volume is not needed.
