---
title: Nearest matrices
---

A complex number $z = e^{i\theta}r$ with $r \ge 0$ is nearest to $e^{i\theta}$ among the numbers of absolute value $1$, and it is farthest from $-e^{i\theta}$. The polar decomposition $A = UP$ of @thm:spec-polar is the matrix form of $z = e^{i\theta}r$, with a unitary $U$ and $P = (A^*A)^{1/2}$ positive semidefinite. In this section the factor $U$ plays the part of $e^{i\theta}$, in every unitarily invariant norm. We write $\mathbf{1} = (1, \dots, 1) \in \mathbb{R}^n$.

::: theorem thm:uinv-nearest-unitary (Nearest unitary matrix) {lean="none: Mathlib has no polar decomposition of a matrix"}
Let $A \in M_n$, and let $A = UP$ with $U$ unitary and $P = (A^*A)^{1/2}$. For every unitary $W \in M_n$ and every symmetric gauge function $\Phi$,
$$ \lVert A - U \rVert_\Phi \le \lVert A - W \rVert_\Phi \le \lVert A + U \rVert_\Phi . $$
:::

::: proof
The matrix $P$ is positive semidefinite with $P^2 = A^*A$, so its eigenvalues are $\sigma_1(A), \dots, \sigma_n(A)$. Now $A - U = U(P - I)$, so $\sigma(A - U) = \sigma(P - I)$. The Hermitian matrix $P - I$ has the eigenvalues $\sigma_i(A) - 1$, and as in the proof of @thm:uinv-hermitian its singular values are the numbers $|\sigma_i(A) - 1|$ in decreasing order. So $\lVert A - U \rVert_\Phi = \Phi(\sigma(A) - \mathbf{1})$. Since $W^*W = I$, we have $\sigma(W) = \mathbf{1}$, and @thm:uinv-mirsky gives
$$ \lVert A - U \rVert_\Phi = \Phi(\sigma(A) - \sigma(W)) \le \lVert A - W \rVert_\Phi . $$

For the upper bound, $A + U = U(P + I)$, and $P + I$ has the eigenvalues $\sigma_i(A) + 1 > 0$. So $\sigma(A + U) = \sigma(A) + \mathbf{1}$. As in the proof of @thm:uinv-von-neumann, $\sigma(A - W) \prec_w \sigma(A) + \sigma(-W) = \sigma(A) + \mathbf{1}$. By part 2 of @lem:uinv-gauge-monotone, $\lVert A - W \rVert_\Phi \le \Phi(\sigma(A) + \mathbf{1}) = \lVert A + U \rVert_\Phi$.
:::

If $A$ is invertible, then $U = AP^{-1}$ is unique. If $A$ is singular, there are several polar decompositions, and each of them gives a nearest unitary matrix.

::: example ex:uinv-nearest-singular (Many nearest unitary matrices)
Let $A = \begin{pmatrix} 2 & 0 \\ 0 & 0 \end{pmatrix}$. Then $P = A$, and $A = U_\theta P$ for each $U_\theta = \operatorname{diag}(1, e^{i\theta})$ with $\theta$ real. The difference $A - U_\theta = \operatorname{diag}(1, -e^{i\theta})$ has the singular values $1, 1$. So all the matrices $U_\theta$ are at the same distance from $A$, and by the theorem they are all nearest unitary matrices in every unitarily invariant norm. The farthest ones are the matrices $-U_\theta$, with $\sigma(A + U_\theta) = (3, 1)$.
:::

For a real $2 \times 2$ matrix $A$ with $\det A > 0$ the polar factor $U$ is a rotation. Indeed $P$ is real, since it is the positive square root of the real matrix $A^TA$. So $U = AP^{-1}$ is real orthogonal, and $\det U = \det A/\det P > 0$. @fig:uinv-nearest shows the distance from such a matrix to all rotations.

::: figure fig:uinv-nearest {fig=a17-uinv-nearest width=0.95}
The distance from $A = \begin{pmatrix} 2 & 1 \\ 0 & 1 \end{pmatrix}$ to the rotation $R(\theta)$ by the angle $\theta$, in the operator norm (blue) and the Frobenius norm (orange). The vertical line marks the angle of the polar factor $U$, where both curves have their smallest value. The dashed lines are at the heights $\lVert A - U \rVert = \sigma_1(A) - 1$ and $\lVert A + U \rVert = \sigma_1(A) + 1$. See that the largest value is at $-U$, half a turn away, as @thm:uinv-nearest-unitary says.
:::

The nearest Hermitian matrix is easier, and its proof uses only the triangle inequality.

::: proposition prop:uinv-nearest-hermitian (Nearest Hermitian matrix) {lean="none: Mathlib has no unitarily invariant norms"}
Let $A \in M_n$ and $H = (A + A^*)/2$. For every $X \in H_n$ and every symmetric gauge function $\Phi$,
$$ \lVert A - H \rVert_\Phi \le \lVert A - X \rVert_\Phi . $$
:::

::: proof
Put $Y = A - X$. Since $X^* = X$, we have $Y - Y^* = A - A^*$, so $A - H = (A - A^*)/2 = (Y - Y^*)/2$. By @lem:wmin-jordan-wielandt, $\sigma(Y^*) = \sigma(Y)$, so $\lVert Y^* \rVert_\Phi = \lVert Y \rVert_\Phi$. The triangle inequality gives $\lVert A - H \rVert_\Phi \le (\lVert Y \rVert_\Phi + \lVert Y^* \rVert_\Phi)/2 = \lVert A - X \rVert_\Phi$.
:::

The Hermitian part $(X + X^*)/2$ is the matrix form of the real part of a number. Its eigenvalues are bounded by the singular values of $X$, as $\operatorname{Re} z \le |z|$. You need this bound in @exr:uinv-p-less-one.

::: lemma lem:uinv-real-part (The Hermitian part) {lean="none: Mathlib has no Courant-Fischer theorem for complex matrices"}
Let $X \in M_n$. Then $\lambda_j((X + X^*)/2) \le \sigma_j(X)$ for $j = 1, \dots, n$.
:::

::: proof
Put $R = (X + X^*)/2$. For a unit vector $x$, $x^*Rx = \operatorname{Re}(x^*Xx) \le |x^*Xx| \le \lVert Xx \rVert$, by the inequality of Cauchy and Schwarz. So for each subspace $S$ of dimension $j$,
$$ \min_{x \in S, \, \lVert x \rVert = 1} x^*Rx \le \min_{x \in S, \, \lVert x \rVert = 1} \lVert Xx \rVert = \Big( \min_{x \in S, \, \lVert x \rVert = 1} x^*(X^*X)x \Big)^{1/2} . $$
Take the maximum over $S$. By @eq:wmin-courant-fischer for $R$ and for $X^*X$, the left side becomes $\lambda_j(R)$ and the right side becomes $\lambda_j(X^*X)^{1/2} = \sigma_j(X)$.
:::

::: check chk:uinv-nearest
1. Find a nearest unitary matrix to $\operatorname{diag}(3, -2)$, and its distance in the Frobenius norm.
2. Find the nearest Hermitian matrix to $\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ given by @prop:uinv-nearest-hermitian, and the singular values of the difference.
3. Let $A = 2I_n$. Between which two numbers does $\lVert A - W \rVert$ lie for unitary $W$?
:::
