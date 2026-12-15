---
title: Solutions
---

## Check yourself

::: answer chk:spec-schur
The only eigenvalue is 0, with the unit eigenvector $(0, 1)$. Take $Q = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Then $Q^*AQ = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, which is upper triangular.
:::

::: answer chk:spec-normal
Yes, it is normal: $A^*A = AA^* = 2I$. It is not self-adjoint, because the two entries off the diagonal are $i$ and $i$, which are not conjugates.
:::

::: answer chk:spec-complex
The eigenvalues are $i$ and $-i$, with the unit eigenvectors $(1, i)/\sqrt2$ and $(1, -i)/\sqrt2$. So $U = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ i & -i \end{pmatrix}$ and $D = \operatorname{diag}(i, -i)$.
:::

::: answer chk:spec-real-normal
The real normal form is $\begin{pmatrix} 2 & 0 & 0 \\ 0 & 1 & -1 \\ 0 & 1 & 1 \end{pmatrix}$. The matrix is none of the three types. It is not symmetric, because $1 \pm i$ is not real. It is not skew-symmetric, because 2 is not on the imaginary axis. It is not orthogonal, because $|1 + i| = \sqrt2 \neq 1$.
:::

::: answer chk:spec-commuting
Yes, because the second matrix is $I$ plus the first. The vectors $(1, 1)/\sqrt2$ and $(1, -1)/\sqrt2$ are common eigenvectors, for the eigenvalues 2 and 3, and 0 and 1.
:::

::: answer chk:spec-positive
Only the second and the third. The eigenvalues are $3$ and $-1$ for the first, $1$ and $3$ for the second, $0$ and $2$ for the third, and $0$ and $-1$ for the fourth.
:::

::: answer chk:spec-polar
$T^*T = \operatorname{diag}(4, 9)$, so $P = \operatorname{diag}(2, 3)$ and $U = TP^{-1} = \operatorname{diag}(-1, i)$.
:::

## Exercises

::: solution exr:spec-normal-check
1. $A^{\mathsf T}A = AA^{\mathsf T} = 2I$, so $A$ is normal. It is not symmetric, and it is not orthogonal because its columns have length $\sqrt2$. It is $\sqrt2$ times a turn by $-45$ degrees.
2. It is upper triangular and not diagonal, so it is not normal by @lem:spec-triangular-normal.
3. $A^* = -A$ and $A^*A = -A^2 = I$. So $A$ is unitary and normal, but not self-adjoint.
4. The diagonal is real and the entries $1 + i$ and $1 - i$ are conjugates, so $A$ is self-adjoint and normal. Its first column has length $\sqrt6$, so it is not unitary.
:::

::: solution exr:spec-schur-2
The characteristic polynomial is $\lambda^2 - 6\lambda + 9$, so 3 is the only eigenvalue, with the eigenvector $(1, 1)$. Take $Q = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$. Then $Q^*AQ = \begin{pmatrix} 3 & -4 \\ 0 & 3 \end{pmatrix}$. Check: $\lVert A \rVert_F^2 = 1 + 4 + 4 + 25 = 34 = 9 + 9 + 16$. The triangular factor is not diagonal, so $A$ is not normal by @lem:spec-triangular-normal. Also, a normal matrix with the single eigenvalue 3 is $3I$.
:::

::: solution exr:spec-diagonalize
The matrix is self-adjoint with the eigenvalues 0 and 2 and the unit eigenvectors $u_1 = (1, i)/\sqrt2$ and $u_2 = (i, 1)/\sqrt2$. So $U = \frac{1}{\sqrt2}\begin{pmatrix} 1 & i \\ i & 1 \end{pmatrix}$ and $D = \operatorname{diag}(0, 2)$. The projections are $P_1 = u_1u_1^* = \frac12\begin{pmatrix} 1 & -i \\ i & 1 \end{pmatrix}$ and $P_2 = u_2u_2^* = \frac12\begin{pmatrix} 1 & i \\ -i & 1 \end{pmatrix}$, with $P_1 + P_2 = I$ and $A = 0P_1 + 2P_2$.
:::

::: solution exr:spec-sqrt-2
$P$ has the eigenvalue 16 on $(1, 1)$ and 4 on $(1, -1)$. So $\sqrt P$ has the eigenvalues 4 and 2 on the same vectors, and $\sqrt P = \begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$. A square root $R$ commutes with $P = R^2$, so it maps each eigenspace of $P$ to itself. Both eigenspaces are lines, so $R$ has the eigenvalues $\pm4$ and $\pm2$ on them. This gives four square roots, all self-adjoint: $\pm\begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$ and $\pm\begin{pmatrix} 1 & 3 \\ 3 & 1 \end{pmatrix}$.
:::

::: solution exr:spec-polar-2
$T^{\mathsf T}T = \operatorname{diag}(1, 4)$, so $P = \operatorname{diag}(1, 2)$ and $U = TP^{-1} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. The factor $P$ stretches the second axis by 2, and $U$ turns the plane by 90 degrees counterclockwise. The singular values are 2 and 1.
:::

::: solution exr:spec-normal-parts
1. $T^* = A - iB$. Then $T^*T = A^2 + iAB - iBA + B^2$ and $TT^* = A^2 - iAB + iBA + B^2$. The difference is $2i(AB - BA)$.
2. This follows from part 1.
3. $A$ and $B$ commute, so @thm:spec-commuting gives an orthonormal basis $u_1, \dots, u_n$ with $Au_k = a_ku_k$ and $Bu_k = b_ku_k$. Then $Tu_k = (a_k + ib_k)u_k$. The basis diagonalizes $T$, so these are all the eigenvalues of $T$.
:::

::: solution exr:spec-circulant
1. $(Sf_k)_j = f_k(j + 1) = \omega^{(j + 1)k}/\sqrt N = \omega^kf_k(j)$. The index $j + 1$ is taken modulo $N$, and this is allowed because $\omega^{Nk} = 1$.
2. $Cf_k = \sum_j c_jS^jf_k = \sum_j c_j\omega^{jk}f_k$.
3. $\hat c_k = 1 + 2i^k$, so the eigenvalues are $3$, $1 + 2i$, $-1$ and $1 - 2i$. A program that forms $U^*CU$ gives $\operatorname{diag}(3, 1 + 2i, -1, 1 - 2i)$, with the other entries below $10^{-15}$.
:::

::: solution exr:spec-positive-tests
1. $P + Q$ is self-adjoint, and $\langle v, (P + Q)v \rangle = \langle v, Pv \rangle + \langle v, Qv \rangle \ge 0$.
2. $\langle v, Pv \rangle = \langle \sqrt Pv, \sqrt Pv \rangle = \lVert \sqrt Pv \rVert^2$. If this is 0, then $\sqrt Pv = 0$, so $Pv = \sqrt P\sqrt Pv = 0$.
3. By @thm:spec-commuting there is one orthonormal basis $u_k$ with $Pu_k = p_ku_k$ and $Qu_k = q_ku_k$, where $p_k$ and $q_k$ are at least 0. Then $PQ$ is self-adjoint with the eigenvalues $p_kq_k \ge 0$, so it is positive by @thm:spec-square-root.
4. The product is $\begin{pmatrix} 1 & 0 \\ 1 & 0 \end{pmatrix}$, which is not symmetric.
:::

::: solution exr:spec-rotation-axis
1. All eigenvalues of $Q$ lie on the unit circle, so its real normal form has entries $\pm1$ and turn blocks with $r = 1$. Each block has determinant 1. Since 3 is odd, there is at least one entry $\pm1$. With one block, the entry is $\det Q = 1$. With three entries, their product is 1, so one of them is 1. So 1 is an eigenvalue. Its eigenvector is the axis, and on the orthogonal plane $Q$ acts as a turn block.
2. The trace does not change under $Q \mapsto O^{\mathsf T}QO$, so $\operatorname{tr} Q = 1 + 2\cos\theta$.
3. $\operatorname{tr} Q = 2$, so $\cos\theta = \frac12$ and $\theta = 60$ degrees. Each row of $3Q$ has the sum 3, so $Q(1, 1, 1) = (1, 1, 1)$, and the axis is the line through $(1, 1, 1)$.
:::

::: solution exr:spec-skew
1. $T^*T = -T^2 = TT^*$. If $Tv = \lambda v$ with $\lVert v \rVert = 1$, then $\overline{\lambda} = \langle Tv, v \rangle = \langle v, T^*v \rangle = -\lambda$. So $\lambda$ is on the imaginary axis.
2. The real eigenvalues of $T$ are 0 by part 1, and its turn blocks have $a = 0$. Since $n$ is odd, the real normal form has at least one entry on the diagonal outside the blocks, and this entry is 0. So $\det T = 0$.
3. The eigenvalues $1 - \lambda$ of $I - T$ are not 0, so $I - T$ is invertible. Let $W = (I + T)(I - T)^{-1}$. The factors are polynomials in $T$, so they commute. Then $W^* = (I + T)^{-1}(I - T)$, and $W^*W = (I + T)^{-1}(I - T)(I + T)(I - T)^{-1} = I$.
:::

::: solution exr:spec-newton-2
1. $T^{-1} = \begin{pmatrix} 0 & 1 \\ -\frac12 & 0 \end{pmatrix}$, so $X_0^{-*} = \begin{pmatrix} 0 & -\frac12 \\ 1 & 0 \end{pmatrix}$ and $X_1 = \begin{pmatrix} 0 & -\frac54 \\ 1 & 0 \end{pmatrix}$. In the same way $X_2 = \begin{pmatrix} 0 & -\frac{41}{40} \\ 1 & 0 \end{pmatrix}$.
2. The inverse of $\begin{pmatrix} 0 & -s \\ 1 & 0 \end{pmatrix}$ is $\begin{pmatrix} 0 & 1 \\ -1/s & 0 \end{pmatrix}$, and its conjugate transpose is $\begin{pmatrix} 0 & -1/s \\ 1 & 0 \end{pmatrix}$. The average gives the rule.
3. Six steps. The values $s_k - 1$ are $0.25$, $0.025$, $3.0 \cdot 10^{-4}$, $4.6 \cdot 10^{-8}$ and $1.1 \cdot 10^{-15}$, and the sixth step changes nothing. The result is $U = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ and $P = \operatorname{diag}(1, 2)$, as in @exr:spec-polar-2.
:::

::: hint exr:spec-normal-poly
1. $p(T)^* = \overline{p}(T^*)$, where $\overline{p}$ has the conjugate coefficients. Since $T$ and $T^*$ commute, so do $p(T)$ and $\overline{p}(T^*)$.
2. Let $\lambda_1, \dots, \lambda_m$ be the distinct eigenvalues. Lagrange interpolation gives $q$ with $q(\lambda_j) = \overline{\lambda_j}$. Then $q(T) = \sum_j q(\lambda_j)P_j = \sum_j \overline{\lambda_j}P_j = T^*$, because each $P_j$ is self-adjoint.
3. If $ST = TS$, then $S$ commutes with $q(T) = T^*$.
:::

::: hint exr:spec-schur-inequality
Write $A = QTQ^*$ with $T$ upper triangular. The Frobenius norm does not change under multiplication by unitary matrices, so @eq:spec-schur-norm gives the inequality. Equality holds exactly when $T$ is diagonal. If $T$ is diagonal, then $A$ is normal. If $A$ is normal, then $T$ is normal and triangular, so it is diagonal by @lem:spec-triangular-normal.
:::

::: hint exr:spec-polar-unique
1. $\sqrt{T^*T} = T$, and $U = I$ and $U = \operatorname{diag}(1, -1)$ both work.
2. Apply @thm:spec-polar to $T^*$, which gives $T^* = V\sqrt{TT^*}$, and take adjoints.
3. If $UP = PU$, then $TT^* = UP^2U^* = P^2 = T^*T$. Conversely, if $T$ is normal, then $P^2 = UP^2U^*$. The operator $UPU^*$ is positive and its square is $UP^2U^*$, so $UPU^* = P$ by the uniqueness in @thm:spec-square-root.
:::

::: hint exr:spec-go-normal
1. $A = \operatorname{diag}(1, 2)$ and $B = \operatorname{diag}(1, 0)$, so $H = \operatorname{diag}(1 + c, 2)$. It has a repeated eigenvalue when $c = 1$.
2. With $c = 1$ the matrix $QHQ^*$ is $2I$. The Jacobi method sees a diagonal matrix and returns $U = I$. Then the numbers $\langle u_k, T'u_k \rangle$ are the diagonal entries of $T'$, not its eigenvalues, and $U^*T'U$ is not diagonal. For example, $Q = \frac{1}{\sqrt5}\begin{pmatrix} 1 & 2i \\ 2i & 1 \end{pmatrix}$ gives the wrong values $1.8 + 0.2i$ and $1.2 + 0.8i$.
3. For a fixed $c$, take two eigenvalues with $a_k + cb_k = a_l + cb_l$. For a random normal matrix the eigenvalues satisfy this equation with probability 0.
:::

::: hint exr:spec-numerical-range-normal
1. In a Schur form $Q^*TQ = \begin{pmatrix} \lambda_1 & c \\ 0 & \lambda_2 \end{pmatrix}$ the Frobenius norm is the same as for $T$.
2. The ellipse is the segment exactly when $c = 0$, and $c = 0$ exactly when $T$ is normal, by @lem:spec-triangular-normal.
3. Both foci are 0 and the minor axis is 2, so $W(T)$ is the closed disc of radius 1 about 0. This is the route of Toeplitz [@toeplitz1918].
:::

::: hint exr:spec-newton-converges
1. $\frac12(s + 1/s) - 1 = (s^2 - 2s + 1)/(2s)$.
2. Write $T = W\Sigma V^*$. Then $X_k = W\Sigma_kV^*$ and $X_k - U = W(\Sigma_k - I)V^*$. Apply part 1 to each singular value, and use $\lVert X_k^{-1} \rVert_2 = 1/\min s$.
3. A small $\sigma_n$ gives a first step near $1/(2\sigma_n)$, and later steps only halve the large singular values. This takes about $\log_2(1/\sigma_n)$ steps. With $\mu_k$, the numbers $\mu_k\sigma_1$ and $\mu_k\sigma_n$ have the product 1, so they go to the same value after one step. Higham shows that the scaled method needs few steps [@higham1986].
:::
