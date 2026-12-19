---
title: Solutions
---

## Check yourself

::: answer chk:gmr-opening
1. $A_\beta$ is upper triangular with the diagonal $d_1, \dots, d_{100}$, and the eigenvalues of a triangular matrix are its diagonal entries.
2. The norm $\lVert b - A x \rVert$ over $x \in \mathcal{K}_k(A, b)$, from $x_0 = 0$.
3. Symmetry, or more generally normality: the eigenvectors are orthonormal, so $\kappa(X) = 1$.
:::

::: answer chk:gmr-algorithm
1. By @eq:gmr-residual, $b - A x = V_{k + 1} (\beta e_1 - \tilde{H}_k y)$, and $V_{k + 1}$ has orthonormal columns.
2. Then $c_k = 0$ and $\lVert r_k \rVert = \lvert s_k \rvert \lVert r_{k - 1} \rVert = \lVert r_{k - 1} \rVert$: the step makes no progress.
3. Then $\mathcal{K}_k$ is invariant, $A V_k = V_k H_k$ with $H_k$ nonsingular, and $s_k = 0$ (@prop:gmr-breakdown).
:::

::: answer chk:gmr-polynomial
1. $x - x_0 = q(A) r_0$ with $\deg q < k$, so $b - A x = r_0 - A q(A) r_0 = p(A) r_0$ with $p(z) = 1 - z q(z)$.
2. By the maximum principle $\max \lvert p \rvert$ over a disc that contains 0 is at least $\lvert p(0) \rvert = 1$.
3. The constant $L / (2 \pi \varepsilon)$ grows without limit, while $\Gamma$ shrinks to small curves around the eigenvalues.
:::

::: answer chk:gmr-any-curve
1. $A x$ runs over the span of $w_1, \dots, w_k$, so the best $r_k$ is $b$ minus its projection, $\sum_{j > k} g_j w_j$, of norm $f_k$.
2. $b = \sum_j g_j w_j$ with $g_n = f_{n - 1} \ne 0$, so $w_n$ lies in the span of $b, w_1, \dots, w_{n - 1}$.
3. No bound from the eigenvalues only can hold for every matrix. A bound must also use the eigenvectors or the nonnormality.
:::

::: answer chk:gmr-restart
1. Every cycle ends with $x_m = 0$ (@prop:gmr-stagnation), so the next cycle starts from the same point.
2. $c_k = 0$, $H_k$ is singular and FOM has no iterate.
3. In the Euclidean inner product $A^{\mathsf T} = q(A)$ forces $A$ to be normal. So for a nonnormal matrix no method that minimizes the Euclidean norm of the error has a recurrence with $s + 2$ terms, unless $d(A) \le s + 2$.
:::

::: answer chk:gmr-minres
1. $H_k = V_k^{\mathsf T} A V_k$ is symmetric and upper Hessenberg.
2. The Lanczos vectors and the vectors $d_j$ satisfy three-term recurrences, and $x_k = x_{k - 1} + g_k d_k$.
3. The polynomial must equal 1 at 0 and be small on both sides of 0. By $x \mapsto x^2$ this costs as much as the condition number $\kappa^2$.
:::

::: answer chk:gmr-bicg
1. $w_i^{\mathsf T} A v_j = (A^{\mathsf T} w_i)^{\mathsf T} v_j$, and $A^{\mathsf T} w_i$ lies in the span of $w_1, \dots, w_{i + 1}$, which is biorthogonal to $v_j$ for $i + 1 < j$.
2. $\tilde{r}_k^{\mathsf T} r_k = 0$, a breakdown of the biorthogonalization, and $\tilde{p}_k^{\mathsf T} A p_k = 0$, where $T_{k + 1}$ is singular and the Galerkin iterate $x_{k + 1}$ does not exist.
3. Its residual $\psi_k(A) \varphi_k(A) r_0$ uses only $A$. The coefficients come from inner products with the fixed vector $\hat{r}$.
:::

## Exercises

::: solution exr:gmr-2x2
1. $v_1 = b$, $A v_1 = (2, 1)^{\mathsf T}$, $h_{11} = 1$, $A v_1 - v_1 = (2, 0)^{\mathsf T}$, $h_{21} = 2$, $v_2 = e_1$. So $\tilde{H}_1 = (1, 2)^{\mathsf T}$.
2. $c_1 = 1 / \sqrt{5}$, $s_1 = 2 / \sqrt{5}$, $\lVert r_1 \rVert = 2 / \sqrt{5} \approx 0.894$. $R_1 = \sqrt{5}$ and $g_1 = 1 / \sqrt{5}$, so $y = 1/5$ and $x_1 = (0, 1/5)^{\mathsf T}$. Then $r_1 = (-2/5, 4/5)^{\mathsf T}$, of norm $2 / \sqrt{5}$.
3. $p_1(z) = 1 - z / 5$ and $p_1(1) = 0.8$. But $b$ is not an eigenvector: $p_1(A) = \begin{pmatrix} 0.8 & -0.4 \\ 0 & 0.8 \end{pmatrix}$, and the entry $-0.4$ comes from the nonnormal part.
:::

::: solution exr:gmr-rotation-update
1. A rotation on two entries costs 4 multiplications and 2 additions, so $G_1, \dots, G_{k - 1}$ cost $6 (k - 1)$ flops. $G_k$ needs $\rho^2 + h_{k + 1, k}^2$, a square root and two divisions, and $g_k$, $\gamma_{k + 1}$ cost 2 more.
2. $\lVert r_k \rVert = \lvert s_k \rvert \lVert r_{k - 1} \rVert$ and $c_k^2 + s_k^2 = 1$, so $c_k = 0$ exactly when $\lvert s_k \rvert = 1$.
3. At $k = 1$ there is no earlier rotation, so $\rho = h_{11}$ and $s_1 = h_{21} / (h_{11}^2 + h_{21}^2)^{1/2}$. Use @eq:gmr-sines.
:::

::: solution exr:gmr-shift
1. $v_j = e_j$, and $\tilde{H}_k$ has ones at the places $(j + 1, j)$ and zeros elsewhere for $k \le 3$. At $k = 4$, $S e_4 = e_1$ gives $h_{14} = 1$ and $h_{54} = 0$, so $H_4 = S$.
2. For $k \le 3$ the entry $\rho$ is 0, so $c_k = 0$, $s_k = 1$, and $\gamma_k = (-1)^{k - 1}$. At $k = 4$ the rotated column has $\rho = -1$ in row 4 and 0 in row 5, so $c_4 = -1$, $s_4 = 0$ and $\gamma_5 = 0$.
3. The eigenvalues are $1, i, -1, -i$. Since $S^4 = I$, the residual polynomial of step 4 is $1 - z^4$.
:::

::: solution exr:gmr-disc
1. With $p(z) = (1 - z / c)^k$, $\lvert p(\lambda_i) \rvert = (\lvert c - \lambda_i \rvert / \lvert c \rvert)^k \le (\rho / \lvert c \rvert)^k$. Use @eq:gmr-eigbound. If $c$ is not real, take $\operatorname{Re} p$, the polynomial with the real parts of the coefficients of $p$. It lies in $\mathcal{P}_k^0$, and since $A$ and $r_0$ are real, $(\operatorname{Re} p)(A) r_0 = \operatorname{Re} \bigl( p(A) r_0 \bigr)$, whose norm is at most $\lVert p(A) r_0 \rVert$.
2. Let $u(z) = p(z) \bigl( \rho / (z - c) \bigr)^k$. Since $\deg p \le k$, $u$ is analytic for $\lvert z - c \rvert > \rho$ and bounded at infinity, and $\lvert u \rvert = \lvert p \rvert$ on the circle. The point 0 lies outside the disc, so by the maximum principle $(\rho / \lvert c \rvert)^k = \lvert u(0) \rvert \le \max_{\lvert z - c \rvert = \rho} \lvert p(z) \rvert$.
:::

::: solution exr:gmr-fom-singular
1. $v_1 = e_1$ and $A e_1 = e_2$, so $h_{11} = 0$ and $H_1 = (0)$. $A \mathcal{K}_1$ is spanned by $e_2$, which is orthogonal to $b$, so $\lVert r_1 \rVert = 1$. Then $r_2 = 0$, since $A$ is nonsingular of order 2.
2. $G_1, \dots, G_{k - 1}$ act on rows 1 to $k$ only, so they reduce $H_k$ to an upper triangular matrix with diagonal $r_{11}, \dots, r_{k - 1, k - 1}, \rho$. Here $r_{jj} = (\rho_j^2 + h_{j + 1, j}^2)^{1/2} \ne 0$ for $j < k$. So $H_k$ is singular exactly when $\rho = 0$, that is, when $c_k = 0$. In @eq:gmr-fom this is the case $\lVert r_k^{\mathrm{G}} \rVert = \lVert r_{k - 1}^{\mathrm{G}} \rVert$, where FOM has no iterate.
:::

::: solution exr:gmr-minres-gmres
$H_k = V_k^{\mathsf T} A V_k$ is symmetric and Hessenberg, so $h_{ik} = 0$ for $i < k - 1$, and the Arnoldi step $h_{k + 1, k} v_{k + 1} = A v_k - h_{kk} v_k - h_{k - 1, k} v_{k - 1}$ is the Lanczos step with $\alpha_k = h_{kk}$ and $\beta_{k - 1} = h_{k - 1, k}$. By induction both give the same $V_{k + 1}$, so $\tilde{H}_k = \tilde{T}_k$. The least squares problems are equal, so the iterates are equal. Column $j$ of $D_k R_k = V_k$ is @eq:gmr-minres-d, since column $j$ of $R_k$ has nonzeros only in rows $j - 2$, $j - 1$, $j$. Then $x_k = x_0 + V_k R_k^{-1} g = x_0 + D_k g$.
:::

::: solution exr:gmr-bicg-bump
1. $r_0 = p_0 = (1, 1)^{\mathsf T}$, $A p_0 = (1, -2)^{\mathsf T}$, $\alpha_0 = 2 / (-1) = -2$. So $x_1 = (-2, -2)^{\mathsf T}$ and $r_1 = (3, -3)^{\mathsf T}$, with $\lVert r_1 \rVert = 3 \sqrt{2} = 3 \lVert r_0 \rVert$. Since $A$ is symmetric, $\tilde{r}_1 = r_1$, so $\beta_0 = 18 / 2 = 9$, $p_1 = (12, 6)^{\mathsf T}$, $A p_1 = (12, -12)^{\mathsf T}$, $\alpha_1 = 18 / 72 = 1/4$ and $r_2 = 0$, $x_2 = (1, -1/2)^{\mathsf T}$.
2. The best $\alpha$ in $b - \alpha A b$ is $b^{\mathsf T} A b / \lVert A b \rVert^2 = -1/5$, which gives $r_1 = (6/5, 3/5)^{\mathsf T}$ of norm $3 / \sqrt{5} \approx 1.34$.
3. $H_1 = r_0^{\mathsf T} A r_0 / \lVert r_0 \rVert^2 = -1/2$, so FOM takes $x_1 = (\lVert r_0 \rVert^2 / r_0^{\mathsf T} A r_0) \, r_0 = -2 r_0$, the BiCG iterate.
:::

::: solution exr:gmr-elman-restart
1. $\lVert r - \alpha A r \rVert^2 = \lVert r \rVert^2 - 2 \alpha \, r^{\mathsf T} A r + \alpha^2 \lVert A r \rVert^2$ is smallest at $\alpha = r^{\mathsf T} A r / \lVert A r \rVert^2$, with the value stated.
2. In a cycle started at $x_s$, let $x$ be the iterate after $j - 1$ steps. Then $x \in x_s + \mathcal{K}_{j - 1}$ and $r \in \mathcal{K}_j(A, r_s)$, so $x + \alpha r \in x_s + \mathcal{K}_j$. The first step of a cycle is the case $j = 1$. So each product reduces $\lVert r \rVert^2$ at least by the factor $1 - (r^{\mathsf T} A r)^2 / (\lVert r \rVert^2 \lVert A r \rVert^2) \le 1 - \mu^2 / \lVert A \rVert^2$.
:::

::: solution exr:gmr-qmr-bound
1. $\lVert V \rVert \le \lVert V \rVert_F = \sqrt{k + 1}$.
2. $r_0 = \beta v_1$ and @eq:gmr-two-sided give $r_k = V_{k + 1} (\beta e_1 - \tilde{T}_k y_k)$, so $\lVert r_k \rVert \le \lVert V_{k + 1} \rVert \lVert \beta e_1 - \tilde{T}_k y_k \rVert$.
3. If the columns are orthonormal, $\lVert V_{k + 1} z \rVert = \lVert z \rVert$ for every $z$.
:::

::: solution exr:gmr-chebyshev-interval
1. Take $p(z) = C_k \bigl( (b + a - 2 z) / (b - a) \bigr) / C_k(t_0)$ with $t_0 = (\kappa + 1) / (\kappa - 1)$. On $[a, b]$, $\lvert p \rvert \le 1 / C_k(t_0)$, and $t_0 + \sqrt{t_0^2 - 1} = (\sqrt{\kappa} + 1) / (\sqrt{\kappa} - 1)$, so @eq:bap-chebyshev-outside gives the bound with @eq:gmr-eigbound.
2. The eigenvalues lie in $[0.4, 3.6]$, so $\kappa = 9$ and the rate is $1/2$. With $\kappa(X) \approx 6 \cdot 10^{11}$ the bound $2 \kappa(X) \, 2^{-k}$ falls below 1 only at $k = 41$, after GMRES has ended at $k = 40$.
:::

::: solution exr:gmr-any-curve-2x2
$g = (0, 1)^{\mathsf T}$, $b = e_2$, $w_1 = e_1$. $\chi(z) = z^2 - 3 z + 2$, so $a_0 = 2$ and $a_1 = -3$. Then $A e_2 = e_1$ and $A e_1 = -2 e_2 + 3 e_1$, so $A = \begin{pmatrix} 3 & 1 \\ -2 & 0 \end{pmatrix}$, with trace 3 and determinant 2. $A b = e_1$ is orthogonal to $b$, so $r_1 = b$.
:::

::: solution exr:gmr-pseudo-disc
1. $L = 2 \pi \rho$ and $\max_\Gamma \lvert 1 - z / 2 \rvert^k = (\rho / 2)^k$.
2. The bound is $193 \cdot 0.965^k$: about 66 at $k = 30$, and below 1 first at $k = 148$.
3. The bound uses one family of polynomials and the norm of $p(A)$ from the contour. The minimal polynomial gives $p(A) = 0$, but it is large on $\Gamma$, so the bound cannot see the end at step $n$.
:::

::: hint exr:gmr-two-sided
1. $w_i^{\mathsf T} A v_j = 0$ for $i > j + 1$ since $A v_j$ lies in the span of $v_1, \dots, v_{j + 1}$, and for $j > i + 1$ by the transposed argument. Multiply @eq:gmr-two-sided by $W_k^{\mathsf T}$.
2. Use $V_k^{\mathsf T} A^{\mathsf T} W_k = (W_k^{\mathsf T} A V_k)^{\mathsf T} = T_k^{\mathsf T} \Delta_k$.
3. $w_2$ is orthogonal to $v_1$ and, if $w_2^{\mathsf T} v_2 = 0$, to $v_2$. If $v_2 \ne 0$, then $v_1$ and $v_2$ span $\mathbb{R}^2$, since $v_2 \perp w_1$ while $w_1^{\mathsf T} v_1 \ne 0$.
:::

::: hint exr:gmr-bicgstab-poly
For part 2 show that $\hat{r}^{\mathsf T} \psi_k(A) \varphi_k(A) r_0$ equals $(\omega_1 \cdots \omega_k / \alpha_0 \cdots \alpha_{k - 1}) \, \tilde{r}_k^{\mathsf T} r_k$: by biorthogonality only the leading terms of $\psi_k$ and of the polynomial of $\tilde{r}_k$ count. So the $\alpha$ and $\beta$ of @alg:gmr-bicgstab are those of BiCG. Then $s = \psi_k(A) \varphi_{k + 1}(A) r_0$, $r_{k + 1} = (I - \omega A) s$, and $p_{k + 1} = \psi_{k + 1}(A) (\varphi_{k + 1} + \beta_k \pi_k)(A) r_0$.
:::

::: hint exr:gmr-faber-manteuffel
1. $h_{ij} = \langle A v_j, v_i \rangle = \langle v_j, q(A) v_i \rangle$, and $q(A) v_i \in \mathcal{K}_{i + s}$, which is orthogonal to $v_j$ for $j > i + s$.
2. Liesen and Strakoš [@liesen2013] give a complete proof of this direction.
:::

::: hint exr:gmr-mgs-stable
The proof [@paige2006] uses a result of Björck and Paige: MGS on $B$ is numerically equivalent to Householder QR on $\begin{pmatrix} 0 \\ B \end{pmatrix}$. Paige, Rozložník and Strakoš combine this with a bound on the loss of orthogonality by the smallest singular value of a scaled $[r_0, A V_k]$, which is small only after the least squares residual is small.
:::

::: solution exr:gmr-compute
1. The products to $10^{-6}$ for full GMRES, GMRES(20) and GMRES(10) are 47, 136, 291 for $w = 0$; 75, 129, 104 for $w = 10$; 61, 119, 101 for $w = 50$; and 76, 145, 130 for $w = 200$. A smaller $m$ is sometimes faster.
2. The convection part is skew-symmetric, so $M$ is the 5-point matrix and $\mu = 8 \sin^2 (\pi h / 2) = 0.0205$. $\lVert A \rVert$ is 7.98 for $w \le 50$ and 13.5 for $w = 200$, so Elman's rate is above $0.99999$ in every case and says nothing.
3. $w h / 2 > 1$ for $w = 200$, where $w h / 2 = 3.2$. The off-diagonal entries $-1 + w h / 2$ change sign, $A$ is no longer an M-matrix, and the discrete solution oscillates.
:::

::: solution exr:gmr-lean
```lean
example (z : ℂ) (hz : ‖z - 2‖ ≤ 1) (k : ℕ) : ‖(1 - z / 2) ^ k‖ ≤ (1 / 2 : ℝ) ^ k := by
  have h1 : (1 : ℂ) - z / 2 = (z - 2) / (-2) := by ring
  have h2 : ‖(1 : ℂ) - z / 2‖ ≤ 1 / 2 := by
    rw [h1, Complex.norm_div]
    have h3 : ‖(-2 : ℂ)‖ = 2 := by simp
    rw [h3]
    linarith
  rw [norm_pow]
  exact pow_le_pow_left₀ (norm_nonneg _) h2 k
```
:::
