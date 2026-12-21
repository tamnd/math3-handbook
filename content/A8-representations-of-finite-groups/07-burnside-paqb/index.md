---
title: Algebraic integers and Burnside's $p^a q^b$ theorem
---

The group $A_5$ is simple and not abelian, and its order is $60 = 2^2 \cdot 3 \cdot 5$. Below $1000$, the other simple groups that are not abelian have the orders $168 = 2^3 \cdot 3 \cdot 7$, $360$, $504$ and $660$. Each of these orders has at least three distinct prime factors (@fig:bpq-opening). Is this an accident? Burnside proved in 1904 that it is not: a group whose order has at most two prime factors is solvable. His proof uses characters, together with one new idea. The values of characters are algebraic integers, and an algebraic integer that is rational is an integer.

::: figure fig:bpq-opening {fig=a8-bpq-opening width=0.95}
The numbers from $1$ to $200$ in eight rows of $25$. The color of a cell gives the number of distinct prime factors: one, two, or three and more. The cell of $1$ is blank. The orders $60$ and $168$ of the simple groups $A_5$ and $\mathrm{GL}_3(\mathbb{F}_2)$ are marked. They lie among the $31$ numbers with three or more prime factors.
:::

This chapter defines algebraic integers, the roots of monic polynomials with integer coefficients. They form a ring, and this ring meets $\mathbb{Q}$ in $\mathbb{Z}$. Character values are algebraic integers, and so are the values of the central characters of Chapter 3. Two consequences follow. The degree of an irreducible character divides the order of the group, and a lemma of Burnside controls the values on a class whose size is prime to the degree. The lemma gives Burnside's $p^a q^b$ theorem, which A3 stated without proof. A second theorem, of Frobenius, finds a normal subgroup in a group that acts with few fixed points. A Go package computes the central characters of a table and checks that they are algebraic integers.

## Goals

After this chapter you can:

- decide whether a number is an algebraic integer, with a monic polynomial or with a finitely generated module;
- prove that the degree of an irreducible character divides the order of the group;
- compute the central characters of a table, and find the cells where the value must be $0$ or of the largest modulus;
- prove Burnside's $p^a q^b$ theorem from the class lemma;
- recognize a Frobenius group, and find its Frobenius kernel with characters.

## Prerequisites

From Chapter 3 you need the orthogonality relations (@thm:chor-orthogonality), the class sums and the central characters (@prop:chor-class-sums, @def:chor-central-character), and virtual characters (@prop:chor-virtual-irreducible). From Chapter 4 you need column orthogonality (@thm:ctab-column-orthogonality), kernels (@prop:ctab-kernel) and the table of $A_5$ (@thm:ctab-a5). From Chapter 5 you need induced characters (@thm:indr-induced-character). From A3 you need [[p-group|p-groups]] and [[conjugacy-class|conjugacy classes]] (Chapter 4), [[sylow-subgroup|Sylow subgroups]] (Chapter 5) and [[solvable-group|solvable groups]] (Chapter 10). From A4 you need Gauss's lemma (Chapter 5) and the submodules of $\mathbb{Z}^n$ (Chapter 9).
