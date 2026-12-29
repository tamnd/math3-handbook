---
title: "Chains and antichains: the theorems of Dilworth and Mirsky"
---

A finite poset has two numbers that measure its shape: the size of its longest chain and the size of its largest antichain. This chapter proves that each number is also the answer to a question about covers. The least number of antichains that cover the poset is the size of a longest chain, and the least number of chains is the size of a largest antichain. @fig:dlw-ten shows both answers for the numbers 1 to 10.

::: figure fig:dlw-ten {fig=d13-dlw-ten width=0.7}
The numbers 1 to 10, ordered by divisibility. A line goes up from $x$ to $y$ when $y$ covers $x$. The five colors show five chains that cover all ten numbers. The top row $6, 7, 8, 9, 10$ is an antichain with five elements, so no cover with fewer chains exists.
:::

## Goals

After this chapter you can:

- compute the width and the height of a finite poset, and prove each value with a cover and a chain or an antichain of the same size;
- prove the theorem of Mirsky with the levels of a poset, and the theorem of Dilworth with Galvin's induction;
- turn a chain cover into a matching of the split graph and back, and compute a least chain cover with a certificate;
- apply the two theorems to sequences of numbers, to intervals of the line, to matchings and to the subsets of a finite set;
- prove that the maximum antichains of a poset form a lattice, and use its greatest element to prove the theorem of Sperner;
- prove that comparability graphs and their complements are perfect, and bound the size of a union of $k$ antichains with a chain partition.

## Prerequisites

You need posets, [[poset-chain|chains]] and [[antichain|antichains]] (@def:mob-chain, @def:mob-antichain) and the [[boolean-lattice|Boolean lattice]] from D2. @sec:dlw-mirsky and @sec:dlw-sequences use the pigeonhole principle (@thm:pigeonhole-general) and the theorem of Erdős and Szekeres (@thm:erdos-szekeres) from D1. @sec:dlw-matchings uses [[bipartite-graph|bipartite graphs]], [[matching|matchings]] and [[vertex-cover|vertex covers]] with the theorem of Kőnig (@thm:konig) and the search for a matching (@alg:bipartite-matching) from D1. @sec:dlw-families uses [[perfect-graph|perfect graphs]] (@def:vcol-perfect) from D3.
