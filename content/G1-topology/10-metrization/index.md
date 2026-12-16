---
title: Metrization theorems
---

A metric gives a topology: the open sets are the unions of open balls. This chapter asks the converse question. Given a topological space, is there a metric whose balls give its topology? The open sets must then carry all the marks of a metric. Each point has a countable neighbourhood basis of nested balls, as in @fig:metz-opening, and disjoint closed sets have disjoint neighbourhoods.

::: figure fig:metz-opening {fig=g1-metz-opening width=0.9}
(a) In a metric space the balls $B(x, 2^{-n})$ form a countable neighbourhood basis at $x$, and each open set $U$ that contains $x$ contains one of them. (b) The Sorgenfrey line has the countable basis $[x, x + 2^{-n})$ at each point, but its topology comes from no metric.
:::

Section 1 lists the properties that a metrizable space must have, and shows spaces that fail them. Section 2 proves the theorem of Urysohn: a regular second countable space is metrizable. Section 3 treats products. Sections 4 and 5 go past countable bases. They introduce locally finite families and paracompact spaces, prove the theorem of A. H. Stone that metric spaces are paracompact, and state the Nagata-Smirnov theorem, which characterizes the metrizable spaces.

## Goals

After this chapter you can:

- say which properties a metrizable space has, and use them to show that a space is not metrizable;
- prove the Urysohn metrization theorem by an embedding in the cube $[0, 1]^{\mathbb{N}}$;
- write a metric for a countable product of metric spaces, and show that an uncountable product is not metrizable;
- prove that a paracompact Hausdorff space is normal, and that a metric space is paracompact;
- state the Nagata-Smirnov, Bing and Smirnov metrization theorems, and use the long line to show why paracompactness is necessary.

## Prerequisites

From N3 you need metric spaces, compactness in metric spaces and the Hilbert cube (@thm:cpt-sequential-equivalence, @def:cpt-hilbert-cube). From Chapter 6 you need the countability and separation axioms (@def:sax-first-countable, @def:sax-second-countable, @def:sax-regular, @def:sax-normal, @thm:sax-second-countable, @thm:sax-lindelof-normal, @thm:sax-metric-normal). From Chapters 7 and 9 you need the Urysohn lemma, the embedding in a cube and the Tychonoff theorem (@thm:ury-urysohn, @thm:ury-cube-embedding, @thm:tych-tychonoff).
