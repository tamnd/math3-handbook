---
title: "Randomized classes: BPP, RP and ZPP"
---

A walker stands at one end of a row of $30$ rooms. She has no map and no memory of the way she came. In each room she tosses two coins: one of the four results sends her to the left, one to the right, and with the other two she stays. @fig:bppr-walk shows where she can be after $1000$ steps: almost equally likely in each room.

::: figure fig:bppr-walk {fig=d14-bppr-walk width=0.95}
The probability that the walker is in each of the $30$ rooms, after $0$, $10$, $100$ and $1000$ steps. The dashed line is the value $\frac{1}{30}$. At an end of the row, a move out of the row is replaced by a stay.
:::

So a machine with coins and almost no memory finds each room that can be reached. The price is an error: with a small probability it says "there is no way" and is wrong. This chapter asks what machines with coins can do when a small error is allowed, and whether the coins are needed at all.

## Goals

After this chapter you can:

- define the classes $\mathrm{RP}$, $\mathrm{BPP}$, $\mathrm{ZPP}$ and $\mathrm{PP}$ by the errors of machines that toss coins, and compare them with $\mathrm{NP}$ and $\mathrm{PSPACE}$;
- make an error exponentially small by a vote, and count the runs;
- test if an arithmetic circuit computes the zero polynomial;
- prove that $\mathrm{BPP}$ is in the second level of the polynomial hierarchy;
- find a path in an undirected graph with a random walk in logarithmic space;
- use the eigenvalues of a regular graph to count the edges between two sets of vertices;
- build an expander graph of each size, with proof.

## Prerequisites

You need the machines and clocks of Chapter 1, logarithmic space from Chapter 3, and the hierarchy of Chapter 4 for @sec:bppr-sigma-two. The bounds for sums are in P1 (Chapters 4 and 10). Sections 5.6 to 5.8 use the eigenvalues of symmetric matrices (A1, Chapter 12).
