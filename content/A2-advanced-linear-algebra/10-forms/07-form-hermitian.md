---
title: Hermitian forms
---

## Forms that are conjugate symmetric

A bilinear form on a complex space cannot measure lengths. It has $B(cv, cv) = c^2B(v, v)$, and for a number $c$ with $c^2 = i$ both sides are real only when $B(v, v) = 0$. So over $\mathbb{C}$ the forms for lengths and energies are those of Chapter 8: linear in the second slot and conjugate linear in the first.

::: definition def:form-hermitian (Hermitian form)
Let $V$ be a complex vector space. A **Hermitian form** on $V$ is a map $H : V \times V \to \mathbb{C}$ that is linear in the second slot and has $H(v, u) = \overline{H(u, v)}$ for all $u$ and $v$.
:::

::: lean def:form-hermitian
:::

The two conditions together make $H$ conjugate linear in the first slot, $H(cu, v) = \overline{c}H(u, v)$. They also make $H(v, v)$ real for every $v$. A Hermitian inner product (@def:cip-hermitian-inner-product) is a Hermitian form with $H(v, v) > 0$ for every $v \neq 0$. The form $H(z, w) = \overline{z_1}w_1 - \overline{z_2}w_2$ on $\mathbb{C}^2$ is Hermitian, and $H(z, z) = |z_1|^2 - |z_2|^2$ takes both signs.

In a basis $v_1, \dots, v_n$ the matrix $A$ with the entries $a_{jk} = H(v_j, v_k)$ is Hermitian, $A^* = A$, and $H(u, v) = x^*Ay$ for the coordinate vectors $x$ and $y$. If the columns of $P$ give a second basis, the new matrix is $P^*AP$. The conjugate appears because the first slot is conjugate linear. When $V$ has an inner product and the basis is orthonormal, $H(u, v) = \langle u, Tv \rangle$ for the operator $T$ with the matrix $A$, and $T$ is self-adjoint.

## Inertia

::: theorem thm:form-hermitian-inertia (Sylvester's law for Hermitian forms) {lean="none: Mathlib has the signature of a real quadratic form, but not the law of inertia for Hermitian forms"}
Let $H$ be a Hermitian form on a complex space $V$ of dimension $n$. Then $V$ has a basis $v_1, \dots, v_n$ with $H(v_j, v_k) = 0$ for $j \neq k$ and each $H(v_k, v_k)$ equal to $1$, $-1$ or $0$. The numbers $n_+$, $n_-$ and $n_0$ of each value do not depend on the basis. For each matrix $A$ of $H$, $n_+$ and $n_-$ count the positive and the negative eigenvalues of $A$, with multiplicity.
:::

::: proof
The matrix $A$ is normal, so @thm:spec-complex gives $A = UDU^*$ with $U$ unitary and $D$ diagonal, and the diagonal entries of $D$ are real by @thm:cip-self-adjoint-real. Since $U^* = U^{-1}$, the matrix $D = U^*AU$ is the matrix of $H$ in the basis of the columns of $U$. Divide each basis vector with $d_k \neq 0$ by $\sqrt{|d_k|}$. This gives the basis of the theorem, and its counts are the counts of the signs of the eigenvalues. The proof of @thm:form-sylvester applies word for word to complex subspaces, because $H(u, u)$ is real. So $n_+$ is the largest dimension of a subspace on which $H(u, u) > 0$ for every $u \neq 0$, and the same holds for $n_-$.
:::

So two Hermitian matrices are congruent in the sense $A' = P^*AP$ exactly when they have the same signature. Symmetric elimination works with one change. To clear the entry $a_{ki}$, replace $v_i$ by $v_i - (a_{ki}/a_{kk})v_k$, and the column operation is the conjugate of the row operation. The repair for a zero pivot needs care, because $H(v_k + v_j, v_k + v_j) = a_{kk} + a_{jj} + 2\operatorname{Re}a_{kj}$, and $\operatorname{Re}a_{kj}$ can be 0. Then $v_k + iv_j$ works instead.

A Hermitian form is determined by its real values $q(v) = H(v, v)$. The proof of @eq:cip-operator-polarization gives
$$ H(u, v) = \frac14\sum_{k=0}^{3} i^k\,q(i^ku + v) . $$ {#eq:form-hermitian-polarization}
This plays the part of @eq:form-polarization, and it needs no condition on the field.

## The real view

A complex space $V$ of dimension $n$ is also a real space of dimension $2n$. A Hermitian form splits as $H = S + i\,\omega$ into two real forms on it. The real part $S(u, v) = \operatorname{Re}H(u, v)$ is a symmetric bilinear form over $\mathbb{R}$. The imaginary part $\omega(u, v) = \operatorname{Im}H(u, v)$ is alternating, because $H(v, v)$ is real. The two parts are linked by $\omega(u, v) = S(iu, v)$. Take the standard inner product of $\mathbb{C}^n$ and write $z_k = x_k + iy_k$. Then the real part is the dot product of $\mathbb{R}^{2n}$, and the imaginary part is the standard form $\omega$ of @sec:form-alternating, with $x_k$ as positions and $y_k$ as momenta. So the three structures of this part of the book fit together: an inner product, a symmetric form and a symplectic form. @exr:form-hermitian-real-part computes the signature of $S$.

The Hermitian $2 \times 2$ matrices give a second link. They form a real space of dimension 4, with the coordinates $t$, $x$, $y$ and $z$ in
$$ X = \begin{pmatrix} t + x & y - iz \\ y + iz & t - x \end{pmatrix}, \qquad \det X = t^2 - x^2 - y^2 - z^2 . $$ {#eq:form-hermitian-det}
So the determinant is a real quadratic form of signature $(1, 3)$, the form of space and time. By @thm:form-hermitian-inertia the signature of $X$ as a Hermitian form is $(2, 0)$ when $\det X > 0$ and $t > 0$, $(0, 2)$ when $\det X > 0$ and $t < 0$, and $(1, 1)$ when $\det X < 0$. @fig:form-hermitian-cone shows the case $z = 0$, the real symmetric matrices.

::: figure fig:form-hermitian-cone {fig=a2-form-hermitian-cone width=0.75}
The real symmetric $2 \times 2$ matrices $\begin{pmatrix} t + x & y \\ y & t - x \end{pmatrix}$ as the points $(x, y, t)$. The cone $t^2 = x^2 + y^2$ is the set of singular matrices. Inside its upper half (coloured) the matrix is positive definite, inside the lower half (grey) it is negative definite, and outside the cone its signature is $(1, 1)$. The positive operators of Chapter 9 fill the closed upper half.
:::

::: check chk:form-hermitian
Find a basis of $\mathbb{C}^2$ that is orthogonal for the Hermitian form with the matrix $\begin{pmatrix} 1 & 2i \\ -2i & 1 \end{pmatrix}$, and the signature of the form.
:::
