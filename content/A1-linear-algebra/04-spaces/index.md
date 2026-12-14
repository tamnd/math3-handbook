---
title: Vector spaces and subspaces
---

Arrows in the plane add head to tail. Two functions add point by point: the value of $f + g$ at $x$ is $f(x) + g(x)$. Two infinite sequences add term by term. These are three different kinds of objects, but @fig:spaces-opening shows that the addition looks the same in each picture, and so does the multiplication by a number. In Chapter 1 we proved eight rules for the vectors of $\mathbb{R}^n$. The functions and the sequences obey the same eight rules, with the same proofs.

::: figure fig:spaces-opening {fig=a1-spaces-opening width=0.95}
Three kinds of vectors. (a) Two arrows $\mathbf{u}$ and $\mathbf{v}$ and their sum. (b) The functions $f(x) = x$ and $g(x) = 1 - x^2$ and their sum $f + g$, added at each point $x$. (c) The sequences $a_k = k/2$ and $b_k = (-1)^k$ for $k = 0, \dots, 5$ and their sum, added term by term.
:::

This chapter takes the eight rules as a definition. A vector space is any set with an addition and a multiplication by numbers that obey them. Everything we prove from the rules then holds at once for arrows, for lists of numbers, for matrices, for polynomials, for functions and for sequences. A subspace is a part of a vector space that is a vector space by itself. The two subspaces of a matrix, its column space and its null space, give names to the questions of Chapter 2. The system $A\mathbf{x} = \mathbf{b}$ has a solution when $\mathbf{b}$ is in the column space, and the null space describes how many solutions there are. The last section lets the numbers come from other number systems, and builds a code that corrects errors with the two numbers 0 and 1.

## Goals

After this chapter you can:

- state the eight rules of a vector space, and prove from them that $0\mathbf{v} = \mathbf{0}$ and $(-1)\mathbf{v} = -\mathbf{v}$;
- give examples of vector spaces of lists, matrices, polynomials, functions and sequences;
- decide whether a subset is a subspace with the subspace test, or show by one example that it is not;
- describe the span of a list of vectors as the smallest subspace that contains them;
- find the null space and the column space of a matrix, and test whether a vector is in the column space;
- form the sum and the intersection of two subspaces, and decide whether a sum is direct;
- compute in the field with two elements, and encode, check and correct words of the Hamming code.

## Prerequisites

You need the [[vector|vectors]], [[linear-combination|linear combinations]] and [[span|spans]] of Chapter 1 and its eight rules of vector arithmetic (@prop:vector-arithmetic). From Chapter 2 you need the [[homogeneous-system|homogeneous systems]], the [[reduced-echelon-form|reduced echelon form]] and the [[special-solution|special solutions]], and from Chapter 3 the [[matrix|matrices]] and their [[transpose|transposes]]. From the companion volume on proofs, this chapter uses [[set>|sets]], [[function>|functions]], and proofs that an object is unique.
