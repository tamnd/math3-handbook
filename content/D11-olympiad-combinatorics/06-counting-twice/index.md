---
title: Double counting and incidence matrices
---

Seven points and seven lines make the small drawing on the left of @fig:dbc-opening. Each line holds three points, and each point lies on three lines. Each two points lie on exactly one line, the side, the median or the circle that joins them. The table on the right writes the same facts as 0s and 1s, a row for each line and a column for each point. Its rows add up to $7 \cdot 3 = 21$, and so do its columns. There are also $\binom{7}{2} = 21$ pairs of points, and each pair lies on one line. That third 21 is a count of the same table, made in a different way.

::: figure fig:dbc-opening {fig=d11-dbc-opening}
Left: the Fano plane, with seven points and seven lines. The lines are the three sides of the triangle, its three medians, and the circle through the midpoints of the sides. Right: its incidence matrix, a row for each line and a column for each point. Each row and each column holds three 1s, and the table holds 21 of them.
:::

Double counting came in D1 Chapter 1 as a way to prove identities. At olympiad strength it proves inequalities. One side of the count is exact, and the other side is a bound. Each pair of judges agrees at most $k$ times. Each pair of points has at most one common neighbour. Each chain holds at most one set of a family. When we put the two sides together, the bound on one side becomes a bound on the whole problem.

Section 1 recalls the method and writes a set system as a table of 0s and 1s. Section 2 counts pairs inside the sets, and uses the convexity of $\binom{x}{2}$ for the judges of IMO 1998. Section 3 gives each cell of the table a weight, for the fixed points of IMO 1987. Section 4 counts paths of length 2 in a graph, and bounds the edges of a graph with no 4-cycle. Section 5 counts chains and circles, for the theorems of Sperner and of Erdős, Ko and Rado.

## Goals

After this chapter you can:

- write a set system as an incidence matrix, and count its 1s by rows, by columns and by pairs;
- derive the counts $nr = mk$ and $\lambda \binom{n}{2} = m \binom{k}{2}$ of a set system, and use them to show that a system cannot exist;
- use the convexity of $\binom{x}{2}$ to turn a count of pairs into a bound, as in IMO 1998, Problem 2;
- solve IMO 1987, Problem 1 by counting the pairs of a permutation and a fixed point, and read the count as an expectation;
- count the paths of length 2 of a graph in two ways, and prove Mantel's bound and the bound for graphs with no 4-cycle;
- prove the LYM inequality with chains, and the Erdős-Ko-Rado theorem with Katona's circle.

## Prerequisites

You need [[double-counting|double counting]] from D1 Chapter 1 and [[binomial-coefficient|binomial coefficients]] from F1 Chapter 7. Section 3 uses [[permutation|permutations]], [[derangement|derangements]] and the [[cycle-decomposition|cycle decomposition]] from D1 Chapters 2, 5 and 8, and the [[expectation-finite|expectation]] and the [[indicator-variable|indicator variables]] of D1 Chapter 15. Section 4 uses the [[vertex-degree|degree]] of a vertex, the handshake lemma and the [[complete-bipartite-graph|complete bipartite graphs]] of D1 Chapter 9. Section 5 uses the [[power-set|power set]] of F1 Chapter 4.
