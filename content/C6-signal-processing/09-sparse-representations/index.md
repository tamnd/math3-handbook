---
title: "Sparse representations"
---

A signal of 256 samples rises from $0$ to $2.4$, falls to $-2$ and jumps to $3$ (@fig:sprs-coefficients). We keep its 20 largest coefficients in an orthonormal basis and drop the other 236. In the basis of the samples the error is 92 percent of the norm of the signal. In the Fourier basis it is 20 percent, and in the Haar basis 2.9 percent.

::: figure fig:sprs-coefficients {fig=c6-sprs-coefficients width=0.95}
Left: the signal. Right: the sizes of its 60 largest coefficients in three orthonormal bases, in falling order, on a logarithmic scale.
:::

So a signal can need few terms in one basis and many in another. We first measure how well $k$ terms can do, and we remove noise by dropping small coefficients. Then we leave the orthonormal bases. A larger family of vectors gives more ways to write a signal, and we look for the way with the fewest terms. That search is hard in general. Two methods solve it when the vectors are far enough from parallel: a greedy one, and a linear program. At the end we learn the family from data.

## Goals

After this chapter you can:

- find the best approximation of a vector with $k$ terms and bound its error;
- compare the Haar basis and the Fourier basis on signals with jumps;
- clean a noisy record by thresholding, and explain the choice of the level;
- compute the spark and the coherence of a matrix, and decide whether a sparse representation is unique;
- run orthogonal matching pursuit by hand and by program;
- write basis pursuit as a linear program, and prove with a certificate that a vector solves it;
- learn a dictionary from data, and say what the method guarantees.

## Prerequisites

From A1 you need least squares (@thm:least-squares-unique) and null spaces (@def:null-space). From N7 you need orthogonal projections (@thm:hilb-decomposition), Parseval's identity (@thm:hilb-parseval) and the Haar system (@prop:hilb-haar-complete). From P1 you need the normal law (@def:normal-law) and the bound for a union of events (@thm:union-bound). From C4 you need soft thresholding (@def:prox-soft-thresholding) and linear programs (@def:lpsx-linear-program). @sec:sprs-uncertainty continues the Donoho-Stark inequality (@thm:uncp-donoho-stark).

Here $\mathbb{K}$ is $\mathbb{R}$ or $\mathbb{C}$, and $\langle u, v \rangle = \sum_i \overline{u_i} v_i$. The norm $\lVert x \rVert$ without a subscript is the Euclidean one. A matrix $A$ has $m$ rows and $N$ columns $a_1, \dots, a_N$. For a set $S$ of indices, $A_S$ is the matrix of the columns $a_j$ with $j \in S$, and $x_S$ holds the entries of $x$ with these indices.
