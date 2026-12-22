---
title: "Regularity in L² by difference quotients"
---

The equation $-\Delta u = f$ says something about the sum $\partial_{11} u + \dots + \partial_{nn} u$. It says nothing about each term, and nothing about the mixed derivatives. The function $x^2 - y^2$ has the Laplacian $0$, although its second derivatives are not small. Could two large second derivatives not hide behind a small sum?

At a single point they can. On average they cannot. For functions with compact support the integral of $|D^2 u|^2$ is equal to the integral of $(\Delta u)^2$. One number per point, in the sense of $L^2$, controls all second derivatives.

::: figure fig:edq-opening {fig=n11-edq-opening width=0.95}
Level lines for $u = (1 - x^2)^2 (1 - y^2)^2$ in the square $(-1, 1)^2$; positive levels are drawn solid, negative ones dashed. The levels are $\pm 0.7$, $\pm 2.1$, $\pm 3.5$ and so on in all four maps. (a) $\Delta u$, (b) $\partial_{11} u$, (c) $\partial_{12} u$, (d) $\partial_{22} u$. The integrals of the squares are $53.5$, $20.8$, $5.9$ and $20.8$, and $53.5 = 20.8 + 2 \cdot 5.9 + 20.8$.
:::

This chapter turns the identity into a theorem on weak solutions. A weak solution has one derivative, so we may not write down its second derivatives. We replace them by difference quotients, prove a bound that does not depend on the step, and let the step go to $0$. The result is regularity: where the data are smooth, the solution is smooth. At corners of the boundary the theorem fails, and we compute exactly how.

## Goals

After this chapter you can:

- recognize a weak derivative in $L^p$ from the difference quotients, for $1 < p < \infty$;
- bound the energy of a solution in a ball by its size in a larger ball;
- prove that a weak solution has two derivatives in $L^2$, inside and up to a smooth boundary;
- repeat the step, and get smooth solutions from smooth data;
- predict from the angle of a corner how singular a solution is there;
- prove the second order of convergence of linear finite elements in $L^2$, and repair the order at a corner.

## Prerequisites

From Chapter 1: approximation (@prop:esb-local-approximation), the change of variables (@prop:esb-change), traces and their kernel (@thm:esb-trace-kernel). From Chapter 2: the embedding theorem (@thm:esm-embedding). From Chapter 3: weak solutions (@def:ewk-weak-solution), their existence (@thm:ewk-existence) and finite elements (@thm:ewk-fem). From N7: the dual of $L^p$ (@thm:refl-lp-dual), and weak limits of subsequences (@thm:wtop-reflexive-ball).

$U$ is a nonempty open subset of $\mathbb{R}^n$, and $V \Subset U$ means that $\bar V$ is a compact subset of $U$. We write $\lVert \cdot \rVert$ for the norm of $L^2(U)$, $D^2 u$ for the matrix of the second derivatives, and $|D^2 u|^2 = \sum_{i,j} (\partial_{ij} u)^2$. $L$ is the operator @eq:ewk-operator with the coefficients $A$, $b$, $c$, uniformly elliptic with the bounds $a_0$ and $a_1$.
