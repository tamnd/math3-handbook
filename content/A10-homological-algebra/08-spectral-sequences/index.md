---
title: Spectral sequences
---

A complex with one subcomplex has a long exact sequence. It compares the cohomology of the subcomplex, of the quotient and of the whole, and one connecting morphism decides everything. Many complexes come with a longer chain of subcomplexes. @fig:spsq-opening shows a small one with three layers. The cohomology of each layer is easy to find. How much of it survives in the cohomology of the whole complex?

::: figure fig:spsq-opening {fig=a10-spsq-opening width=0.95}
A complex with three layers. Each dot is a basis element, and each arrow is a part of the differential. Arrows inside a layer cancel first, then arrows that fall by one layer, then arrows that fall by two. The two hollow dots survive.
:::

The answer comes in rounds. In each round a differential removes pairs of classes, and the differentials of later rounds connect layers that are farther apart. A *spectral sequence* is the record of these rounds. This chapter studies the machine without its applications. It defines the pages and their limit, and builds them from an exact couple. It shows what the limit says about the answer, and what it does not say. Chapter 9 feeds the machine with double complexes, and Chapter 10 with the composite of two functors.

## Goals

After this chapter you can:

- read a page of a spectral sequence, and say where each differential starts and ends;
- derive an exact couple, and find the pages of a filtered complex over a field;
- say what convergence means, and use the edges and the comparison theorem;
- write down the exact sequence of the five terms of low degree, and the long exact sequence of a page with two rows;
- see when the limit page determines the answer, and use a product to find differentials.

## Prerequisites

You need complexes and the snake lemma from Chapter 1, and the long exact sequence with its connecting morphism from Chapter 2. The derived limit of Chapter 4 occurs in one exercise. Most examples are vector spaces over a field, which we call $K$ in this chapter, since $k$ is the name of a map.
