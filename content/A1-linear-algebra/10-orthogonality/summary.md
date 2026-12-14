---
title: Summary
---

- An inner product is symmetric, linear in each slot and positive. The dot product, the weighted products and the integral $\int f g$ are inner products. Each inner product gives lengths, distances and angles, and the Cauchy-Schwarz and triangle inequalities hold for it.
- Orthogonality depends on the inner product. An orthogonal set of nonzero vectors is independent (@thm:orthogonal-independent).
- In an orthonormal basis the coordinates of $\mathbf{v}$ are the inner products $\langle \mathbf{v}, \mathbf{q}_i \rangle$, and lengths and inner products are computed from the coordinates by the dot product. A matrix $Q$ has orthonormal columns exactly when $Q^{\mathsf T}Q = I$.
- The orthogonal complement $W^{\perp}$ is a subspace. For a matrix, $N(A) = C(A^{\mathsf T})^{\perp}$ and $N(A^{\mathsf T}) = C(A)^{\perp}$. In a finite-dimensional space $V = W \oplus W^{\perp}$, $\dim W + \dim W^{\perp} = \dim V$ and $(W^{\perp})^{\perp} = W$.
- The orthogonal projection $\mathbf{p}$ of $\mathbf{b}$ on $W$ lies in $W$, and $\mathbf{b} - \mathbf{p}$ lies in $W^{\perp}$. It is $\sum \langle \mathbf{b}, \mathbf{q}_i \rangle \mathbf{q}_i$ for an orthonormal basis of $W$, and $A\hat{\mathbf{x}}$ with $A^{\mathsf T}A\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b}$ for $W = C(A)$.
- The projection is the point of $W$ nearest to $\mathbf{b}$ (@thm:best-approximation). The projection matrix $P = A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$ has $P^2 = P = P^{\mathsf T}$.
- The Gram-Schmidt process turns independent vectors into orthonormal vectors with the same spans, one at a time. So each finite-dimensional inner product space has an orthonormal basis.
- A matrix with independent columns is $A = QR$ in exactly one way with orthonormal columns in $Q$ and $R$ upper triangular with a positive diagonal.
- An orthogonal matrix keeps lengths, inner products and angles, has $Q^{-1} = Q^{\mathsf T}$ and $\det Q = \pm 1$. In the plane it is a rotation or a reflection.
- A Householder reflection $I - 2\mathbf{v}\mathbf{v}^{\mathsf T}/\mathbf{v}^{\mathsf T}\mathbf{v}$ sends $\mathbf{x}$ to $\mp\lVert \mathbf{x} \rVert\mathbf{e}_1$. A sequence of them gives $A = QR$ with a $Q$ that is orthogonal to the last digits, while Gram-Schmidt loses orthogonality when the columns of $A$ are close to dependent.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\langle \mathbf{u}, \mathbf{v} \rangle$ | the inner product of $\mathbf{u}$ and $\mathbf{v}$ | @sec:inner-products |
| $W^{\perp}$ | the orthogonal complement of the subspace $W$ | @sec:complements |
| $P$ | the projection matrix on a subspace | @sec:projections |
| $Q$ | a matrix with orthonormal columns | @sec:gram-schmidt |
| $R$ | the upper triangular factor in $A = QR$ | @sec:gram-schmidt |
| $H$ | a Householder reflection | @sec:householder |
