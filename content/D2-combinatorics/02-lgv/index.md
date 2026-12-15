---
title: Non-crossing lattice paths and the Lindström-Gessel-Viennot lemma
---

@fig:lgv-opening shows three lattice paths, from $A_1, A_2, A_3$ to $B_1, B_2, B_3$, that do not touch. How many such families are there? For one path the answer is a binomial coefficient. For three paths it is a $3 \times 3$ determinant of binomial coefficients, here 4116. This chapter proves that determinants count families of paths that do not meet, and then uses this fact to count plane partitions, tilings of a hexagon and tableaux.

::: figure fig:lgv-opening {fig=d2-lgv-opening width=1.0}
Three lattice paths that do not meet, coloured, from the sources $A_r = (r, -r)$ to the sinks $B_r = (r + 4, 3 - r)$. There are 4116 such families, the determinant of the matrix $\bigl(\binom{7}{4 - i + j}\bigr)_{i,j=1}^{3}$.
:::

The determinant of a matrix is a signed sum over the permutations. If the entries count paths, each term counts families of paths, with a sign. A sign-reversing involution from Chapter 1 swaps the tails of two paths at a meeting point and cancels all the families in which two paths meet. This is the lemma of Lindström, Gessel and Viennot. When the sources and the sinks lie in the right order in the plane, only the identity survives, and the determinant is a count. The applications are MacMahon's formula for plane partitions in a box, the Hankel determinants of the Catalan numbers, and the count of semistandard tableaux.

## Goals

After this chapter you can:

- compute the path matrix of a weighted acyclic graph and its determinant by fraction-free elimination;
- state and prove the Lindström-Gessel-Viennot lemma by the tail swap;
- check that the sources and sinks of lattice paths force the identity permutation, and count pairs of paths by a $2 \times 2$ determinant;
- pass between plane partitions in a box, lozenge tilings of a hexagon and families of paths, and state MacMahon's formula;
- evaluate the Hankel determinants of the Catalan and Motzkin numbers by families of paths;
- count the semistandard tableaux of a shape by a determinant of binomial coefficients.

## Prerequisites

From D1 you need [[lattice-path|lattice paths]] and their count by binomial coefficients (Chapter 3), and [[integer-partition|partitions]] and the [[catalan-number|Catalan numbers]] (Chapter 7). From A1 you need the [[determinant|determinant]] as a signed sum over permutations (Chapter 7). From Chapter 1 you need [[sign-reversing-involution|sign-reversing involutions]] and [[dyck-path|Dyck paths]].
