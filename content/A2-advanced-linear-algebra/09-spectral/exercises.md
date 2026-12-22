---
title: Exercises
---

::: exercise exr:spec-normal-check {level=1}
Which of these matrices are normal? Which are self-adjoint, and which are unitary?

1. $\begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix}$
2. $\begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$
3. $\begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix}$
4. $\begin{pmatrix} 2 & 1 + i \\ 1 - i & 3 \end{pmatrix}$
:::

::: exercise exr:spec-schur-2 {level=1}
Let $A = \begin{pmatrix} 1 & 2 \\ -2 & 5 \end{pmatrix}$. Find a unitary $Q$ and an upper triangular $T$ with $A = QTQ^*$. Then check @eq:spec-schur-norm, and explain why $A$ is not normal.
:::

::: exercise exr:spec-diagonalize {level=1}
Let $A = \begin{pmatrix} 1 & i \\ -i & 1 \end{pmatrix}$. Find a unitary $U$ and a diagonal $D$ with $A = UDU^*$. Write $A$ in the form @eq:spec-decomposition, and give the two orthogonal projections.
:::

::: exercise exr:spec-sqrt-2 {level=1}
Find the positive square root of $P = \begin{pmatrix} 10 & 6 \\ 6 & 10 \end{pmatrix}$. How many self-adjoint square roots does $P$ have?
:::

::: exercise exr:spec-polar-2 {level=1}
Find the polar decomposition $T = UP$ of $T = \begin{pmatrix} 0 & -2 \\ 1 & 0 \end{pmatrix}$, and describe $U$ and $P$ in words. Give the singular values of $T$.
:::

::: exercise exr:spec-normal-parts {level=2}
Let $T = A + iB$ with $A$ and $B$ self-adjoint.

1. Show that $T^*T - TT^* = 2i(AB - BA)$.
2. Conclude that $T$ is normal exactly when $AB = BA$.
3. Let $T$ be normal. Show that the eigenvalues of $T$ are the numbers $a_k + ib_k$, where $a_k$ and $b_k$ are the eigenvalues of $A$ and $B$ on a common eigenvector.
:::

::: exercise exr:spec-circulant {level=2 compute=true}
Let $C = c_0I + c_1S + \dots + c_{N-1}S^{N-1}$ be a circulant of order $N$, with $(Sx)_j = x_{j+1}$ and indices taken modulo $N$.

1. Show that each Fourier vector $f_k(j) = \omega^{jk}/\sqrt N$ is an eigenvector of $S$ for the eigenvalue $\omega^k$.
2. Conclude that $Cf_k = \hat c_kf_k$ with $\hat c_k = \sum_j c_j\omega^{jk}$.
3. For $N = 4$ and $c = (1, 2, 0, 0)$, find the four eigenvalues. Check them with a program that forms $U^*CU$ for the Fourier matrix $U$.
:::

::: exercise exr:spec-positive-tests {level=2}
Let $P$ and $Q$ be positive operators.

1. Show that $P + Q$ is positive.
2. Show that if $\langle v, Pv \rangle = 0$, then $Pv = 0$. Hint: use $\sqrt P$.
3. Show that if $PQ = QP$, then $PQ$ is positive.
4. Show that $\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$ is not self-adjoint. So part 3 needs $PQ = QP$.
:::

::: exercise exr:spec-rotation-axis {level=2}
Let $Q$ be a real orthogonal $3 \times 3$ matrix with $\det Q = 1$.

1. Use @cor:spec-real-normal-form to show that $Q$ has the eigenvalue 1. So $Q$ is a turn by an angle $\theta$ about an axis.
2. Show that $\operatorname{tr} Q = 1 + 2\cos\theta$.
3. For $Q = \frac13\begin{pmatrix} 2 & -1 & 2 \\ 2 & 2 & -1 \\ -1 & 2 & 2 \end{pmatrix}$, find the axis and the angle.
:::

::: exercise exr:spec-skew {level=2}
An operator $T$ is skew-self-adjoint when $T^* = -T$.

1. Show that $T$ is normal and that its eigenvalues lie on the imaginary axis.
2. Let $T$ be a real skew-symmetric $n \times n$ matrix with $n$ odd. Use @cor:spec-real-normal-form to show that $\det T = 0$.
3. Show that $I - T$ is invertible and that $(I + T)(I - T)^{-1}$ is unitary.
:::

::: exercise exr:spec-newton-2 {level=2 compute=true}
Let $T = \begin{pmatrix} 0 & -2 \\ 1 & 0 \end{pmatrix}$, as in @exr:spec-polar-2.

1. Compute $X_1$ and $X_2$ of the Newton iteration @eq:spec-newton by hand.
2. Show that $X_k = \begin{pmatrix} 0 & -s_k \\ 1 & 0 \end{pmatrix}$ with $s_0 = 2$ and $s_{k+1} = \frac12(s_k + 1/s_k)$.
3. Run `polar.Decompose` on $T$ with the tolerance $10^{-12}$. How many steps does it take?
:::

::: exercise exr:spec-normal-poly {level=3 lean=true}
Let $T$ be a normal operator on a finite-dimensional complex inner product space.

1. Show that $p(T)$ is normal for each polynomial $p$ with complex coefficients.
2. Show that $T^* = q(T)$ for some polynomial $q$. Hint: use @eq:spec-decomposition and a polynomial with $q(\lambda_j) = \overline{\lambda_j}$ for each eigenvalue.
3. Conclude that each operator that commutes with $T$ also commutes with $T^*$.
:::

::: lean exr:spec-normal-poly
:::

::: exercise exr:spec-schur-inequality {level=3 lean=true}
Let $A$ be a complex $n \times n$ matrix with eigenvalues $\lambda_1, \dots, \lambda_n$, counted with multiplicity. Prove Schur's inequality
$$ |\lambda_1|^2 + \dots + |\lambda_n|^2 \le \lVert A \rVert_F^2 , $$
and show that equality holds exactly when $A$ is normal.
:::

::: exercise exr:spec-polar-unique {level=3}
1. Let $T = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$. Find two different unitary matrices $U$ with $T = U\sqrt{T^*T}$.
2. Show that every operator also has a left polar decomposition $T = P'U'$ with $P' = \sqrt{TT^*}$ and $U'$ unitary.
3. Let $T$ be invertible with $T = UP$. Show that $T$ is normal exactly when $UP = PU$.
:::

::: exercise exr:spec-go-normal {level=3 compute=true}
The function `normal.Diagonalize` uses $H = A + cB$ with $c = 0.618\dots$.

1. Let $T = \operatorname{diag}(1 + i, 2)$. For which $c$ does $H$ have a repeated eigenvalue?
2. Let $Q$ be a unitary matrix that is not diagonal, and set $T' = QTQ^*$. Change the constant to that value of $c$, run `Diagonalize` on $T'$, and show that the result can be wrong. Explain the error.
3. Explain why each fixed $c$ fails for some normal matrix, and why a random normal matrix almost never makes the method fail.
:::

::: exercise exr:spec-numerical-range-normal {level=4 source=toeplitz1918}
Let $T$ be an operator on $\mathbb{C}^2$ with the eigenvalues $\lambda_1$ and $\lambda_2$. By @exr:cip-numerical-range, $W(T)$ is a filled ellipse with foci $\lambda_1$ and $\lambda_2$ and minor axis $|c|$, where $c$ is the entry above the diagonal in a Schur form of $T$.

1. Use @eq:spec-schur-norm to show that $|c|^2 = \lVert T \rVert_F^2 - |\lambda_1|^2 - |\lambda_2|^2$.
2. Conclude that $W(T)$ is the segment from $\lambda_1$ to $\lambda_2$ exactly when $T$ is normal.
3. Find $W(T)$ for $T = \begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$.
:::

::: exercise exr:spec-newton-converges {level=4 source=higham1986}
Let $T$ be invertible with the polar decomposition $T = UP$, and let $X_k$ follow @eq:spec-newton.

1. Show that $s_{k+1} - 1 = (s_k - 1)^2/(2s_k)$ for the rule $s_{k+1} = \frac12(s_k + 1/s_k)$, and that $s_k \ge 1$ for $k \ge 1$.
2. Use the SVD to show that $\lVert X_{k+1} - U \rVert_2 \le \frac12\lVert X_k^{-1} \rVert_2\lVert X_k - U \rVert_2^2$.
3. Explain why the error does not fall fast at first when $\sigma_n$ is small, and why the scaled step $X_{k+1} = \frac12(\mu_kX_k + \mu_k^{-1}X_k^{-*})$ with $\mu_k = (\sigma_1\sigma_n)^{-1/2}$ helps.
:::
