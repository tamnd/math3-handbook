---
title: "The dimension of a poset"
---

Chapter 2 showed that a finite poset is the intersection of all its linear extensions. Often a few of them are sufficient. The least number that is sufficient is the dimension of the poset. Two rankings of ten flats, by rent and by floor area, give a poset of dimension $2$, and @fig:odm-flats shows it as points in the plane. This chapter computes the dimension of small posets, bounds it by the width and by half the number of elements, and describes the posets of dimension $2$.

::: figure fig:odm-flats {fig=d13-odm-flats width=0.8}
Ten flats A to J as points: the monthly rent goes to the right and the floor area goes up. A flat is better than another when it is cheaper and larger, so the better flat lies up and to the left. A line joins two flats when one is better than the other and no third flat lies between them in this order.
:::

## Goals

After this chapter you can:

- find a realizer of a small poset, compute its dimension, and embed the poset in a product of chains;
- prove that the standard example $S_n$ and the subsets of an $n$-set have dimension $n$;
- find the critical pairs of a poset, and use alternating cycles to decide which of them one linear extension can reverse;
- bound the dimension by the width and, for $n \ge 4$ elements, by $\lfloor n/2 \rfloor$;
- recognize the posets of dimension at most $2$ by a second order on the same set, and the interval orders by the absence of $2 + 2$.

## Prerequisites

You need posets, [[poset-chain|chains]] and [[antichain|antichains]] from D2 (@def:mob-chain, @def:mob-antichain), the width and Dilworth's theorem from Chapter 1 (@def:dlw-width, @thm:dlw-dilworth), and the [[linear-extension|linear extensions]] of Chapter 2 (@def:lnx-extension, @cor:lnx-intersection). @sec:odm-critical uses [[topological-order|topological orders]] of directed graphs from D3 (@thm:dig-topological-order). @sec:odm-two uses the comparability graph of Chapter 1 (@def:dlw-comparability-graph), and @sec:odm-interval names the [[interval-graph|interval graphs]] of D3.
