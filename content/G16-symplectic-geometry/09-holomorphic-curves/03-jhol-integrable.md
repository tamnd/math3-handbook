---
title: When J comes from coordinates
---

The structure $J_0$ is constant in the coordinates of $\mathbb{C}^n$. On a manifold a structure $J$ is given at each point, and we can ask whether some coordinates make it constant. The metric has a similar question, and there the curvature is the answer. Here the answer is a tensor too, and it uses only first derivatives of $J$.

## Complex charts

A map between open sets of $\mathbb{C}^n$ is *holomorphic* if it is smooth and its derivative at each point commutes with $J_0$. A *complex manifold* is a manifold with an atlas of charts into $\mathbb{C}^n$ whose changes of charts are holomorphic. These charts are its *complex charts*. In each of them we have the constant structure $J_0$. The derivative of a change of charts commutes with $J_0$, so these structures fit together to one almost complex structure on $M$. We say that $J$ *comes from complex charts*, or that it is *integrable*.

For vector fields $X$ and $Y$ the bracket $[X, Y]$ is the vector field of G4. As a derivation it is $f \mapsto X(Yf) - Y(Xf)$, so $[fX, Y] = f[X, Y] - (Yf)X$.

::: definition def:jhol-nijenhuis (Nijenhuis tensor) {lean="none: Mathlib has no almost complex structures on manifolds"}
Let $J$ be an almost complex structure on $M$. Its **Nijenhuis tensor** is the map
$$ N_J(X, Y) = [JX, JY] - J[JX, Y] - J[X, JY] - [X, Y] $$ {#eq:jhol-nijenhuis}
on pairs of vector fields $X$, $Y$.
:::

::: proposition prop:jhol-nijenhuis (Properties of the Nijenhuis tensor) {lean="none: Mathlib has no almost complex structures on manifolds"}
1. The value of $N_J(X, Y)$ at a point depends only on the values of $X$ and $Y$ at this point. The map is bilinear, and $N_J(Y, X) = -N_J(X, Y)$.
2. If $J$ comes from complex charts, then $N_J = 0$.
3. If $M$ has dimension $2$, then $N_J = 0$.
:::

::: proof
*Part 1.* The bracket is antisymmetric. The exchange of $X$ and $Y$ exchanges the two middle terms, so $N_J(Y, X) = -N_J(X, Y)$. The map is additive in each argument. Let $f$ be a function. Then
$$ N_J(fX, Y) = f\,N_J(X, Y) - (JYf)\,JX + (Yf)\,J^2X + (JYf)\,JX + (Yf)\,X . $$ {#eq:jhol-tensorial}
The four extra terms come from the four brackets in this order, and they cancel because $J^2X = -X$. So $N_J(fX, Y) = fN_J(X, Y)$, and by antisymmetry the same holds for $Y$. Near a point $x$ write $X = \sum_i a_iE_i$ and $Y = \sum_j b_jE_j$ in a local frame. Then $N_J(X, Y) = \sum_{i,j} a_ib_jN_J(E_i, E_j)$, and at $x$ only the numbers $a_i(x)$ and $b_j(x)$ matter. The fields may be changed away from $x$ by a function that is $1$ near $x$, so a local frame is enough.

*Part 2.* In a complex chart the coordinate fields have the constant matrix $J_0$. So $\partial_i$ and $J\partial_i$ have constant coefficients, and all brackets of such fields are $0$. By part 1 the tensor is $0$.

*Part 3.* Let $X(x) \ne 0$. Then $X$ and $JX$ are a basis of the plane $T_xM$, and by part 1 it is enough to compute
$$ N_J(X, JX) = [JX, -X] - J[JX, JX] - J[X, -X] - [X, JX] = [X, JX] - [X, JX] = 0 . $$
:::

The converse of part 2 holds. If $J$ is smooth and $N_J = 0$, then $J$ comes from complex charts. This is the theorem of Newlander and Nirenberg [@newlandernirenberg1957]. It is *stated* here. Its proof solves a system of partial differential equations [@wendl2010, Theorem 2.4]. With part 3 it follows that each almost complex structure on a surface comes from complex charts.

::: example ex:jhol-not-integrable (A structure without complex charts)
On $\mathbb{R}^4$ with the coordinates $(t, x, y, z)$ take the frame
$$ E_1 = \partial_t , \quad E_2 = \partial_x , \quad E_3 = \partial_y + x\,\partial_z , \quad E_4 = \partial_z . $$ {#eq:jhol-kt-frame}
The only bracket of two of them that is not $0$ is $[E_2, E_3] = E_4$, up to the order. Define $J$ by $JE_1 = E_2$ and $JE_3 = E_4$, so $JE_2 = -E_1$ and $JE_4 = -E_3$. In coordinates, $J\partial_t = \partial_x$ and
$$ J\partial_y = x\,\partial_y + (1 + x^2)\,\partial_z , \qquad J\partial_z = -\partial_y - x\,\partial_z . $$
We compute $N_J(E_1, E_3) = [E_2, E_4] - J[E_2, E_3] - J[E_1, E_4] - [E_1, E_3] = -JE_4 = E_3$. This is not $0$, so no complex chart exists near any point.

The forms of the Kodaira-Thurston manifold $M_{\mathrm{KT}}$ (@eq:darb-kt-forms) are the dual frame: $e_j(E_k)$ is $1$ for $j = k$ and $0$ otherwise. So the $E_k$ and $J$ go down to $M_{\mathrm{KT}}$. For $\omega = e_1 \wedge e_2 + e_3 \wedge e_4$ we have $\omega(E_j, JE_k) = 1$ for $j = k$ and $0$ otherwise. Thus $J$ is compatible with the symplectic form of $M_{\mathrm{KT}}$, and it is not integrable.
:::

## Kähler manifolds

::: definition def:jhol-kahler (Kähler manifold) {lean="none: Mathlib has no Kähler manifolds"}
A **Kähler manifold** is a complex manifold $M$ with a symplectic form $\omega$ that is compatible with the almost complex structure of the complex charts. The form $\omega$ is then a *Kähler form*.
:::

So a Kähler manifold has three structures that fit together: complex coordinates, a symplectic form and the metric $g_J$. The space $\mathbb{C}^n$ with $\omega_0$ is a Kähler manifold, and so is the quotient $\mathbb{C}^n/\Lambda$ by a lattice $\Lambda$.

::: proposition prop:jhol-kahler-examples (Projective space and its submanifolds) {lean="none: Mathlib has no Kähler manifolds"}
1. The space $\mathbb{C}P^n$ with $\omega_{\mathrm{FS}}$ is a Kähler manifold.
2. Let $M$ be a Kähler manifold, and let $Q$ be a complex submanifold, that is, an embedded submanifold with a complex structure such that the inclusion is holomorphic. Then $Q$ with the restriction of $\omega$ is a Kähler manifold.
:::

::: proof
*Part 1.* Let $\pi$ be the projection of the unit sphere $S^{2n + 1}$ to $\mathbb{C}P^n$, and let $z \in S^{2n + 1}$. Let $H_z$ be the set of the vectors $v \in \mathbb{C}^{n + 1}$ that are orthogonal to $z$ and to $iz$. This is a complex subspace. The map $\pi$ is the restriction of the holomorphic projection $\mathbb{C}^{n + 1} \setminus \{0\} \to \mathbb{C}P^n$, and the kernel of the derivative of that projection at $z$ is $\mathbb{C}z$. So $d\pi_z \colon H_z \to T\mathbb{C}P^n$ is an isomorphism that commutes with $i$. By @prop:darb-fubini-study it pulls $\omega_{\mathrm{FS}}$ back to $\omega_0$ on $H_z$. There $\omega_0(v, iw) = \langle v, w\rangle$ is an inner product.

*Part 2.* The tangent space $T_xQ$ is a subspace of $T_xM$ with $J(T_xQ) = T_xQ$. The restriction of $\omega$ is closed, and $\omega(v, Jw)$ is an inner product on $T_xQ$, as the restriction of one. In particular the restricted form is nondegenerate.
:::

So each curve $z_1^d + z_2^d + z_3^d = 0$ of @ex:darb-curves is a Kähler manifold. This gives many closed symplectic manifolds, and one may ask whether there are others. A theorem of Hodge theory gives a test. *The Betti number $b_1$ of a closed connected Kähler manifold is even.* This is *stated*, and it holds for all odd Betti numbers [@cannasdasilva2001, Lecture 17]. By @prop:darb-kodaira-thurston $M_{\mathrm{KT}}$ has $b_1 = 3$. So it has no Kähler form at all: no symplectic form on it is compatible with an integrable structure. This is the observation of Thurston [@thurston1976].

A symplectic form, a complex structure and a metric are therefore of different strength. Each symplectic manifold has a compatible $J$, by @thm:jhol-compatible. It is not always possible to choose an integrable one.

We can also start with $J$ and ask for the form. In dimension $4$ Donaldson asked whether a structure $J$ on a closed manifold that is tamed by some symplectic form is also compatible with some symplectic form. A preprint dated 6 October 2026 claims a proof that the answer is yes [@openai2026cb]. We have not checked it, and it was not refereed when we wrote this.

::: check chk:jhol-integrable
1. Compute $N_J(E_2, E_3)$ for the structure of @ex:jhol-not-integrable.
2. Is the product of two Kähler manifolds a Kähler manifold?
3. Can $S^1 \times S^3$ be a Kähler manifold?
:::
