---
title: Summary
---

- The second partial derivatives of $f$ at $\mathbf{a}$ form the Hessian matrix $H_f(\mathbf{a})$, the Jacobian matrix of the gradient (@def:hessian).
- If the mixed partial derivatives $f_{xy}$ and $f_{yx}$ exist near a point and are continuous at it, they agree there (@thm:schwarz). The proof writes the double difference $S(h, k)$ in two ways. So the Hessian matrix of a function of class $C^2$ is symmetric (@prop:hessian-symmetric). Without continuity the mixed partial derivatives can differ (@ex:hder-peano-counterexample).
- A function is of class $C^k$ if all its partial derivatives of order up to $k$ exist and are continuous (@def:class-ck-rn). Sums, products, quotients and compositions of such functions are of class $C^k$, and for them the order of the partial derivatives does not matter.
- Along a segment, $\varphi(t) = f(\mathbf{a} + t\mathbf{h})$ has $\varphi'' = \mathbf{h}^{\mathsf T} H_f \mathbf{h}$, and Taylor's formula of N1 for $\varphi$ gives Taylor's formula of order two in $\mathbb{R}^n$: $f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot \mathbf{h} + \tfrac12 \mathbf{h}^{\mathsf T} H_f(\mathbf{a}) \mathbf{h} + o(\lVert \mathbf{h} \rVert^2)$ (@thm:taylor-second-order-rn).
- With multi-indices, Taylor's formula of order $k$ reads $f(\mathbf{a} + \mathbf{h}) = \sum_{|\alpha| \le k} \partial^\alpha f(\mathbf{a}) \, \mathbf{h}^\alpha / \alpha! + o(\lVert \mathbf{h} \rVert^k)$, the formula of one variable with $\alpha$ in place of $k$ (@thm:taylor-higher-order-rn).
- The Laplacian $\Delta f$ is the trace of the Hessian matrix, and a harmonic function has $\Delta f = 0$ (@def:laplacian, @def:harmonic). The five point formula approximates $\Delta u$ with an error of order $h^2$ (@prop:hder-five-point). A function with $\Delta u > 0$ has no local maximum (@prop:hder-no-interior-max), and a harmonic function on a bounded set takes its maximum on the boundary.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H_f(\mathbf{a})$ | the Hessian matrix of a function $f$ at a point $\mathbf{a}$ | @sec:hder-hessian |
| $\partial^\alpha$ | the partial derivative of the multi-index $\alpha$ | @sec:hder-multi-index |
| $\Delta$ | the Laplacian of a function, the trace of its Hessian matrix | @sec:hder-laplacian |
