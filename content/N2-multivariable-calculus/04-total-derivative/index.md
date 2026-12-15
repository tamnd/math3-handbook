---
title: Partial derivatives and the total derivative
---

A function of one variable has a derivative, a single number that gives the slope of its graph. A function of two variables has a graph that is a surface, and a surface has a slope in each direction. In this chapter we find the right notion of a derivative for a map from $\mathbb{R}^n$ to $\mathbb{R}^m$.

@fig:tot-tangent-plane shows the graph of a function of two variables and the plane that is closest to it near a point. This plane is the graph of the linear approximation of the function, and the linear map in it is the derivative of the function at the point.

::: figure fig:tot-tangent-plane {fig=n2-tangent-plane width=0.75}
The graph of $f(x, y) = 1.8 - x^2/2 - 0.4\,y^2$ and its tangent plane at the point above $(0.4, -0.5)$, which is $z = 1.62 - 0.4\,(x - 0.4) + 0.4\,(y + 0.5)$. Near the point the plane and the graph are close, and they separate as we move away from it.
:::

The first idea is to move along one axis at a time. This gives the partial derivatives, and more generally the directional derivatives. They are easy to compute, but they say too little: a function can have all its partial derivatives at a point and still jump there. The right notion comes from N1, where $f'(a)$ is the number that makes $f(a) + f'(a)h$ the best linear approximation of $f(a + h)$. For a map of $\mathbb{R}^n$ we keep the approximation and replace the number by a linear map. This linear map is the total derivative. Its matrix is the matrix of the partial derivatives, and for a function with values in $\mathbb{R}$ it is the gradient, the vector that points in the direction of the steepest ascent.

## Goals

After this chapter you can:

- compute partial derivatives, directional derivatives, gradients and Jacobian matrices;
- explain with an example why partial derivatives do not make a function differentiable;
- prove from the definition that a map is differentiable, and use the fact that continuous partial derivatives make it differentiable;
- find the direction of steepest ascent of a function and the tangent plane of a graph.

## Prerequisites

From N1 you need the derivative and its linear approximation (@def:derivative, @prop:linear-approximation), and the mean value theorem (@thm:mean-value). From A1 you need linear maps and their matrices (@def:linear-map, @thm:matrix-of-map) and the dot product (@def:dot-product).

From Chapter 1 you need the norm, the Cauchy-Schwarz inequality and the operator norm (@def:euclidean-norm, @eq:rn-cauchy-schwarz, @def:operator-norm). From Chapter 2 you need open sets, limits and continuity in $\mathbb{R}^n$ (@def:open-set, @def:top-function-limit, @def:continuous-rn).
