---
title: "Order complexes and Philip Hall's theorem"
---

The Möbius function of a poset is a sum over chains with signs. This chapter reads each chain as a face of a space, the order complex, and the sum as the reduced Euler characteristic of this space. Then the tools of geometry become tools for counting. A cone counts zero, and a join multiplies. An element with one upper cover can be removed, and a good order of the faces makes all signs equal. The proofs use only finite sets and counting. At the end, labels on the covers of a lattice give $\mu$ as a count of chains, with a sign that we know in advance.

::: figure fig:ocx-hexagon {fig=d13-ocx-hexagon width=0.6}
Left: the Boolean lattice $B_3$ of the subsets of $\{1, 2, 3\}$. Right: its proper part, the six sets other than $\varnothing$ and $\{1, 2, 3\}$, with a segment between two sets when one contains the other. The segments form a hexagon with $6$ vertices and $6$ segments, and $-1 + 6 - 6 = -1 = \mu(\varnothing, \{1, 2, 3\})$.
:::

## Goals

After this chapter you can:

- compute the reduced Euler characteristic of a complex, also with cones, joins and gluing;
- find the order complex of an open interval, and compute $\mu$ from it by Hall's theorem;
- go from a complex to its face poset and back, and see the product theorem of D2 on complexes;
- take a poset apart by removable elements, and prove that a dismantlable poset has the fixed point property;
- test an order of facets for a shelling, find its restrictions, and read $\tilde{\chi}$ from the closing facets;
- prove that an EL-labelling gives a shelling, and count falling chains to find $\mu$;
- write down an EL-labelling of a semimodular or distributive lattice, and use it on $\Pi_4$;
- compute the numbers $\beta(S)$ of a graded poset as counts of chains with a given descent set.

## Prerequisites

You need [[poset-chain|chains]] and their lengths (@def:mob-chain), [[graded-poset|graded posets]] (@def:mob-graded), intervals (@def:mob-interval) and [[lattice-order|lattices]] (@def:mob-lattice) from D2 Chapter 9. From the same chapter you need the [[mobius-function-poset|Möbius function]] with its recursion (@prop:mob-recursion), Hall's theorem (@thm:mob-hall) and the product theorem (@thm:mob-product). You also need the values on the [[boolean-lattice|Boolean lattice]], the divisor lattice, the subspaces and the [[partition-lattice|partition lattice]] (@thm:mob-boolean, @thm:mob-divisor, @thm:mob-subspace, @thm:mob-partition-lattice). @sec:ocx-ranks uses descents of permutations from D2 Chapter 3 (@def:pst-descent).

From this volume you need [[join-irreducible-element|join-irreducible elements]] (@def:dml-join-irreducible, @prop:dml-irreducible-join), [[distributive-lattice|distributive lattices]] (@def:dml-distributive) and [[semimodular-lattice|semimodular lattices]] (@def:dml-semimodular, @thm:dml-semimodular, @prop:dml-partitions) from Chapter 4. From Chapter 5 you need Birkhoff's theorem (@thm:brk-birkhoff) and the maximal chains of a [[lattice-of-down-sets|lattice of down-sets]] (@prop:brk-maximal-chains). @sec:ocx-lattices compares its result with the sign theorem of Chapter 6 (@thm:mfl-sign).
