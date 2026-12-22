---
title: "Designs from codes: the Assmus-Mattson theorem"
---

Seven people want to form teams of three. Each two of them must be together in exactly one team. Is there a plan? And can 24 people form teams of eight, so that each five of them are together in exactly one team?

::: figure fig:asm-opening {fig=d5-asm-opening width=1}
The seven codewords of weight 3 of the $[7, 4]$ Hamming code, and the sets of their nonzero positions, drawn as six segments and a circle. Each two points lie in exactly one set. The letters mark the same set in both pictures.
:::

The first plan is in @fig:asm-opening. The second is in the Golay code of length 24. In this chapter we prove that a code gives such plans if its dual code has few different weights.

## Goals

After this chapter you can:

- compute the numbers of a design, and exclude parameters by divisibility and by Fisher's inequality;
- find designs from a group of symmetries of a code;
- state and prove the Assmus-Mattson theorem, and apply it to a weight distribution;
- construct the Steiner systems of the Golay codes;
- explain how codes helped to show that there is no projective plane of order 10.

## Prerequisites

You need the dual code (@def:lcod-dual), the Hamming and Golay codes of Chapter 3, their weights (@prop:macw-golay-weights), and the MacWilliams identity with its moments (@thm:macw-identity, @prop:macw-pless). From D1 you need double counting (@thm:double-counting) and inclusion and exclusion (@thm:inclusion-exclusion). From A1 you need the rank of a matrix, and from A3 the orbits of a group action.
