---
title: Bijections and sign-reversing involutions
---

There are 14 Dyck paths of semilength 4, and @fig:invol-opening sorts them by the place where they first return to the axis. The four classes have 5, 2, 2 and 5 paths. A formula from D1 gives these numbers as $C_k C_{3-k}$, but a map explains them: swap the part before the first return with the part after it. This chapter is about proofs by maps, and about their partner for sums with signs. A sign-reversing involution pairs each positive term with a negative one, so that only the unpaired terms remain.

::: figure fig:invol-opening {fig=d2-invol-opening width=1.0}
The 14 Dyck paths of semilength 4, coloured by their first return to the axis, at step 2, 4, 6 or 8; the large dot marks it. The classes have $5 = C_0C_3$, $2 = C_1C_2$, $2 = C_2C_1$ and $5 = C_3C_0$ paths.
:::

The chapter starts with the bijective proofs of D1 and adds weights, so that one map proves an identity of generating functions. Then it adds signs. A single theorem, that the signed sum equals the signed count of the fixed points, gives the alternating sums of binomial coefficients, inclusion-exclusion in one stroke, and Gessel's proof of the Vandermonde determinant by tournaments. The involution principle of Garsia and Milne turns two involutions and a bijection into a bijection. The last section joins five Catalan families by explicit maps and proves the cycle lemma, which gives a third proof of the Catalan formula.

## Goals

After this chapter you can:

- prove an identity of generating functions by a weight-preserving bijection;
- evaluate an alternating sum by a sign-reversing involution, and check by program that a map is one;
- prove inclusion-exclusion, the derangement formula and binomial inversion with one involution;
- prove the Vandermonde determinant by Gessel's involution on tournaments;
- run the involution principle and explain why it gives a bijection;
- pass between Dyck paths, plane trees, binary trees, triangulations and noncrossing partitions;
- use the cycle lemma to count words, and derive the Catalan formula and the ballot theorem from it.

## Prerequisites

From D1 you need the [[bijective-proof|bijective proofs]] and the [[vandermonde-identity|Vandermonde identity]] (Chapter 3), [[inclusion-exclusion|inclusion-exclusion]] and [[derangement|derangements]] (Chapter 5), and the [[catalan-number|Catalan numbers]] with their families (Chapter 7, Section 4). From A1 you need the [[determinant|determinant]] as a signed sum over permutations (Chapter 7, Section 4). From F1 you need [[bijective|bijections]] and induction.
