---
title: Connectedness and path-connectedness
---

A space is in one piece when it is not the union of two disjoint nonempty open sets. A space is in one piece in a stronger sense when a continuous path joins any two of its points. N3 met both ideas for metric spaces, and it met a space that has the first property and not the second: the topologist's sine curve of @fig:tcon-opening.

::: figure fig:tcon-opening {fig=g1-tcon-opening width=0.85}
The topologist's sine curve: the graph $G$ of $\sin(1/x)$ for $0 < x \le 1$, together with the segment $J$ from $(0, -1)$ to $(0, 1)$. The space is connected, and it has two path components, $G$ and $J$.
:::

This chapter takes these ideas to topological spaces. The definitions and many proofs of N3 use only open sets, so they carry over with no change. New questions come with the new spaces. A product of infinitely many connected spaces is connected in the product topology, and not in the box topology. A space splits into components, and also into quasi-components, and the two can differ. A space can be path-connected and still have points where small neighbourhoods are not connected, as in the comb space. The chapter ends with connectedness as a tool to show that two spaces are not homeomorphic.

## Goals

After this chapter you can:

- test a space for connectedness with clopen sets or with maps to $\{ 0, 1 \}$, and use images, unions and closures of connected sets;
- prove that a product of connected spaces is connected, and find a separation of $\mathbb{R}^\omega$ in the box topology;
- find the components, the quasi-components and the path components of a space;
- tell local connectedness from connectedness, with the comb space as an example;
- use connectedness and cut points to show that two spaces are not homeomorphic.

## Prerequisites

From N3 you need separations, connected sets, components, paths and cut points (@def:mcon-separation, @def:mcon-connected, @def:mcon-component, @def:mcon-path-connected, @def:mcon-cut-point), with the connected subsets of $\mathbb{R}$ (@thm:mcon-intervals) and the topologist's sine curve (@prop:mcon-sine-curve). From Chapters 1 to 3 you need closed sets, the closure, bases, continuous maps, homeomorphisms, subspaces, products and quotients (@def:tsp-closed, @def:tsp-closure, @def:tsp-basis, @def:tmap-continuous, @def:tmap-homeomorphism, @def:spq-subspace, @def:spq-product, @def:spq-box, @def:spq-quotient).
