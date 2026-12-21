---
title: Matrix completion
---

Hide half of the pixels of the 1797 digits of Chapter 3 at random. @fig:mcp-opening shows six digits before and after, and the same six digits with the hidden pixels filled in by a method of this chapter. The method knows nothing about digits. It assumes only that the matrix of all the images has low rank, approximately.

::: figure fig:mcp-opening {fig=c5-mcp-opening width=1}
The first six digits (top), the same digits with the pixels hidden by the mask of seed 12 at the fraction $\frac12$ in colour (middle), and the digits completed by soft-impute (bottom). Over all 1797 digits the completion has the relative error 0.406 on the hidden pixels.
:::

A matrix of rank $r$ has far fewer free numbers than entries, so a fraction of the entries can fix the rest. The rank is not convex, and a search for the matrix of least rank that agrees with the samples is hard. The nuclear norm, the sum of the singular values, takes its place. Its proximal operator shrinks the singular values, and an algorithm that alternates this shrinkage with the filling of the hidden entries completes the digits. A factorization $U V^{\mathsf T}$ with a few columns gives a second method, alternating least squares, which a variational formula of the nuclear norm ties to the first.

The programs are in `examples/C5/complete/`.

## Goals

After this chapter you can:

- compute the nuclear norm and its subdifferential, and prove its variational form;
- prove that the proximal operator of the nuclear norm soft thresholds the singular values;
- explain with an example why some matrices of low rank cannot be completed, and state the recovery theorem for incoherent matrices;
- complete a matrix by soft-impute along a path of penalties, and prove that each step decreases the objective;
- complete a matrix by alternating least squares, with one ridge regression for each row;
- state the decomposition of a matrix into a low rank part and a sparse part.

## Prerequisites

From A1 you need the [[singular-value|singular values]] and the [[svd|SVD]] (@thm:svd) and the [[rank-of-matrix|rank]]. From C3 you need the [[schatten-norm|Schatten norms]] (@def:cond-schatten), the trace inequality of von Neumann (@eq:cond-trace-inequality), the [[dual-norm|dual norm]] (@def:cond-dual-norm) and the [[low-rank-approximation|truncated SVD]] (@prop:svdc-truncated-error). From C4 you need the [[subdifferential]] (@def:cvxf-subgradient, @prop:cvxf-optimality-subgradient), the [[proximal-operator|proximal operator]] (@def:prox-operator, @prop:prox-characterization), [[soft-thresholding|soft thresholding]] (@def:prox-soft-thresholding) and the [[admm|alternating direction method]] (@def:prox-admm). From P2 you need [[ridge-regression|ridge regression]] (@prop:ols-ridge-svd). From this volume you need the missing data of Chapter 1 (@def:dmx-missing-mechanisms) and the Eckart-Young-Mirsky theorem of Chapter 3 (@thm:eym-mirsky-approximation).
