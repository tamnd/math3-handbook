---
title: The complex spectral theorem
---

We now show that the condition $T^*T = TT^*$ of @sec:spec-normal is also sufficient. The proof joins Schur's theorem to one fact about triangular matrices.

## Triangular and normal

::: lemma lem:spec-triangular-normal (Triangular normal matrices)
A normal upper triangular matrix is diagonal.
:::

::: proof
Let $T = (t_{jk})$ be upper triangular and normal, of order $n$, and let $e_1, \dots, e_n$ be the standard basis. Column 1 of $T$ is $t_{11}e_1$, and column 1 of $T^*$ holds the conjugates of row 1 of $T$. By the norm test (@prop:spec-normal-norm),
$$ |t_{11}|^2 = \lVert Te_1 \rVert^2 = \lVert T^*e_1 \rVert^2 = |t_{11}|^2 + |t_{12}|^2 + \dots + |t_{1n}|^2 . $$
So $t_{12} = \dots = t_{1n} = 0$. Now column 2 of $T$ is $t_{22}e_2$, and the same comparison for $e_2$ gives $t_{23} = \dots = t_{2n} = 0$. Continue row by row.
:::

::: lean lem:spec-triangular-normal
:::

## The theorem

::: theorem thm:spec-complex (Complex spectral theorem)
Let $T$ be an operator on a finite-dimensional complex inner product space $V$. The following are equivalent:

1. $T$ is normal;
2. $V$ has an orthonormal basis of eigenvectors of $T$;
3. the matrix of $T$ in some orthonormal basis is diagonal.

For matrices: $A$ is normal if and only if $A = UDU^*$ with $U$ unitary and $D$ diagonal.
:::

::: proof
Statements 2 and 3 say the same thing. Statement 3 gives statement 1, as at the start of @sec:spec-normal: in an orthonormal basis the matrix of $T^*$ is the conjugate transpose $\overline{D}$, and $\overline{D}D = D\overline{D}$. Now let $T$ be normal. By Schur's theorem (@thm:spec-schur), the matrix $A$ of $T$ in some orthonormal basis is upper triangular. In an orthonormal basis the matrix of $T^*$ is $A^*$, so $A^*A = AA^*$. By @lem:spec-triangular-normal, $A$ is diagonal.
:::

::: lean thm:spec-complex
:::

A1 proved the real form of this theorem (@thm:spectral-real): a real matrix has a real orthonormal basis of eigenvectors exactly when it is symmetric. A real symmetric matrix is self-adjoint, so its eigenvalues are real. Then the real eigenspaces have the full dimension, and the complex theorem gives the real one.

::: example ex:spec-complex-2 (A normal matrix that is neither Hermitian nor unitary)
Let $T = \begin{pmatrix} 2 & i \\ i & 2 \end{pmatrix}$. Then $T^* = \begin{pmatrix} 2 & -i \\ -i & 2 \end{pmatrix}$, and $T^*T = TT^* = 5I$. So $T$ is normal. Since $T(1, 1) = (2 + i)(1, 1)$ and $T(1, -1) = (2 - i)(1, -1)$,
$$ T = UDU^*, \qquad U = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}, \qquad D = \begin{pmatrix} 2 + i & 0 \\ 0 & 2 - i \end{pmatrix} . $$
The two eigenvalues are not real, so $T$ is not self-adjoint. They do not have modulus 1, so $T$ is not unitary.
:::

## The spectral decomposition

Let $\lambda_1, \dots, \lambda_m$ be the distinct eigenvalues of a normal operator $T$, with the eigenspaces $E_1, \dots, E_m$. By @prop:spec-normal-eigen these eigenspaces are orthogonal, and by @thm:spec-complex they add up to $V$. Let $P_k$ be the orthogonal projection onto $E_k$. Then
$$ T = \lambda_1P_1 + \dots + \lambda_mP_m, \qquad P_1 + \dots + P_m = I, \qquad P_jP_k = 0 \text{ for } j \neq k . $$ {#eq:spec-decomposition}
This is the [[spectral-decomposition|spectral decomposition]] of $T$. It acts on a vector in three steps: split $v$ into its parts $P_kv$ in the eigenspaces, multiply each part by its eigenvalue, and add. @fig:spec-projections shows the three steps.

::: figure fig:spec-projections {fig=a2-spec-projections width=0.7}
The spectral decomposition $T = 3P_1 + P_2$ of $T = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. The vector $v = (1.6, 0.4)$ splits into $P_1v = (1, 1)$ on the eigenline for 3 and $P_2v = (0.6, -0.6)$ on the eigenline for 1. The coloured vector $Tv = 3P_1v + P_2v = (3.6, 2.4)$ adds the stretched parts.
:::

The products $P_jP_k = 0$ make powers easy: $T^2 = \sum \lambda_k^2P_k$, and $p(T) = \sum p(\lambda_k)P_k$ for each polynomial $p$. For any function $f$ on the eigenvalues we can define $f(T) = \sum f(\lambda_k)P_k$. @sec:spec-positive uses $f(x) = \sqrt x$.

The eigenvalues now tell the type of a normal operator. By @eq:spec-decomposition, $T^* = \sum \overline{\lambda_k}P_k$ and $T^*T = \sum |\lambda_k|^2P_k$. So a normal operator is self-adjoint exactly when its eigenvalues are real, skew-adjoint exactly when they are imaginary, and unitary exactly when they lie on the unit circle.

## The numerical range of a normal operator

Let $T$ be normal with an orthonormal basis $e_1, \dots, e_n$ of eigenvectors, $Te_k = \lambda_ke_k$. For a unit vector $v = \sum c_ke_k$,
$$ \langle v, Tv \rangle = \sum_k |c_k|^2\lambda_k, \qquad \sum_k |c_k|^2 = 1 . $$
This is an average of the eigenvalues with weights $|c_k|^2$. So the numerical range $W(T)$ of @sec:cip-self-adjoint is the convex polygon with the eigenvalues as corners. For an operator that is not normal it is larger, as @fig:spec-numerical-range shows.

::: figure fig:spec-numerical-range {fig=a2-spec-numerical-range width=0.95}
Two matrices of order 4 with the same four eigenvalues (dots). Left: $T_1$ is normal, and its numerical range is the polygon with the eigenvalues as corners. Right: $T_2$ is upper triangular with the entry 0.8 above the diagonal, and its numerical range is a larger convex region around the same polygon (dashed).
:::

::: check chk:spec-complex
The matrix $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ is normal. Find a unitary $U$ and a diagonal $D$ with $A = UDU^*$.
:::
