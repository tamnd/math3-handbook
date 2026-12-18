---
title: Floating point arithmetic and backward stability
---

Four numbers near $10^8$ have the variance 30. One formula computes it in double precision as 30, another as $29.33$, and after a shift of the data to $10^9$ the second formula gives a negative variance. Both formulas are correct in exact arithmetic. The difference lies in the rounding errors that each one makes and in the way those errors meet the data. This chapter gives the tools to tell such algorithms apart before they run.

The main tool is backward error analysis. Instead of following each rounding error forward to the result, it asks for which data the computed result is exact. If those data are close to the given data, the algorithm is backward stable, and the forward error is at most the condition number of Chapter 1 times the backward error, as @fig:bks-backward-forward shows. The chapter proves error bounds for inner products, matrix products and triangular systems in this way. It finds the backward error of an approximate solution of $Ax = b$ in two measures, normwise and componentwise. Then it turns to the formats of modern hardware: half precision, bfloat16, stochastic rounding and mixed precision.

::: figure fig:bks-backward-forward {fig=c3-bks-backward-forward width=0.9}
The data $x$ and the results $y = f(x)$. The algorithm takes $x$ to $\hat{y}$. When $\hat{y} = f(x + \Delta x)$ for a small $\Delta x$, the algorithm is backward stable, and the forward error $\lVert \hat{y} - y \rVert$ is at most about the condition number times the backward error.
:::

The programs are in `examples/C3/fpa/`, and each figure is drawn by a program in `figs/C3/` that checks its numbers.

## Goals

After this chapter you can:

- explain why two formulas for the same quantity can differ by many digits, and use Welford's update for the variance;
- give $u$, the range and the smallest normal number of double, single, half precision and bfloat16, and round a number to a format by hand;
- prove and use the rules for $\gamma_n$;
- bound the error of an inner product in any order of summation, and of a matrix product entry by entry;
- define forward, backward and mixed stability, and derive a forward error bound from a backward one;
- prove that the outer product is forward stable but not backward stable;
- compute the normwise and the componentwise backward error of an approximate solution of $Ax = b$, and prove the formulas of Rigal and Gaches and of Oettli and Prager;
- bound the forward error of substitution by the componentwise condition number;
- compute a running error bound, state the probabilistic bound of order $\sqrt n \, u$, and explain stagnation and stochastic rounding.

## Prerequisites

From C1 you need the [[floating-point-number|floating point numbers]] (@def:flp-system), the [[unit-roundoff|unit roundoff]] (@def:flp-unit-roundoff), the [[standard-model-floating-point|standard model]] (@def:flp-standard-model), the error of recursive and pairwise summation (@thm:flp-recursive-sum, @prop:flp-pairwise), the [[forward-error|forward error]] and the [[backward-error|backward error]] (@def:flp-forward-backward), and the [[relative-condition-number|relative condition number]] (@def:flp-condition-number). You also need the error of a triangular solve (@thm:dls-triangular-backward) and [[iterative-refinement|iterative refinement]] (@def:dls-refinement). From A2 you need $\gamma_n$ (@lem:nla-gamma), the error of an inner product (@prop:nla-dot), the definition of a [[backward-stability|backward stable]] algorithm (@def:nla-backward-stable) and Strassen's identity (@prop:tp-strassen). From Chapter 1 you need dual vectors (@def:cond-dual-norm), the norm of a rank-one matrix (@lem:cond-rank-one), the perturbation theorem (@thm:cond-perturbation) and the componentwise condition numbers (@def:cond-skeel).
