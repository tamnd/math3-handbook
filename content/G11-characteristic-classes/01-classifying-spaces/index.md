---
title: Vector bundles and classifying spaces
---

A vector bundle over a space $X$ puts a vector space over each point, and the spaces change continuously. If all the fibres lie in one big space $\mathbb{R}^N$, each fibre is a point of the space of $k$-planes in $\mathbb{R}^N$. So the bundle gives a map from $X$ to a Grassmannian. This chapter turns the idea around. A map to a Grassmannian gives a bundle, homotopic maps give isomorphic bundles, and each bundle comes from a map that is unique up to homotopy. @fig:clsp-mobius shows the first example, the Möbius band. Its fibres are lines in the plane, so the band gives a loop in the space of the lines.

::: figure fig:clsp-mobius {fig=g11-clsp-mobius width=0.97}
(a) The Möbius band. Over each point $z$ of the circle it has a line $L(z)$, drawn as a short segment. (b) The lines $L(z)$ for eight points $z$ of the circle, all drawn through $0$. When $z$ goes once round, the line turns by half a turn. @sec:clsp-opening gives the formulas.
:::

The result changes a question on bundles into a question on maps. Over a sphere the maps can be counted, since a bundle over $S^n$ is two trivial bundles over two discs, glued along the equator by a map $S^{n-1} \to \mathrm{U}(k)$ or $S^{n-1} \to SO(k)$. Over $S^2$ the complex bundles are counted by the integers. The oriented real bundles of rank at least $3$ have only two classes.

The Grassmannians are CW complexes, with cells that are counted by partitions. This structure is the tool of Chapter 2, which computes the cohomology of the Grassmannians from it. The homotopy groups of the Grassmannians are the homotopy groups of the orthogonal and unitary groups, shifted by one. This explains why large ranks behave in a stable way.

If you read on your own, take Sections 1.2 to 1.6 first. Sections 1.7 and 1.8 have the homotopy groups, which Chapter 7 and Chapter 9 need. Section 1.9 shows that each manifold is a base, so the theorems hold for all manifolds.

## Goals

After this chapter you can:

- construct new bundles from old ones, and give a bundle a metric and a complement;
- prove that homotopic maps give isomorphic bundles;
- write down the Schubert cells of a Grassmannian, and count them by partitions;
- replace a bundle by a map to a Grassmannian, and a bundle with an orientation by a map to the oriented Grassmannian;
- count the bundles over $S^1$, $S^2$ and $S^3$ by clutching maps;
- use the exact homotopy sequence of a fibre bundle, and find the ranges in which a bundle splits off a trivial line;
- give each open set of $\mathbb{R}^N$ and each manifold the structure of a base, and make a continuous bundle over a compact manifold smooth.

## Prerequisites

From G4 you need [[vector-bundle|vector bundles]] with their transition functions (@thm:vbd-cocycle), [[pullback-bundle|pullbacks]] (@def:vbd-pullback), the [[tautological-bundle|tautological bundle]] (@def:vbd-tautological), the [[grassmannian|Grassmannian]] (@def:smf-grassmannian) and [[clutching-function|clutching functions]] (@def:vbd-clutching). From G5 you need [[cw-complex|CW complexes]] (@def:cw-complex), [[homotopy-class-of-maps|homotopy classes]], the [[fundamental-group|fundamental group]] and cellular approximation (@thm:cell-approximation). From G1 you need [[paracompact-space|paracompact spaces]] and [[partition-of-unity|partitions of unity]] (@thm:metz-partition). From G9 you need the approximation theorem of Whitney (@thm:trnv-whitney-approximation), embeddings (@thm:msrd-whitney), tubes (@thm:tubn-tubular) and the degree (@thm:oint-hopf-degree).
