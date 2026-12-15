---
title: "Factors and Petersen's theorem"
---

Six teams play a tournament. Each team plays each other team once, and each team plays one game in each round. How many rounds do they need, and how do we plan them? Each round is a perfect matching of $K_6$, and the five rounds of @fig:fctr-opening use each edge once. A plan of this kind splits the edges of a graph into spanning subgraphs of one type.

::: figure fig:fctr-opening {fig=d3-fctr-opening width=0.5}
A round robin for six teams. Each color is one round, a perfect matching of $K_6$. Round $i$ takes the edge from the center $5$ to $i$ and the edges $\{i - j, i + j\}$ modulo 5 for $j = 1, 2$.
:::

This chapter studies these spanning subgraphs, the factors. A 1-factor is a perfect matching, and a 2-factor is a set of disjoint cycles through all vertices. Petersen proved in 1891 that a cubic graph without bridges has a 1-factor and that every regular graph of even degree has a 2-factor. We prove both, with stronger forms, and then the theorem of Sumner on claw-free graphs. At the end Tutte's gadget turns the search for a subgraph with given degrees into a search for a perfect matching.

## Goals

After this chapter you can:

- split $K_{2n}$ and a regular bipartite graph into perfect matchings;
- show that a regular graph with enough edge connectivity has a perfect matching through or around given edges;
- find a 2-factor of a regular graph of even degree from an Euler circuit, and split $K_{2k+1}$ into Hamiltonian cycles;
- use the claw to show that a graph has a perfect matching;
- turn a question about an $f$-factor into a question about a perfect matching, and solve it with the blossom algorithm.

## Prerequisites

From D1 you need [[regular-graph|regular graphs]], [[eulerian-circuit|Euler circuits]] (@thm:euler-trail), Hall's theorem and @cor:match-regular, Petersen's theorem (@thm:match-petersen) and the round robin of @prop:col-round-robin. From Chapter 1 you need [[k-edge-connected-graph|edge connectivity]]. From Chapter 2 you need Tutte's theorem (@thm:gmat-tutte) and the blossom algorithm (@alg:gmat-blossom).
