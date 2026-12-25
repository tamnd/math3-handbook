---
title: The symplectic group
---

The symplectic maps of $\mathbb{R}^{2n}$ to itself form a group of matrices. C8 gave tests for its elements (@prop:cano-linear). New here are its eigenvalues, its Lie algebra and its meeting with the unitary group. This section also introduces the matrix $J_0$ that ties the form to the inner product.

## Matrices that keep the form

::: definition def:slin-group (Symplectic group)
The **symplectic group** $\operatorname{Sp}(2n)$ is the group of the real $2n \times 2n$ matrices $P$ with $\omega_0(Pv, Pw) = \omega_0(v, w)$ for all $v, w \in \mathbb{R}^{2n}$. For a symplectic vector space $(V, \omega)$, the group of its symplectic maps $V \to V$ is $\operatorname{Sp}(V, \omega)$.
:::

A symplectic matrix has an inverse, because $Pv = 0$ gives $\omega_0(v, w) = 0$ for all $w$. The columns of $P$ form a symplectic basis, and each symplectic basis arises in this way. This group is not the compact group that some books call $Sp(n)$, which consists of quaternion matrices.

We identify $\mathbb{R}^{2n}$ with $\mathbb{C}^n$ by $z_j = q_j + ip_j$. Let $J_0$ be the multiplication by $i$. As a matrix with blocks of size $n$,
$$ J_0 = \begin{pmatrix} 0 & -I \\ I & 0 \end{pmatrix} , \qquad J_0(q, p) = (-p, q) , \qquad J_0^2 = -I , \qquad J_0^{\mathsf T} = -J_0 . $$ {#eq:slin-j0}
From the formula @eq:slin-standard-form we read
$$ \omega_0(v, w) = \langle J_0v, w \rangle , \qquad \langle v, w \rangle = \omega_0(v, J_0w) , \qquad \sum_j z_j(v)\,\overline{z_j(w)} = \langle v, w \rangle - i\,\omega_0(v, w) . $$ {#eq:slin-hermitian}
The matrix that C8 calls $J$ is $-J_0$, so there the field of $H$ is $J\nabla H$ and here it is $X_H = -J_0\nabla H$. The two books have the same form and the same field. The matrix $J_0$ is the better letter here, because it is a multiplication by $i$ and not by $-i$. In matrix form $P$ is symplectic exactly if
$$ P^{\mathsf T}J_0P = J_0 , \quad\text{or}\quad PJ_0P^{\mathsf T} = J_0 , \quad\text{or}\quad P^{-1} = -J_0P^{\mathsf T}J_0 . $$ {#eq:slin-matrix-tests}
This is @prop:cano-linear, whose conditions do not change when $J$ becomes $-J$. The second test says that $P^{\mathsf T}$ is symplectic too, so the rows of $P$ also form a symplectic basis. The same proposition gives $\det P = 1$. The reason is that $P$ keeps $\omega_0$ and so also the product $\omega_0 \wedge \dots \wedge \omega_0$ with $n$ factors, which is $n!$ times the volume form up to a sign that depends only on $n$.

## Eigenvalues in groups

::: proposition prop:slin-eigenvalues (Eigenvalues of a symplectic matrix) {lean="none: Mathlib has the group and its determinant, but not the symmetry of the eigenvalues"}
Let $P \in \operatorname{Sp}(2n)$, and let $\lambda \in \mathbb{C}$ be an eigenvalue of $P$ with the algebraic multiplicity $m$. Then $1/\lambda$, $\bar\lambda$ and $1/\bar\lambda$ are eigenvalues with the multiplicity $m$. If $1$ or $-1$ is an eigenvalue, its multiplicity is even.
:::

::: proof
By @eq:slin-matrix-tests $P^{-1} = J_0^{-1}P^{\mathsf T}J_0$, so $P^{-1}$ is similar to $P^{\mathsf T}$ and has the characteristic polynomial of $P$. The eigenvalues of $P^{-1}$ are the inverses of those of $P$. So $\lambda$ and $1/\lambda$ have the same multiplicity. The polynomial is real, so $\bar\lambda$ has the same multiplicity as $\lambda$ too.

The eigenvalues other than $1$ and $-1$ fall into pairs $\{ \lambda, 1/\lambda \}$ with two different members and the product $1$. So the number of eigenvalues equal to $1$ or $-1$ is even, when we count multiplicities. The product of all eigenvalues is $\det P = 1$. So $-1$ has an even multiplicity, and then $1$ has one too.
:::

So an eigenvalue off the real line and off the unit circle comes in a group of four. A real eigenvalue other than $1$ and $-1$ comes in a pair $\lambda, 1/\lambda$, and one on the unit circle in a pair $\lambda, \bar\lambda$ (@fig:slin-eigenvalues). Let $P$ change continuously. A simple eigenvalue on the circle cannot leave it: off the circle, $\lambda$ and $1/\bar\lambda$ would be two eigenvalues near one point. This matters for the stability of periodic motions.

::: figure fig:slin-eigenvalues {fig=g16-slin-eigenvalues width=0.95}
The groups of eigenvalues of a symplectic matrix and the unit circle. (a) Two pairs on the unit circle. (b) Two pairs on the real line. (c) A group of four $\lambda, \bar\lambda, 1/\lambda, 1/\bar\lambda$. Each dashed line through $0$ joins an eigenvalue and the inverse of its conjugate.
:::

## The Lie algebra

The group $\operatorname{Sp}(2n)$ is a closed subgroup of $\mathrm{GL}_{2n}(\mathbb{R})$, so it is a Lie group by @thm:lgp-closed-subgroup.

::: proposition prop:slin-lie-algebra (Quadratic Hamiltonians) {lean="none: Mathlib has the Lie algebra of the group, but not the group as a Lie group"}
The Lie algebra of $\operatorname{Sp}(2n)$ is
$$ \mathfrak{sp}(2n) = \{ X : X^{\mathsf T}J_0 + J_0X = 0 \} = \{ -J_0S : S \text{ symmetric} \} . $$ {#eq:slin-lie-algebra}
Its dimension, and the dimension of $\operatorname{Sp}(2n)$, is $n(2n + 1)$. The field $z \mapsto -J_0Sz$ is the Hamiltonian field of $\frac12\langle Sz, z \rangle$.
:::

::: proof
By @thm:lgp-closed-subgroup, $X$ is in the Lie algebra exactly if $e^{tX^{\mathsf T}}J_0e^{tX} = J_0$ for all $t$. The derivative at $t = 0$ gives $X^{\mathsf T}J_0 + J_0X = 0$. Conversely this equation makes the derivative of $e^{tX^{\mathsf T}}J_0e^{tX}$ zero for all $t$. Put $S = J_0X$, so that $X = -J_0S$. The equation says $X^{\mathsf T}J_0 = -S$, and $X^{\mathsf T}J_0 = S^{\mathsf T}J_0J_0 = -S^{\mathsf T}$. So it holds exactly if $S$ is symmetric. The symmetric matrices of size $2n$ have the dimension $2n(2n + 1)/2$. The gradient of $\frac12\langle Sz, z \rangle$ is $Sz$, and $X_H = -J_0\nabla H$.
:::

For example $S = 2\pi I$ gives $H = \pi|z|^2$, and the flow is $e^{-2\pi tJ_0}$, that is, $z \mapsto e^{-2\pi it}z$. It turns each plane of $q_j$ and $p_j$ clockwise, once in each unit of time.

## The unitary matrices

A complex $n \times n$ matrix $X + iY$ acts on $\mathbb{C}^n = \mathbb{R}^{2n}$ as the real matrix with the blocks $X, -Y$ in the first row and $Y, X$ in the second. The real matrices of this form are those that commute with $J_0$. In this sense $\mathrm{GL}_n(\mathbb{C})$ and $U(n)$ are subgroups of $\mathrm{GL}_{2n}(\mathbb{R})$.

::: proposition prop:slin-unitary (Two out of three) {lean="none: planned for the Lean file of this chapter"}
The intersection of any two of the groups $\operatorname{Sp}(2n)$, $O(2n)$ and $\mathrm{GL}_n(\mathbb{C})$ is $U(n)$.
:::

::: proof
The matrix $P$ is in $O(2n)$ if $P^{\mathsf T}P = I$, in $\mathrm{GL}_n(\mathbb{C})$ if $PJ_0 = J_0P$, and in $\operatorname{Sp}(2n)$ if $P^{\mathsf T}J_0P = J_0$. If $P^{\mathsf T} = P^{-1}$, the third condition is the second one. If $P$ commutes with $J_0$ and is symplectic, then $J_0 = P^{\mathsf T}J_0P = P^{\mathsf T}PJ_0$, so $P^{\mathsf T}P = I$. So any two of the conditions give the third. A complex matrix is unitary exactly if it keeps the Hermitian product in @eq:slin-hermitian. The real part of this product is the inner product, and the imaginary part is $-\omega_0$. So $U(n)$ is the set of the matrices with all three conditions.
:::

For $n = 1$ the group $\operatorname{Sp}(2)$ is $SL(2, \mathbb{R})$ of dimension $3$, and $U(1)$ is the group of rotations. For $n = 2$ the dimensions are $10$ and $4$.

::: check chk:slin-group
1. The matrix $P \in \operatorname{Sp}(4)$ has the eigenvalue $\frac12(1 + i)$. Find the other three.
2. Can a matrix in $\operatorname{Sp}(4)$ have the eigenvalues $2, \frac12, 1, -1$?
3. Find the matrix $S$ and the quadratic Hamiltonian for $X = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ in $\mathfrak{sp}(2)$.
4. Let $P$ be a symplectic matrix that is also symmetric and orthogonal. Show that $P^2 = I$ and that $P$ is complex linear.
:::
