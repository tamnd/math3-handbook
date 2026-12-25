---
title: Codes from sparse graphs
---

Chapter 4 showed that good codes exist at every rate, but it gave no fast decoder for them. By @prop:lcod-hard we cannot expect a fast decoder that works for all linear codes. So we ask for one family of codes.

The question is this. Is there an asymptotically good family of codes with a decoder that corrects a fixed fraction of wrong letters with $O(n)$ operations at length $n$?

This chapter answers yes. Both the distance and the decoder come from one property of a graph.

## The graph of a check matrix

::: definition def:expc-tanner (Tanner graph)
Let $H = (h_{ji})$ be an $m \times n$ matrix over $\mathbb{F}_q$, and let $C = \{x \in \mathbb{F}_q^n : Hx^{\mathsf T} = 0\}$. The **Tanner graph** of $H$ is the [[bipartite-graph|bipartite graph]] with the $n$ positions on the left and the $m$ rows of $H$, called checks, on the right. Position $i$ and check $j$ are joined exactly when $h_{ji} \ne 0$. We also call it a Tanner graph of the code $C$.
:::

::: lean def:expc-tanner
:::

The rows of $H$ may be dependent here, so $H$ need not be a parity check matrix as in @def:lcod-parity-check. For $q = 2$ the graph determines $H$, and so it determines the code. We write $C(G)$ for the binary code of the graph $G$. A word lies in $C(G)$ exactly when at each check the letters of the joined positions have the sum 0. For $q > 2$ one must also write the entry $h_{ji}$ on each edge.

::: example ex:expc-seven (The Hamming code of length 7)
Let column $i$ of $H$ be the number $i$ in base two, with the lowest digit on top:
$$ H = \begin{bmatrix} 1 & 0 & 1 & 0 & 1 & 0 & 1 \\ 0 & 1 & 1 & 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 1 & 1 & 1 & 1 \end{bmatrix} . $$
In @fig:expc-opening the positions 1, 2 and 4 have degree 1, position 7 has degree 3, and the others have degree 2. Each check has degree 4. The word $1110000$ is a codeword: check 1 reads the positions 1 and 3, check 2 reads 2 and 3, and check 3 reads no letter 1.
:::

## One code, many graphs

A Tanner graph belongs to a matrix, and a code has many matrices. If we add row 1 to row 2, the code stays the same, but check 2 now has the positions 1, 2, 5 and 6. We may also add the sum of two rows as a new row. The code does not change, but the graph has one more check.

A decoder that works on the graph sees these differences. So the question about a decoder becomes a question about good graphs. We want few edges, since each edge costs work. We also want each small set of positions to have many different checks, so that a few errors leave many traces.

::: check chk:expc-opening
1. Which positions does the check $h_1 + h_2 + h_3$ of the matrix in @ex:expc-seven read, where $h_j$ is row $j$?
2. Draw the Tanner graph of the binary code of all words of even weight and length 5, with one check. Draw another one for the repetition code of length 5 with four checks.
3. A binary Tanner graph has a position of degree 0. What is the minimum distance of its code?
:::
