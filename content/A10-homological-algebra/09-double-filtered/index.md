---
title: The spectral sequences of a double complex and of a filtered complex
---

A double complex can be read by columns or by rows. The two readings go through different pages and end at the same cohomology (@fig:dbcx-opening).

::: figure fig:dbcx-opening {fig=a10-dbcx-opening width=0.95}
One double complex and what is left of it after the first step, with the columns first and with the rows first. The dots are the elements of a basis, and an arrow joins an element to its image. The total cohomology has dimension $2$.
:::

This chapter builds the spectral sequence of a filtered complex with explicit pages, and proves when it finds the cohomology. A double complex gives two of them.

## Goals

After this chapter you can:

- write each page of a filtered complex as a quotient, and compute its differential on representatives;
- say when the sequence of a filtration converges, and show by an example what goes wrong otherwise;
- write down both second pages of a double complex, and find $d_2$ by a staircase;
- prove diagram lemmas and balance theorems by the comparison of two pages;
- relate $\operatorname{Tor}$ and $\operatorname{Ext}$ over two rings, and compute with the quotient by one element;
- use the Künneth spectral sequence over a ring that is not a principal ideal domain.

## Prerequisites

You need Chapter 8: pages and their bidegrees (@def:spsq-spectral-sequence), the couple of a filtered complex (@eq:spsq-filtered-couple), and convergence (@def:spsq-convergence). From Chapter 1 we use the total complex and its sign (@def:chcx-total). From Chapter 5 we use $\operatorname{Tor}$, $\operatorname{Ext}$ and their balance (@thm:exto-tor-balance, @thm:exto-ext-balance). The rings and modules are those of A6.
