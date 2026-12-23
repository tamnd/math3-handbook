---
title: Matrix concentration inequalities
---

Chapter 1 bounds a sum of independent numbers through the mean of its exponential. In this chapter the terms are independent symmetric matrices, and we want the norm of the sum. For numbers $e^{a+b} = e^a e^b$, but for matrices this rule fails.

@fig:mci-opening shows the failure for the matrices $A = \operatorname{diag}(1, -1)$ and $B$ with the rows $(0, 1)$ and $(1, 0)$.

::: figure fig:mci-opening {fig=p8-mci-opening width=1.0 panels=2}
Images of the unit circle, dotted. (a) Under $e^A$, solid, and $e^B$, dashed. (b) Under $e^{A+B}$, solid, and under the symmetric matrix $e^{A/2} e^B e^{A/2}$, dashed. The half-axes of an ellipse are the eigenvalues. In (b) their sum is $4.356$ for the solid ellipse and $4.762$ for the dashed one.
:::

The trace of $e^{A+B}$ is at most the trace of $e^A e^B$, for all symmetric $A$ and $B$. This inequality and a stronger one of Lieb carry the proofs of Hoeffding and Bernstein over to matrices. The price is a factor $n$, the dimension, in front of the exponential function. The entries of one summand may depend on each other. So the bounds apply to random graphs, to samples of columns and to incomplete tables.

## Goals

After this chapter you can:

- compare symmetric matrices, and say which functions keep the order;
- prove the inequality of Golden and Thompson and the concavity theorem of Lieb;
- bound the norm of a sum of independent matrices by its variance;
- say when the logarithm of the dimension is needed;
- apply the bounds to graphs, matrix products and tables with missing entries;
- compute functions of a symmetric matrix by rotations.

## Prerequisites

Chapter 1: @thm:sgv-bernstein-bounded, @prop:sgv-gaussian-maximum, @prop:sgv-degrees. Chapter 5: @thm:lsi-variational. Chapter 6: @thm:rmn-upper. P1: @thm:markov-inequality, @thm:chebyshev-inequality, @thm:union-bound. A1: @thm:spectral-real, @thm:exp-diagonal, @thm:norm-sigma, @thm:eckart-young. A2: @cor:man-weyl. N6: @thm:fub-tonelli, @prop:lsp-jensen, @thm:lsp-holder, @thm:mct-dominated.

All matrices are real. The letter $n$ is the dimension, and $N$ is the number of summands. The norm $\lVert A \rVert$ is the largest singular value (@thm:norm-sigma), which for a symmetric $A$ is the largest absolute value of an eigenvalue, and $\lVert A \rVert_F$ is the Frobenius norm. The largest and the smallest eigenvalue are $\lambda_{\max}(A)$ and $\lambda_{\min}(A)$. The signs $\varepsilon_1, \varepsilon_2, \ldots$ are independent and take the values $1$ and $-1$ with the probability $\frac12$ each. The mean of a random matrix is the matrix of the means of its entries.

The programs are in `examples/P8/matrixsums/`.
