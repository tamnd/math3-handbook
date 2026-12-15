---
title: Summary
---

- The derivative of a composition is the composition of the derivatives: $D(\mathbf{g} \circ \mathbf{f})(\mathbf{a}) = D\mathbf{g}(\mathbf{f}(\mathbf{a})) \circ D\mathbf{f}(\mathbf{a})$ (@thm:chain-rule-rn). The proof bounds the two remainders and never divides by $\lVert \mathbf{k} \rVert$.
- In matrices, $J_{\mathbf{g} \circ \mathbf{f}}(\mathbf{a}) = J_{\mathbf{g}}(\mathbf{f}(\mathbf{a})) J_{\mathbf{f}}(\mathbf{a})$, and each entry is a sum over the middle variables (@thm:jacobian-product). For square matrices the determinants multiply.
- The chain rule needs the total derivative of the outer map; partial derivatives are not enough (@ex:chain-partials-not-enough).
- Along a curve, $(f \circ \boldsymbol{\gamma})' = \nabla f \cdot \boldsymbol{\gamma}'$. So the gradient is orthogonal to each curve in a level set (@prop:chain-gradient-level-set), and implicit differentiation gives $y' = -F_x / F_y$.
- For a real function, $f(\mathbf{b}) - f(\mathbf{a}) = \nabla f(\mathbf{c}) \cdot (\mathbf{b} - \mathbf{a})$ for a point $\mathbf{c}$ of the segment (@prop:chain-mvt-scalar). For maps into $\mathbb{R}^m$ only the mean value inequality $\lVert \mathbf{f}(\mathbf{b}) - \mathbf{f}(\mathbf{a}) \rVert \le M \lVert \mathbf{b} - \mathbf{a} \rVert$ holds (@thm:mean-value-inequality), and it needs the segment in the domain.
- A map with zero derivative on a path-connected open set is constant (@prop:zero-derivative-constant-rn).
- A function is homogeneous of degree $k$ if and only if $\mathbf{x} \cdot \nabla f(\mathbf{x}) = k f(\mathbf{x})$ (@prop:euler-homogeneous).
- The polar, cylindrical and spherical maps have the Jacobian determinants $r$, $r$ and $\rho^2 \sin\varphi$ (@prop:chain-spherical-determinant).
