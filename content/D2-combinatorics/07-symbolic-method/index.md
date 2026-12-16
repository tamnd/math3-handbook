---
title: The symbolic method for unlabelled structures
---

D1 found the equation $C(x) = 1 + x C(x)^2$ of the Catalan numbers by cutting a binary tree at its root. The cut was a picture before it was an equation: a binary tree is empty, or it is a root with a pair of binary trees. This chapter turns such pictures into a method. Each way to build objects from smaller ones, such as a choice, a pair, a sequence or a multiset, becomes an operation on generating functions, and @fig:smb-opening lists them.

::: figure fig:smb-opening {fig=d2-smb-opening width=1.0}
The dictionary of the symbolic method. Each row names a construction, draws a small example of it with the parts in coloured boxes, and gives the operation on generating functions that it becomes.
:::

With the dictionary, a description of a class of objects in words gives the generating function with no computation. The compositions of an integer, the partitions, the necklaces, the paths of Motzkin and Schröder and the trees of all kinds come out of a few lines each. A second variable records a parameter, such as the number of parts or of leaves, and its derivatives give the mean and the variance. The chapter ends with the rooted trees that Cayley counted in 1857, where the children of a vertex have no order and the multiset construction is needed.

## Goals

After this chapter you can:

- describe a class of objects by the constructions sum, product, sequence, multiset, set and cycle, and write its generating function;
- count compositions, words and partitions with restrictions on the parts by the sequence and multiset constructions;
- compute the coefficients of a multiset construction by the Pólya exponential and its recurrence;
- write the equation of a recursive class, such as the Motzkin and Schröder paths and the plane trees, and get its first coefficients;
- record a parameter in a bivariate generating function and find its mean and variance;
- count the unlabelled rooted trees, and the free trees by Otter's formula.

## Prerequisites

From D1 you need [[formal-power-series|formal power series]] with products, inverses and derivatives, [[ordinary-generating-function|generating functions]], the [[catalan-number|Catalan numbers]] and the [[integer-partition|integer partitions]] (Chapter 7), and [[rooted-tree|rooted trees]] (Chapter 11). From Chapter 1 you need [[plane-tree|plane trees]], [[dyck-path|Dyck paths]] and the cycle lemma. From F1 you need [[euler-phi|Euler's function]].
