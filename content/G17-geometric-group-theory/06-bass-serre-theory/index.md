---
title: "Bass-Serre theory"
---

A tree is a poor space: between two points there is only one way. So a group that acts on a tree cannot hide much. In @fig:bsth-opening three groups act on trees, and the quotient graphs below are small. The quotient graph alone does not give the group back. But if we also write the stabilizers at its vertices and edges, then we get the whole group.

::: figure fig:bsth-opening {fig=g17-bsth-opening width=1.0}
Three groups act on trees. Below each tree is its quotient graph. For $D_\infty$ the hollow vertices are the middle points of the old edges.
:::

Free groups, amalgams and the groups $BS(m, n)$ are examples. The theory gives normal forms for them, and it describes their subgroups without a computation with words. With the tree of Chapter 5 it proves the theorem of Stallings: a group with more than one end splits over a finite group. At the end we meet groups for which no such splitting exists.

## Goals

After this chapter you can:

- find the quotient graph and the stabilizers of an action on a tree;
- decide with normal forms and with Britton's lemma whether a word is $1$;
- write a group that acts on a tree as an amalgam, an HNN extension or a graph of groups;
- write a matrix of $SL(2, \mathbb{Z})$ as a word in two generators of finite order;
- prove that a group fixes a vertex of each tree.

## Prerequisites

You need trees and maximal trees (@def:svk-graph, @def:svk-maximal-tree), amalgams (@def:svk-amalgam), presentations (@def:pres-presentation) and the groups of @sec:wmet-gallery. Section 6.7 uses cuts and the structure tree of Chapter 5 (@thm:gend-structure-tree). As before, groups act from the left and $[x, y] = xyx^{-1}y^{-1}$.
