---
title: Finite projective planes, the Bruck-Ryser theorem and the plane of order 10
---

Write the points of a finite plane as columns and its lines as rows, and put a black square where a point lies on a line. @fig:fnpl-matrix shows the result for the plane of order $3$, with $13$ rows and $13$ columns. Each row has four black squares, and two rows share exactly one column. The whole plane is in this picture, so each question about a plane is a question about a matrix of zeros and ones.

::: figure fig:fnpl-matrix {fig=g25-fnpl-matrix width=0.6}
The incidence matrix of the plane of order $3$: black means that the point of the column is on the line of the row. Column $x$ is the residue $x$ modulo $13$, and row $j$ is the line $D + j$ for the difference set $D = \{0, 1, 3, 9\}$ of @sec:fnpl-singer. Each row and each column has $4$ black squares, and any two rows, or any two columns, share exactly one.
:::

Chapters 1 to 4 have many planes with coordinates and some without. This chapter asks which finite orders occur at all. Each known finite plane has a prime power as order. Algebra excludes some other orders: the theorem of Bruck and Ryser excludes $6$, $14$, $21$ and $22$, and many more. It does not exclude $10$. For this order the answer came from computers, after twenty years of work, and the chapter says what they did and what you must trust.

On the way we meet the tools of finite geometry. They are the eigenvalues of the matrix, ovals and the theorem of Segre, the cyclic planes of Singer and the multipliers of Hall, and the code of a plane over a field with $p$ elements.

## Goals

After this chapter you can:

- compute with the incidence matrix of a plane, and count the absolute points of a polarity;
- decide with the theorem of Bruck and Ryser whether it excludes a given order;
- prove that each oval of a plane over a field of odd order is a conic, and find the nucleus of an oval in even order;
- build cyclic planes from the fields of Singer, and exclude cyclic planes of some orders with multipliers;
- compute the dimension and the least weight of the code of a plane, and explain the search for the plane of order $10$;
- prove that there is exactly one plane of each of the orders $2$, $3$ and $4$.

## Prerequisites

The chapter uses the axioms of a [[projective-plane|projective plane]] and the counts of @thm:rpp-counts: a plane of order $n$ has $n^2 + n + 1$ points and lines, with $n + 1$ points on each line. Collineations are as in @def:pmap-collineation. From linear algebra it uses the [[spectral-decomposition|spectral decomposition]] of a symmetric matrix (@thm:spectral-real), and over the integers the [[smith-normal-form|Smith normal form]] (@thm:snf-smith). From group theory it uses [[burnside-lemma|Burnside's lemma]] (@thm:act-burnside). From number theory it uses the primes that are sums of two squares (@thm:ufd-two-squares). From A5 it uses the [[finite-field|finite fields]] (@thm:ffld-existence) and their cyclic group of units (@prop:ffld-generators). From G2 it uses projective frames (@thm:pmap-frame) and the conic $xz = y^2$ (@thm:pmap-conic-normal-form). From Chapter 1 it uses the deck of cards of @prop:plax-deck.
