---
title: "Ends of groups"
---

Take a road that is infinitely long in both directions, and close a piece in the middle. Two parts that are infinite remain. Now take an infinite plane and remove a disc. One part remains, however large the disc is. In an infinite tree that branches at each vertex the parts become more and more when the disc grows (@fig:gend-opening).

::: figure fig:gend-opening {fig=g17-gend-opening width=1.0}
The Cayley graphs of $\mathbb{Z}$, $\mathbb{Z}^2$ and $F_2$ without the ball of radius $1$. The removed vertices are hollow. In $\mathbb{Z}$ two infinite parts remain, in $\mathbb{Z}^2$ one, and in $F_2$ twelve.
:::

The number of parts that stay infinite is the number of *ends*. It is the same for each finite generating set of a group. A finitely generated group has $0$, $1$, $2$ or infinitely many ends, and nothing in between. If there are at least two ends, then a few edges cut the Cayley graph into two infinite sides. From such cuts we construct a tree on which the group acts. This is the main theorem of the chapter.

## Goals

After this chapter you can:

- find the ends of a graph, and prove that a quasi-isometry keeps them;
- prove that a group has one end, by paths around a finite set;
- recognize the groups with two ends as the groups that contain $\mathbb{Z}$ with finite index;
- find the narrow cuts of a Cayley graph, and count edges at the four corners of two cuts;
- construct a tree from a set of nested cuts, and describe the action of the group on it.

## Prerequisites

You need Cayley graphs (@def:cos-cayley-graph), trees (@def:svk-graph), free products (@def:svk-free-product), the word metric (@def:wmet-word-metric) and the examples of @sec:wmet-gallery. From Chapter 2 you need quasi-isometries (@def:qiso-quasi-isometry) and the lemma of Švarc and Milnor (@thm:qiso-svarc-milnor). Section 5.3 uses the Cantor set (@def:cpt-cantor-set).

In this chapter a *graph* is connected, has at least one vertex and has no multiple edges. Its edges have length $1$. It is *locally finite* if each vertex has only finitely many edges. $V$ is the set of vertices, and $d$ is the distance on $V$. A set of vertices is *connected* if any two of its points are joined by a path inside the set. For a finite generating set $S$ of a group $G$ we use the simple Cayley graph of @sec:wmet-graph, so an element of order $2$ in $S$ gives one edge and not two. The group $G$ acts on it from the left, and this action on the vertices is free.
