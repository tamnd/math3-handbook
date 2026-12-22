---
title: Normal operators
---

Suppose an operator $T$ has an orthonormal basis of eigenvectors. Its matrix $D$ in this basis is diagonal, and the matrix of $T^*$ is the conjugate transpose $\overline{D}$, also diagonal. Two diagonal matrices commute, so $T^*T = TT^*$. This necessary condition gives the class of operators of this chapter.

## The definition

::: definition def:spec-normal (Normal operator)
An operator $T$ on a finite-dimensional inner product space is **normal** when $T^*T = TT^*$. A square complex matrix $A$ with $A^*A = AA^*$ is a **normal matrix**.
:::

::: lean def:spec-normal
:::

Most operators of Chapter 8 are normal:

- a self-adjoint operator, since $T^*T = T^2 = TT^*$;
- a skew-adjoint operator, since $T^*T = -T^2 = TT^*$;
- a unitary operator, since $U^*U = I = UU^*$;
- each polynomial $p(T)$ in a normal operator $T$ (@exr:spec-normal-poly).

But normal operators need not be of these types. The matrix $\begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$ is normal. It is neither self-adjoint nor skew-adjoint, and it is not unitary, since it stretches each vector by $\sqrt2$. The matrix $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ is not normal: $A^*A = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$ but $AA^* = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$.

The Cartesian decomposition $T = A + iB$ of @eq:cip-cartesian gives a second view. A short computation gives $T^*T - TT^* = 2i(AB - BA)$. So $T$ is normal exactly when its two self-adjoint parts commute (@exr:spec-normal-parts). In the language of complex numbers, $z = x + iy$ has commuting parts because all numbers commute. For operators this holds only for the normal ones.

## The norm test

::: proposition prop:spec-normal-norm (The norm test)
An operator $T$ on a finite-dimensional complex inner product space is normal if and only if $\lVert Tv \rVert = \lVert T^*v \rVert$ for every vector $v$.
:::

::: proof
For every $v$,
$$ \lVert Tv \rVert^2 - \lVert T^*v \rVert^2 = \langle Tv, Tv \rangle - \langle T^*v, T^*v \rangle = \langle v, (T^*T - TT^*)v \rangle . $$
The operator $S = T^*T - TT^*$ is self-adjoint. If $T$ is normal, then $S = 0$, and the two norms agree. Conversely, if the norms agree, then $\langle v, Sv \rangle = 0$ for every $v$, and so $S = 0$ by the remark after @thm:cip-self-adjoint-real.
:::

::: lean prop:spec-normal-norm
:::

The test has three quick consequences for a normal $T$.

::: proposition prop:spec-normal-eigen (Eigenvectors of a normal operator)
Let $T$ be normal. Then:

1. $\ker T = \ker T^*$;
2. if $Tv = \lambda v$, then $T^*v = \overline{\lambda}v$;
3. eigenvectors of $T$ for different eigenvalues are orthogonal.
:::

::: proof
Part 1 follows from the norm test: $Tv = 0$ exactly when $T^*v = 0$. For part 2, the operator $T - \lambda I$ is normal, because its adjoint is $T^* - \overline{\lambda}I$, and these two commute. Apply part 1 to it: $(T - \lambda I)v = 0$ gives $(T^* - \overline{\lambda}I)v = 0$. For part 3, let $Tu = \lambda u$ and $Tv = \mu v$ with $\lambda \neq \mu$. By part 2, $T^*u = \overline{\lambda}u$, so
$$ \lambda\langle u, v \rangle = \langle \overline{\lambda}u, v \rangle = \langle T^*u, v \rangle = \langle u, Tv \rangle = \mu\langle u, v \rangle . $$
Thus $(\lambda - \mu)\langle u, v \rangle = 0$, and $\langle u, v \rangle = 0$.
:::

::: lean prop:spec-normal-eigen
:::

Part 3 says that a normal operator separates its eigenspaces at right angles. The matrix $M$ of @fig:spec-opening fails this: its eigenvectors $(1, 0)$ and $(1, 1)$ are not orthogonal, so $M$ is not normal.

::: pitfall pit:spec-normal-sum (Sums and products of normal operators)
The normal operators do not form a subspace, and they are not closed under products. Both $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ are normal, but their sum $\begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$ is not. Sums and products of normal operators are normal when the operators commute (@sec:spec-commuting).
:::

::: check chk:spec-normal
Is $\begin{pmatrix} 1 & i \\ i & 1 \end{pmatrix}$ normal? Is it self-adjoint?
:::
