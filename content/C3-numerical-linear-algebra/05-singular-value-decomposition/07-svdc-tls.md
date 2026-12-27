---
title: Total least squares
---

Least squares puts all the error in $b$: it changes $b$ as little as possible so that $A x = b$ becomes solvable. In many fits the matrix is measured too. To fit a line to points with errors in both coordinates, least squares measures the vertical distances, while the natural measure is the perpendicular one. Pearson fitted lines in this way in 1901 [@pearson1901]. Golub and Van Loan gave the analysis by the SVD [@golubvanloan1980].

::: definition def:svdc-tls (Total least squares)
Let $A$ be a real $m \times n$ matrix with $m > n$, and $b \in \mathbb R^{m}$. The **total least squares problem** is
$$ \min \bigl\lVert [\Delta A, \; \Delta b] \bigr\rVert_F \quad \text{subject to} \quad (A + \Delta A) x = b + \Delta b . $$ {#eq:svdc-tls}
A vector $x$ that solves the constraint with a minimal correction is a total least squares solution $x_{\mathrm{TLS}}$.
:::

::: lean def:svdc-tls
:::

Write $C = [A, \; b]$, of size $m \times (n + 1)$, and $\Delta C = [\Delta A, \; \Delta b]$. The constraint says $(C + \Delta C) z = 0$ for $z = (x, -1)$. So we look for the nearest matrix to $C$ with a null vector whose last entry is not 0. By @thm:eckart-young the nearest matrix of rank $n$ comes from the last singular triple of $C$.

::: theorem thm:svdc-tls (Solution of total least squares) {lean="none: the proof needs the Eckart-Young theorem for the matrix [A, b] and the interlacing of the singular values of A and of [A, b], and Mathlib has neither"}
Let $C = [A, \; b]$ have the singular values $\sigma_1(C) \ge \dots \ge \sigma_{n + 1}(C)$, and let $v$ be a unit right singular vector of $C$ for $\sigma_{n + 1}(C)$, with the components $v_1, \dots, v_{n + 1}$. If
$$ \sigma_n(A) > \sigma_{n + 1}(C) , $$ {#eq:svdc-tls-cond}
then $v_{n + 1} \ne 0$, and the problem @eq:svdc-tls has the unique solution
$$ x_{\mathrm{TLS}} = -\frac{1}{v_{n + 1}} \, (v_1, \dots, v_n)^{\mathsf T} , \qquad \Delta C = -C v v^{\mathsf T} , \qquad \lVert \Delta C \rVert_F = \sigma_{n + 1}(C) . $$ {#eq:svdc-tls-x}
It also solves $(A^{\mathsf T} A - \sigma_{n + 1}(C)^{2} I) x = A^{\mathsf T} b$.
:::

::: proof
Write $\sigma = \sigma_{n + 1}(C)$. Let $\Delta C$ and $x$ satisfy the constraint, and $z = (x, -1)$. Then $\Delta C z = -C z$, so
$$ \lVert \Delta C \rVert_F \ge \lVert \Delta C \rVert_2 \ge \frac{\lVert \Delta C z \rVert}{\lVert z \rVert} = \frac{\lVert C z \rVert}{\lVert z \rVert} \ge \sigma , $$
since $\sigma^{2}$ is the least eigenvalue of $C^{\mathsf T} C$. Next, $v_{n + 1} \ne 0$: if $v = (w, 0)$ with $\lVert w \rVert = 1$, then $\sigma = \lVert C v \rVert = \lVert A w \rVert \ge \sigma_n(A)$, against @eq:svdc-tls-cond. So $x$ in @eq:svdc-tls-x is defined, and $z = (x, -1) = -v / v_{n + 1}$. With $\Delta C = -C v v^{\mathsf T}$, $(C + \Delta C) v = C v - C v = 0$, so the constraint holds, and $\lVert \Delta C \rVert_F = \lVert C v \rVert \lVert v \rVert = \sigma$. The bound is attained.

For uniqueness, a solution $x'$ with $\lVert \Delta C' \rVert_F = \sigma$ has equality in the chain, so $z' = (x', -1)$ attains the least value of $\lVert C z \rVert / \lVert z \rVert$. Then $z'$ is an eigenvector of $C^{\mathsf T} C$ for $\sigma^{2}$. This eigenvalue is simple. Indeed $A^{\mathsf T} A$ is a principal submatrix of $C^{\mathsf T} C$, and Cauchy interlacing (@cor:man-interlacing) gives $\sigma_n(C) \ge \sigma_n(A) > \sigma$. So $z'$ is a multiple of $v$, and $x' = x$. @exr:svdc-tls proves the last claim.
:::

If @eq:svdc-tls-cond fails, the problem may have no solution or many. The function `TLS` returns an error in that case.

::: algorithm alg:svdc-tls (Total least squares)
1. $C \leftarrow [A, \; b]$
2. compute $\sigma_n(A)$, $\sigma_{n + 1}(C)$ and the right singular vector $v$ of $C$ for $\sigma_{n + 1}(C)$
3. if $\sigma_n(A) \le \sigma_{n + 1}(C)$: stop, there is no unique solution
4. return $x = -(v_1, \dots, v_n)^{\mathsf T} / v_{n + 1}$ and $\sigma_{n + 1}(C)$
:::

The cost is that of two SVDs, of $A$ and of $C$, at least four times that of least squares by QR. When $m$ is much larger than $n$, a QR factorization of $C$ first reduces both to matrices of order $n + 1$, since the leading block of its $R$ factor is that of $A$. The equation $(A^{\mathsf T} A - \sigma^{2} I) x = A^{\mathsf T} b$ compares the methods. Least squares solves it with $\sigma = 0$, and Tikhonov adds $\lambda^{2} I$. Total least squares subtracts $\sigma^{2} I$, which makes the matrix closer to singular. So $\lVert x_{\mathrm{TLS}} \rVert \ge \lVert x_{\mathrm{LS}} \rVert$, and the problem is worse conditioned than least squares.

For a line $y = \eta t$ through the origin, $A = t$ and $b = y$ are columns, and $z = (\eta, -1)$. The quotient $\lVert C z \rVert^{2} / \lVert z \rVert^{2} = \sum (\eta t_i - y_i)^{2} / (1 + \eta^{2})$ is the sum of the squared perpendicular distances to the line. So total least squares is the perpendicular fit, and the minimum is $\sigma_2(C)^{2}$. In @fig:svdc-tls this sum is $5.42$, against $5.81$ for the least squares line. Least squares flattens the slope, since the errors in $t$ act like extra spread in the data. Total least squares assumes that the errors in all columns are independent and of the same size. Otherwise the columns should be scaled first.

::: figure fig:svdc-tls {fig=c3-svdc-tls width=0.95}
A line $y = \eta t$ fitted to 12 centred points with errors in both coordinates. Left: least squares, with slope 0.67, which minimizes the squared vertical distances (grey segments). Right: total least squares, with slope 0.82, which minimizes the squared perpendicular distances.
:::

::: check chk:svdc-tls
1. What is $x_{\mathrm{TLS}}$ when $b$ lies in the column space of $A$?
2. Why is the TLS slope in @fig:svdc-tls steeper than the least squares slope?
3. What does @alg:svdc-tls do when $A$ has a zero column?
:::
