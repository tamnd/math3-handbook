---
title: Dependent random choice
---

A bipartite graph has two parts $X$ and $Y$ with 12 vertices each, and each pair $x, y$ is an edge with probability $1/2$. Can we find a large set $U$ in $X$ in which every two vertices have many common neighbors? In a general dense graph some pairs have few common neighbors, and a random subset of $X$ contains many of them. @fig:drch-opening shows a better way.

::: figure fig:drch-opening {fig=d4-drch-opening width=1}
A random bipartite graph with 12 vertices in each part and 74 edges (seed 1). (a) Two random vertices of the bottom part, in the accent color. (b) Their common neighborhood $A$, the 3 top vertices adjacent to both. The mean size of $A$ is $3.74$, and the bound of @sec:drch-opening is $3.17$.
:::

Pick a few random vertices $T$ in $Y$, and let $A$ be the set of their common neighbors in $X$. A pair with few common neighbors is unlikely to lie in $A$, since all of $T$ must fall among these neighbors. The vertices of $A$ are not chosen independently, and this gives the method its name.

The chapter proves the lemma behind the method and applies it to Turán numbers, Ramsey numbers and subdivisions.

## Goals

After this chapter you can:

- compute the bound $d^t / n^{t-1} - \binom{n}{r} (m/n)^t$ of the lemma, and choose the best $t$;
- prove the lemma of dependent random choice with linearity of expectation and Jensen's inequality;
- embed a bipartite graph $H$ into a set $U$ in which every $r$ vertices have at least $\lvert V(H) \rvert$ common neighbors;
- prove $\operatorname{ex}(n, H) = O(n^{2 - 1/r})$ when each vertex of one part of $H$ has degree at most $r$;
- prove $r(H) \le \Delta \, 2^{\Delta + 3} \, n$ for a bipartite graph $H$ with $n$ vertices and maximum degree $\Delta$, and bound the Ramsey numbers of cubes;
- find the 1-subdivision of $K_k$ for each $k \le \varepsilon^{3/2} \sqrt{n}$ in a graph with $\varepsilon n^2$ edges;
- run the method as a program, and compare the size of the set it finds with the lemma.

## Prerequisites

From D1 Chapter 9 you need [[neighbourhood|neighborhoods]], [[bipartite-graph|bipartite graphs]], [[complete-bipartite-graph|complete bipartite graphs]] (@def:graph-complete-bipartite) and the [[hypercube-graph|hypercube]] $Q_d$ (@def:graph-hypercube). From D1 Chapter 14 you need [[ramsey-number|Ramsey numbers]] (@def:ramsey-number). From D3 Chapter 8 you need [[extremal-number|extremal numbers]] (@def:tur-extremal-number) and the bound of Kővári, Sós and Turán (@thm:tur-kst). D3 Chapter 5 defined [[degenerate-graph|degenerate graphs]] (@def:vcol-degenerate), and D3 Chapter 12 defined a [[graph-subdivision|subdivision]] (@def:kur-subdivision). From P1 you need Jensen's inequality for a [[convex-function|convex]] function (@thm:jensen). You need linearity of expectation (@thm:linearity-expectation-finite) from D1 Chapter 15, and from Chapter 2 the [[deletion-method|deletion method]] (@thm:altr-independent).
