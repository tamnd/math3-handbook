---
title: "Zaslavsky's theorem"
---

A real hyperplane arrangement cuts space into open convex pieces, its regions. Zaslavsky's theorem counts them with the characteristic polynomial of Chapter 12: the value at $-1$ counts all regions, and the value at $1$ counts the bounded ones. The proof adds one hyperplane at a time, and the count follows the deletion and restriction rule. The theorem then counts the acyclic orientations of a graph, the faces of each dimension, and the regions of the braid, Shi and Catalan arrangements. The beta invariant of a matroid counts the bounded regions when one hyperplane goes to infinity. The Shi arrangement has as many regions as there are parking functions, and a labelling of Pak and Stanley matches them. The last section looks at complex arrangements. @fig:zsl-seven shows the two cases that open the chapter.

::: figure fig:zsl-seven {fig=d13-zsl-seven width=0.9}
Left: three lines in general position cut the plane into $7$ pieces, and only piece $1$ (shaded) is bounded. Right: three lines through one point cut the plane into $6$ pieces, and none of them is bounded.
:::

## Goals

After this chapter you can:

- describe the regions of a real arrangement by sign vectors, and decide which regions are bounded or relatively bounded;
- prove Zaslavsky's theorem by deletion and restriction, and use it to count the regions of the arrangements of Chapter 12;
- match the regions of a graphical arrangement with the acyclic orientations of the graph, and count the faces of an arrangement with the Möbius function;
- compute the beta invariant of a matroid, and use it to count the bounded regions after one hyperplane goes to infinity;
- count parking functions by a round parking place, and state the labelling of the Shi regions by parking functions.

## Prerequisites

From Chapter 12 you need arrangements and their deletion and restriction (@def:har-arrangement, @def:har-deletion-restriction). You also need the characteristic polynomial and its sums, the essential form and the cone (@eq:har-characteristic, @prop:har-whitney, @eq:har-recursion, @prop:har-essential, @prop:har-cone, @prop:har-geometric), and the polynomials of the Shi and Catalan arrangements (@eq:har-shi, @eq:har-catalan). From Chapter 9 you need the characteristic polynomial of a matroid (@def:glt-characteristic, @eq:glt-subsets). From Chapter 6 you need the signs of the Möbius function (@thm:mfl-sign). @sec:zsl-beta uses direct sums, connected matroids and the rank of a contraction from Chapter 10 (@def:mdm-direct-sum, @def:mdm-connected, @prop:mdm-components, @thm:mdm-connected, @eq:mdm-contraction-rank). @sec:zsl-orientations uses the swaps of Chapter 2 (@prop:lnx-swaps). From D2 Chapter 9 you need the recursion of the Möbius function (@eq:mob-recursion). From A1 you need rank and the solutions of linear systems (@thm:rank-nullity, @thm:rank-nullity-maps, @cor:consistency, @thm:solution-structure). @sec:zsl-shi uses Cayley's formula of D1 (@thm:cayley-formula), and @exr:zsl-catalan uses the Catalan numbers of D1 (@thm:catalan-formula).
