---
title: Summary
---

- The partial derivative $\partial_i f(\mathbf{a})$ is the derivative of $t \mapsto f(\mathbf{a} + t\mathbf{e}_i)$ at 0, and the directional derivative $D_{\mathbf{u}} f(\mathbf{a})$ is the derivative of $t \mapsto f(\mathbf{a} + t\mathbf{u})$ at 0 (@def:partial-derivative, @def:directional-derivative). You compute $\partial f / \partial x$ with the other variables held constant.
- A function can have all its partial derivatives at a point and not be continuous there, as $xy/(x^2 + y^2)$ at the origin (@ex:tot-bad-function). It can even have all its directional derivatives and not be continuous, as $x^2y/(x^4 + y^2)$ (@ex:tot-all-directions).
- A map $\mathbf{f}$ is differentiable at $\mathbf{a}$ if a linear map $D\mathbf{f}(\mathbf{a})$ gives $\mathbf{f}(\mathbf{a} + \mathbf{h}) = \mathbf{f}(\mathbf{a}) + D\mathbf{f}(\mathbf{a})\mathbf{h} + \lVert \mathbf{h} \rVert \, \boldsymbol{\varepsilon}(\mathbf{h})$ with $\boldsymbol{\varepsilon}(\mathbf{h}) \to \mathbf{0}$ (@def:total-derivative). This linear map is unique (@thm:total-derivative-unique), and a differentiable map is continuous (@prop:differentiable-continuous-rn).
- A differentiable map has all its directional derivatives, and $D_{\mathbf{u}} \mathbf{f}(\mathbf{a}) = D\mathbf{f}(\mathbf{a})\mathbf{u}$ is linear in $\mathbf{u}$ (@prop:tot-directional-linear). A map is differentiable if and only if each coordinate is differentiable (@prop:tot-coordinates).
- The matrix of $D\mathbf{f}(\mathbf{a})$ is the Jacobian matrix $J_{\mathbf{f}}(\mathbf{a})$, with the entries $\partial_j f_i(\mathbf{a})$ (@def:jacobian-matrix, @thm:jacobian-represents-derivative). For polar coordinates its determinant is $r$.
- If all the partial derivatives exist and are continuous on $U$, the map is differentiable on $U$ (@thm:c1-implies-differentiable). The proof moves along the axes and uses the mean value theorem on each piece. The converse is false (@pit:tot-c1-not-necessary).
- The gradient $\nabla f(\mathbf{a})$ is the vector of the partial derivatives, and $D_{\mathbf{u}} f(\mathbf{a}) = \nabla f(\mathbf{a}) \cdot \mathbf{u}$ (@def:gradient, @prop:directional-from-gradient). The gradient points in the direction of the steepest ascent, with the slope $\lVert \nabla f(\mathbf{a}) \rVert$ (@thm:gradient-steepest), and it is orthogonal to the level curves.
- The tangent plane of the graph $z = f(x, y)$ at $(a, b, f(a, b))$ is $z = f(a, b) + f_x(a, b)(x - a) + f_y(a, b)(y - b)$ (@def:tangent-plane).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\partial_i f(\mathbf{a})$ | the partial derivative of $f$ with respect to the $i$-th variable at a point | @sec:tot-partial |
| $D_{\mathbf{u}} f(\mathbf{a})$ | the directional derivative of $f$ at a point along a vector $\mathbf{u}$ | @sec:tot-partial |
| $D\mathbf{f}(\mathbf{a})$ | the total derivative of a map at a point, a linear map | @sec:tot-derivative |
| $J_{\mathbf{f}}(\mathbf{a})$ | the Jacobian matrix of a map at a point, the matrix of its partial derivatives | @sec:tot-jacobian |
| $\nabla f(\mathbf{a})$ | the gradient of a real function at a point, the vector of its partial derivatives | @sec:tot-gradient |
