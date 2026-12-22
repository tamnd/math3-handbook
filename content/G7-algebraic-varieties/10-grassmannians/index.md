---
title: Grassmannians
---

Take four lines in space, in no special position. How many straight lines meet all four of them? The answer is two (@fig:grsm-opening). It is hard to see this in a picture, and it is not easy to calculate it with equations of lines either. The problem becomes a short calculation when we look at it in another space, where each point stands for a line.

::: figure fig:grsm-opening {fig=g7-grsm-opening width=0.72}
Four lines in space, drawn thin, and the two lines that meet all of them, drawn thick. The eight dots are the common points. This is @ex:grsm-golden after a change of coordinates.
:::

This space is the Grassmannian. Its points are all linear subspaces of one dimension in a given vector space, and it is a projective variety. For the lines of $\mathbb{P}^3$ it is a quadric in $\mathbb{P}^5$. To meet a given line is then one linear equation, so the four lines give four linear equations and one of degree two.

With varieties of subspaces we can use dimensions to answer questions about lines. The best example of this chapter is a theorem about all surfaces of degree $3$: each of them contains a line. The proof does not solve an equation. It looks at one surface with three lines and compares dimensions. At the end we cut the Grassmannian into cells, count its points over finite fields, and calculate with conditions such as "meets a line" as in a ring.

## Goals

After this chapter you can:

- describe a subspace by its Plücker coordinates, and find the subspace from the coordinates;
- use the charts of a Grassmannian to find its dimension and to show that it is smooth and irreducible;
- decide with the Klein quadric whether two lines meet, and describe pencils, lines through a point and lines in a plane;
- set up an incidence variety, find its dimension, and use it to prove that every cubic surface contains a line;
- list the Schubert cells of a Grassmannian and count its points over a finite field;
- find all lines that meet four given lines, and check the answer with the Schubert calculus.

## Prerequisites

From this book you need the first five chapters.

- Chapter 1: irreducible sets, regular functions on affine varieties.
- Chapter 2: projective varieties and the projective Nullstellensatz.
- Chapter 3: morphisms, closed subsets of products, and the closed image of a projective variety.
- Chapter 4: the dimension of fibres (@thm:vdim-fibres) and the test for an irreducible variety (@thm:vdim-irreducible).
- Chapter 5: smooth points and smooth forms.

From A2 you need the exterior power $\Lambda^r V$, [[decomposable-k-vector|decomposable vectors]] and the [[plucker-coordinates|Plücker coordinates]] (Chapter 12), and the bilinear forms (Chapter 10). From A1 you need the [[echelon-form|echelon form]] of a matrix, determinants and [[eigenvector|eigenvectors]].
