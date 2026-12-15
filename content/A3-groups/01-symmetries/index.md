---
title: Symmetries and the axioms of a group
---

Lay a paper square in a square hole, pick it up and put it back. You can do this in eight ways: four turns, and four flips across an axis. @fig:grp-opening draws all eight. Do one move and then another, and the result is again one of the eight. Every move can be undone by another move, and the move that does nothing is one of them. These three facts, with the rule that the order of brackets in a chain of moves does not matter, are the axioms of a group.

::: figure fig:grp-opening {fig=a3-grp-opening width=0.95}
The eight symmetries of a square. The places 1 to 4 are fixed, counterclockwise from the top right, and each square shows which corner sits at each place after the move. The top row holds the turns $e$, $r$, $r^2$, $r^3$ by $0$, $90$, $180$ and $270$ degrees. The bottom row holds the four reflections, each with its axis dashed. The product $r^k s$ means first $s$, then $r^k$.
:::

The same axioms hold for the integers under addition, for the units modulo $n$ under multiplication, for the invertible matrices of A1, and for the shuffles of a set of $n$ objects. A theorem proved from the axioms holds in all these places at once. That is the reason to study groups. The tables of small groups are also a source of patterns that you can compute with a short program and then prove.

The chapter starts with the symmetries of a square, a triangle and a snowflake, and states the axioms. It then collects the groups of numbers and matrices, the dihedral groups of regular polygons, and the symmetric groups of permutations. It defines the order of an element, and it ends with isomorphisms, which say when two groups are the same group under different names.

## Goals

After this chapter you can:

- find the symmetries of a regular polygon, compose them, and write their table;
- test whether a set with an operation is a group, and use cancellation and the rule $(ab)^{-1} = b^{-1}a^{-1}$;
- compute in $\mathbb{Z}/n$, in the group of units $U(n)$, in $GL_n(F)$ and in the dihedral group $D_n$;
- multiply permutations in cycle notation from right to left, and find their orders and inverses;
- find the order of an element and of its powers;
- prove that two groups are isomorphic by a renaming, and prove that they are not by an invariant.

## Prerequisites

From the companion volume on proofs you need [[function|functions]], [[composition]], [[bijective|bijections]] and [[inverse-function|inverse functions]] (Chapter 5), [[equivalence-relation|equivalence relations]] (Chapter 6), [[strong-induction|strong induction]] (Chapter 7), the [[greatest-common-divisor|greatest common divisor]] and the [[least-common-multiple|least common multiple]] (Chapter 8), and [[residue-class|residue classes]], [[modular-inverse|inverses modulo n]] and [[euler-phi|Euler's function]] (Chapter 9). From A1 you need the [[matrix-product|product of matrices]] and [[inverse-matrix|inverse matrices]] (Chapter 3), the [[determinant]] (Chapter 7) and [[orthogonal-matrix|orthogonal matrices]] (Chapter 10). @sec:grp-examples uses complex numbers and roots of unity from the school volume on vectors and complex numbers (S23, Chapters 6 and 11).
