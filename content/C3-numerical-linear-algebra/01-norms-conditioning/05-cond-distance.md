---
title: The distance to singularity
---

The matrix of the opening is close to a singular matrix: change its last entry by $10^{-10}$ and the rows become equal. Its large condition number is no accident. The condition number measures exactly how close a matrix is to the singular matrices.

## The theorem of Gastinel and Kahan

For an invertible matrix $A$ and an operator norm, the **distance to singularity** of $A$ is
$$ \operatorname{dist}(A) = \min \{ \lVert \Delta A \rVert : A + \Delta A \text{ is singular} \} , $$ {#eq:cond-distance}
and $\operatorname{dist}(A)/\lVert A \rVert$ is the relative distance. The minimum exists, since the singular matrices form a closed set and the matrices with $\lVert \Delta A \rVert \le \lVert A \rVert$ form a closed and bounded set, which contains $\Delta A = -A$.

::: theorem thm:cond-gastinel-kahan (Gastinel and Kahan) {lean="none: Mathlib has no distance to the singular matrices, and the proof builds a nearest singular matrix from dual vectors in every operator norm"}
Let $A$ be invertible. In every operator norm
$$ \operatorname{dist}(A) = \frac{1}{\lVert A^{-1} \rVert} , \qquad \frac{\operatorname{dist}(A)}{\lVert A \rVert} = \frac{1}{\kappa(A)} . $$ {#eq:cond-gastinel-kahan}
A nearest singular matrix is $A + \Delta A$ with $\Delta A = -w y^* / \lVert A^{-1} \rVert$, where $\lVert w \rVert = 1$, $\lVert A^{-1} w \rVert = \lVert A^{-1} \rVert$, and $y$ is a dual vector of $A^{-1} w$.
:::

::: proof
If $\lVert \Delta A \rVert < 1/\lVert A^{-1} \rVert$, then $\lVert A^{-1} \rVert \, \lVert \Delta A \rVert < 1$, and $A + \Delta A$ is invertible by @lem:man-near-invertible. So $\operatorname{dist}(A) \ge 1/\lVert A^{-1} \rVert$.

For the other inequality let $w$, $x = A^{-1} w$ and $y$ be as in the statement, so that $\lVert x \rVert = \lVert A^{-1} \rVert$, $y^* x = \lVert x \rVert$ and $\lVert y \rVert_D = 1$. The vector $w$ exists because the maximum in @eq:cond-operator-norm is attained, and $y$ exists by @prop:cond-dual-dual. With $\Delta A = -w y^* / \lVert x \rVert$,
$$ (A + \Delta A) x = w - w \, \frac{y^* x}{\lVert x \rVert} = 0 , $$
and $x \ne 0$, so $A + \Delta A$ is singular. By @lem:cond-rank-one, $\lVert \Delta A \rVert = \lVert w \rVert \, \lVert y \rVert_D / \lVert x \rVert = 1/\lVert A^{-1} \rVert$.
:::

So a matrix with $\kappa(A) = 10^{10}$ becomes singular after a relative change of $10^{-10}$, and no smaller change does it. If $\kappa(A) u \ge 1$, then rounding the entries of $A$ to double precision can give a singular matrix. Such a matrix is singular to working precision, and no method can tell it apart from a singular one.

Example: for $A$ with the rows $(1, 2)$ and $(3, 4)$ in the $\infty$-norm, $\lVert A^{-1} \rVert_\infty = 3$, and as in @sec:cond-problems we take $w = (-1, 1)$, $x = (3, -2)$ and $y = (1, 0)$. Then $\Delta A = -\frac13 w y^{\mathsf T}$ has the rows $(\frac13, 0)$ and $(-\frac13, 0)$, and $A + \Delta A$ has the rows $(\frac43, 2)$ and $(\frac83, 4)$. Its determinant is $\frac{16}{3} - \frac{16}{3} = 0$, and $\lVert \Delta A \rVert_\infty = \frac13$.

## The 2-norm

In the 2-norm, $\lVert A^{-1} \rVert_2 = 1/\sigma_n$ by @eq:svd-inverse, so $\operatorname{dist}_2(A) = \sigma_n$. The construction of the proof gives the nearest singular matrix of A1. Take $w = u_n$, the last left singular vector. Then $x = A^{-1} u_n = v_n / \sigma_n$, its dual vector is $y = v_n$, and $\Delta A = -\sigma_n u_n v_n^*$. This is the matrix of the theorem of Eckart and Young (@thm:eckart-young) for the rank $n - 1$. Dropping the last term of the singular value decomposition gives the nearest singular matrix, in the 2-norm and in the Frobenius norm.

For the matrix of the opening with $\delta = 10^{-10}$, the singular values are $\sigma_1 \approx 2$ and $\sigma_2 \approx 5 \cdot 10^{-11}$. So $\kappa_2(A) \approx 4 \cdot 10^{10}$, and the nearest singular matrix is at the 2-norm distance $5 \cdot 10^{-11}$, a relative distance of $2.5 \cdot 10^{-11}$. The test `TestDistance` of the package `norms` checks $\sigma_2 = 1/\lVert A^{-1} \rVert_2$ for this matrix, with both sides computed by the Jacobi method of `SingularValues`.

@fig:cond-distance shows the theorem in a plane of $2 \times 2$ matrices. The plane passes through $A = \operatorname{diag}(2, 0.5)$, and its points are $A + s E_1 + t E_2$, where $E_1$ and $E_2$ are orthonormal for the Frobenius inner product. Since $\det(A + s E_1 + t E_2) = 2(0.5 + s) - t^2/2$, the singular matrices of the plane form a parabola.

::: figure fig:cond-distance {fig=c3-cond-distance width=0.7}
The plane of the matrices $A + s E_1 + t E_2$ through $A = \operatorname{diag}(2, 0.5)$, with $E_1 = e_2 e_2^{\mathsf T}$ and $E_2 = (e_1 e_2^{\mathsf T} + e_2 e_1^{\mathsf T})/\sqrt2$. The singular matrices of the plane form the parabola $s = t^2/4 - 0.5$. The disc of radius $\sigma_2 = 0.5$ about $A$ touches it only at its vertex, the matrix $A - \sigma_2 u_2 v_2^{\mathsf T} = \operatorname{diag}(2, 0)$.
:::

Chapter 6 links condition and distance in the same way for eigenvalues: an eigenvalue with a large condition number belongs to a matrix that is close to a matrix with a double eigenvalue.

::: check chk:cond-distance
1. Find the 2-norm distance from $\operatorname{diag}(3, 0.01)$ to the singular matrices, and a nearest singular matrix.
2. Find $\operatorname{dist}_\infty(A)$ for $A$ with the rows $(1, 1)$ and $(1, 2)$.
3. If $\kappa_\infty(A) = 10^{20}$, can a program in double precision decide whether $A$ is singular? Explain.
:::
