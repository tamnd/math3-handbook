---
title: "Flag algebras"
---

A graph with a million vertices has no triangle. How many edges can it have? You cannot look at all of it, so you take a sample. You choose three vertices at random and write down how many edges you see. After many samples you know how often you see 0, 1 or 2 edges, and you never see 3. @fig:flga-opening shows the four cases.

::: figure fig:flga-opening {fig=d7-flga-opening width=1}
The four graphs on three vertices. Under each graph is the part of the three pairs that are edges: $0$, $\frac13$, $\frac23$ and $1$. If $d_0, d_1, d_2, d_3$ are the chances to see these graphs in a random sample, then the edge density of the large graph is $\frac13 d_1 + \frac23 d_2 + d_3$. In a graph with no triangle $d_3 = 0$.
:::

The samples give the edge density of the whole graph. They also obey a second rule, which comes from a square: the average of a square is never negative. The two rules together already prove Mantel's theorem, that at most half of all pairs are edges, up to an error that goes to 0.

This is a small case of a machine. We look at samples of $m$ vertices, for a fixed small $m$. We use rules that come from squares, and we look for the best combination of them. In 2007 A. A. Razborov gave the machine its algebra [@razborov2007]. Since then a computer can search for the squares, and it has found proofs that nobody had found by hand.

One of them is the aim of this chapter. A graph with no triangle can still have many cycles of length five. In 1984 Erdős asked for the largest number, and he expected $(n/5)^5$ for $n$ vertices. The answer came after 28 years, and it came from this machine. You will see a complete proof, with a certificate of seven squares that you can check with a pencil or with a short program.

## Goals

After this chapter you can:

- list the flags of a type, compute their densities, and use the chain rule;
- multiply flags, and say what the error is when you multiply densities in a finite graph;
- pass from a sequence of graphs to a limit, and compute with it as with numbers;
- average a square over the marked vertices, and get an inequality for densities;
- prove Mantel's theorem and Goodman's theorem in a few lines of algebra;
- write and check a certificate for an upper bound, with exact rational numbers;
- prove that a triangle-free graph with $n$ vertices has at most $(n/5)^5$ pentagons;
- say what is proved, and what is only computed, about $K_4^{(3)}$ and about the densities of triangles and edges.

## Prerequisites

You need [[induced-subgraph|induced subgraphs]], [[graph-isomorphism|isomorphisms of graphs]] and Mantel's theorem (@thm:tur-mantel). From A1 you need [[positive-semidefinite|positive semidefinite]] matrices. From Chapter 2 you need the [[hypergraph-turan-density|Turán density]] of a hypergraph and blow-ups (@def:esst-blowup). @sec:flga-triangle-density uses one exercise of Chapter 6 (@exr:sset-lovasz-steps). From probability you need only finite sample spaces and mean values.

All graphs are finite, with no loops and no multiple edges. A graph is $H$-free if it has no subgraph isomorphic to $H$, induced or not. We write $G[S]$ for the induced subgraph of $G$ on a set $S$ of vertices, $\overline{G}$ for the complement, and $[k] = \{1, \dots, k\}$ with $[0] = \emptyset$. A *pentagon* is a cycle of length five.
