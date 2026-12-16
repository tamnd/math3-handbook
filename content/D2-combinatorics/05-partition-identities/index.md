---
title: "Partition identities: Euler's pentagonal number theorem and the Jacobi triple product"
---

The number 8 has 22 partitions. @fig:ptid-opening draws them as Ferrers diagrams, sorted by their number of parts. One partition has one part, four have two parts, and the numbers with $1, 2, \dots, 8$ parts are $1, 4, 5, 5, 3, 2, 1, 1$. Read the diagrams by columns instead of rows, and the same numbers count the partitions by their largest part.

::: figure fig:ptid-opening {fig=d2-ptid-opening width=1.0}
The 22 partitions of 8 as Ferrers diagrams, one row of cells for each part. They are sorted by their number of parts, from 1 on the left of the top row to 8 at the end, and the colour gets darker as the number of parts grows.
:::

D1 Chapter 7 counted partitions with the infinite product $\prod_j 1/(1 - q^j)$, and Chapter 4 sorted it by the number of parts. This chapter studies the identities between such products and sums. The first is Euler's pentagonal number theorem. It says that most coefficients of $(1 - q)(1 - q^2)(1 - q^3) \cdots$ are 0, and that the others are $\pm 1$ at the pentagonal numbers $1, 2, 5, 7, 12, 15, \dots$. The proof is an involution of Franklin on the partitions into distinct parts, in the style of Chapter 1. The theorem gives a fast recurrence for the numbers $p(n)$, and a strange recurrence for the sums of divisors.

The pentagonal theorem is a special case of the Jacobi triple product, which has a second variable. We prove it with a bijection of Wright, which cuts each Ferrers diagram with a rectangle. Bijections of Glaisher and Sylvester explain why some classes of partitions have the same size, and the Durfee square splits a diagram into three pieces. The chapter ends with the Rogers-Ramanujan identities. They are as easy to state as the others, but their proofs need tools beyond this chapter, so we state them and check them by machine.

## Goals

After this chapter you can:

- write the generating functions of classes of partitions with $q$-Pochhammer symbols, and prove identities by cutting Ferrers diagrams at the Durfee square;
- run the bijections of Glaisher and Sylvester, and prove that they are bijections;
- prove Euler's pentagonal number theorem by Franklin's involution;
- compute $p(n)$ by Euler's recurrence in about $n^{3/2}$ steps, and compute the sums of divisors by a recurrence of the same form;
- prove the Jacobi triple product by Wright's bijection, and derive the pentagonal theorem and Gauss's identities from it;
- state the Rogers-Ramanujan identities in the form of series and in the form of partitions, and check them by machine.

## Prerequisites

From D1 you need [[integer-partition|integer partitions]], [[formal-power-series|formal power series]] and [[ordinary-generating-function|generating functions]] (Chapter 7), and [[conjugate-partition|conjugate partitions]] (Chapter 8). From Chapter 1 you need [[sign-reversing-involution|sign-reversing involutions]] and the [[involution-principle|involution principle]]. From Chapter 4 you need the [[q-factorial|q-factorials]] and Euler's two products in the [[q-binomial-theorem|q-binomial theorem]].
