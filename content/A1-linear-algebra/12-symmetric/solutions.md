---
title: Solutions
---

## Check yourself

::: answer chk:sym-real
1. The characteristic polynomial is $(1 - \lambda)^2 - 9$, with the roots 4 and $-2$. The eigenvectors are $(1, 1)$ for 4 and $(1, -1)$ for $-2$, and $(1, 1) \cdot (1, -1) = 0$.
2. $\bar{\mathbf{x}}^{\mathsf T}\mathbf{x} = |1 + i|^2 + |2i|^2 = 2 + 4 = 6$.
3. The eigenvalues are different, so the eigenvectors are orthogonal by part 2 of @thm:symmetric-real-eigenvalues: $2 + 2a - 2 = 0$, so $a = 0$.
:::

::: answer chk:sym-spectral
1. $Q = \frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ and $\Lambda = \begin{bmatrix} 4 & 0 \\ 0 & -2 \end{bmatrix}$.
2. $2\mathbf{e}_1\mathbf{e}_1^{\mathsf T} + 5\mathbf{e}_2\mathbf{e}_2^{\mathsf T}$, with $P_1 = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ and $P_2 = \begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix}$, the projections onto the two axes.
3. $2\mathbf{q}_1\mathbf{q}_1^{\mathsf T} - \mathbf{q}_2\mathbf{q}_2^{\mathsf T} = \frac{2}{25}\begin{bmatrix} 9 & 12 \\ 12 & 16 \end{bmatrix} - \frac{1}{25}\begin{bmatrix} 16 & -12 \\ -12 & 9 \end{bmatrix} = \frac{1}{25}\begin{bmatrix} 2 & 36 \\ 36 & 23 \end{bmatrix}$.
:::

::: answer chk:sym-principal
1. $A = \begin{bmatrix} 3 & -1 \\ -1 & 3 \end{bmatrix}$, with the eigenvalue 4 along $(1, -1)/\sqrt2$ and 2 along $(1, 1)/\sqrt2$. The curve is $4u^2 + 2v^2 = 1$, an ellipse with the semi-axes $\tfrac12$ along $(1, -1)/\sqrt2$ and $1/\sqrt2$ along $(1, 1)/\sqrt2$.
2. The first matrix is $\begin{bmatrix} 1 & 3 \\ 3 & 2 \end{bmatrix}$ with determinant $-7 < 0$, so the eigenvalues have opposite signs and the curve is a hyperbola. The second is $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ with determinant 3 and trace 4, so both eigenvalues are positive and the curve is an ellipse.
3. $A = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 2 & -1 \\ 2 & -1 & -1 \end{bmatrix}$. Each mixed term $c\,x_ix_j$ puts $c/2$ in the two entries $(i, j)$ and $(j, i)$.
:::

::: answer chk:sym-tests
1. The first entry 4 is positive, and the determinant $36 - b^2$ is positive exactly when $|b| < 6$.
2. Elimination gives the rows $(1, 2, 0)$, $(0, 1, 3)$ and $(0, 0, 1)$, so the pivots are $1, 1, 1$ and the matrix is positive definite. The energy is $(x_1 + 2x_2)^2 + (x_2 + 3x_3)^2 + x_3^2$.
3. The determinant is 0 and the trace is 5, so the eigenvalues are 5 and 0. The matrix is positive semidefinite, and $(2, -1)$ has energy 0.
:::

::: answer chk:sym-cholesky
1. $l_{11} = 3$, $l_{21} = 1$ and $l_{22} = \sqrt{5 - 1} = 2$, so $L = \begin{bmatrix} 3 & 0 \\ 1 & 2 \end{bmatrix}$.
2. $l_{11} = 1$ and $l_{21} = 2$. For $j = 2$ the number $d = 3 - 4 = -1$ is negative, so the algorithm stops at step 3. The matrix is not positive definite; its determinant is $-1$, so it is indefinite.
3. Four multiplications: the squares $l_{21}^2$, $l_{31}^2$ and $l_{32}^2$ in step 2, and the product $l_{31}l_{21}$ in step 5. There are also three divisions and three square roots.
:::

::: answer chk:sym-rayleigh
1. $R(1, 0) = 2$, $R(1, 1) = 6/2 = 3$ and $R(1, -1) = 2/2 = 1$. The values 3 and 1 are the eigenvalues, at the eigenvectors $(1, 1)$ and $(1, -1)$.
2. $R(1, 1, 1) = 12/3 = 4$, so $\lambda_1 \ge 4$. The bound is sharp: $(1, 1, 1)$ is an eigenvector and $\lambda_1 = 4$.
3. For a $2 \times 2$ matrix one rotation gives a diagonal matrix with the same eigenvalues. The trace is 3 and the determinant is $-4$, so the eigenvalues are 4 and $-1$, and the result is $\begin{bmatrix} 4 & 0 \\ 0 & -1 \end{bmatrix}$. The angle is at most $45^\circ$, so the larger eigenvalue takes the place of the larger diagonal entry.
:::

## Exercises

::: solution exr:sym-diagonalize-two
1. The eigenvalues are 3 and $-1$, with the unit eigenvectors $(1, 1)/\sqrt2$ and $(1, -1)/\sqrt2$. So $Q = \frac{1}{\sqrt2}\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ and $\Lambda = \begin{bmatrix} 3 & 0 \\ 0 & -1 \end{bmatrix}$.
2. The determinant is 0 and the trace is 5, so the eigenvalues are 5 and 0, with the unit eigenvectors $(2, -1)/\sqrt5$ and $(1, 2)/\sqrt5$. So $Q = \frac{1}{\sqrt5}\begin{bmatrix} 2 & 1 \\ -1 & 2 \end{bmatrix}$ and $\Lambda = \begin{bmatrix} 5 & 0 \\ 0 & 0 \end{bmatrix}$. The matrix is $5\mathbf{q}_1\mathbf{q}_1^{\mathsf T}$, of rank 1.
:::

::: solution exr:sym-diagonalize-three
The vector $\mathbf{e}_2$ is an eigenvector for 1. On the plane of $x_1$ and $x_3$ the matrix acts as $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$, with the eigenvalues 2 and 0. So the eigenvalues are 2, 1, 0, with the orthonormal eigenvectors $(1, 0, 1)/\sqrt2$, $(0, 1, 0)$ and $(1, 0, -1)/\sqrt2$. The spectral sum is
$$ A = 2 \cdot \tfrac12\begin{bmatrix} 1 & 0 & 1 \\ 0 & 0 & 0 \\ 1 & 0 & 1 \end{bmatrix} + 1 \cdot \begin{bmatrix} 0 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 0 \end{bmatrix} + 0 \cdot \tfrac12\begin{bmatrix} 1 & 0 & -1 \\ 0 & 0 & 0 \\ -1 & 0 & 1 \end{bmatrix} . $$
:::

::: solution exr:sym-classify-forms
1. $\begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$ has the pivots 2 and $\tfrac12$: positive definite. The energy is $2(x + y/2)^2 + y^2/2$.
2. $\begin{bmatrix} 1 & -3 \\ -3 & 1 \end{bmatrix}$ has the eigenvalues 4 and $-2$: indefinite.
3. The form is $(2x + y)^2$, and the matrix $\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}$ has the eigenvalues 5 and 0: positive semidefinite.
4. The form is $-(x - y)^2 - 2y^2$, which is negative except at $(0, 0)$: negative definite.
:::

::: solution exr:sym-real-condition
1. The characteristic polynomial is $(1 - \lambda)^2 - ab$, with the roots $1 \pm \sqrt{ab}$. They are real exactly when $ab \ge 0$.
2. Exactly when $a = b$. If $ab > 0$, the eigenvectors are $(a, \sqrt{ab})$ and $(a, -\sqrt{ab})$, with dot product $a^2 - ab = a(a - b)$, which is 0 only for $a = b$. If $a = b = 0$, then $A = I$ and every pair of orthogonal vectors works. If one of $a$, $b$ is 0 and the other is not, then 1 is a double eigenvalue and $A - I$ has rank 1, so there is only one line of eigenvectors. If $ab < 0$ there are no real eigenvectors.
:::

::: solution exr:sym-five-tests
The leading principal minors are $1$, $2 - 1 = 1$ and $\det A = 1$, all positive (test 4). Elimination gives the rows $(1, 1, 1)$, $(0, 1, 1)$, $(0, 0, 1)$, so the pivots are $1, 1, 1$ (test 5). The entry $(i, j)$ of $A$ is $\min(i, j)$, and the upper triangular matrix of ones $R = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}$ has $R^{\mathsf T}R = A$. So
$$ \mathbf{x}^{\mathsf T}A\mathbf{x} = |R\mathbf{x}|^2 = (x_1 + x_2 + x_3)^2 + (x_2 + x_3)^2 + x_3^2 . $$
The product of the eigenvalues is $\det A = 1$ and their sum is the trace, 6.
:::

::: solution exr:sym-conic
1. $A = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$ has the eigenvalue 4 along $(1, 1)/\sqrt2$ and 2 along $(-1, 1)/\sqrt2$. The curve is $4u^2 + 2v^2 = 8$, or $u^2/2 + v^2/4 = 1$: an ellipse with the semi-axes $\sqrt2$ along $(1, 1)/\sqrt2$ and 2 along $(-1, 1)/\sqrt2$.
2. $A = \begin{bmatrix} 2 & -2 \\ -2 & -1 \end{bmatrix}$ has the eigenvalue 3 along $(2, -1)/\sqrt5$ and $-2$ along $(1, 2)/\sqrt5$. The curve is $3u^2 - 2v^2 = 6$, or $u^2/2 - v^2/3 = 1$: a hyperbola that crosses the $u$ axis at $u = \pm\sqrt2$. The asymptotes are the lines where the form is 0, $v = \pm\sqrt{3/2}\,u$; in the old coordinates, $2x^2 - 4xy - y^2 = 0$ gives $y = (-2 \pm \sqrt6)x$.
:::

::: solution exr:sym-cholesky-hand
1. Column 1: $l_{11} = 1$, $l_{21} = 2$, $l_{31} = 3$. Column 2: $l_{22} = \sqrt{8 - 4} = 2$ and $l_{32} = (10 - 3 \cdot 2)/2 = 2$. Column 3: $l_{33} = \sqrt{22 - 9 - 4} = 3$. So $L = \begin{bmatrix} 1 & 0 & 0 \\ 2 & 2 & 0 \\ 3 & 2 & 3 \end{bmatrix}$.
2. $L\mathbf{y} = (4, 12, 25)$ gives $\mathbf{y} = (4, 2, 3)$, and $L^{\mathsf T}\mathbf{x} = \mathbf{y}$ gives $\mathbf{x} = (1, 0, 1)$. Check: $A(1, 0, 1) = (4, 12, 25)$.
3. $l_{11} = 1$, $l_{21} = 1$, $l_{31} = 1$, and then $d = 1 - 1 = 0$ for $j = 2$. The algorithm stops at step 3: the leading $2 \times 2$ minor is 0, so the matrix is not positive definite. The vector $(1, -2, 1)$ has $A\mathbf{x} = (0, 1, 0)$ and energy $\mathbf{x} \cdot A\mathbf{x} = -2$, so the matrix is indefinite.
:::

::: solution exr:sym-spectral-powers
1. $\mathbf{q}_1 = (2, 1)/\sqrt5$ and $\mathbf{q}_2 = (-1, 2)/\sqrt5$, so
$$ A = \frac65\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} + \frac15\begin{bmatrix} 1 & -2 \\ -2 & 4 \end{bmatrix} . $$
2. $P_1^2 = P_1$, $P_2^2 = P_2$ and $P_1P_2 = P_2P_1 = 0$, so $A^m = 6^mP_1 + P_2$. With $m = -1$, $A^{-1} = \tfrac16P_1 + P_2 = \frac16\begin{bmatrix} 2 & -2 \\ -2 & 5 \end{bmatrix}$, which agrees with the formula for the inverse of a $2 \times 2$ matrix.
3. $B = \sqrt6\,P_1 + P_2 = \frac15\begin{bmatrix} 4\sqrt6 + 1 & 2\sqrt6 - 2 \\ 2\sqrt6 - 2 & \sqrt6 + 4 \end{bmatrix}$.
:::

::: solution exr:sym-skew
1. The number $\mathbf{x}^{\mathsf T}A\mathbf{x}$ equals its transpose $\mathbf{x}^{\mathsf T}A^{\mathsf T}\mathbf{x} = -\mathbf{x}^{\mathsf T}A\mathbf{x}$, so it is 0.
2. Let $A\mathbf{x} = \lambda\mathbf{x}$ with a complex $\mathbf{x} \neq \mathbf{0}$, and let $z = \bar{\mathbf{x}}^{\mathsf T}A\mathbf{x} = \lambda\,\bar{\mathbf{x}}^{\mathsf T}\mathbf{x}$. Since $A$ is real, $\bar z = \mathbf{x}^{\mathsf T}A\bar{\mathbf{x}}$, and this number equals its transpose $\bar{\mathbf{x}}^{\mathsf T}A^{\mathsf T}\mathbf{x} = -z$. So $z$ has real part 0. The number $\bar{\mathbf{x}}^{\mathsf T}\mathbf{x}$ is real and positive by @eq:sym-complex-length, so $\lambda = z/\bar{\mathbf{x}}^{\mathsf T}\mathbf{x}$ has real part 0 too.
3. The characteristic polynomial is $\lambda^2 + 1$, with the roots $i$ and $-i$.
:::

::: solution exr:sym-rayleigh-bounds
At $(1, -1, 1)$: $K\mathbf{x} = (3, -4, 3)$, so $R = 10/3 \approx 3.333$, a lower bound for $\lambda_1$. At $(1, 1.4, 1)$: $K\mathbf{x} = (0.6, 0.8, 0.6)$, so $R = 2.32/3.96 \approx 0.58586$, an upper bound for $\lambda_3$. The eigenvalues are $2 + \sqrt2 \approx 3.414$, $2$ and $2 - \sqrt2 \approx 0.58579$. The second vector is close to the eigenvector $(1, \sqrt2, 1)$, at an angle of about $0.005$, and the error in $R$ is of the order of the square of that angle, as @sec:rayleigh explains.
:::

::: solution exr:sym-hessian
1. $H = \begin{bmatrix} 2 & 3 \\ 3 & 2 \end{bmatrix}$ has determinant $-5$, so it is indefinite and $(0, 0)$ is a saddle point. On the line $y = -x$ the function is $-x^2$, and on $y = x$ it is $5x^2$.
2. $H = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$; the term $x^4$ adds nothing to the second derivatives at 0. $H$ is positive definite, so $(0, 0)$ is a local minimum.
3. $H = \begin{bmatrix} -2 & 1 \\ 1 & -2 \end{bmatrix}$ has the eigenvalues $-1$ and $-3$. It is negative definite, so $(0, 0)$ is a local maximum.
:::

::: solution exr:sym-jacobi-rotation
1. $\tau = (3 - 4)/2 = -\tfrac12$ and $t = -1/(\tfrac12 + \sqrt{5}/2) = -(\sqrt5 - 1)/2 \approx -0.618$. Then $c \approx 0.851$ and $s \approx -0.526$.
2. $J^{\mathsf T}AJ \approx \begin{bmatrix} 4.618 & 0 & 0.526 \\ 0 & 2.382 & 0.851 \\ 0.526 & 0.851 & 2 \end{bmatrix}$. Before the rotation, $\operatorname{off}(A)^2 = 2(1^2 + 1^2) = 4$. After it, $2(0.526^2 + 0.851^2) = 2(s^2 + c^2) = 2$, a drop of $2a_{12}^2 = 2$.
3. It is $-s \cdot a_{23} \approx 0.526$. The rotation mixes rows 1 and 2, and row 2 had the nonzero entry $a_{23} = 1$ in column 3. This is why the method needs many sweeps.
:::

::: solution exr:sym-cholesky-tridiagonal
1. By @eq:pivot-minors the pivots are $d_k = \det K_k / \det K_{k-1} = (k + 1)/k$, so $l_{kk} = \sqrt{d_k} = \sqrt{(k + 1)/k}$. By induction on the columns, row $k + 1$ of $L$ has zeros before column $k$: the entries $a_{k+1,j}$ with $j < k$ are 0, and the sums in step 5 of @alg:cholesky have zero terms. So $l_{k+1,k} = a_{k+1,k}/l_{kk} = -\sqrt{k/(k + 1)}$, and all other entries below the diagonal are 0.
2. The test builds $K_{100}$ and compares every entry of $L$ with the formula.

```go file=examples/A1/chol/chol_test.go region=k100
n := 100
a := make(Matrix, n)
for i := range a {
    a[i] = make([]float64, n)
    a[i][i] = 2
    if i > 0 {
        a[i][i-1], a[i-1][i] = -1, -1
    }
}
l, err := Cholesky(a)
if err != nil {
    t.Fatal(err)
}
for i := range l {
    k := float64(i + 1) // rows and columns count from 1 in the text
    for j := range l[i] {
        want := 0.0
        switch {
        case j == i:
            want = math.Sqrt((k + 1) / k)
        case j == i-1:
            want = -math.Sqrt((k - 1) / k)
        }
        if !near(l[i][j], want, 1e-14) {
            t.Fatalf("L[%d][%d] = %v, want %v", i, j, l[i][j], want)
        }
    }
}
```

In row $i$ of the program, counted from 0, the text has $k = i + 1$, and the entry left of the diagonal is $l_{k,k-1} = -\sqrt{(k - 1)/k}$. The test passes: rounding changes these entries by at most a few units in the last place.
:::

::: solution exr:sym-ata
1. $\mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x} = (A\mathbf{x}) \cdot (A\mathbf{x}) = |A\mathbf{x}|^2 \ge 0$, and $A^{\mathsf T}A$ is symmetric.
2. The energy $|A\mathbf{x}|^2$ is 0 exactly when $A\mathbf{x} = \mathbf{0}$. So it is positive for every $\mathbf{x} \neq \mathbf{0}$ exactly when the null space of $A$ is $\{\mathbf{0}\}$, that is, when the columns of $A$ are independent.
3. By part 2 with $A^{\mathsf T}$ in place of $A$, $AA^{\mathsf T}$ is positive definite exactly when the rows of $A$ are independent. Both are positive definite only when the rank is $n$ and $m$ at the same time, so only when $m = n$.
:::

::: solution exr:sym-sum-pd
1. $\mathbf{x}^{\mathsf T}(A + B)\mathbf{x} = \mathbf{x}^{\mathsf T}A\mathbf{x} + \mathbf{x}^{\mathsf T}B\mathbf{x} > 0$ for $\mathbf{x} \neq \mathbf{0}$.
2. $A^{-1}$ is symmetric. If $A = Q\Lambda Q^{\mathsf T}$, then $A^{-1} = Q\Lambda^{-1}Q^{\mathsf T}$, with the positive eigenvalues $1/\lambda_k$.
3. $C^{\mathsf T}AC$ is symmetric, and $\mathbf{x}^{\mathsf T}C^{\mathsf T}AC\mathbf{x} = (C\mathbf{x})^{\mathsf T}A(C\mathbf{x})$. This is positive whenever $C\mathbf{x} \neq \mathbf{0}$, so it is positive for all $\mathbf{x} \neq \mathbf{0}$ exactly when the columns of $C$ are independent.
4. No: $AB = \begin{bmatrix} 2 & 1 \\ 4 & 4 \end{bmatrix}$ is not symmetric, so it is not positive definite. Its eigenvalues $3 \pm \sqrt5$ are positive, though. This always happens: let $S$ be the positive definite matrix with $S^2 = A$ from @exr:sym-square-root. Then $S^{-1}(AB)S = SBS$, which is positive definite by part 3, so $AB$ has the positive eigenvalues of $SBS$.
:::

::: solution exr:sym-square-root
Existence: if $A = Q\Lambda Q^{\mathsf T}$, then $B = Q\sqrt\Lambda Q^{\mathsf T}$ is positive semidefinite and $B^2 = A$.

Uniqueness: let $C$ be positive semidefinite with $C^2 = A$, and write $C = \sum_k \mu_k\mathbf{p}_k\mathbf{p}_k^{\mathsf T}$ with $\mu_k \ge 0$. Then $A\mathbf{p}_k = C^2\mathbf{p}_k = \mu_k^2\mathbf{p}_k$. So each $\mathbf{p}_k$ lies in the eigenspace of $A$ for $\lambda = \mu_k^2$, and $C\mathbf{p}_k = \sqrt\lambda\,\mathbf{p}_k$, because $\mu_k \ge 0$. The vectors $\mathbf{p}_k$ in one eigenspace of $A$ span it, since they are orthonormal and the eigenspaces of $A$ add up to $\mathbb{R}^n$. So on each eigenspace of $A$ for $\lambda$, the matrix $C$ multiplies by $\sqrt\lambda$. The same holds for $B$, so $B$ and $C$ agree on a basis of $\mathbb{R}^n$, and $B = C$.
:::

::: solution exr:sym-courant-fischer
Let $V$ have dimension $k$, and let $W$ be the span of $\mathbf{q}_k, \dots, \mathbf{q}_n$, of dimension $n - k + 1$. The dimensions add up to $n + 1$, so $V \cap W$ holds a vector $\mathbf{x} \neq \mathbf{0}$. In the basis of eigenvectors, $\mathbf{x} = c_k\mathbf{q}_k + \dots + c_n\mathbf{q}_n$, and
$$ R(\mathbf{x}) = \frac{\lambda_kc_k^2 + \dots + \lambda_nc_n^2}{c_k^2 + \dots + c_n^2} \le \lambda_k . $$
So the minimum of $R$ over $V$ is at most $\lambda_k$. For $V$ the span of $\mathbf{q}_1, \dots, \mathbf{q}_k$, the same computation gives $R(\mathbf{x}) \ge \lambda_k$ on $V$, with equality at $\mathbf{q}_k$. So the maximum over all $V$ is $\lambda_k$.

For the perturbation, let $\rho$ be the largest $|\lambda|$ of $E$. By @thm:rayleigh, $|\mathbf{x}^{\mathsf T}E\mathbf{x}| \le \rho\,\mathbf{x}^{\mathsf T}\mathbf{x}$, so the Rayleigh quotient of $A + E$ is at most the one of $A$ plus $\rho$ at every $\mathbf{x}$. Take the minimum over $V$ and then the maximum over $V$: $\lambda_k(A + E) \le \lambda_k(A) + \rho$. The same argument with $A = (A + E) + (-E)$ gives $\lambda_k(A) \le \lambda_k(A + E) + \rho$.
:::

::: solution exr:sym-sylvester-semidefinite
1. Let $P$ be the $n \times k$ matrix with the columns $\mathbf{e}_{i_1}, \dots, \mathbf{e}_{i_k}$. The submatrix is $P^{\mathsf T}AP$, and $\mathbf{y}^{\mathsf T}P^{\mathsf T}AP\mathbf{y} = (P\mathbf{y})^{\mathsf T}A(P\mathbf{y}) \ge 0$. So the submatrix is positive semidefinite, its eigenvalues are at least 0, and its determinant, their product, is at least 0.
2. $A = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & -1 \end{bmatrix}$ has the leading principal minors $0, 0, 0$, and $\mathbf{e}_3$ has energy $-1$. The principal minor of rows and columns 3 is $-1$.
3. Let all principal minors be at least 0. Then every $E_k \ge 0$, so $\det(tI + A) \ge t^n > 0$ for every $t > 0$. If $A$ had an eigenvalue $\lambda < 0$, then $t = -\lambda > 0$ would give $\det(tI + A) = \det(A - \lambda I) = 0$. So all the eigenvalues are at least 0, and $A$ is positive semidefinite.
:::

::: hint exr:sym-real-condition
Find the eigenvectors for $1 + \sqrt{ab}$ and $1 - \sqrt{ab}$ and take their dot product. Treat the cases $ab = 0$ apart.
:::

::: hint exr:sym-five-tests
Look at the entries of $A$: the entry $(i, j)$ is the smaller of $i$ and $j$. Try a triangular $R$ with all its nonzero entries equal to 1.
:::

::: hint exr:sym-skew
Compare $z = \bar{\mathbf{x}}^{\mathsf T}A\mathbf{x}$ with its conjugate, as in the proof of part 1 of @thm:symmetric-real-eigenvalues.
:::

::: hint exr:sym-jacobi-rotation
Only rows and columns 1 and 2 change. Column 3 of $AJ$ is column 3 of $A$, and then row 1 of $J^{\mathsf T}(AJ)$ is $c$ times row 1 minus $s$ times row 2.
:::

::: hint exr:sym-cholesky-tridiagonal
For part 1, show by induction on $j$ that column $j$ of $L$ has nonzero entries only in rows $j$ and $j + 1$. For part 2, the package already has a helper `near` for the comparison.
:::

::: hint exr:sym-ata
The energy of $A^{\mathsf T}A$ at $\mathbf{x}$ is the squared length of one vector.
:::

::: hint exr:sym-sum-pd
For part 4, compute the product and look at its transpose.
:::

::: hint exr:sym-square-root
Write a second root as $C = \sum_k \mu_k\mathbf{p}_k\mathbf{p}_k^{\mathsf T}$ and ask how $A = C^2$ acts on each $\mathbf{p}_k$.
:::

::: hint exr:sym-courant-fischer
A subspace of dimension $k$ and a subspace of dimension $n - k + 1$ in $\mathbb{R}^n$ always share a nonzero vector. Choose the second one as the span of the last $n - k + 1$ eigenvectors.
:::

::: hint exr:sym-sylvester-semidefinite
For part 1, a principal submatrix is $P^{\mathsf T}AP$ for a matrix $P$ whose columns are some of the $\mathbf{e}_i$. For part 3, an eigenvalue $\lambda < 0$ of $A$ makes $\det(tI + A)$ zero at a positive $t$.
:::
