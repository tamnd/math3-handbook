---
title: Unitary operators
---

The [[orthogonal-matrix|orthogonal matrices]] of A1 keep lengths and angles. Over $\mathbb{C}$ the same idea gives the unitary operators, the symmetries of a complex inner product space. In quantum mechanics a closed system moves in time by a unitary operator, and the Fourier transform is unitary.

## Six equivalent tests

::: definition def:cip-unitary (Unitary operator)
Let $V$ be a finite-dimensional complex inner product space. An operator $U$ on $V$ is a **unitary operator** when $\langle Uu, Uv \rangle = \langle u, v \rangle$ for all $u$ and $v$ in $V$. A square complex matrix $U$ is a **unitary matrix** when $U^*U = I$.
:::

::: lean def:cip-unitary
:::

By the next theorem, an operator is unitary if and only if its matrix in an orthonormal basis is unitary.

::: theorem thm:cip-unitary-equivalent (Tests for a unitary operator)
Let $U$ be an operator on a complex inner product space $V$ of finite dimension $n$. The following are equivalent:

1. $U$ is unitary: $\langle Uu, Uv \rangle = \langle u, v \rangle$ for all $u$ and $v$;
2. $\lVert Uv \rVert = \lVert v \rVert$ for every $v$;
3. $U^*U = I$;
4. $U$ is invertible and $U^{-1} = U^*$;
5. $U$ sends each orthonormal basis of $V$ to an orthonormal basis;
6. the matrix of $U$ in some orthonormal basis has orthonormal columns.
:::

::: proof
(1) implies (2): put $u = v$. (2) implies (1) by the polarization identity, as @sec:cip-orthonormal showed after @prop:cip-polarization.

(1) implies (3): for all $u$ and $v$,
$$ \langle U^*Uu, v \rangle = \langle Uu, Uv \rangle = \langle u, v \rangle , $$
by @eq:cip-adjoint with $w = Uu$. So $\langle (U^*U - I)u, v \rangle = 0$ for every $v$, and $U^*Uu = u$. (3) implies (1): $\langle Uu, Uv \rangle = \langle U^*Uu, v \rangle = \langle u, v \rangle$.

(3) and (4) are equivalent because $V$ has finite dimension: if $U^*U = I$, then $U$ is injective, so $U$ is invertible, and $U^* = U^*UU^{-1} = U^{-1}$.

(1) implies (5): if $e_1, \dots, e_n$ is orthonormal, then $\langle Ue_j, Ue_k \rangle = \langle e_j, e_k \rangle$, so $Ue_1, \dots, Ue_n$ is an orthonormal list of $n$ vectors, which is a basis.

(5) implies (6): fix an orthonormal basis $e_1, \dots, e_n$. Column $k$ of the matrix of $U$ holds the coordinates of $Ue_k$. By @eq:cip-parseval the inner product of two columns equals the inner product of the two vectors $Ue_j$ and $Ue_k$, which is 1 or 0.

(6) implies (3): let $M$ be the matrix of $U$ in an orthonormal basis, with orthonormal columns. The entry $(j, k)$ of $M^*M$ is the inner product of columns $j$ and $k$, so $M^*M = I$. By @sec:cip-adjoint the matrix of $U^*$ in the same basis is $M^*$, so the matrix of $U^*U$ is $M^*M = I$, and $U^*U = I$.
:::

::: lean thm:cip-unitary-equivalent
:::

Test 6 is the one to use for a matrix. Test 2 says that $U$ keeps distances, and test 4 makes the inverse cost nothing.

::: check chk:cip-unitary
Is the matrix $\frac{1}{\sqrt2}\begin{pmatrix} 1 & i \\ i & 1 \end{pmatrix}$ unitary? Use test 6.
:::

Products and inverses of unitary operators are unitary, because $(UV)^*UV = V^*U^*UV = V^*V = I$ and $(U^{-1})^* = (U^*)^* = U$. So the unitary $n \times n$ matrices form a group, the [unitary group]{.idx} $\mathrm{U}(n)$. For $n = 1$ it is the unit circle. A real unitary matrix is an orthogonal matrix (@def:orthogonal-matrix, A1). Test 3 gives $|\det U|^2 = 1$.

## Eigenvalues on the unit circle

Let $Uv = \lambda v$ with $v \neq 0$. Then $\lVert v \rVert = \lVert Uv \rVert = |\lambda|\,\lVert v \rVert$, so $|\lambda| = 1$. Every eigenvalue of a unitary operator lies on the unit circle. @fig:cip-unitary-spectrum shows this for a random unitary matrix of order 10, and for the Fourier matrix of @sec:cip-fourier.

::: figure fig:cip-unitary-spectrum {fig=a2-cip-unitary-spectrum width=0.95}
The eigenvalues of two unitary matrices, drawn in the complex plane with the unit circle. Left: a random unitary matrix of order 10 has ten eigenvalues (coloured), all on the circle. Right: the Fourier matrix of order 8 has only the eigenvalues $1$, $-1$, $i$ and $-i$, with the multiplicities written next to them, because its fourth power is $I$.
:::

Eigenvectors for different eigenvalues are orthogonal. Let $Uu = \lambda u$ and $Uv = \mu v$ with $\lambda \neq \mu$. Then
$$ \langle u, v \rangle = \langle Uu, Uv \rangle = \overline{\lambda}\mu\,\langle u, v \rangle . $$
Since $|\lambda| = 1$, $\overline{\lambda} = 1/\lambda$, so $\overline{\lambda}\mu = \mu/\lambda \neq 1$. Thus $\langle u, v \rangle = 0$.

::: example ex:cip-rotation (A rotation over $\mathbb{C}$)
The rotation $R = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$ is orthogonal, so it is unitary. For $0 < \theta < \pi$ it has no real eigenvector, since it turns every line of $\mathbb{R}^2$. Over $\mathbb{C}$ it has two:
$$ R\begin{pmatrix} 1 \\ -i \end{pmatrix} = \begin{pmatrix} \cos\theta + i\sin\theta \\ \sin\theta - i\cos\theta \end{pmatrix} = e^{i\theta}\begin{pmatrix} 1 \\ -i \end{pmatrix}, \qquad R\begin{pmatrix} 1 \\ i \end{pmatrix} = e^{-i\theta}\begin{pmatrix} 1 \\ i \end{pmatrix} . $$
The eigenvectors are orthogonal: $\langle (1, -i), (1, i) \rangle = 1 + i^2 = 0$. In the orthonormal basis $(1, \mp i)/\sqrt2$ the rotation is diagonal.
:::

By the spectral theorem of Chapter 9, every unitary operator has an orthonormal basis of eigenvectors. Over $\mathbb{R}$ this fails, as the rotation shows.

## Unitary equivalence

Let $T$ be an operator on $V$ with the matrix $A$ in an orthonormal basis $e_1, \dots, e_n$. In a second orthonormal basis $f_1, \dots, f_n$ it has the matrix $B = P^{-1}AP$, where column $k$ of $P$ holds the coordinates of $f_k$ in the basis $e$. The columns of $P$ are orthonormal by @eq:cip-parseval, so $P$ is unitary and
$$ B = P^*AP . $$ {#eq:cip-unitary-equivalence}
Two matrices related in this way are [unitarily equivalent]{.idx}. Unitary equivalence keeps the conjugate transpose, $B^* = P^*A^*P$, and plain similarity does not. Chapter 9 shows that a matrix is unitarily equivalent to a diagonal matrix if and only if $A^*A = AA^*$.
