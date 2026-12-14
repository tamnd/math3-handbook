---
title: Summary
---

- A system $A\mathbf{x} = \mathbf{b}$ with more equations than unknowns usually has no solution. A least squares solution $\hat{\mathbf{x}}$ makes the length of the residual $\mathbf{r} = \mathbf{b} - A\mathbf{x}$, and so the sum of the squared errors, as small as possible.
- $A\hat{\mathbf{x}}$ is the orthogonal projection $\mathbf{p}$ of $\mathbf{b}$ on $C(A)$, and the residual $\mathbf{b} - \mathbf{p}$ is orthogonal to $C(A)$. Least squares solutions always exist.
- The least squares solutions are the solutions of the normal equations $A^{\mathsf T}A\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b}$ (@thm:normal-equations).
- $N(A^{\mathsf T}A) = N(A)$ and $\operatorname{rank}(A^{\mathsf T}A) = \operatorname{rank} A$. The least squares solution is unique exactly when the columns of $A$ are independent, and then $\hat{\mathbf{x}} = (A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf{b}$. In general the solutions form $\hat{\mathbf{x}} + N(A)$.
- $\sqrt{\det(A^{\mathsf T}A)}$ is the volume of the parallelotope spanned by independent columns of $A$.
- The regression line passes through the mean point, with slope $\sum (t_i - \bar t)(y_i - \bar y) / \sum (t_i - \bar t)^2$. Polynomials, circles and conics are fitted in the same way when the unknowns enter linearly.
- With $A = QR$, the least squares solution solves $R\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b}$. QR loses about half as many digits as the normal equations.
- On $N$ equally spaced samples, the sampled $1, \cos jt, \sin jt$ with $j < N/2$ are orthogonal. The best trigonometric polynomial has the discrete Fourier coefficients, each a single dot product.
- A change $\delta\mathbf{b}$ moves $\hat{\mathbf{x}}$ by a relative amount at most $\kappa(A)\lVert \delta\mathbf{b} \rVert / \lVert \mathbf{p} \rVert$, where $\kappa(A)$ is the ratio of the largest and the least stretch of $A$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\hat{\mathbf{x}}$ | a least squares solution of $A\mathbf{x} = \mathbf{b}$ | @sec:inconsistent-systems |
| $\mathbf{r}$ | the residual $\mathbf{b} - A\mathbf{x}$ | @sec:inconsistent-systems |
