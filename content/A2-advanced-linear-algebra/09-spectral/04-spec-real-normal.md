---
title: Real normal operators
---

On a real inner product space the adjoint of a matrix is its transpose, and a real matrix $A$ is normal when $A^{\mathsf T}A = AA^{\mathsf T}$. Symmetric, skew-symmetric and orthogonal matrices are normal. A real normal matrix can have eigenvalues off the real axis, as the quarter turn does. Then no real basis makes it diagonal, and the best real form has blocks of order 2.

## The real normal form

A complex number $a + ib$ acts on the plane $\mathbb{R}^2 = \mathbb{C}$ by multiplication. In the basis $1, i$ the matrix of this map is
$$ \begin{pmatrix} a & -b \\ b & a \end{pmatrix} = r\begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}, \qquad a + ib = re^{i\theta} , $$ {#eq:spec-rotation-block}
a turn by $\theta$ followed by a stretch by $r$. Its eigenvalues are $a \pm ib$. These blocks are the building pieces of real normal operators.

::: corollary cor:spec-real-normal-form (Real normal form) {lean="none: the proof needs the complexification of a real normal operator and its pairs of conjugate eigenvalues, and it is long"}
Let $T$ be a normal operator on a finite-dimensional real inner product space $V$. Then $V$ has an orthonormal basis in which the matrix of $T$ is block diagonal. Each block is either a real eigenvalue of order 1 or a block @eq:spec-rotation-block with $b > 0$, where $a \pm ib$ are eigenvalues of $T$.
:::

::: proof
We use induction on $\dim V$. Let $A$ be the matrix of $T$ in an orthonormal basis, so $A$ is real and $A^{\mathsf T}A = AA^{\mathsf T}$. As a complex matrix $A$ is normal, and $A^* = A^{\mathsf T}$.

Suppose first that $A$ has a real eigenvalue $\mu$. It has a real unit eigenvector $u$. By @prop:spec-normal-eigen, $A^{\mathsf T}u = \mu u$ as well. Let $L = \operatorname{span}(u)$. For $w$ in $L^\perp$, $\langle u, Aw \rangle = \langle A^{\mathsf T}u, w \rangle = \mu\langle u, w \rangle = 0$, so $L^\perp$ is invariant under $A$, and in the same way under $A^{\mathsf T}$. So $T$ restricted to $L^\perp$ is normal, and the induction hypothesis gives an orthonormal basis of $L^\perp$ with the right form. Add $u$ to it.

Otherwise let $\lambda = a + ib$ with $b > 0$ be an eigenvalue of $A$. Since $A$ is real, $\overline{\lambda} = a - ib$ is an eigenvalue too. Take an eigenvector $z = x + iy$ for $\overline{\lambda}$, with $x$ and $y$ real. Then $\overline{z} = x - iy$ is an eigenvector for $\lambda$, and $\lambda \neq \overline{\lambda}$. By @prop:spec-normal-eigen, $\langle \overline{z}, z \rangle = 0$, that is,
$$ \sum_j z_j^2 = \lVert x \rVert^2 - \lVert y \rVert^2 + 2i\,\langle x, y \rangle = 0 . $$
So $x \perp y$ and $\lVert x \rVert = \lVert y \rVert$, and we can scale $z$ so that $x$ and $y$ are unit vectors. The real and imaginary parts of $Az = (a - ib)(x + iy)$ give $Ax = ax + by$ and $Ay = -bx + ay$. So the plane $P = \operatorname{span}(x, y)$ is invariant, and in the basis $x, y$ the matrix of $A$ on $P$ is @eq:spec-rotation-block. By part 2 of @prop:spec-normal-eigen, $A^{\mathsf T}z = \lambda z$, so $P$ is also invariant under $A^{\mathsf T}$. As in the first case, $P^\perp$ is invariant under $A$ and $A^{\mathsf T}$. Apply the induction hypothesis to $P^\perp$.
:::

@fig:spec-real-block compares a normal block with a matrix that has the same eigenvalues but is not normal.

::: figure fig:spec-real-block {fig=a2-spec-real-block width=0.95}
Eight points of the unit circle (black) and their images (coloured) under two real matrices with the eigenvalues $1 \pm i$. Left: the normal block $N$ turns each point by 45 degrees and stretches it by $\sqrt2$, so the circle goes to a circle. Right: $M$ is not normal, and the circle goes to an ellipse.
:::

## Three special cases

The real normal form sorts the classical real matrices by their blocks.

- A symmetric matrix has real eigenvalues, so all its blocks have order 1. This is the spectral theorem of A1.
- A skew-symmetric matrix has imaginary eigenvalues. Its blocks are 0 and $\begin{pmatrix} 0 & -b \\ b & 0 \end{pmatrix}$.
- An orthogonal matrix has eigenvalues of modulus 1. Its blocks are $1$, $-1$ and turns by an angle $\theta$, with $a = \cos\theta$ and $b = \sin\theta$.

::: example ex:spec-cyclic (A cyclic shift of $\mathbb{R}^3$)
Let $C$ send $e_1 \mapsto e_2 \mapsto e_3 \mapsto e_1$. It is orthogonal, and its characteristic polynomial is $\lambda^3 - 1$, with the roots $1$, $e^{2\pi i/3}$ and $e^{-2\pi i/3}$. The vector $u = (1, 1, 1)/\sqrt3$ is fixed. The plane $x_1 + x_2 + x_3 = 0$ is orthogonal to $u$, so it is invariant, and $C$ turns it by $2\pi/3$. In an orthonormal basis $u, x, y$, with $x$ and $y$ in that plane, $C$ has the matrix
$$ \begin{pmatrix} 1 & 0 & 0 \\ 0 & -1/2 & -\sqrt3/2 \\ 0 & \sqrt3/2 & -1/2 \end{pmatrix} . $$
So $C$ is a turn by 120 degrees about the line of $u$.
:::

Every orthogonal $3 \times 3$ matrix with determinant 1 has the eigenvalue 1, so it is a turn about an axis (@exr:spec-rotation-axis). This is Euler's theorem on rotations.

::: check chk:spec-real-normal
A real normal $3 \times 3$ matrix has the eigenvalues $2$ and $1 \pm i$. Write its real normal form. Is the matrix symmetric, skew-symmetric, orthogonal, or none of these?
:::
