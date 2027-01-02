---
title: "Quasisymmetric functions and P-partitions"
---

A symmetric function does not change when we permute the variables. A quasisymmetric function has a weaker property. Two monomials have the same coefficient if their nonzero exponents come in the same order. Such functions count the maps from a poset to the integers that grow along the order. They also break each skew Schur function into pieces, one for each standard tableau. The chapter uses these pieces to count standard tableaux by their descents and major index, and to count the proper colorings of a graph. @fig:qsym-pieces shows a small case: the Schur function $s_{21}$ in three variables splits into two pieces of four terms each.

::: figure fig:qsym-pieces {fig=d6-qsym-pieces width=0.97}
The eight semistandard tableaux of shape $(2, 1)$ with entries at most $3$, grouped by their standardization. Each has the entries $a, b$ in the first row and $c$ in the second row. The four tableaux below $1\,2 \mid 3$ have $a \le b < c$ and give $F_{3, \{2\}}$. The four below $1\,3 \mid 2$ have $a < c \le b$ and give $F_{3, \{1\}}$. So $s_{21}(x_1, x_2, x_3) = F_{3, \{2\}} + F_{3, \{1\}}$ in three variables.
:::

## Goals

After this chapter you can:

- expand a quasisymmetric function in the bases $M_\alpha$ and $F_\alpha$, and multiply in both bases;
- write the generating function of the P-partitions of a labeled poset as a sum over its linear extensions;
- expand a skew Schur function over the descent sets of standard tableaux, and find the generating function of the major index;
- compute with ribbon Schur functions and with the chromatic symmetric function of a graph.

## Prerequisites

From Chapter 1 you need [[skew-tableau|skew tableaux]] (@def:ptab-skew-tableau) and their strips (@lem:ptab-strips). From Chapter 2 you need the ring $\Lambda$ (@sec:symf-ring), Newton's identities (@eq:symf-newton) and the principal specialization (@def:symf-principal). From Chapter 3 you need the Hall inner product (@def:hinn-hall-inner-product). From Chapter 4 you need [[schur-function|Schur functions]] (@def:schf-schur) and the hook formula (@cor:schf-stable-hook). From D2 you need [[composition-of-integer|compositions]] (@def:smb-composition), [[descent-of-permutation|descent sets]] (@def:pst-descent), the major index (@def:pst-major-index) and the $q$-integers (@def:qan-q-integer). From D1 you need [[coloring|colorings]] (@def:coloring), and from F1 [[partial-order|posets]].
