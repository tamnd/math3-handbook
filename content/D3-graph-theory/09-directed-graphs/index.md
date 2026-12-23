---
title: Directed graphs and tournaments
---

Five teams play a round robin: each pair of teams plays once, and one of the two wins. Draw an arrow from the winner to the loser, and you get a tournament, as in @fig:dig-opening. Who is the best team? The team with the most wins need not beat everybody. But it beats each other team directly, or it beats a team that beats it. Such a team is a king, and every tournament has one.

::: figure fig:dig-opening {fig=d3-dig-opening width=0.42}
A round robin of five teams. An arrow goes from the winner to the loser. Team $a$ wins three games and is a king: it reaches each other team along at most two arrows. Team $e$ wins one game only.
:::

Chapter 1 defined directed graphs and used them to find disjoint paths. This chapter studies them for their own sake. A directed graph without directed cycles has a linear order in which all arcs go forward. A general directed graph splits into strong components, and the components form a directed graph without directed cycles. Tournaments have Hamiltonian paths, and in a strong tournament on $n$ vertices each vertex lies on directed cycles of every length from 3 to $n$. Landau found which sequences of wins are possible. The longest directed paths over all orientations of a graph give its chromatic number. Euler's theorem for directed graphs builds the de Bruijn sequences, and an induction finds a set of vertices close to all others in every directed graph.

## Goals

After this chapter you can:

- find a topological order of a directed graph without directed cycles, and the strong components of any directed graph by Tarjan's algorithm;
- prove Robbins's theorem on strong orientations;
- prove that every tournament has a Hamiltonian path, and that a strong tournament on $n$ vertices has a cycle of each length from 3 to $n$ through each vertex;
- prove Landau's theorems on kings and on score sequences, and test a sequence;
- prove the Gallai-Roy theorem and Stanley's count of the acyclic orientations;
- build de Bruijn sequences from Euler circuits;
- find the kernel of a directed graph without directed cycles, and a semi-kernel of any directed graph.

## Prerequisites

From D1 you need [[walk|walks]], [[graph-path|paths]] and [[graph-cycle|cycles]], [[depth-first-search|depth-first search]] (@alg:dfs), [[bridge|bridges]], [[eulerian-circuit|Eulerian circuits]] with Euler's theorem (@thm:euler-trail), Hall's theorem (@thm:hall), the [[chromatic-number|chromatic number]] (@def:chromatic-number) and [[word|words]] over an alphabet. From Chapter 1 you need [[directed-graph|directed graphs]] with their degrees (@def:kcon-directed-graph, @eq:kcon-directed-handshake) and closed-ear decompositions (@thm:kcon-closed-ears). From Chapter 5 you need the chromatic polynomial and Stanley's theorem (@thm:vcol-stanley). From Chapter 7 you need [[graph-orientation|orientations]] (@def:lcol-orientation) and [[digraph-kernel|kernels]] (@def:lcol-kernel).
