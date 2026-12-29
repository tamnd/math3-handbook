---
title: "Linear extensions and the 1/3-2/3 conjecture"
---

A finite poset can be put in one line in many ways, with each element after all the elements below it. Such a line is a linear extension. This chapter counts the linear extensions and asks how they split under one question: does $x$ come before $y$? The $1/3$-$2/3$ conjecture says that, for each poset that is not a chain, some question splits them at least 1 to 2. @fig:lnx-judge shows the smallest case, where 1 to 2 is the best split.

::: figure fig:lnx-judge {fig=d13-lnx-judge width=0.7}
Left: the poset $2 + 1$, with $a < b$ and a third element $c$ that is comparable to neither. Right: its three linear extensions, each read from the bottom up. The question "does $a$ come before $c$?" splits them 1 to 2: one extension has $c$ before $a$, and two have $a$ before $c$.
:::

## Goals

After this chapter you can:

- prove that each finite poset is the intersection of its linear extensions, and join two linear extensions by swaps of neighbours;
- count the linear extensions with a table over the down-sets, for sums of posets, for forests and for the product of two chains;
- compute the order polynomial and read the number of linear extensions from its leading coefficient;
- compute the shares $p(x, y)$ and the balance constant $\delta(P)$, and bound the number of questions that sorting needs;
- prove the $1/3$-$2/3$ conjecture for posets of width $2$, and state what is known, and what is only claimed, for other posets.

## Prerequisites

You need posets, [[poset-chain|chains]] and [[antichain|antichains]] from D2 (@def:mob-chain, @def:mob-antichain), and the width of Chapter 1 (@def:dlw-width). @sec:lnx-extensions uses [[topological-order|topological orders]] of directed graphs from D3 (@thm:dig-topological-order). @sec:lnx-counting uses lattice paths and the [[catalan-number|Catalan numbers]] from D1 (@cor:bin-paths-below, @thm:catalan-formula). @sec:lnx-balance uses [[decision-tree|decision trees]], and @sec:lnx-width-two uses Dilworth's theorem (@thm:dlw-dilworth).
