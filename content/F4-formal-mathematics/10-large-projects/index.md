---
title: Large projects and blueprints
---

Chapter 9 formalized one chapter of a book. One person can do that in a few weeks. A theorem whose proof fills a long paper, or several papers, needs more: many people, months or years, and a plan that lets them work at the same time without getting in each other's way. This chapter is about such projects. @fig:blue-opening shows the plan of one of them on one day of its work: each dot is a definition or a lemma, and its colour tells how far the work on it has come.

::: figure fig:blue-opening {fig=f4-blue-opening width=1.0}
The dependency graph of the PFR project of Section 10.4 on the evening of 21 November 2023, nine days after the start. The graph is the final one, with 94 nodes; on that day the blueprint had 84 of them. A line joins each node to each node that uses it, from left to right. Teal dots are proved in Lean, open teal dots are stated in Lean, blue dots are ready to start, and grey dots wait for other nodes. The data come from the history of the project.
:::

Section 10.1 tells the history of the large formal proofs, from Automath to the Kepler conjecture. Section 10.2 defines a blueprint and its dependency graph, and proves that the work on a blueprint can always go on until all is done. Sections 10.3, 10.4 and 10.5 look at three projects in Lean: the Liquid Tensor Experiment, the proof of the PFR conjecture, and the project on Fermat's Last Theorem. Section 10.6 shows how you can take part in such a project.

## Goals

After this chapter you can:

- name the large formal proofs from 1967 to today, with their systems and what each one taught;
- read a blueprint: its nodes, its dependency graph and the colours of its nodes;
- write a blueprint for a chapter of mathematics, and order its nodes so that each comes after the nodes that it uses;
- find the nodes that are ready now, and plan the work of several people on a blueprint;
- say how the Liquid Tensor Experiment, the PFR project and the FLT project were organized, and what they changed;
- take a node of a project, prove it on a branch, and bring it through review.

## Prerequisites

You need Chapters 1 to 9 of this book, in particular `sorry` and `#print axioms` (@def:ide-sorry) and the plan of a formalization in Section 9.1. From mathematics you need directed graphs (@def:kcon-directed-graph) and topological orders (@def:dig-topological-order) from D3, or the short summary of them in Section 10.2. Sections 10.3 to 10.5 talk about research mathematics. You do not need to understand it: the chapter explains what it needs, and the point is how the work was organized.
