---
title: Kuratowski's theorem
---

Some graphs can be drawn in the plane without crossings, and some cannot. A drawing with crossings does not settle the question, since a better drawing may exist. @fig:kur-opening shows the cube drawn twice, first with crossings and then without. For $K_{3,3}$ every drawing has a crossing, and D1 proved this with Euler's formula.

::: figure fig:kur-opening {fig=d3-kur-opening width=1.0}
(a) The cube $Q_3$ drawn as a box seen in perspective: two of its edges cross two others. (b) The same graph drawn as a square inside a square, without crossings. (c) The graph $K_{3,3}$, with one crossing, ringed. No drawing of $K_{3,3}$ avoids every crossing.
:::

In 1930 K. Kuratowski found the complete answer [@kuratowski1930]. A graph can be drawn without crossings exactly when it contains no subdivision of $K_5$ and no subdivision of $K_{3,3}$. D1 stated this theorem without a proof. This chapter proves it, and it uses the proof for more: a drawing with straight edges and convex faces, a test for planarity that is an algorithm, and colorings of maps.

The four color theorem says that every planar graph has a coloring with four colors. Its proofs use a computer, and in 2005 G. Gonthier checked a complete proof with a proof assistant [@gonthier2008]. The chapter ends with this formal proof.

## Goals

After this chapter you can:

- work with the dual of a plane graph and with plane triangulations;
- find subdivisions and minors of $K_5$ and $K_{3,3}$ in a graph, and change one kind into the other;
- prove Kuratowski's theorem and Wagner's form of it;
- draw a 3-connected planar graph with straight edges and convex faces by Tutte's method;
- test whether a graph is planar, and give a drawing or a subdivision of $K_5$ or $K_{3,3}$ as the answer;
- explain the discharging method of the four color theorem;
- find the faces and the genus of a rotation system, and prove Heawood's bound for colorings on surfaces.

## Prerequisites

From D1 you need [[plane-graph|plane graphs]] and [[planar-graph|planar graphs]] (@def:plane-graph), [[face-of-plane-graph|faces]] (@def:face) and the Jordan curve theorem for polygons (@thm:col-jordan). You also need Euler's formula (@thm:euler-formula), the bound on the number of edges (@prop:planar-edge-bound) and the five color theorem with [[kempe-chain|Kempe chains]] (@thm:five-color). From this volume you need 3-connected graphs (@def:kcon-k-connected), contractions with Thomassen's lemma (@def:kcon-contraction, @thm:kcon-contractible-edge), ear decompositions (@def:kcon-ear-decomposition), critical graphs (@thm:vcol-critical-degree) and Tait's theorem (@thm:ecol-tait). Section 4 uses the Laplacian quadratic form @eq:gmx-laplacian-form.

All graphs are finite and simple unless we say otherwise. The graphs $K_5$ and $K_{3,3}$ are the [Kuratowski graphs]{.idx}.
