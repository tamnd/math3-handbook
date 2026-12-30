---
title: Solutions
---

## Check yourself

::: answer chk:form-bilinear
The matrix is $A = \begin{pmatrix} 0 & 1 \\ 1 & 3 \end{pmatrix}$. It is symmetric, so $B$ is symmetric. Since $\det A = -1 \neq 0$, the form is nondegenerate. With $P = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ the new matrix is $P^{\mathsf T}AP = \begin{pmatrix} 0 & 1 \\ 1 & 5 \end{pmatrix}$.
:::

::: answer chk:form-orthogonal-bases
The matrix is $\begin{pmatrix} 1 & 3 \\ 3 & 5 \end{pmatrix}$. Keep $v_1 = (1, 0)$ and replace $e_2$ by $v_2 = e_2 - 3e_1 = (-3, 1)$. Then $Q(v_2) = 9 - 18 + 5 = -4$, and the matrix in the basis $v_1$, $v_2$ is $\operatorname{diag}(1, -4)$. In other words, $Q = (x_1 + 3x_2)^2 - 4x_2^2$.
:::

::: answer chk:form-quadratic
The matrix is $\begin{pmatrix} 3 & -2 & 0 \\ -2 & 0 & \frac12 \\ 0 & \frac12 & 0 \end{pmatrix}$. By @eq:form-polarization, $B(e_1, e_2) = \frac12(Q(e_1 + e_2) - Q(e_1) - Q(e_2)) = \frac12(-1 - 3 - 0) = -2$, the entry in row 1 and column 2.
:::

::: answer chk:form-inertia
The matrix is $\begin{pmatrix} 1 & 2 & 0 \\ 2 & 1 & 0 \\ 0 & 0 & 2 \end{pmatrix}$. The pivots are $1$, $1 - 4 = -3$ and $2$, so the signature is $(2, 1)$. The eigenvalues are $3$, $-1$ and $2$, with the same signs.
:::

::: answer chk:form-quadrics
The matrix of $3x^2 + 2xy + 3y^2$ is $\begin{pmatrix} 3 & 1 \\ 1 & 3 \end{pmatrix}$, with the eigenvalues 4 and 2. The signature is $(2, 0)$, so the conic is an ellipse. The form $x^2 - y^2 - z^2$ has the signature $(1, 2)$. Its negative has the signature $(2, 1)$ and the value $-1$, so the surface is a hyperboloid of two sheets.
:::

::: answer chk:form-alternating
The matrix has $a_{13} = 1$, $a_{23} = 2$, the negatives below the diagonal, and zeros elsewhere. Take $e_1 = (1, 0, 0)$ and $f_1 = (0, 0, 1)$, since $B(e_1, f_1) = 1$. Step 5 of @alg:form-symplectic-basis replaces $(0, 1, 0)$ by $(0, 1, 0) - 2e_1 = (-2, 1, 0)$, and $B$ is zero on it and every vector. So $z_1 = (-2, 1, 0)$ spans the radical, and the rank is 2.
:::

::: answer chk:form-hermitian
Keep $v_1 = (1, 0)$ with $H(v_1, v_1) = 1$. To clear $a_{12} = 2i$, put $v_2 = e_2 - 2ie_1 = (-2i, 1)$. Then $H(v_1, v_2) = -2i + 2i = 0$ and $H(v_2, v_2) = -3$. The signature is $(1, 1)$. The eigenvalues 3 and $-1$ give the same answer.
:::

## Exercises

::: solution exr:form-matrix-change
The matrix is $A = \begin{pmatrix} 1 & 3 \\ 1 & 2 \end{pmatrix}$, and it is not symmetric. With $P = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$,
$$ P^{\mathsf T}AP = \begin{pmatrix} 7 & -3 \\ 1 & -1 \end{pmatrix} . $$
For example $B(w_1, w_2) = 1 - 3 + 1 - 2 = -3$. Since $\det A = -1 \neq 0$, the form is nondegenerate. Check: $\det P^{\mathsf T}AP = -4 = (\det P)^2\det A$. The symmetric part has the matrix $\frac12(A + A^{\mathsf T}) = \begin{pmatrix} 1 & 2 \\ 2 & 2 \end{pmatrix}$, and the alternating part has the matrix $\frac12(A - A^{\mathsf T}) = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$. So $B(x, y) = (x_1y_1 + 2x_1y_2 + 2x_2y_1 + 2x_2y_2) + (x_1y_2 - x_2y_1)$.
:::

::: solution exr:form-diagonalize
1. The pivot $a_{11} = 1$ gives $v_2 = e_2 - e_1$ and leaves the block $\begin{pmatrix} 1 & 2 \\ 2 & 5 \end{pmatrix}$. The next pivot is 1, it gives $v_3 = e_3 - 2v_2 = (2, -2, 1)$, and the last pivot is $5 - 4 = 1$. So the basis $(1, 0, 0)$, $(-1, 1, 0)$, $(2, -2, 1)$ is orthogonal, the matrix is $I$, and $Q = (x_1 + x_2)^2 + (x_2 + 2x_3)^2 + x_3^2$. The signature is $(3, 0)$.
2. The matrix has zero diagonal and $\frac12$ elsewhere. The repair $v_1 = e_1 + e_2$ gives the pivot $Q(v_1) = 1$. Clearing gives $v_2 = e_2 - \frac12v_1 = (-\frac12, \frac12, 0)$ with $Q(v_2) = -\frac14$, and $v_3 = e_3 - v_1 = (-1, -1, 1)$ with $Q(v_3) = 1 - 1 - 1 = -1$. One checks $B(v_2, v_3) = 0$. The diagonal matrix is $\operatorname{diag}(1, -\frac14, -1)$, and the signature is $(1, 2)$.
:::

::: solution exr:form-classify
1. The left side is $(x - 2y)^2$, of signature $(1, 0)$. The curve is the pair of parallel lines $x - 2y = 1$ and $x - 2y = -1$.
2. The matrix $\begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix}$ has determinant $-3$, so the signature is $(1, 1)$ and the curve is a hyperbola.
3. The left side is $(x + y)^2 + z^2$, of signature $(2, 0)$ with the radical spanned by $(1, -1, 0)$. The surface is a cylinder over an ellipse, with its axis along $(1, -1, 0)$.
4. By @exr:form-diagonalize the signature is $(1, 2)$. The negative form has the signature $(2, 1)$ and the value $-1$, so the surface is a hyperboloid of two sheets.
:::

::: solution exr:form-mixed-hessian
For $f$ the Hessian is $\begin{pmatrix} 2 & 3 \\ 3 & 2 \end{pmatrix}$, with determinant $-5$. The signature is $(1, 1)$, so the origin is a saddle point. Along the line $y = -x$, $f = -x^2 < 0$. For $g$ the Hessian is $\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$, with the pivots 2 and $\frac32$. The signature is $(2, 0)$, so the origin is a strict minimum. The diagonal entries only give the values of the form on the two axes, and the term $3xy$ makes $f$ negative between them.
:::

::: solution exr:form-hermitian-2
For the first matrix the determinant is $2 - |1 + i|^2 = 0$ and the trace is 3, so the eigenvalues are 3 and 0. The signature is $(1, 0)$, and the form is degenerate, with the radical spanned by $(1 + i, -2)$. For the second matrix the determinant is $-1$, so the eigenvalues have opposite signs. They are 1 and $-1$, the signature is $(1, 1)$, and the form is nondegenerate.
:::

::: solution exr:form-perp-dim
Let $n = \dim V$ and $k = \dim W$. Send each $v$ in $V$ to the linear form $w \mapsto B(w, v)$ on $W$. This map $V \to W^*$ is onto: the map $v \mapsto B(\cdot, v)$ from $V$ to $V^*$ is an isomorphism because $B$ is nondegenerate, and each linear form on $W$ extends to one on $V$. Its kernel is $W^\perp$, so $\dim W^\perp = n - k$. Every $w$ in $W$ has $B(v, w) = \pm B(w, v) = 0$ for $v$ in $W^\perp$, so $W \subseteq (W^\perp)^\perp$. Both have dimension $n - (n - k) = k$, so they are equal. Finally $W \cap W^\perp$ is the radical of $B$ restricted to $W$. If it is 0, the dimension count gives $V = W \oplus W^\perp$, and if it is not 0, the sum is not direct.
:::

::: solution exr:form-quadratic-polynomial
Suppose $Q$ is a quadratic form. By the definition of $B_Q$, $Q(u + v) = Q(u) + Q(v) + B_Q(u, v)$. Apply this to $u = x_1e_1$ and $v = x_2e_2 + \dots + x_ne_n$, and repeat with $v$:
$$ Q(x) = \sum_i x_i^2Q(e_i) + \sum_{i < j} x_ix_jB_Q(e_i, e_j) . $$
So $c_{ii} = Q(e_i)$ and $c_{ij} = B_Q(e_i, e_j)$ for $i < j$. No division appears, so this works in characteristic 2. Conversely, a polynomial $Q$ of this form has $Q(ax) = a^2Q(x)$, and $Q(x + y) - Q(x) - Q(y) = \sum_{i \le j} c_{ij}(x_iy_j + y_ix_j)$, which is bilinear.
:::

::: solution exr:form-two-squares
If $a^2 = b^2$, then $(a - b)(a + b) = 0$, so $b = \pm a$. For $a \neq 0$ the numbers $a$ and $-a$ differ, because $p$ is odd. So the $p - 1$ nonzero numbers give $(p - 1)/2$ nonzero squares, and with 0 there are $(p + 1)/2$ squares. The set $\{a^2\}$ and the set $\{c - b^2\}$ each have $(p + 1)/2$ elements of $\mathbb{F}_p$. Together they have $p + 1 > p$ elements, so they meet: $a^2 = c - b^2$ for some $a$ and $b$. In $\mathbb{F}_2$ it is true too, because $0 = 0^2 + 0^2$ and $1 = 1^2 + 0^2$.
:::

::: solution exr:form-jacobi-minors
Suppose the first $k - 1$ steps needed no repair. They added multiples of earlier rows to later rows, and the same for the columns. Such steps keep every leading principal minor, and they made the leading $k \times k$ block the diagonal matrix $\operatorname{diag}(d_1, \dots, d_k)$. So $D_k = d_1 \cdots d_k$, and $d_k = D_k/D_{k-1} \neq 0$. Thus step $k$ needs no repair either. Now $d_k < 0$ exactly when $D_k$ and $D_{k-1}$ have opposite signs, so $n_-$ is the number of sign changes. For the example, $D_1 = 2$, $D_2 = -3$ and $D_3 = -11$. The sequence $1, 2, -3, -11$ has one sign change, and the pivots are $2$, $-\frac32$ and $\frac{11}{3}$. The signature is $(2, 1)$.
:::

::: solution exr:form-parabola
Here $A = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$, $b = (-1, -1)$ and $c = 0$. The system $Ax_0 = -b$ reads $x_0 - y_0 = 1$ and $-x_0 + y_0 = 1$, which have no common solution. In the new coordinates $(x - y)^2 = 2u^2$ and $-2x - 2y = -2\sqrt2\,v$, so the equation is $v = u^2/\sqrt2$, a parabola. In general, turn the axes by @thm:spectral-real so that $A = \operatorname{diag}(\lambda, 0)$ with $\lambda > 0$. The equation is $\lambda x^2 + 2b_1x + 2b_2y + c = 0$. A center exists exactly when $b_2 = 0$, so here $b_2 \neq 0$. Completing the square gives $\lambda(x + b_1/\lambda)^2 = -2b_2y + c'$, which is a parabola.
:::

::: solution exr:form-symplectic-4
Since $B(e_1, e_2) = 1$, the first pair is $e_1 = (1, 0, 0, 0)$, $f_1 = (0, 1, 0, 0)$. Step 5 gives $v_3 + e_1 = (1, 0, 1, 0)$ and $v_4 - f_1 = (0, -1, 0, 1)$, and $B$ of these two is 2. Over $\mathbb{Q}$ the second pair is $e_2 = (1, 0, 1, 0)$ and $f_2 = (0, -\frac12, 0, \frac12)$, and the rank is 4. Over $\mathbb{F}_2$ the number 2 is 0, so the two vectors $(1, 0, 1, 0)$ and $(0, 1, 0, 1)$ span the radical, and the rank is 2. The Pfaffian is $a_{12}a_{34} - a_{13}a_{24} + a_{14}a_{23} = 1 - 0 + 1 = 2$, and $\det A = 4$. The rank is 4 exactly when $\det A \neq 0$ in the field, and $4 = 0$ in $\mathbb{F}_2$. In Go, `SymplecticBasis(field.Q{}, a)` returns $m = 2$, and the same call with the field of `field.NewFp(2)` returns $m = 1$.
:::

::: solution exr:form-count-conic
The program loops over all $p^2$ pairs. The first count is $p + 1$ for $p = 3, 7, 11, 19, \dots$ and $p - 1$ for $p = 5, 13, 17, 29, \dots$, which is $p - (-1)^{(p-1)/2}$. The second count is 1 when $p$ leaves the remainder 3 on division by 4, and $2p - 1$ when it leaves 1. In the second case $-1 = s^2$, and $x^2 + y^2 = (x - sy)(x + sy)$ is zero on two lines through 0, which share one point. A line through $(-1, 0)$ with the slope $t$ meets the curve in one more point, except when $1 + t^2 = 0$. So the curve has one point for each of the $p$ slopes, plus $(-1, 0)$ itself, minus one point for each isotropic slope.
:::

::: hint exr:form-signature-stable
Let $(p, q)$ be the signature of $A$, with $p + q = n$. Take a subspace $U$ of dimension $p$ on which $x^{\mathsf T}Ax > 0$, and let $m > 0$ be the least value of $x^{\mathsf T}Ax$ on the unit vectors of $U$. For $\lVert A' - A \rVert < m$, the form of $A'$ is still positive on $U$. Do the same for $q$, and use $n'_+ + n'_- \le n$. For the example, compare $\operatorname{diag}(1, \varepsilon)$ and $\operatorname{diag}(1, -\varepsilon)$ near $\operatorname{diag}(1, 0)$.
:::

::: hint exr:form-odd-skew
Compare $\det A$, $\det A^{\mathsf T}$ and $\det(-A) = (-1)^n\det A$, and divide by 2. Over $\mathbb{F}_2$ look at the $1 \times 1$ matrix $(1)$. An alternating matrix has an even rank, and an even number is less than an odd $n$.
:::

::: hint exr:form-trace-signature
Split $X = S + K$ into a symmetric part and a skew-symmetric part. Show that $\operatorname{tr}(SK) = 0$, that $\operatorname{tr}(S^2) = \sum_{i,j} s_{ij}^2$, and that $\operatorname{tr}(K^2) = -\sum_{i,j} k_{ij}^2$. Then count the dimensions of the two parts. The form $\operatorname{tr}(X^{\mathsf T}Y) = \sum_{i,j} x_{ij}y_{ij}$ is positive definite.
:::

::: hint exr:form-hermitian-real-part
Take a basis $v_1, \dots, v_n$ as in @thm:form-hermitian-inertia. Show that $v_1, iv_1, \dots, v_n, iv_n$ is a real basis that is orthogonal for $S$, with $S(iv_k, iv_k) = S(v_k, v_k) = H(v_k, v_k)$. For $\omega$ use $\omega(u, v) = S(iu, v)$: a vector in the radical of $\omega$ is in the radical of $S$.
:::

::: hint exr:form-witt-cancellation
By an orthogonal basis of $Q$ it is enough to cancel a form $ax^2$ of dimension 1 with $a \neq 0$. Then the whole space has a form $\Phi$ and two vectors $u$ and $w$ with $\Phi(u) = \Phi(w) = a$, and $Q_1$ and $Q_2$ are $\Phi$ on $u^\perp$ and on $w^\perp$. Since $\Phi(u + w) + \Phi(u - w) = 4a \neq 0$, one of the two is not 0. Show that $s_{u-w}$ takes $u$ to $w$ if $\Phi(u - w) \neq 0$, and that $s_ws_{u+w}$ does if $\Phi(u + w) \neq 0$. The map keeps $\Phi$, so it takes $u^\perp$ to $w^\perp$.
:::

::: hint exr:form-finite-field
Repeat the count of @exr:form-two-squares in the field with $q$ elements to show that $ax^2 + by^2 = c$ has a solution for all nonzero $a$ and $b$. So a nondegenerate form of rank at least 2 takes the value 1. Split off the line of a vector $v$ with $Q(v) = 1$ and use induction, to reach $x_1^2 + \dots + x_{n-1}^2 + dx_n^2$. The class of $d$ modulo the nonzero squares is that of the determinant, and there are two such classes.
:::
