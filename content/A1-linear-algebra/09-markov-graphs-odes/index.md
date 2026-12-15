---
title: Markov chains, graphs and differential equations
---

Many processes change step by step, or from moment to moment, by a rule that is linear. The share of a population in the city and in the suburbs next year is a fixed combination of the shares this year. The rank of a web page is a weighted sum of the ranks of the pages that link to it. The rates of change of two quantities in a chemical reaction or a predator-prey model are, near a balance point, combinations of the two quantities. In each case a matrix $A$ moves a state $\mathbf{x}$, and we ask where the state goes in the long run.

::: figure fig:dynamics-opening {fig=a1-dynamics-opening width=0.75}
The flow of $\mathbf{x}' = A\mathbf{x}$ for $A = \begin{bmatrix} 1 & 1 \\ 4 & 1 \end{bmatrix}$. Each curve is a solution, and the arrows show its direction. The two eigenlines (in the accent colour) carry straight solutions: on the line through $(1, 2)$ they move out like $e^{3t}$, and on the line through $(1, -2)$ they move in like $e^{-t}$. Every other solution comes in along the second line and leaves along the first.
:::

@fig:dynamics-opening shows the answer for one system of differential equations. The solutions curve, but two lines carry straight solutions: the eigenlines of $A$. Along one of them the solution grows like $e^{3t}$, and along the other it decays like $e^{-t}$, where 3 and $-1$ are the eigenvalues. Every solution is a combination of these two, so in the long run each solution follows the eigenline of the larger eigenvalue. This is the idea of the whole chapter: the eigenvalues and eigenvectors of Chapter 8 decide the long-run behaviour.

The chapter treats three kinds of system. A Markov chain moves probabilities by a matrix whose columns add up to 1. Such a matrix always has the eigenvalue 1, and its eigenvector is the steady state that the chain approaches; the ranking of web pages by PageRank is an example. A graph has a Laplacian matrix, whose null space counts the pieces of the graph and whose second eigenvalue measures how well the graph hangs together. A system of differential equations $\mathbf{x}' = A\mathbf{x}$ has the solution $e^{tA}\mathbf{x}_0$, with the exponential of a matrix, and the real parts of the eigenvalues of $A$ decide whether the solutions grow or die out.

## Goals

After this chapter you can:

- write a Markov chain as $\mathbf{x}_{k+1} = P\mathbf{x}_k$, find its steady state, and say when the chain converges to it;
- build the PageRank matrix of a small web and compute the ranks by the power method;
- write the incidence and Laplacian matrices of a graph, and read the number of connected pieces from the null space of the Laplacian;
- solve $\mathbf{x}' = A\mathbf{x}$ from the eigenvectors of $A$, and sketch the phase portrait of a $2 \times 2$ system;
- compute $e^{tA}$ for a diagonalizable matrix, and for a few matrices that are not diagonalizable;
- decide from the eigenvalues whether a differential equation or an iteration is stable.

## Prerequisites

You need the [[eigenvalue|eigenvalues]], [[eigenvector|eigenvectors]] and [[diagonalizable]] matrices of Chapter 8, with the formula $A^k = PD^kP^{-1}$ of @sec:recurrences, the power method of @sec:power-method and the real form of @sec:complex-eigenvalues. From Chapter 3 you need the [[adjacency-matrix|adjacency matrix]] of a graph and the walks of @sec:walks. @sec:laplacian uses the [[null-space|null space]] of Chapter 4 and, for one remark, the spectral theorem of Chapter 12. @sec:linear-odes and @sec:matrix-exponential use a little calculus: the derivative of $e^{at}$, of $\cos t$ and of $\sin t$, the product rule, and the fact that a function with derivative zero on an interval is constant. Each section says which of these facts it uses.
