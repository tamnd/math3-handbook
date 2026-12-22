---
title: Bilinear forms
---

## Forms and their matrices

::: definition def:form-bilinear (Bilinear form)
Let $V$ be a vector space over a field $F$. A **bilinear form** on $V$ is a map $B : V \times V \to F$ that is linear in each slot when the other slot is fixed:
$$ B(au + bu', v) = aB(u, v) + bB(u', v), \qquad B(u, av + bv') = aB(u, v) + bB(u, v') . $$
It is [symmetric]{.idx} when $B(u, v) = B(v, u)$ and skew-symmetric when $B(u, v) = -B(v, u)$, for all $u$ and $v$.
:::

::: lean def:form-bilinear
:::

Here are four examples.

- The dot product $B(x, y) = x_1y_1 + \dots + x_ny_n$ on $F^n$ is symmetric.
- The form $B(x, y) = x_1y_1 + x_2y_2 + x_3y_3 - x_4y_4$ on $\mathbb{R}^4$ is symmetric, and $B(x, x)$ can be negative. Physics measures intervals in space and time with it.
- The signed area $B(u, v) = u_1v_2 - u_2v_1$ on $F^2$ is skew-symmetric, and $B(v, v) = 0$ for every $v$.
- On the $n \times n$ matrices, $B(X, Y) = \operatorname{tr}(XY)$ is symmetric.

A Hermitian inner product is not bilinear, because it is conjugate linear in the first slot. @sec:form-hermitian treats such forms.

::: definition def:form-matrix (Matrix of a bilinear form)
Let $v_1, \dots, v_n$ be a basis of $V$. The **matrix of the form** $B$ in this basis is the $n \times n$ matrix $A$ with the entries $a_{ij} = B(v_i, v_j)$.
:::

::: lean def:form-matrix
:::

If $x$ and $y$ are the coordinate vectors of $u$ and $v$, then bilinearity gives
$$ B(u, v) = \sum_{i,j} x_iy_jB(v_i, v_j) = x^{\mathsf T}Ay . $$ {#eq:form-matrix}
So every $n \times n$ matrix $A$ over $F$ gives a bilinear form on $F^n$, and every bilinear form on $V$ comes from exactly one matrix in a given basis. The form is symmetric exactly when $A^{\mathsf T} = A$, and skew-symmetric exactly when $A^{\mathsf T} = -A$. The matrix of the signed area in the standard basis is $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$.

## Change of basis

Let $w_1, \dots, w_n$ be a second basis, with $w_j = \sum_i p_{ij}v_i$. So the columns of $P$ are the old coordinates of the new basis vectors. Then
$$ B(w_i, w_j) = (Pe_i)^{\mathsf T}A(Pe_j) = (P^{\mathsf T}AP)_{ij} . $$
The new matrix is $P^{\mathsf T}AP$. For a linear operator the rule is $P^{-1}AP$, so a bilinear form and an operator are different objects, even though both have square matrices.

::: definition def:form-congruent (Congruent matrices)
Two $n \times n$ matrices $A$ and $A'$ over $F$ are **congruent matrices** when $A' = P^{\mathsf T}AP$ for an invertible matrix $P$.
:::

::: lean def:form-congruent
:::

Congruence is an equivalence relation, and two matrices are congruent exactly when they are the matrices of one bilinear form in two bases. Congruent matrices have the same rank, because $P$ and $P^{\mathsf T}$ are invertible. The determinant can change: $\det(P^{\mathsf T}AP) = (\det P)^2\det A$. So it changes by a nonzero square of $F$. Over $\mathbb{R}$ its sign does not change, and over $\mathbb{C}$ it carries no information.

When $P$ is orthogonal, $P^{\mathsf T} = P^{-1}$, and congruence is also similarity. This is the case of A1, where the principal axes come from an orthogonal $P$. In general the eigenvalues of $A$ are not invariants of the form. For example $\operatorname{diag}(1, 1)$ and $\operatorname{diag}(4, 9)$ are congruent with $P = \operatorname{diag}(2, 3)$.

@fig:form-congruence shows one form in two bases.

::: figure fig:form-congruence {fig=a2-form-congruence width=0.95}
The form $Q(x) = 2x_1^2 + 2x_1x_2 + x_2^2$ and its level curve $Q = 1$ (coloured). Left: the standard basis, with the matrix $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$. Right: the basis $w_1 = (1, 0)$, $w_2 = (-\frac12, 1)$, in which the matrix is $\operatorname{diag}(2, \frac12)$. The vectors $w_1$ and $w_2$ are not perpendicular, but $B(w_1, w_2) = 0$. They lie on two conjugate diameters of the ellipse: the tangent at the end of one is parallel to the other.
:::

## The radical and nondegenerate forms

A bilinear form gives a linear map $\beta : V \to V^*$ into the dual space of Chapter 3, with $\beta(u) = B(u, \cdot)$. In dual bases its matrix is $A^{\mathsf T}$.

::: definition def:form-nondegenerate (Nondegenerate form)
The **radical** of a symmetric or skew-symmetric form $B$ is the subspace $\operatorname{rad} B$ of the vectors $u$ with $B(u, v) = 0$ for every $v$ in $V$. The form is **nondegenerate** when $\operatorname{rad} B = 0$.
:::

::: lean def:form-nondegenerate
:::

The radical is the kernel of $\beta$, and also the null space of $A$ in coordinates. So for finite-dimensional $V$ these are equivalent: $B$ is nondegenerate, $\beta : V \to V^*$ is an isomorphism, and $\det A \neq 0$. The dot product is nondegenerate. The form $x_1y_1$ on $F^2$ is degenerate, with the radical spanned by $(0, 1)$. The rank of the form is the rank of $A$, which is $n - \dim \operatorname{rad} B$.

A nondegenerate form gives each subspace $W$ an orthogonal space $W^\perp = \{ v : B(w, v) = 0 \text{ for all } w \text{ in } W \}$, and $\dim W + \dim W^\perp = \dim V$ (@exr:form-perp-dim). But $W \cap W^\perp$ can be nonzero. For $x^2 - y^2$ the line through $(1, 1)$ is orthogonal to itself. A vector $v \neq 0$ with $B(v, v) = 0$ is an [isotropic vector]{.idx}. The grey lines of @fig:form-opening are made of isotropic vectors.

::: check chk:form-bilinear
Find the matrix of $B(x, y) = x_1y_2 + x_2y_1 + 3x_2y_2$ on $\mathbb{R}^2$. Is $B$ symmetric? Is it nondegenerate? Find its matrix in the basis $(1, 0)$, $(1, 1)$.
:::
