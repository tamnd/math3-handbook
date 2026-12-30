---
title: Solutions
---

## Check yourself

::: answer chk:ctrb-opening
1. The difference $\delta = \theta_1 - \theta_2$ and its rate, that is $x_1 - x_3$ and $x_2 - x_4$. They obey $\delta'' = (g/\ell) \delta$ for each control.
2. $g^2 (\ell_1 - \ell_2)^2 / (\ell_1^4 \ell_2^4) = 96.2361 \cdot 1 / (16 \cdot 81) = 0.07425625$, in SI units.
3. Three distinct lengths. Two equal lengths give a difference that the control cannot touch.
:::

::: answer chk:ctrb-gramian
1. $e^{As} B = 1$, so $W_T = T$, $u^* = 1/T$, and the energy is $1/T$.
2. With $U = \mathbb{R}^m$ the controls form a vector space, and by @eq:ctrb-solution with $x^0 = 0$ the endpoint $\int_0^T e^{A(T-s)} B u(s) \, ds$ is linear in $u$. The image of a linear map is a subspace.
3. $u^* = 6(2t - T)/T^3$ changes its sign at $t = T/2$. There $x_1 = 1 + \int_0^{T/2} (T/2 - s) u^*(s) \, ds = 1 - \tfrac12 = \tfrac12$.
:::

::: answer chk:ctrb-kalman
1. For the rotation, $A e_1 = (0, -1)^{\mathsf T}$, and the rank is $2$. For $A = I_2$, $A e_1 = e_1$, and the rank is $1$.
2. $R_1(x^0) = e^{A} x^0 + R_1(0)$, and $R_1(0)$ is the plane $x_1 = x_3$. Since $(x_1 - x_3)' = -(x_1 - x_3)$, the reachable set is the plane $x_1 - x_3 = e^{-1}$.
3. $A = \operatorname{diag}(1, 0)$ and $B = e_1$. Then $A^2 = A \ne 0$, and $u_0 = -(x_0)_1$ gives $x_1 = 0$; then $u_1 = 0$ keeps it there. The rank of $[e_1, A e_1] = [e_1, e_1]$ is $1$.
:::

::: answer chk:ctrb-decomposition
1. The pair is already in the form @eq:ctrb-decomposition with $A_{11} = 1$, $A_{12} = 0$, $A_{22} = 2$ and $B_1 = 1$. The control misses the mode $x_2(t) = e^{2t} x_2(0)$.
2. The only eigenvalue is $\lambda = 0$, and $[-A, e_1] = \begin{bmatrix} 0 & -1 & 1 \\ 0 & 0 & 0 \end{bmatrix}$ has rank $1$. The row $q = e_2^{\mathsf T}$ has $qA = 0$ and $q e_1 = 0$.
3. With $K = (k_1, k_2)$ the matrix $A + bK$ has the characteristic polynomial $s^2 - k_2 s - k_1$. So $K = (-1, -2)$. The new pair is controllable by @prop:ctrb-generic.
:::

::: answer chk:ctrb-single-input
1. $\chi_A(s) = s^2 + 3s + 2$, so $A_c = \begin{bmatrix} 0 & 1 \\ -2 & -3 \end{bmatrix}$ and $z_1'' + 3 z_1' + 2 z_1 = u$. Here $v_2 = (1, 1)^{\mathsf T}$, $v_1 = Ab + 3b = (2, 1)^{\mathsf T}$, and $AS = S A_c$ for $S = [v_1, v_2]$.
2. Exactly when $\lambda_1 \ne \lambda_2$. For $\lambda_1 = \lambda_2$ the matrix is $\lambda_1 I$, and $b, Ab$ are parallel.
3. $A_c e_2 = (1, 3)^{\mathsf T}$, so $\mathcal{C}(A_c, e_2) = \begin{bmatrix} 0 & 1 \\ 1 & 3 \end{bmatrix}$ with the inverse $\begin{bmatrix} -3 & 1 \\ 1 & 0 \end{bmatrix}$. Then $\begin{bmatrix} 0 & 1 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} -3 & 1 \\ 1 & 0 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ -1 & 1 \end{bmatrix} = S$.
:::

::: answer chk:ctrb-time-varying
1. $B_0 = (1, t)^{\mathsf T}$, $B_1 = -B_0' = (0, -1)^{\mathsf T}$ and $B_2 = 0$. The matrix $[B_0(t), B_1(t)]$ has the determinant $-1$, so the system is controllable on $[0, 1]$.
2. $B_0 = t^2$, $B_1 = -2t$ and $B_2 = 2$. At $\bar t = 0$ the first two vanish, so $k = 1$ gives the rank $0$, and the test is only sufficient. With $k = 2$ the rank is $1$.
3. $U$ contains the open ball of radius $\rho = 1$ about $\bar u = 0$, so each $\varepsilon$ with $0 < \varepsilon \le 1$ is allowed.
:::

::: answer chk:ctrb-bounded
1. $\mathcal{N}_T = \{ \int_0^T e^{-s} u(s) \, ds \}$ is the interval $[-(1 - e^{-T}), 1 - e^{-T}]$, with the ends from $u = \pm 1$. So $\mathcal{N} = (-1, 1)$.
2. Yes. The pair is controllable and both eigenvalues are $0$.
3. $\mathcal{N} = \{ x : |x_1| < 1 \}$. The first coordinate of a point of $\mathcal{N}_T$ is $\int_0^T e^{-s} u \, ds$, of absolute value at most $1 - e^{-T} < 1$. Conversely, the pair is controllable, so $\mathcal{N}$ is convex, open and nonempty by @lem:ctrb-null-sets. Suppose that $|\hat x_1| < 1$ and $\hat x \notin \mathcal{N}$. By @prop:cvxs-disjoint-separation there is $w \ne 0$ with $w^{\mathsf T} x \le w^{\mathsf T} \hat x$ on $\mathcal{N}$. As in the proof of @thm:ctrb-bounded, the largest value of $w^{\mathsf T} x$ on $\mathcal{N}_T$ is $h_T = \int_0^T |w_1 e^{-s} + w_2 e^{s}| \, ds$. If $w_2 \ne 0$, the integrand is at least $|w_2| e^s - |w_1|$, and $h_T \to \infty$, which is impossible. So $w_2 = 0$, and $h_T = |w_1| (1 - e^{-T}) \to |w_1|$. Then $|w_1| \le w_1 \hat x_1 < |w_1|$, a contradiction.
:::

::: answer chk:ctrb-cost
1. $12/2^3 = 3/2$ for the move. The speed $1$ with the position back at the start costs $4/2 = 2$, since $d = (0, 1)$.
2. $k = 0$, so $c_1 T \le \lambda_{\min}(W_T) \le c_2 T$. Indeed $W_T$ is close to $T B B^{\mathsf T}$ for small $T$.
3. Entry by entry, $(\lambda_i + \lambda_j) W_{ij} + 1 = 0$, so $W = \begin{bmatrix} 1/2 & 1/3 \\ 1/3 & 1/4 \end{bmatrix}$. Its diagonal is positive and $\det W = 1/8 - 1/9 = 1/72 > 0$, so it is positive definite. The pair is controllable by @exr:ctrb-diagonal.
:::

## Exercises

::: solution exr:ctrb-four-ranks
1. $A e_1 = 0$: rank $1$, not controllable.
2. $A e_2 = e_1$: rank $2$, controllable.
3. $Ab = (1, 2)^{\mathsf T}$ and $\det [b, Ab] = 1$: rank $2$, controllable.
4. $Ab = b$: rank $1$, not controllable.
:::

::: solution exr:ctrb-reachable-space
$Ab = (1, 0, 2)^{\mathsf T}$ and $A^2 b = (1, 0, 4)^{\mathsf T}$. All three vectors have $x_2 = 0$, and $b$, $Ab$ are independent. By @thm:ctrb-image, $R_T(0)$ is the plane $x_2 = 0$ for each $T$. The reason: $x_2' = x_2$, and no control enters this equation.
:::

::: solution exr:ctrb-scalar-gramian
$W_T = \int_0^T e^{-2s} \, ds = (1 - e^{-2T})/2$ and $W_\infty = 1/2$. Check: $-\tfrac12 - \tfrac12 + 1 = 0$. From $0$ to $1$, $d = 1$ and the energy is $2/(1 - e^{-2T})$, which falls to $2$. From $1$ to $0$, $d = -e^{-T}$ and the energy is $2/(e^{2T} - 1)$, which goes to $0$: the decay does the work.
:::

::: solution exr:ctrb-diagonal
Use @thm:ctrb-hautus. For $\lambda$ not among the $\lambda_i$, the matrix $\lambda I - A$ is invertible. If $b_i = 0$, row $i$ of $[\lambda_i I - A, b]$ is $0$. If $\lambda_i = \lambda_j$ with $i \ne j$, rows $i$ and $j$ of $[\lambda_i I - A, b]$ are $b_i$ and $b_j$ times the same unit row. In both cases the rank is less than $n$. Conversely, let the $\lambda_k$ be distinct and all $b_k \ne 0$. In $[\lambda_i I - A, b]$, each row $k \ne i$ has the entry $\lambda_i - \lambda_k \ne 0$ in column $k$ and no other entry among the first $n$ columns, and row $i$ is $b_i \ne 0$ in the last column. These $n$ rows are independent.
:::

::: solution exr:ctrb-two-inputs
Over $\mathbb{C}$, $\dim \ker(\lambda I - A) \ge 2$, so $\operatorname{rank}(\lambda I - A) \le n - 2$. Then $\operatorname{rank} [\lambda I - A, B] \le n - 2 + \operatorname{rank} B$. By @thm:ctrb-hautus this rank is $n$, so $\operatorname{rank} B \ge 2$.
:::

::: solution exr:ctrb-double-integrator-cost
$e^{AT}(a, b)^{\mathsf T} = (a + bT, b)^{\mathsf T}$, so $d = -(a + bT, b)^{\mathsf T}$, and with $W_T^{-1}$ from @sec:ctrb-cost
$$ d^{\mathsf T} W_T^{-1} d = \frac{12 (a + bT)^2}{T^3} - \frac{12 (a + bT) b}{T^2} + \frac{4 b^2}{T} . $$
For $(a, b) = (1, 0)$ this is $12/T^3$.
:::

::: solution exr:ctrb-gramian-grows
1. $W_{T'} - W_T = \int_T^{T'} e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} \, ds$ is positive semidefinite.
2. Expand: $2 x^{\mathsf T} y - y^{\mathsf T} P y = x^{\mathsf T} P^{-1} x - (y - P^{-1} x)^{\mathsf T} P (y - P^{-1} x)$. The last term is at least $0$, with equality at $y = P^{-1} x$.
3. For each $y$, $2 x^{\mathsf T} y - y^{\mathsf T} W_T y \ge 2 x^{\mathsf T} y - y^{\mathsf T} W_{T'} y$. Take the maximum over $y$: $x^{\mathsf T} W_T^{-1} x \ge x^{\mathsf T} W_{T'}^{-1} x$. Both proofs say that the least energy from $0$ to $x$ does not grow with $T$.
:::

::: solution exr:ctrb-bbt
Since $x^{\mathsf T} B B^{\mathsf T} x = |B^{\mathsf T} x|^2$, the kernels of $B B^{\mathsf T}$ and $B^{\mathsf T}$ are equal. Both images are the orthogonal complement of this kernel, so $\operatorname{im} B B^{\mathsf T} = \operatorname{im} B$. Then $\operatorname{im} A^j B B^{\mathsf T} = A^j (\operatorname{im} B)$ for each $j$, and $\operatorname{im} \mathcal{C}(A, B B^{\mathsf T}) = \operatorname{im} \mathcal{C}(A, B)$. Apply @thm:ctrb-kalman.
:::

::: solution exr:ctrb-broom-form
$A$ is block diagonal with the blocks $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ and $\begin{bmatrix} 0 & 1 \\ g/\ell & 0 \end{bmatrix}$, and $b = (0, 1, 0, -1/\ell)^{\mathsf T}$. So $\chi_A(s) = s^4 - (g/\ell) s^2$, with $a_1 = 0$, $a_2 = -g/\ell$ and $a_3 = a_4 = 0$. The recursion $v_k = A v_{k+1} + a_{4-k} b$ gives
$$ v_4 = \big( 0, 1, 0, -\tfrac{1}{\ell} \big), \quad v_3 = \big( 1, 0, -\tfrac{1}{\ell}, 0 \big), \quad v_2 = \big( 0, -\tfrac{g}{\ell}, 0, 0 \big), \quad v_1 = \big( -\tfrac{g}{\ell}, 0, 0, 0 \big) , $$
and $A v_1 = 0$, as the proof needs. The equation is $z_1'''' - (g/\ell) z_1'' = u$. From $x = \sum_k z_k v_k$ we get $z_1 = -(\ell/g)(z + \ell\theta)$, a multiple of the place of the top of the broom.
:::

::: solution exr:ctrb-triple-integrator
1. $e^{As} b = (s^2/2, s, 1)^{\mathsf T}$, so
$$ W_T = \begin{bmatrix} T^5/20 & T^4/8 & T^3/6 \\ T^4/8 & T^3/3 & T^2/2 \\ T^3/6 & T^2/2 & T \end{bmatrix} , \qquad \det W_T = \frac{T^9}{8640} . $$
By cofactors, the diagonal of $W_T^{-1}$ is $720/T^5$, $192/T^3$ and $9/T$.
2. The largest eigenvalue of $W_T^{-1}$ is at least $e_1^{\mathsf T} W_T^{-1} e_1 = 720/T^5$ and at most the trace. Its inverse is $\lambda_{\min}(W_T)$.
3. A program gives $\lambda_{\min}(W_T)/T^5 = 0.0011015$, $0.0013854$ and $0.0013889$ for $T = 1, 0.1, 0.01$, close to $1/720 = 0.0013889$. Here $k = 2$, and the exponent is $2k + 1 = 5$.
:::

::: solution exr:ctrb-discrete-steps
$x_1 = A x_0 + b u_0 = (1, u_0)$ and $x_2 = A x_1 + b u_1 = (1 + u_0, u_0 + u_1)$. So $u_0 = -1$ and $u_1 = 1$. In one step $x_1 = (1, u_0) \ne 0$ for each $u_0$.
:::

::: solution exr:ctrb-two-systems
The joint pair has $A = \operatorname{diag}(A_1, A_2)$ and $b = (b_1, b_2)$. A row vector $w = (w_1, w_2)$ fails the test of @thm:ctrb-hautus at $\lambda$ exactly when $w_1 (\lambda I - A_1) = 0$, $w_2 (\lambda I - A_2) = 0$ and $w_1 b_1 + w_2 b_2 = 0$.

If $(A_1, b_1)$ fails the test at $\lambda$ with $w_1$, then $w = (w_1, 0)$ fails it for the joint pair; the same holds for the second pair. If $\lambda$ is an eigenvalue of both, take left eigenvectors $w_1$ and $w_2$. The one equation $\alpha w_1 b_1 + \beta w_2 b_2 = 0$ has a solution $(\alpha, \beta) \ne 0$, and $w = (\alpha w_1, \beta w_2) \ne 0$ fails the test.

Conversely, let both pairs be controllable with no common eigenvalue, and let $w$ fail the test at $\lambda$. If $\lambda$ is not an eigenvalue of $A_2$, then $w_2 = 0$, so $w_1 (\lambda I - A_1) = 0$ and $w_1 b_1 = 0$, and $w_1 = 0$ by the test for the first pair. The case where $\lambda$ is not an eigenvalue of $A_1$ is the same. So $w = 0$.

For the pendulums, $A_i = \begin{bmatrix} 0 & 1 \\ g/\ell_i & 0 \end{bmatrix}$ has the eigenvalues $\pm \sqrt{g/\ell_i}$, and each pair is controllable. So the cart controls both exactly when $\ell_1 \ne \ell_2$.
:::

::: solution exr:ctrb-energy-ball
If a control with $\int |u|^2 \le 1$ steers $0$ to $x$, then @thm:ctrb-energy with $d = x$ gives $x^{\mathsf T} W_T^{-1} x \le \int |u|^2 \le 1$. Conversely, for such an $x$ the control $u^*$ of @eq:ctrb-least-control reaches $x$ with the energy $x^{\mathsf T} W_T^{-1} x \le 1$. The ellipsoid lies in the ball of radius $\lambda_{\max}(W_T)^{1/2}$, so it is bounded and is not $\mathbb{R}^n$.
:::

::: solution exr:ctrb-flat
1. With $A = 0$, $B_{i+1} = -B_i'$, so $B_i = (-1)^i b^{(i)}$, and all vanish at $0$.
2. Here $\Phi = 1$, and the Gramian of @prop:ctrb-interval on $[-1, 1]$ is $\int_0^1 e^{-2/t} \, dt > 0$, so the system is controllable. On $[-1, 0]$ we have $b = 0$, the Gramian is $0$, and $x$ never moves.
3. The converse needs analytic data. An analytic function with all derivatives $0$ at a point is $0$ near that point, and $b$ is not $0$ for $t > 0$. So $b$ is not analytic at $0$.
:::

::: solution exr:ctrb-positive-control
Since $u \ge 0$, $x_2$ never decreases. If $x(T) = 0$, then $x_2 \le 0$ on $[0, T]$, and $x_1(0) = -\int_0^T x_2 \ge 0$. If $x_2(0) = 0$, then $x_2 = 0$ throughout, so $x_1$ is constant and $x(0) = 0$. Let $x_2(0) = -c < 0$. Then $x_2(t) \le -c + t$ and $x_2(t) \le 0$. From $0 = x_2(T) \le -c + T$ we get $T \ge c$, so $x_1(0) = \int_0^T (-x_2) \ge \int_0^c (c - t) \, dt = c^2/2$. Conversely, for $x_1(0) \ge c^2/2$, let $u = 0$ for the time $\tau = (x_1(0) - c^2/2)/c$ and then $u = 1$ for the time $c$. This ends at $0$. @thm:ctrb-bounded needs $U = [-1, 1]^m$; here $0$ is not an interior point of $U$, and $u \mapsto -u$ does not preserve $U$.
:::

::: solution exr:ctrb-polynomial-control
1. Let $V_N$ be the set of the points $\int_0^T e^{A(T-s)} B u(s) \, ds$ for the controls with polynomial entries of degree at most $N$. The $V_N$ are subspaces and grow with $N$, so they become constant, equal to some $V$. Suppose that $V \ne \mathbb{R}^n$, and take $w \ne 0$ orthogonal to $V$. Put $g(s) = B^{\mathsf T} e^{A^{\mathsf T}(T-s)} w$. Then $\int_0^T g \cdot p \, ds = 0$ for each vector $p$ of polynomials. By @thm:weierstrass-approximation there are such $p_j$ with $p_j \to g$ uniformly on $[0, T]$, so $\int_0^T |g|^2 = \lim_j \int_0^T g \cdot p_j = 0$. Then $w^{\mathsf T} W_T w = 0$, and $w = 0$ by @thm:ctrb-kalman, a contradiction. So $V_N = \mathbb{R}^n$ for some $N$, and it contains $x^1 - e^{AT} x^0$.
2. Here $e^{A(2\pi - s)} b = (-\sin s, \cos s)^{\mathsf T}$. For $p = 1$, $s$ and $s^2$ the endpoints $\big( -\int_0^{2\pi} p \sin s \, ds, \int_0^{2\pi} p \cos s \, ds \big)$ are $(0, 0)$, $(2\pi, 0)$ and $(4\pi^2, 4\pi)$. Degree $1$ gives only the line $x_2 = 0$, and degree $2$ gives the plane.
:::

::: solution exr:ctrb-lean-rank
Since $(S^{-1} A S)(S^{-1} B) = S^{-1} A B$, the new matrix is $[S^{-1} B, S^{-1} AB] = S^{-1} [B, AB]$, and an invertible factor does not change the rank. Lean with Mathlib accepts this proof.

```lean
import Mathlib

open Matrix

/-- After the change of coordinates `x = S z`, the pair `(A, B)` becomes `(S⁻¹ A S, S⁻¹ B)`.
The matrix `[B, AB]` of the new pair has the same rank as that of the old pair. -/
theorem rank_ctrb_two_coords {n m : ℕ} (A S : Matrix (Fin n) (Fin n) ℝ)
    (B : Matrix (Fin n) (Fin m) ℝ) (hS : IsUnit S.det) :
    (fromCols (S⁻¹ * B) ((S⁻¹ * A * S) * (S⁻¹ * B))).rank = (fromCols B (A * B)).rank := by
  have key : fromCols (S⁻¹ * B) ((S⁻¹ * A * S) * (S⁻¹ * B)) = S⁻¹ * fromCols B (A * B) := by
    rw [mul_fromCols]
    congr 1
    rw [Matrix.mul_assoc, Matrix.mul_assoc, ← Matrix.mul_assoc S, mul_nonsing_inv _ hS,
      Matrix.one_mul]
  rw [key]
  exact rank_mul_eq_right_of_isUnit_det _ _ (isUnit_nonsing_inv_det _ hS)
```
:::
