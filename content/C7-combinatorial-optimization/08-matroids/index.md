---
title: Matroid optimization and matroid intersection
---

Six villages want a network of lanes for bikes. Nine lanes are possible, and five firms offer to build them. Each lane belongs to one firm. The council has two rules. The lanes must join all villages, with as few lanes as possible. And each firm may build at most one lane, so that nobody can say that one firm got too much. Can both rules hold together? @fig:mati-opening shows the lanes. The number on a lane is its firm.

::: figure fig:mati-opening {fig=c7-mati-opening width=0.95}
Six villages, nine possible lanes a to i, and the firm of each lane. On the left, the thick lanes a, b, c, d were taken one after the other, and no fifth lane fits. On the right, the thick lanes c, e, f, g, h join all villages, and each of the five firms builds one of them.
:::

A set of lanes without a cycle and a set of lanes with different firms are both good sets of a well-known kind. Each kind is a *matroid*, and for one matroid the greedy algorithm always succeeds. For both rules together it can get stuck, as the picture on the left shows. This is the point where a new idea is needed: not a better first choice, but a chain of exchanges that repairs the choice. The chain here takes back three lanes and adds four.

The same method solves problems that look different at first. It finds matchings in a bipartite graph. It packs spanning trees into a graph, and it covers a graph with forests. And each time it stops, it hands over a small certificate which proves that no larger solution exists.

One matroid is easy, and two matroids can be handled by this chapter. With three matroids the problem is NP-hard. So we work at a border.

## Goals

After this chapter you can:

- compute ranks, circuits, duals and minors of small matroids;
- read a proof of optimality from the greedy algorithm;
- prove with a set $S$ that no larger common independent set of two matroids exists;
- draw the exchange graph and improve a solution along a shortest path;
- decide how many spanning trees without a common edge a graph has, and how many forests cover it;
- split weights in two parts to prove that a common base is a heaviest one;
- recognize problems about two matroids, and say why three matroids are too many.

## Prerequisites

From D12 you need the definition of a [[matroid]] (@def:grd-matroid), its bases (@def:grd-matroid-base), the [[graphic-matroid|matroid of a graph]] (@prop:grd-graphic-is-matroid) and the greedy algorithm (@alg:grd-matroid-greedy). From Chapter 2 you need duality (@prop:pldy-duality) and totally dual integral systems (@def:pldy-tdi). Chapter 3 has the spanning tree polytope (@thm:spst-tree-polytope), and Chapter 7 has [[totally-unimodular-matrix|totally unimodular matrices]] (@def:tuni-tu). From D1 you need the counts of edges in forests (@prop:tree-forest-edges) and the theorems of Kőnig and Hall (@thm:konig, @thm:hall). From D3 you need the dual of a plane graph (@def:kur-dual). Section 8.9 uses [[np-complete|NP-complete]] problems.
