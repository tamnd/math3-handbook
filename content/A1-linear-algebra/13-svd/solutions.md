---
title: Solutions
---

## Check yourself

::: answer chk:svd-circle
1. $A^{\mathsf T}A = \begin{bmatrix} 9 & 0 \\ 0 & 4 \end{bmatrix}$, so the singular values are 3 and 2. The length $\lVert A\mathbf{x} \rVert$ is largest at $\mathbf{x} = \pm\mathbf{e}_1$, where $A\mathbf{x} = \pm(0, 3)$.
2. Here $p = \min(1, 2) = 1$. $AA^{\mathsf T} = 25$, so $\sigma_1 = 5$, the length of the row.
3. The ellipse has the semi-axes 4 and 1, so its area is $4\pi$.
:::

::: answer chk:svd-decomposition
1. $A^{\mathsf T}A = \begin{bmatrix} 2 & 2 \\ 2 & 2 \end{bmatrix}$ has the eigenvalues 4 and 0, so $\sigma_1 = 2$ and $\sigma_2 = 0$. With $\mathbf{v}_1 = (1, 1)/\sqrt2$, $\mathbf{u}_1 = A\mathbf{v}_1/2 = (1, 1)/\sqrt2$. Complete with $\mathbf{v}_2 = \mathbf{u}_2 = (-1, 1)/\sqrt2$. The full form is $U = V = \frac{1}{\sqrt2}\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$ and $\Sigma = \begin{bmatrix} 2 & 0 \\ 0 & 0 \end{bmatrix}$. The reduced form is $A = 2\mathbf{u}_1\mathbf{v}_1^{\mathsf T}$.
2. $A\mathbf{v}_2 = (-3, 1)/\sqrt2 = \sqrt5\,(-3, 1)/\sqrt{10}$, since $\sqrt5/\sqrt{10} = 1/\sqrt2$. And $A^{\mathsf T}\mathbf{u}_2 = (-9 + 4, 5)/\sqrt{10} = 5(-1, 1)/\sqrt{10} = \sqrt5\,(-1, 1)/\sqrt2$.
3. The eigenvalues are $1$ and $10^{-20}$. The entries of the computed $A^{\mathsf T}A$ have rounding errors of about $10^{-16}$, ten thousand times the small eigenvalue, so no digit of it survives.
:::

::: answer chk:svd-reading
1. The rank is 2. The row space has dimension 2 and the null space 1, both in $\mathbb{R}^3$. The column space has dimension 2 and the left null space 3, both in $\mathbb{R}^5$.
2. The left null space is spanned by $\mathbf{u}_3$. The null space is $\{\mathbf{0}\}$, so no column of $V$ is needed: both columns of $V$ belong to positive singular values.
3. $|\det A| = 5 \cdot 2 \cdot 0.1 = 1$. The largest singular value of $A^{-1}$ is $1/0.1 = 10$.
:::

::: answer chk:svd-norms
1. The singular values are 4, 2, 1. So $\lVert A \rVert = 4$, $\lVert A \rVert_F = \sqrt{21}$ and $\kappa(A) = 4$.
2. All singular values are 1, so $\lVert Q \rVert = 1$ and $\kappa(Q) = 1$.
3. About $10 - 6 = 4$ digits.
:::

::: answer chk:svd-pinv
1. The zero matrix of size $n \times m$.
2. $A^{+} = \operatorname{diag}(\tfrac12, 0, -\tfrac15)$.
3. $B^{+}\mathbf{b} = \tfrac13(2 - 1 + 2, 2 + 2 - 1) = (1, 1)$, and $B(1, 1) = (2, 1, 1) = \mathbf{b}$. Here $\mathbf{b}$ lies in the column space, since $b_1 = b_2 + b_3$.
:::

::: answer chk:svd-low-rank
1. In the spectral norm $\sigma_3 = 1$, and in the Frobenius norm $\sqrt{1 + 0.25} \approx 1.118$.
2. Both singular values are 5, so @thm:eckart-young gives the bound $\sigma_2 = 5$. The best matrix is not unique: $B = 5\mathbf{w}\mathbf{w}^{\mathsf T}$ has the error $\lVert 5(I - \mathbf{w}\mathbf{w}^{\mathsf T}) \rVert = 5$ for each unit vector $\mathbf{w}$.
3. $k(m + n + 1)$ numbers: $k$ vectors of length $m$, $k$ of length $n$, and $k$ singular values.
:::

::: answer chk:svd-picture
1. $10 \cdot 257 = 2570$ numbers, about 15.7% of $128^2 = 16384$.
2. The rank is 1, unless the picture is all black. Then $A_1 = A$, with error 0.
3. All entries are positive and of similar size, so $A$ is close to the matrix of rank one whose entries all equal the average gray value. With $\mathbf{x} = \mathbf{y} = (1, \dots, 1)/\sqrt{128}$, $\sigma_1 \ge \mathbf{y}^{\mathsf T}A\mathbf{x}$, which is 128 times the average, while $\lVert A \rVert_F$ is 128 times the root mean square of the entries. The two are close when the entries vary little.
:::

## Exercises

::: solution exr:svd-two-by-two
$A^{\mathsf T}A = \begin{bmatrix} 5 & 3 \\ 3 & 5 \end{bmatrix}$ has the eigenvalues 8 and 2, with $\mathbf{v}_1 = (1, 1)/\sqrt2$ and $\mathbf{v}_2 = (-1, 1)/\sqrt2$. So $\sigma_1 = 2\sqrt2$ and $\sigma_2 = \sqrt2$. Then $A\mathbf{v}_1 = (4, 0)/\sqrt2 = 2\sqrt2\,\mathbf{e}_1$ and $A\mathbf{v}_2 = (0, 2)/\sqrt2 = \sqrt2\,\mathbf{e}_2$, so $\mathbf{u}_1 = \mathbf{e}_1$ and $\mathbf{u}_2 = \mathbf{e}_2$:
$$ A = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 2\sqrt2 & 0 \\ 0 & \sqrt2 \end{bmatrix}\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix} . $$
The ellipse has its long axis, of half-length $2\sqrt2$, along the $x$-axis and its short axis, of half-length $\sqrt2$, along the $y$-axis.
:::

::: solution exr:svd-rank-one
1. $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \\ 2 & 4 \end{bmatrix}$. All rows are multiples of $(1, 2)$, so the rank is 1.
2. $A = \lVert \mathbf{a} \rVert\,\lVert \mathbf{b} \rVert\,\frac{\mathbf{a}}{\lVert \mathbf{a} \rVert}\frac{\mathbf{b}^{\mathsf T}}{\lVert \mathbf{b} \rVert}$, so $\sigma_1 = \lVert \mathbf{a} \rVert\,\lVert \mathbf{b} \rVert = 3\sqrt5$, $\mathbf{u}_1 = (1, 2, 2)/3$ and $\mathbf{v}_1 = (1, 2)/\sqrt5$.
3. $\mathbf{v}_2 = (-2, 1)/\sqrt5$. For $U$ we need an orthonormal basis of the plane $x + 2y + 2z = 0$, for example $\mathbf{u}_2 = (2, -1, 0)/\sqrt5$ and $\mathbf{u}_3 = (2, 4, -5)/(3\sqrt5)$, the cross product of $3\mathbf{u}_1$ and $\sqrt5\,\mathbf{u}_2$ divided by its length.
:::

::: solution exr:svd-diagonal
1. $A^{\mathsf T}A = \operatorname{diag}(9, 25)$, so $\sigma_1 = 5$ with $\mathbf{v}_1 = \mathbf{e}_2$, and $\sigma_2 = 3$ with $\mathbf{v}_2 = \mathbf{e}_1$. Then $\mathbf{u}_1 = A\mathbf{e}_2/5 = -\mathbf{e}_2$ and $\mathbf{u}_2 = \mathbf{e}_1$:
$$ A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}\begin{bmatrix} 5 & 0 \\ 0 & 3 \end{bmatrix}\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} . $$
2. $A^{\mathsf T}A = \operatorname{diag}(1, 4)$, so $\sigma_1 = 2$ with $\mathbf{v}_1 = \mathbf{e}_2$, and $\sigma_2 = 1$ with $\mathbf{v}_2 = \mathbf{e}_1$. Then $\mathbf{u}_1 = A\mathbf{e}_2/2 = -\mathbf{e}_1$ and $\mathbf{u}_2 = A\mathbf{e}_1 = \mathbf{e}_2$:
$$ A = \begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix} . $$
:::

::: solution exr:svd-read
1. The rank is 2. By @thm:svd-rank, $\mathbf{v}_1, \mathbf{v}_2$ is a basis of the row space, $\mathbf{v}_3$ of the null space, $\mathbf{u}_1, \mathbf{u}_2$ of the column space and $\mathbf{u}_3, \mathbf{u}_4$ of the left null space.
2. $\lVert A \rVert = 6$ and $\lVert A \rVert_F = \sqrt{36 + 4} = 2\sqrt{10}$.
3. $A\mathbf{x} = \mathbf{0}$ exactly for $\mathbf{x} = c\,\mathbf{v}_3$. Since $A\mathbf{v}_1 = 6\mathbf{u}_1$, the solutions of $A\mathbf{x} = \mathbf{u}_1$ are $\mathbf{x} = \mathbf{v}_1/6 + c\,\mathbf{v}_3$. The vector $\mathbf{u}_3$ is orthogonal to the column space and not zero, so $A\mathbf{x} = \mathbf{u}_3$ has no solution.
:::

::: solution exr:svd-norm-condition
1. $A^{\mathsf T}A = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}$ has the characteristic polynomial $\lambda^2 - 3\lambda + 1$ and the eigenvalues $(3 \pm \sqrt5)/2$. Since $\varphi^2 = (6 + 2\sqrt5)/4 = (3 + \sqrt5)/2$ and $\varphi^{-2} = (3 - \sqrt5)/2$, the singular values are $\varphi \approx 1.618$ and $1/\varphi \approx 0.618$.
2. $\lVert A \rVert = \varphi$, $\kappa(A) = \varphi^2 \approx 2.618$, and $\lVert A \rVert_F = \sqrt{1 + 1 + 1} = \sqrt3$. Check: $\varphi^2 + \varphi^{-2} = 3$.
3. An eigenvalue tells how $A$ acts on its eigenvectors only. The shear keeps the line of $\mathbf{e}_1$, so the eigenvalue is 1, but it stretches other directions, such as $\mathbf{v}_1$, by up to $\varphi$. The product of the singular values is $\det A = 1$, as for the eigenvalues.
:::

::: solution exr:svd-pinv-small
1. $A = \mathbf{e}_1\mathbf{e}_1^{\mathsf T}$ with $\sigma_1 = 1$, so $A^{+} = \mathbf{e}_1\mathbf{e}_1^{\mathsf T} = A$, and $AA^{+}A = A^3 = A$.
2. $\sigma_1 = \sqrt2$, $\mathbf{u}_1 = (1, 1)/\sqrt2$ and $v_1 = 1$. So $A^{+} = v_1\mathbf{u}_1^{\mathsf T}/\sqrt2 = \begin{bmatrix} \tfrac12 & \tfrac12 \end{bmatrix}$, and $AA^{+}A = A \cdot 1 = A$.
3. $\sigma_1 = 3$, $u_1 = 1$ and $\mathbf{v}_1 = (1, 2, 2)/3$. So $A^{+} = (1, 2, 2)^{\mathsf T}/9$, $AA^{+} = 9/9 = 1$, and $AA^{+}A = A$.
4. $\sigma_1 = 2$ and $\mathbf{u}_1 = \mathbf{v}_1 = (1, 1)/\sqrt2$, so $A^{+} = \tfrac12\mathbf{v}_1\mathbf{u}_1^{\mathsf T} = A/4$. Since $A^2 = 2A$, $AA^{+}A = A^3/4 = 4A/4 = A$.
:::

::: solution exr:svd-symmetric
1. $A^{\mathsf T}A = A^2 = Q\Lambda^2Q^{\mathsf T}$ has the eigenvalues $\lambda_i^2$, so $\sigma_i = \sqrt{\lambda_i^2} = |\lambda_i|$, after sorting.
2. Order the eigenvalues so that $|\lambda_1| \ge \dots \ge |\lambda_n|$, and let $S$ be the diagonal matrix with $s_i = -1$ if $\lambda_i < 0$ and $s_i = 1$ otherwise. Then $\Lambda = S|\Lambda|$, and $A = (QS)|\Lambda|Q^{\mathsf T}$ is an SVD, since $QS$ is orthogonal. We can take $U = V = Q$ when no eigenvalue is negative, that is, when $A$ is positive semidefinite.
3. $\lambda_1 = 3$ with $\mathbf{q}_1 = (1, 1)/\sqrt2$ and $\lambda_2 = -1$ with $\mathbf{q}_2 = (1, -1)/\sqrt2$. The singular values are 3 and 1, with $V = [\mathbf{q}_1 \; \mathbf{q}_2]$ and $U = [\mathbf{q}_1 \; -\mathbf{q}_2]$.
:::

::: solution exr:svd-orthogonal
1. $Q^{\mathsf T}Q = I$ has all eigenvalues 1, so all singular values are 1. An SVD is $Q = Q\,I\,I^{\mathsf T}$.
2. If all singular values are 1, then $\Sigma = I$ and $A = UV^{\mathsf T}$ is a product of orthogonal matrices, which is orthogonal by @prop:orth-matrix-group.
3. $(cQ)^{\mathsf T}(cQ) = c^2I$, so all singular values are $|c|$.
:::

::: solution exr:svd-tall-full
$A^{\mathsf T}A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ has the eigenvalues 3 and 1, with $\mathbf{v}_1 = (1, 1)/\sqrt2$ and $\mathbf{v}_2 = (-1, 1)/\sqrt2$. So $\sigma_1 = \sqrt3$, $\sigma_2 = 1$, $\mathbf{u}_1 = A\mathbf{v}_1/\sqrt3 = (1, 1, 2)/\sqrt6$ and $\mathbf{u}_2 = A\mathbf{v}_2 = (-1, 1, 0)/\sqrt2$. A unit vector orthogonal to both is $\mathbf{u}_3 = (1, 1, -1)/\sqrt3$. Then
$$ A = \begin{bmatrix} 1/\sqrt6 & -1/\sqrt2 & 1/\sqrt3 \\ 1/\sqrt6 & 1/\sqrt2 & 1/\sqrt3 \\ 2/\sqrt6 & 0 & -1/\sqrt3 \end{bmatrix}\begin{bmatrix} \sqrt3 & 0 \\ 0 & 1 \\ 0 & 0 \end{bmatrix}\frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ -1 & 1 \end{bmatrix} . $$
The column $\mathbf{u}_3$ spans the left null space. Check: $A^{\mathsf T}\mathbf{y} = (y_1 + y_3, y_2 + y_3) = \mathbf{0}$ gives $\mathbf{y} = c(1, 1, -1)$.
:::

::: solution exr:svd-ellipse
1. $\mathbf{x} = A^{-1}\mathbf{y}$, so $\lVert \mathbf{x} \rVert^2 = \mathbf{y}^{\mathsf T}(A^{-1})^{\mathsf T}A^{-1}\mathbf{y} = \mathbf{y}^{\mathsf T}(AA^{\mathsf T})^{-1}\mathbf{y}$.
2. $AA^{\mathsf T} = \begin{bmatrix} 9 & 12 \\ 12 & 41 \end{bmatrix}$, with determinant 225, so $(AA^{\mathsf T})^{-1} = \frac{1}{225}\begin{bmatrix} 41 & -12 \\ -12 & 9 \end{bmatrix}$ and the ellipse is $41y_1^2 - 24y_1y_2 + 9y_2^2 = 225$. For $\sigma_1\mathbf{u}_1 = 3\sqrt5\,(1, 3)/\sqrt{10} = (3, 9)/\sqrt2$: $(41 \cdot 9 - 24 \cdot 27 + 9 \cdot 81)/2 = (369 - 648 + 729)/2 = 225$.
3. $(AA^{\mathsf T})^{-1} = U\Sigma^{-2}U^{\mathsf T}$, with the eigenvalues $1/\sigma_i^2$ and the eigenvectors $\mathbf{u}_i$. In the coordinates of @cor:principal-axes the equation is $y_1'^2/\sigma_1^2 + y_2'^2/\sigma_2^2 = 1$, an ellipse with the semi-axes $\sigma_1$ along $\mathbf{u}_1$ and $\sigma_2$ along $\mathbf{u}_2$, as @prop:ellipse says.
:::

::: solution exr:svd-condition-sensitivity
1. The solutions are $(1, 1)$ and $(0, 2)$. The right side moved by $0.001$, relative change $0.001/\lVert (2, 2.001) \rVert \approx 3.5 \times 10^{-4}$. The solution moved by $\lVert (-1, 1) \rVert = \sqrt2$, relative change $\sqrt2/\sqrt2 = 1$. The ratio is about 2800.
2. $\sigma_1 \approx 2.0005$ and $\sigma_2 \approx 4.999 \times 10^{-4}$, so $\kappa(A) \approx 4002$. The observed factor 2800 is within a factor $\sqrt2$ of the bound: $\mathbf{b}$ points almost along $\mathbf{u}_1 \approx (1, 1)/\sqrt2$, and $\delta\mathbf{b} = (0, 0.001)$ makes an angle of $45°$ with $\mathbf{u}_2 \approx (1, -1)/\sqrt2$.
3. The image of the unit circle is a thin ellipse along $(1, 1)$, with half-width $5 \times 10^{-4}$. A small move of $\mathbf{b}$ across the ellipse needs a move of $\mathbf{x}$ about 2000 times larger along $\mathbf{v}_2$.
:::

::: solution exr:svd-jacobi-step
The columns are $\mathbf{w}_1 = (3, 4)$ and $\mathbf{w}_2 = (0, 5)$, so $\alpha = 25$, $\beta = 25$ and $\gamma = 20$. Then $\zeta = 0$, $t = 1$ and $c = s = 1/\sqrt2$. The new columns are $(\mathbf{w}_1 - \mathbf{w}_2)/\sqrt2 = (3, -1)/\sqrt2$ and $(\mathbf{w}_1 + \mathbf{w}_2)/\sqrt2 = (3, 9)/\sqrt2$, with dot product $(9 - 9)/2 = 0$ and lengths $\sqrt5$ and $3\sqrt5$. The columns of $V$ become $(1, -1)/\sqrt2$ and $(1, 1)/\sqrt2$. The next sweep finds orthogonal columns and stops. After sorting, $\sigma_1 = 3\sqrt5$ with $\mathbf{v}_1 = (1, 1)/\sqrt2$ and $\mathbf{u}_1 = (1, 3)/\sqrt{10}$, and $\sigma_2 = \sqrt5$ with $\mathbf{v}_2 = (1, -1)/\sqrt2$ and $\mathbf{u}_2 = (3, -1)/\sqrt{10}$. This is @ex:svd-square with the signs of $\mathbf{u}_2$ and $\mathbf{v}_2$ both changed.
:::

::: solution exr:svd-best-rank-one
1. $A_1 = \begin{bmatrix} 1.5 & 1.5 \\ 4.5 & 4.5 \end{bmatrix}$ from @sec:reading-the-svd. The error $A - A_1$ has rank one with the single singular value $\sqrt5$, so both errors are $\sqrt5 \approx 2.236$.
2. $A - B = \begin{bmatrix} 3 & 0 \\ 0 & 0 \end{bmatrix}$ has norm 3, larger than $\sqrt5$, as @thm:eckart-young says.
:::

::: solution exr:svd-transpose
From $A = U\Sigma V^{\mathsf T}$ we get $A^{\mathsf T} = V\Sigma^{\mathsf T}U^{\mathsf T}$. Here $V$ and $U$ are orthogonal and $\Sigma^{\mathsf T}$ is an $n \times m$ matrix with the same positive numbers $\sigma_1, \dots, \sigma_r$ on its diagonal. So this is an SVD of $A^{\mathsf T}$, with the columns of $V$ as left and the columns of $U$ as right singular vectors. Then $\lVert A^{\mathsf T} \rVert = \sigma_1 = \lVert A \rVert$ by @thm:norm-sigma. For square invertible $A$ all $n$ singular values agree, so $\kappa(A^{\mathsf T}) = \sigma_1/\sigma_n = \kappa(A)$.
:::

::: solution exr:svd-norm-sigma
$\lVert A \rVert_F^2 = \operatorname{tr}(A^{\mathsf T}A)$, and by @thm:trace-det-eigenvalues the trace is the sum of the eigenvalues of $A^{\mathsf T}A$. These are $\sigma_1^2, \dots, \sigma_p^2$ and zeros. Another way: $\lVert QB \rVert_F = \lVert B \rVert_F$ for orthogonal $Q$, because $Q$ keeps the length of each column of $B$. The same holds for $BR$, by transposing. So $\lVert A \rVert_F = \lVert U\Sigma V^{\mathsf T} \rVert_F = \lVert \Sigma \rVert_F$, which is $\sqrt{\sigma_1^2 + \dots + \sigma_p^2}$.
:::

::: solution exr:svd-polar
1. $A = U\Sigma V^{\mathsf T} = (UV^{\mathsf T})(V\Sigma V^{\mathsf T})$. The first factor is orthogonal as a product of orthogonal matrices. The second is symmetric with the eigenvalues $\sigma_i \ge 0$, so it is positive semidefinite.
2. With $V = \frac{1}{\sqrt2}\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$ and $U = \frac{1}{\sqrt{10}}\begin{bmatrix} 1 & -3 \\ 3 & 1 \end{bmatrix}$ from @ex:svd-square,
$$ S = 3\sqrt5\,\mathbf{v}_1\mathbf{v}_1^{\mathsf T} + \sqrt5\,\mathbf{v}_2\mathbf{v}_2^{\mathsf T} = \sqrt5\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} , \qquad Q = UV^{\mathsf T} = \frac{1}{\sqrt5}\begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix} . $$
Check: $QS = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix}\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$. $Q$ is the rotation by the angle whose tangent is $\tfrac12$.
3. $S^2 = V\Sigma^2V^{\mathsf T} = V\Sigma^{\mathsf T}U^{\mathsf T}U\Sigma V^{\mathsf T} = A^{\mathsf T}A$. If $A = QS$ with $Q$ orthogonal and $S$ positive semidefinite, then $A^{\mathsf T}A = SQ^{\mathsf T}QS = S^2$, so $S$ is the positive semidefinite square root of $A^{\mathsf T}A$, which is unique by @exr:sym-square-root. When $A$ is invertible, so is $S$, and $Q = AS^{-1}$ is unique too.
:::

::: solution exr:svd-penrose
Write $A = U\Sigma V^{\mathsf T}$ and $X = V\Sigma^{+}U^{\mathsf T}$. Then $AXA = U\Sigma\Sigma^{+}\Sigma V^{\mathsf T} = A$, because $\sigma \cdot \sigma^{-1} \cdot \sigma = \sigma$ on the diagonal and zeros stay zero. In the same way $XAX = V\Sigma^{+}\Sigma\Sigma^{+}U^{\mathsf T} = X$. Next, $AX = U(\Sigma\Sigma^{+})U^{\mathsf T}$, and $\Sigma\Sigma^{+}$ is diagonal with $r$ ones and zeros, so $AX$ is symmetric. So is $XA = V(\Sigma^{+}\Sigma)V^{\mathsf T}$.

For uniqueness, let $X$ and $Y$ both satisfy the four equations. Using them in turn,
$$ X = XAX = X(AX)^{\mathsf T} = XX^{\mathsf T}A^{\mathsf T} = XX^{\mathsf T}A^{\mathsf T}Y^{\mathsf T}A^{\mathsf T} = X(AX)^{\mathsf T}(AY)^{\mathsf T} = XAXAY = XAY , $$
$$ Y = YAY = (YA)^{\mathsf T}Y = A^{\mathsf T}Y^{\mathsf T}Y = A^{\mathsf T}X^{\mathsf T}A^{\mathsf T}Y^{\mathsf T}Y = (XA)^{\mathsf T}(YA)^{\mathsf T}Y = XAYAY = XAY . $$
So $X = Y$.
:::

::: solution exr:svd-eigen-bound
1. Let $A\mathbf{x} = \lambda\mathbf{x}$ with a real unit vector $\mathbf{x}$. Then $\lambda^2 = \lVert A\mathbf{x} \rVert^2 = \mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x}$, which lies between the smallest and the largest eigenvalue of $A^{\mathsf T}A$ by @thm:rayleigh, that is between $\sigma_n^2$ and $\sigma_1^2$.
2. By @thm:trace-det-eigenvalues, $\det A$ is the product of the eigenvalues, and by @eq:svd-det, $|\det A| = \sigma_1\cdots\sigma_n$.
3. Both eigenvalues are 1, while $\sigma_1 \approx 10.099$ and $\sigma_2 \approx 0.099$, with product 1. The powers are $A^k = \begin{bmatrix} 1 & 10k \\ 0 & 1 \end{bmatrix}$, so $\lVert A^k \rVert$ grows like $10k$, far slower than the bound $\sigma_1^k$. The eigenvalues decide the growth of $A^k$ for large $k$; the singular values decide the largest stretch in one step.
:::

::: solution exr:svd-randomized
1. The test prints the worst relative errors $1.2 \times 10^{-1}$, $2.2 \times 10^{-2}$ and $3.6 \times 10^{-3}$ for $q = 0, 1, 2$.
2. $(AA^{\mathsf T})^qA = U\Sigma^{2q+1}V^{\mathsf T}$, with the singular values $\sigma_i^{2q+1}$ and the same singular vectors. The sample $Y$ is a random combination of the $\sigma_i^{2q+1}\mathbf{u}_i$. The parts along $\mathbf{u}_i$ with $i > k + p$ are smaller by the factor $(\sigma_i/\sigma_k)^{2q+1}$, so $Y$ lies closer to the span of $\mathbf{u}_1, \dots, \mathbf{u}_k$. The singular values of the picture fall slowly after $\sigma_{20}$, so the ratio $\sigma_{31}/\sigma_{20}$ is not small, and the powers help.
3. With $l = k + p$, the products $A\Omega$ and $Q^{\mathsf T}A$ cost $mnl$ each, each power step $2mnl$, and the orthonormalizations about $2ml^2$ each. The SVD of the $l \times n$ matrix is cheap for small $l$. For $m = n = 128$, $l = 30$ and $q = 2$ this is about $3 \times 10^6$ multiplications. One sweep of @alg:svd-jacobi costs $n(n - 1)/2$ rotations of about $7m + 4n$, which is about $10^7$, and the picture needs 13 sweeps.
:::

::: solution exr:svd-interlacing
$B^{\mathsf T}B$ is $A^{\mathsf T}A$ with its last row and column removed. Write $\lambda_k$ and $\mu_k$ for the eigenvalues of $A^{\mathsf T}A$ and $B^{\mathsf T}B$, and identify $\mathbb{R}^{n-1}$ with the subspace $H$ of $\mathbb{R}^n$ of vectors with last entry 0. For $\mathbf{x}$ in $H$, the two Rayleigh quotients agree, since $B\mathbf{x}' = A\mathbf{x}$.

By @exr:sym-courant-fischer, $\mu_k$ is the maximum over subspaces $W$ of $H$ of dimension $k$ of the minimum of the Rayleigh quotient on $W$. These $W$ are among the subspaces of $\mathbb{R}^n$ of dimension $k$, so $\mu_k \le \lambda_k$. Next, let $V$ be any subspace of $\mathbb{R}^n$ of dimension $k + 1$. Then $V \cap H$ has dimension at least $k$, so it contains a subspace $W$ of dimension $k$. The minimum of the quotient on $V$ is at most its minimum on $W$, which is at most $\mu_k$. Taking the maximum over $V$ gives $\lambda_{k+1} \le \mu_k$. Square roots keep the order, so $\sigma_k(A) \ge \sigma_k(B) \ge \sigma_{k+1}(A)$.

For the example, $\sigma(A) = \sqrt7, 1, 1$ and $\sigma(B) = \sqrt5, 1$, and $\sqrt7 \ge \sqrt5 \ge 1 \ge 1 \ge 1$.
:::

::: hint exr:svd-two-by-two
$A^{\mathsf T}A$ has equal diagonal entries, so its eigenvectors are $(1, 1)$ and $(-1, 1)$.
:::

::: hint exr:svd-rank-one
For a matrix $\mathbf{a}\mathbf{b}^{\mathsf T}$, divide $\mathbf{a}$ and $\mathbf{b}$ by their lengths.
:::

::: hint exr:svd-diagonal
The singular values are never negative. Put the sign into a column of $U$.
:::

::: hint exr:svd-norm-condition
The golden ratio satisfies $\varphi^2 = \varphi + 1$.
:::

::: hint exr:svd-symmetric
Compute $A^{\mathsf T}A = A^2$ from the spectral decomposition.
:::

::: hint exr:svd-ellipse
Write $\mathbf{x} = A^{-1}\mathbf{y}$ and use $(A^{-1})^{\mathsf T}A^{-1} = (AA^{\mathsf T})^{-1}$.
:::

::: hint exr:svd-polar
Insert $V^{\mathsf T}V = I$ between $U$ and $\Sigma$.
:::

::: hint exr:svd-penrose
For uniqueness, use the four equations to move from $X$ to $XAY$ and from $Y$ to $XAY$.
:::

::: hint exr:svd-eigen-bound
Take a unit eigenvector $\mathbf{x}$ and compute $\lVert A\mathbf{x} \rVert$ in two ways.
:::

::: hint exr:svd-randomized
Write the $q$ power steps with the SVD of $A$.
:::

::: hint exr:svd-interlacing
$B^{\mathsf T}B$ is a principal submatrix of $A^{\mathsf T}A$. Use the minimax principle of @exr:sym-courant-fischer twice.
:::
