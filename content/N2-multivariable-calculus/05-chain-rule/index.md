---
title: The chain rule
---

A hiker walks along a path on a hillside. The height of the ground is a function $f(x, y)$ of the position, and the position is a function $\boldsymbol{\gamma}(t)$ of the time. How fast does the hiker climb? In one variable the chain rule of N1 answers such questions with a product of two derivatives. In several variables the derivatives are linear maps, and the product becomes a composition. @fig:chain-curve shows the answer for one path: the rate of climb is the dot product of the gradient of the height with the velocity of the hiker.

::: figure fig:chain-curve {fig=n2-chain-curve width=0.95}
A function along a curve. (a) Level curves $x^2 + 2y^2 = c$ (ellipses), the unit circle $\boldsymbol{\gamma}(t) = (\cos t, \sin t)$, and at $\boldsymbol{\gamma}(\pi/4)$ the gradient $\nabla f$ and the velocity $\boldsymbol{\gamma}'$. The circle crosses the level curves outwards there, so $f$ grows. (b) The graph of $\varphi(t) = f(\boldsymbol{\gamma}(t)) = 1 + \sin^2 t$, with its tangent of slope $\nabla f \cdot \boldsymbol{\gamma}' = 1$ at $t = \pi/4$.
:::

This chapter proves the chain rule for total derivatives. It writes the rule in three ways: as a composition of linear maps, as a product of Jacobian matrices, and in the classical form with sums over the variables in the middle. With it we compute derivatives along curves and prove that the gradient is orthogonal to level sets. The mean value theorem of N1 survives for functions with real values, but for maps into $\mathbb{R}^m$ only an inequality remains, and this inequality is the tool that later chapters use. Euler's identity for homogeneous functions is a first application. The chapter ends with polar, cylindrical and spherical coordinates and their Jacobian matrices.

## Goals

After this chapter you can:

- compute the derivative of a composition as a composition of linear maps and as a product of Jacobian matrices;
- use the classical form of the chain rule with a tree of variables, and differentiate a function along a curve;
- bound the change of a map with the mean value inequality, and know when the bound fails;
- test a function for homogeneity with Euler's identity;
- change between Cartesian, polar, cylindrical and spherical coordinates, and transform partial derivatives.

## Prerequisites

From Chapter 4 you need the total derivative and the Jacobian matrix (@def:total-derivative, @def:jacobian-matrix, @thm:jacobian-represents-derivative), the gradient (@def:gradient), and the fact that continuous partial derivatives give a derivative (@thm:c1-implies-differentiable). From Chapter 1 you need the operator norm (@def:operator-norm) and its inequality @eq:rn-operator-inequality, and from Chapter 2 convex and path-connected sets (@def:path-connected). From A1 you need the matrix product and its link with composition (@def:matrix-product, @thm:composition-matrix), and the determinant of a product (@thm:det-product). From N1 you need the chain rule and the mean value theorem (@thm:chain-rule, @thm:mean-value, @prop:zero-derivative-constant).
