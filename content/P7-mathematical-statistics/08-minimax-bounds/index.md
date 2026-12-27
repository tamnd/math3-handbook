---
title: "Nonparametric estimation and minimax lower bounds by Le Cam, Fano and Assouad"
---

How well can we estimate a whole function from $n$ observations? The error falls more slowly than for a mean (@fig:mnlb-price). This chapter has methods with an error of a certain order, and proofs that no method has a better one in the worst case.

::: figure fig:mnlb-price {fig=p7-mnlb-price width=0.8}
The error against the number $n$ of observations, both on logarithmic axes. The solid curve is the mean integrated squared error of the kernel estimate of a normal density with the best bandwidth. The dashed line is the error $\frac1n$ of the sample mean. The dotted line has the slope $-\frac45$.
:::

## Goals

After this chapter you can:

- find the bias, the variance and the best bandwidth of kernel estimates and local polynomials;
- prove a lower bound for all estimators with two laws, with many laws, or with a cube of laws;
- choose between these three methods;
- estimate a sequence of normal means by projections, linear rules and thresholds;
- say what an answer costs that protects the person who gives it.

## Prerequisites

Chapter 2: @prop:dcsn-mean-minimax. Chapter 4: @prop:umpt-error-sum, @eq:umpt-affinity-bounds, @prop:umpt-affinity-bounds. P1: @thm:hoeffding. P2: @def:desc-kde. P8: @thm:lsi-variational, @eq:lsi-pinsker.

The letter $\varepsilon$ is a noise level in Sections 8.7 and 8.8 and a level of privacy in Section 8.9. The letter $K$ is a kernel or a bump. The total variation distance is $d_{TV}(P, Q) = \sup_A \lvert P(A) - Q(A) \rvert$.

The programs are in `examples/P7/rates/`.
