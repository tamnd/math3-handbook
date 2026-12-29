---
title: Solutions
---

## Check yourself

::: answer chk:cdfr-opening
1. $-y_1 A_1 = y_1 (E_{12} + E_{21} + E_{33})$ and $-y_2 A_2 = y_2 E_{22}$. Adding $C = E_{33}$ gives the entries $y_1$ at $(1, 2)$ and $(2, 1)$, $y_2$ at $(2, 2)$ and $1 + y_1$ at $(3, 3)$, which is $M(y)$.
2. $M(0, 5) = \operatorname{diag}(0, 5, 1)$, so $\langle M(y), E_{33} \rangle = 1$. Also $\langle C, X \rangle = 1$ and $\langle b, y \rangle = 0$, so the difference is $1$ too.
3. Both matrices have $X_{22} = 0$, $X_{12} = 0$ and $X_{33} = 1$, so both constraints hold. Both are positive semidefinite: the first is diagonal with entries $1, 0, 1$, and the second is $v v^{\mathsf T}$ with $v = e_1 + e_3$. Both have a zero second row, so both lie in $\mathcal{F}$.
:::

::: answer chk:cdfr-duality
1. $\operatorname{ri} \mathbb{R}^n_+ = \operatorname{int} \mathbb{R}^n_+$ is the set of vectors with all entries positive. Part 1 asks for $x > 0$ with $A x = b$. For linear programs the condition is not needed (@thm:lpsx-duality).
2. $y = (\frac{1}{100}, 100)$, since $y_1 y_2 = 1$.
3. Each feasible $X$ of (P) has $X_{22} = 0$, so it is singular and not in $\operatorname{int} \mathbb{S}^3_+ = \operatorname{ri} \mathbb{S}^3_+$. Each feasible $M(y)$ of (D) has the entry $0$ at $(1, 1)$, so it is singular too.
:::

::: answer chk:cdfr-infeasible
1. The eigenvalues are $(3 \pm \sqrt{13})/2$. The nearest point of $\mathbb{S}^2_+$ removes the negative eigenvalue, so the distance is $(\sqrt{13} - 3)/2 \approx 0.303$.
2. $y = 1$: then $A^* y = (1, 1) \in \mathbb{R}^2_+$ and $\langle b, y \rangle = -1 < 0$. The bound is $\operatorname{dist}(V, K) \ge 1/\sqrt 2$, and it is exact: the nearest point of $V$ to $0$ is $(-\frac12, -\frac12)$.
3. All $y = (y_1, 0)$ with $y_1 \le 0$, since each of them has the value $\langle b, y \rangle = 0 = d$.
:::

::: answer chk:cdfr-closed
1. $\ker A \cap K = \{ (t, t) : t \ge 0 \}$, which is not a subspace, so the proposition does not apply. Still $A(K) = \mathbb{R}$ is closed, as each polyhedral image is.
2. Write (D) as the program (P$'$) of the proof of @thm:cdfr-conic-duality, so that its value is $p' = -d = 0$ and its dual value is $-p = 0$. The point $0$ is not attained, so $S = (0, \infty)$, while $R = [0, \infty)$.
3. If $X \succeq 0$ and $A X = 0$, then $\langle A^* y, X \rangle = \langle y, A X \rangle = 0$. By part 3 of @prop:cdfr-slackness, $A^* y \, X = 0$, and $A^* y$ is invertible, so $X = 0$.
:::

::: answer chk:cdfr-faces
1. The matrix is $v v^{\mathsf T}$ with $v = e_1 + e_2$, so its range is $L = \operatorname{span}(v)$, and the minimal face is the ray $\{ t v v^{\mathsf T} : t \ge 0 \}$. The projection onto $L^\perp$, $Z = I - \frac12 v v^{\mathsf T}$, exposes it, and so does $(e_1 - e_2)(e_1 - e_2)^{\mathsf T} + E_{33}$.
2. Here $u = 0$ and $v, w > 0$, so the face is $R_1$.
3. The faces are $\emptyset$, $\{ 0 \}$, the two half axes and $\mathbb{R}^2_+$. Exposing vectors are $a = 0$ with $\beta = 1$ for $\emptyset$, $(1, 1)$ for $\{ 0 \}$, $(0, 1)$ for the half axis $x_2 = 0$, $(1, 0)$ for the half axis $x_1 = 0$, and $0$ for $\mathbb{R}^2_+$.
:::

::: answer chk:cdfr-reduction
1. $y = 1$ and $z = E_{11}$, so $F_1 = \{ X \succeq 0 : X e_1 = 0 \} = \{ t E_{22} : t \ge 0 \}$. The solutions are exactly $F_1$, and $E_{22} \in \operatorname{ri} F_1$, so $F_1$ is minimal.
2. $y = (1, 1, 1, 1, -2, 0, -2)$, for the constraints in the order $X_{11}, X_{22}, X_{33}, X_{44}, X_{12}, X_{23}, X_{34}$. Then $\langle b, y \rangle = 4 - 2 \cdot 1 - 2 \cdot 1 = 0$.
3. $\langle z_2, X \rangle = \langle y_2, A X \rangle = \langle b, y_2 \rangle = 0$ holds for each solution, by the constraints only. Positivity is needed only on $F_1$, where it holds.
:::

::: answer chk:cdfr-ramana
1. For $i = 1$ the block matrix is $\left[\begin{smallmatrix} 0 & W_1 \\ W_1^{\mathsf T} & \beta_1 I \end{smallmatrix}\right]$. Its diagonal block $0$ forces the rows of $W_1$ to be $0$.
2. Take $w_1 = (0, -1)$, $U_1 = E_{22}$, $W_1 = 0$, $\beta_1 = 0$, and $w_i = 0$, $U_i = 0$, $W_i = 0$, $\beta_i = 0$ for $i = 2, 3$. So $S_3 = E_{22}$. Take $y = (-1, 0)$. Then $C - A^* y = M(-1, 0) = -(E_{12} + E_{21})$. Put $U_4 = 0$ and $W_4 = -E_{21}$, whose only nonzero row is row $2$, so that $W_4^{\mathsf T} e_1 = W_4^{\mathsf T} e_3 = 0$. Then $W_4 + W_4^{\mathsf T} = -(E_{12} + E_{21})$, and the block matrix with $S_3 = E_{22}$ is positive semidefinite for $\beta_4 \ge 1$ by @eq:cprg-schur, since $W_4 W_4^{\mathsf T} = E_{22}$.
3. The numbers $\beta_i$ are variables, and the identity matrices are fixed data of size $n$. The data of (D$_R$) are copies of the given data and of the constants $0$ and $1$.
:::

::: answer chk:cdfr-errors
1. $(2, 4, 16, 256)$. In binary $256 = 2^8$ has $9$ digits, and $9 > 2^3 = 8$.
2. $\varepsilon^{1/2} = \frac14$ and $\varepsilon^{1/4} = \frac12$, so $X_\varepsilon$ has the rows $(\frac{1}{16}, \frac18, 0)$, $(\frac18, 1, \frac14)$ and $(0, \frac14, \frac14)$. Then $\det X_\varepsilon = \frac12 \cdot \frac{1}{64} = \frac{1}{128}$.
3. The exponent $2^{-1} = \frac12$: the distance is at most a constant times the square root of the residual.
:::

## Exercises

::: solution exr:cdfr-dual-sdp
1. $C = E_{12} + E_{21}$, $A_1 = E_{11}$, $A_2 = E_{22}$ and $b = (1, 1)$. So (D) is $d = \sup \{ y_1 + y_2 : C - y_1 E_{11} - y_2 E_{22} \succeq 0 \}$.
2. The matrix $C - y_1 E_{11} - y_2 E_{22}$ has the rows $(-y_1, 1)$ and $(1, -y_2)$. It is positive semidefinite if and only if $-y_1 \ge 0$, $-y_2 \ge 0$ and $y_1 y_2 \ge 1$. With $u = -y_1$ and $v = -y_2$ we get $u + v \ge 2 \sqrt{u v} \ge 2$, so $y_1 + y_2 \le -2$, with equality at $y = (-1, -1)$. So $d = -2$.
3. $X = I$ is feasible and positive definite. For $y = (-2, -2)$ the matrix has the rows $(2, 1)$ and $(1, 2)$, which is positive definite. So @thm:cdfr-conic-duality gives $p = d = -2$, with solutions on both sides.
:::

::: solution exr:cdfr-slackness-check
1. $S = C - A^* y = E_{11} + E_{12} + E_{21} + E_{22}$, the matrix of ones. Each row of $X$ has the sum $0$, so $X S = 0$.
2. $X = (1, -1)(1, -1)^{\mathsf T}$ is positive semidefinite with $X_{11} = X_{22} = 1$, and $S \succeq 0$. Since $\langle X, S \rangle = \operatorname{tr}(X S) = 0$, @prop:cdfr-slackness gives that $X$ and $y$ are optimal. Indeed $2 X_{12} = -2 = y_1 + y_2$.
3. Each solution $X'$ has $\langle C, X' \rangle = -2 = \langle b, y \rangle$, so $\langle X', S \rangle = 0$ and $X' S = 0$ by part 3 of @prop:cdfr-slackness. So $X' (1, 1) = 0$, $X' = t (1, -1)(1, -1)^{\mathsf T}$, and $X'_{11} = 1$ gives $t = 1$.
:::

::: solution exr:cdfr-four-systems
1. No positive definite solution, since $X_{11} = 0$. The system is feasible, for example with $E_{22}$.
2. No solution: $X_{11}, X_{22} \ge 0$ with the sum $1$ give $X_{11} X_{22} \le \frac14 < 1 = X_{12}^2$. Write the second constraint with $A_2 = \frac12 (E_{12} + E_{21})$ and take $y = (1, -2)$. Then $A^* y = I - E_{12} - E_{21}$ has the rows $(1, -1)$ and $(-1, 1)$, so it is positive semidefinite, and $\langle b, y \rangle = 1 - 2 = -1 < 0$.
3. The matrix with the rows $(1, 1)$ and $(1, 2)$ has the determinant $1$, so it is positive definite.
4. $X = I$.
:::

::: solution exr:cdfr-face-psd3
1. $L = \operatorname{range} X = \operatorname{span}(v)$ with $v = (1, 1, 0)$. By @thm:cdfr-faces-psd the face is $\{ t v v^{\mathsf T} : t \ge 0 \}$, of dimension $1$.
2. $Z = (e_1 - e_2)(e_1 - e_2)^{\mathsf T} + E_{33}$ is positive semidefinite with $\operatorname{range} Z = L^\perp$. For $Y \succeq 0$, $\langle Y, Z \rangle = 0$ holds if and only if $Y Z = 0$, that is, $\operatorname{range} Y \subseteq \ker Z = L$.
3. No. $\operatorname{range}(X + E_{33}) = \operatorname{span}(v, e_3)$ is not in $L$, so $X + E_{33} \notin \mathcal{F}_L$.
:::

::: solution exr:cdfr-zero-diagonal
1. $A_1 = E_{11} + E_{22}$, $A_2 = E_{33}$ and $b = (1, 0)$. Take $y = (0, 1)$: then $z = E_{33} \succeq 0$ and $\langle b, y \rangle = 0$. The face is $\{ X \succeq 0 : X_{33} = 0 \} = \mathcal{F}_L$ with $L = \operatorname{span}(e_1, e_2)$.
2. On the face $X = \operatorname{diag}(W, 0)$ with $W \in \mathbb{S}^2_+$, and the system becomes $W_{11} + W_{22} = 1$. It has the solution $W = \frac12 I \succ 0$. No solution is positive definite, since $X_{33} = 0$. So the singularity degree is $1$.
:::

::: solution exr:cdfr-neither-attained
1. The matrices with the rows $(\varepsilon, 1)$ and $(1, 1/\varepsilon)$ are feasible with the value $\varepsilon$, so the value is $0$. A solution would have $X_{11} = 0$, which forces $X_{12} = 0 \ne 1$. With $C = E_{11}$ and $A_1 = \frac12 (E_{12} + E_{21})$, the dual asks $\sup \{ y : C - y A_1 \succeq 0 \}$. The matrix $C - y A_1$ has the rows $(1, -y/2)$ and $(-y/2, 0)$, which is positive semidefinite only for $y = 0$. So the dual value is $0$, attained at $y = 0$.
2. Take $E = \mathbb{S}^2 \times \mathbb{S}^2$, the sum of the two objectives and both sets of constraints. Since $(K_1 \times K_2)^* = K_1^* \times K_2^*$, the dual is the product of the two duals, and both values are sums. So $p = 0 + 0$ and $d = 0 + 0$. A solution of the new (P) would give a solution of the program of part 1. A solution of the new (D) would give a solution of the dual in @ex:cdfr-not-attained. Neither exists.
:::

::: solution exr:cdfr-opening-a
1. Now $C = a E_{33}$, with $A_1$, $A_2$ and $b$ as in @sec:cdfr-opening. As there, each feasible $X$ has $X_{22} = 0$, $X_{12} = 0$ and $X_{33} = 1$, so its value is $a$, and $E_{33}$ is feasible. So $p = a$.
2. The $(1, 1)$ entry of the dual matrix is $0$, so $y_1 = 0$, and the matrix is $\operatorname{diag}(0, y_2, a)$. For $a \ge 0$ the feasible points are the $(0, y_2)$ with $y_2 \ge 0$, and $d = \sup(-y_1) = 0$.
3. For $a < 0$ the same argument shows that no $y$ is feasible. Take $y = (-a, k)$ with $k > 0$. The matrix has the rows $(0, -a, 0)$, $(-a, k, 0)$ and $(0, 0, 0)$. Adding $(a^2 / k) E_{11}$ gives a positive semidefinite matrix, since its leading $2 \times 2$ block has the determinant $0$. So the distance to $\mathbb{S}^3_+$ is at most $a^2 / k$, which tends to $0$. By @def:cdfr-weak-infeasibility, (D) is weakly infeasible.
:::

::: solution exr:cdfr-lorentz-kinds
Let $x_1 = r$, $x_2 = t$ and $x_3 = r + s$. The point is in $\mathbb{L}^3$ if and only if $r^2 + t^2 \le (r + s)^2$ and $r + s \ge 0$.

1. $s > 0$: for large $r$, $t^2 < 2 r s + s^2$, so the point is in $\operatorname{int} K$.
2. $s = 0$: then $x_2 = 0$ is forced, so $t = 0$. For $b = 0$ the solutions $(r, 0, r)$ with $r \ge 0$ lie on the boundary.
3. $s = 0$ and $t \ne 0$: there is no solution, but $(\delta, t) \in A(K)$ for each $\delta > 0$. So $b \in \operatorname{cl} A(K)$, and the system is weakly infeasible.
4. $s < 0$: each $x \in K$ has $x_3 \ge \lvert x_1 \rvert$, so $x_3 - x_1 \ge 0$. With $y = (1, 0)$, $A^* y = (-1, 0, 1) \in \mathbb{L}^3 = K^*$ and $\langle b, y \rangle = s < 0$. So the system is strongly infeasible.

So $A(K) = \{ (s, t) : s > 0 \} \cup \{ 0 \}$.
:::

::: solution exr:cdfr-sum-not-closed
1. $K_1 + K_2$ is the set of $(x_1 + s, x_2, x_3 - s)$ with $x \in \mathbb{L}^3$ and $s \ge 0$. If $(a, 1, -a)$ were such a point, then $x_2 = 1$ and $x_1 + x_3 = 0$. But $x_3 \ge (x_1^2 + 1)^{1/2} > \lvert x_1 \rvert$, so $x_1 + x_3 > 0$. For large $r$ take $x = (-r, 1, (r^2 + 1)^{1/2})$ and $s = a + r$. The sum is $(a, 1, -a + \delta_r)$ with $\delta_r = (r^2 + 1)^{1/2} - r \to 0$.
2. $A(x, s) = x + s (1, 0, -1)$. Then $A(x, s) = 0$ means $x = (-s, 0, s)$, which is in $\mathbb{L}^3$ for each $s \ge 0$. So $\ker A \cap K$ is the ray of $(-1, 0, 1, 1)$, and it is not a subspace. The hypothesis of @prop:cdfr-closed-image fails, as it must.
:::

::: solution exr:cdfr-polyhedral-nice
1. Apply @thm:csep-farkas to $G^{\mathsf T}$ and the cone $\mathbb{R}^k_+$: a vector $w$ lies in $\operatorname{cl} G^{\mathsf T}(\mathbb{R}^k_+)$ if and only if $\langle w, x \rangle \ge 0$ for each $x$ with $G x \ge 0$. By @prop:cvxs-cone-closed this cone is closed, so $K^* = G^{\mathsf T}(\mathbb{R}^k_+)$. If $w_1, \dots, w_r$ span $F^\perp$, then $K^* + F^\perp$ is the image of $\mathbb{R}^{k + 2r}_+$ under the matrix $[G^{\mathsf T}, W, -W]$, which is closed by @prop:cvxs-cone-closed.
2. If $J$ is empty, then $F_J = K$, and no step is needed. For each $j \in J$ the linear program $\max \{ g_j^{\mathsf T} x : A x = b , \ G x \ge 0 \}$ has the value $0$. Its dual $\min \{ b^{\mathsf T} y : A^{\mathsf T} y - G^{\mathsf T} \lambda = g_j , \ \lambda \ge 0 \}$ then has a solution $y^{(j)}, \lambda^{(j)}$ with $b^{\mathsf T} y^{(j)} = 0$ (@thm:lpsx-duality). Let $y = \sum_{j \in J} y^{(j)}$ and $\lambda = \sum_{j \in J} \lambda^{(j)}$. Then $z = A^{\mathsf T} y = \sum_{j \in J} g_j + G^{\mathsf T} \lambda$ lies in $K^*$, and $\langle b, y \rangle = 0$. For $x \in K$, $\langle z, x \rangle \ge \sum_{j \in J} g_j^{\mathsf T} x \ge 0$, so $K \cap z^\perp \subseteq F_J$. The set $K \cap z^\perp$ is a face that contains all solutions, so it contains $F_{\min}$.

Conversely, for each $i \notin J$ some solution has $g_i^{\mathsf T} x > 0$. The mean $\bar x$ of these solutions is a solution with $g_i^{\mathsf T} \bar x > 0$ for all $i \notin J$. Let $w \in F_J$. For small $\varepsilon > 0$, $\bar x - \varepsilon w \in K$. Now $\bar x \in F_{\min}$ is the midpoint of $2 (\bar x - \varepsilon w)$ and $2 \varepsilon w$, which lie in $K$, so both lie in $F_{\min}$, and $w \in F_{\min}$. So $F_J \subseteq F_{\min} \subseteq K \cap z^\perp \subseteq F_J$. If $F_J = K$, then the solution set meets $\operatorname{ri} K$ by @prop:cdfr-minimal-face, and no step is needed. Otherwise $z \notin K^\perp$, and one step reaches $F_{\min}$.
:::

::: solution exr:cdfr-correlation
1. With $A_1 = E_{11}$, $A_2 = E_{22}$, $A_3 = E_{33}$, $A_4 = \frac12 (E_{12} + E_{21})$ and $b = (1, 1, 1, 1)$, take $y = (1, 1, 0, -2)$. Then $A^* y = E_{11} + E_{22} - E_{12} - E_{21}$ and $\langle b, y \rangle = 0$.
2. The face is $\mathcal{F}_L$ with $L = (e_1 - e_2)^\perp = \operatorname{span}(u, e_3)$, $u = e_1 + e_2$. Write $X = W_{11} u u^{\mathsf T} + W_{12} (u e_3^{\mathsf T} + e_3 u^{\mathsf T}) + W_{22} E_{33}$ with $W \in \mathbb{S}^2_+$. Then $X_{11} = X_{22} = X_{12} = W_{11}$ and $X_{33} = W_{22}$. So the reduced system is $W_{11} = W_{22} = 1$, and $W = I$ is a strict point.
3. The solutions are the matrices with the rows $(1, 1, w)$, $(1, 1, w)$ and $(w, w, 1)$ with $\lvert w \rvert \le 1$.
:::

::: solution exr:cdfr-compute
1. For $n = 5$, $A_1 = E_{11}$, $A_{k+1} = E_{k+1, k+1} - E_{k 5} - E_{5 k}$ for $k = 1, 2, 3$, and $b = 0$. `TestChain` runs `Reduce` and finds four steps with $y_i = e_i$ and $z_i = A_i$. The faces are $F_i = \{ X \succeq 0 : X e_1 = \dots = X e_i = 0 \}$, and the final face is $F_4 = \{ t E_{55} : t \ge 0 \}$.
2. $z_1 = E_{11} \succeq 0$. On $F_1$ write $X = V W V^{\mathsf T}$ with $V = [e_2, \dots, e_5]$. Then $V^{\mathsf T} z_2 V$ has the single entry $1$ in the corner of $e_2$, since the entries of $z_2$ in the row and column $1$ drop out. So $z_2$ is positive semidefinite on $F_1$, and not $0$ on it. Both have $\langle b, y_i \rangle = 0$ since $b = 0$.
3. $X_{11} = 0$ makes the first row zero, so $X_{15} = 0$ and $X_{22} = 2 X_{15} = 0$. Then the second row is zero, and so on up to $X_{44} = 0$. Only $X_{55}$ can be nonzero.
:::

::: solution exr:cdfr-birkhoff
1. The range of $Y_P$ is spanned by $(1, x)$, and $W^{\mathsf T} (1, x) = T x - e = 0$. If $\sum_i \alpha_i (\text{row sum } i) + \sum_j \beta_j (\text{column sum } j) = 0$, the coefficient of the entry $(i, j)$ gives $\alpha_i + \beta_j = 0$ for all $i, j$. So the rows of $T$ have one relation, and $\operatorname{rank} T = 2n - 1$. The column $-e$ of $W^{\mathsf T} = [-e, T]$ is in the range of $T$, since $T \operatorname{vec} I = e$. So $\dim L = 1 + n^2 - (2n - 1) = (n - 1)^2 + 1$.
2. Let $(t, x) \in L$, and let $X$ be the matrix of $x$, whose row and column sums are $t$. Let $J$ be the matrix of ones, and take $s > 0$ so large that $X + s J \ge 0$ and $t + n s > 0$. By the theorem of Birkhoff and von Neumann, $(X + s J)/(t + n s)$ is a convex combination of permutation matrices, so $(t + n s, x + s \operatorname{vec} J)$ lies in the span. The sum of the $n$ cyclic shift matrices is $J$, so $(n, \operatorname{vec} J)$ lies in the span too. Then $(t, x)$ is the first vector minus $s$ times the second.
3. The mean $\bar Y$ of all $Y_P$ lies in the relative interior of their convex hull. By @prop:cdfr-minimal-face the minimal face is that of $\bar Y$, which is $\mathcal{F}_L$ with $L = \operatorname{range} \bar Y$, the span of the vectors $(1, \operatorname{vec} P)$. The matrix $W W^{\mathsf T}$ is positive semidefinite with range $\operatorname{range} W = L^\perp$, so it exposes $\mathcal{F}_L$, as in @exr:cdfr-face-psd3.
:::

::: solution exr:cdfr-lorentz-degree
Hint. If there is no solution in $\operatorname{int} K$, one step gives a proper face $F_1 = K \cap z^\perp$, which is $\{ 0 \}$ or a ray by @ex:cdfr-lorentz-faces. If $F_1$ is a ray and some solution is not $0$, that solution lies in $\operatorname{ri} F_1$. If $0$ is the only solution, then $b = 0$ and $\ker A \cap K = \{ 0 \}$. Then $\operatorname{range} A^*$ meets $\operatorname{int} K^*$: otherwise separate the subspace from the open cone, and get $x \ne 0$ with $A x = 0$ and $x \in K^{**} = K$. A vector $z = A^* y \in \operatorname{int} K^*$ has $K \cap z^\perp = \{ 0 \}$ and $\langle b, y \rangle = 0$, so one step suffices.
:::

::: solution exr:cdfr-roshchina
Hint.

1. Each point of $F$ is a multiple of $(1, 2 q + c)$ with $q \in \operatorname{conv}(\gamma_3 \cup \gamma_4)$. Its last entry is $\frac12$, since $\gamma_3$ and $\gamma_4$ have the third entry $0$. So $\langle u, (1, 2 q + c) \rangle = 1 - 2 \cdot \frac12 = 0$.
2. By part 3 of @lem:cdfr-face-facts, $K \cap \operatorname{span} F = F$. So $(K^* + F^\perp)^* = K \cap \operatorname{span} F = F$, and @prop:cvxs-bidual-cone gives $\operatorname{cl}(K^* + F^\perp) = F^*$. Then $\langle w, (1, 2 \gamma_3(t) + c) \rangle = 2 - 2 \cos t \ge 0$ and $\langle w, (1, 2 \gamma_4(t) + c) \rangle = 2 \sin t \ge 0$.
3. Let $w = h + \lambda u$ with $h \in K^*$. The point $(1, 2 \gamma_1(t) + c)$ lies in $K$, and $h$ takes on it the value $4 (1 - \lambda)(1 - \cos t) - 2 \sin t$. For $0 < t$ small this is negative, since $1 - \cos t \le t^2 / 2$ and $\sin t \ge \frac{2}{\pi} t$ there. This contradicts $h \in K^*$.
:::

::: solution exr:cdfr-chain
Hint. Let $L_k = \operatorname{span}(e_k, \dots, e_n)$, so that $F_{k-1} = \mathcal{F}_{L_k}$ in @exr:cdfr-compute. Show by induction that each step from $\mathcal{F}_{L_k}$ ends in $\mathcal{F}_{L_k}$ or $\mathcal{F}_{L_{k+1}}$. Let $V = [e_k, \dots, e_n]$ and $z = A^* y$ with $V^{\mathsf T} z V \succeq 0$. The corner entry of $V^{\mathsf T} z V$ at $e_n$ is $0$, so its last row is $0$. This row holds the numbers $-y_{j+1}$ for $k \le j \le n - 2$, so $V^{\mathsf T} z V = y_k E_{kk}$ in the indices of $V$. So each step removes at most one index, and $n - 1$ steps are needed to reach $\mathcal{F}_{L_n}$.
:::

::: solution exr:cdfr-sturm-chain
Hint. Let $a_1 = \varepsilon$ and $a_{k+1} = (a_k / d)^{1/2}$, so that $a_{d+1} \ge \varepsilon^{2^{-d}} / d$. Let $X_\varepsilon$ have the diagonal $(a_1, \dots, a_d, 1)$ and the entries $X_{k n} = X_{n k} = a_{k+1}/2$ for $k = 1, \dots, d$, and $0$ elsewhere. All constraints but $X_{11} = 0$ hold, and $X_\varepsilon - \varepsilon E_{11} \in V$. The Schur complement of the corner $1$ is positive definite, since $\sum_{k=1}^{d} a_{k+1}^2 / (4 a_k) = \frac14 < 1$. Each solution has the entries $0$ at $(d, n)$ and $(n, d)$, so $\operatorname{dist}(X_\varepsilon, \mathcal{S}) \ge a_{d+1} / \sqrt 2$. For $d = 2$ this is @ex:cdfr-sturm-exponent, up to constants and the order of the indices.
:::

::: solution exr:cdfr-chordal
Hint. For the direction "only if", let $v_1, \dots, v_k$ with $k \ge 4$ be a cycle without a chord. Give the diagonal $1$, the entry $1$ on the edges $v_i v_{i+1}$ for $i < k$, the entry $-1$ on $v_k v_1$, and $0$ on all other edges. The fully given submatrices are positive semidefinite. In a completion $X = U^{\mathsf T} U$ the unit columns $u_{v_i}$ with inner product $1$ are equal, so $u_{v_1} = u_{v_k}$, which contradicts $\langle u_{v_k}, u_{v_1} \rangle = -1$. For "if", use that a chordal graph that is not complete has a missing edge whose addition keeps the graph chordal and puts the edge into a single maximal clique. Fill this entry by $x = b^{\mathsf T} M^{+} c$ in the block matrix with rows $(a, b^{\mathsf T}, x)$, $(b, M, c)$ and $(x, c^{\mathsf T}, e)$, and use induction on the number of missing edges.
:::

::: solution exr:cdfr-lean-duality
```lean
import Mathlib

open Matrix

variable {m n : Type*} [Fintype m] [Fintype n]

theorem cdfr_gap (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) : (c - Aᵀ *ᵥ y) ⬝ᵥ x = c ⬝ᵥ x - b ⬝ᵥ y := by
  rw [sub_dotProduct, mulVec_transpose, ← dotProduct_mulVec, hx, dotProduct_comm y b]

theorem cdfr_weak_duality (K : Set (n → ℝ)) (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ)
    (y : m → ℝ) (hx : A *ᵥ x = b) (hxK : x ∈ K) (hy : ∀ z ∈ K, 0 ≤ (c - Aᵀ *ᵥ y) ⬝ᵥ z) :
    b ⬝ᵥ y ≤ c ⬝ᵥ x := by
  have h := hy x hxK
  rw [cdfr_gap A b c x y hx] at h
  linarith

theorem cdfr_slackness (A : Matrix m n ℝ) (b : m → ℝ) (c x : n → ℝ) (y : m → ℝ)
    (hx : A *ᵥ x = b) (heq : c ⬝ᵥ x = b ⬝ᵥ y) : (c - Aᵀ *ᵥ y) ⬝ᵥ x = 0 := by
  rw [cdfr_gap A b c x y hx, heq, sub_self]
```
:::
