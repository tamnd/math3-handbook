---
title: Solutions
---

## Check yourself

::: answer chk:stbz-opening
1. Here $(s + 2)^4 = s^4 + 8 s^3 + 24 s^2 + 32 s + 16$. With $\lambda^2 = 9.81$ this gives $k_1 = 16 / 9.81 = 1600/981 \approx 1.6310$, $k_2 = 3200/981 \approx 3.2620$, $k_3 = 24 + k_1 + 9.81 = 3476761/98100 \approx 35.4410$ and $k_4 = 8 + k_2 = 11048/981 \approx 11.2620$.
2. With $k_1 = k_2 = 0$, @eq:stbz-cart-poly becomes $s^4 + k_4 s^3 + (k_3 - \lambda^2) s^2$. It has the double root $0$, so $A + bK$ is not Hurwitz.
:::

::: answer chk:stbz-ackermann
1. By hand, $s^2 - k_2 s - k_1 = s^2 + 2 s + 2$ gives $K = (-2, -2)$. By the formula, $\mathcal{C}(A, b)$ has the rows $(0, 1)$ and $(1, 0)$, so $e_2^{\mathsf T} \mathcal{C}(A, b)^{-1} = (1, 0)$. Also $p(A) = A^2 + 2A + 2I$ has the rows $(2, 2)$ and $(0, 2)$, so $K = -(2, 2)$.
2. $3 + 2K = -5$, so $K = -4$.
3. The proof uses only the controller form and the theorem of Cayley and Hamilton. Neither uses the roots of $p$, so they may lie anywhere and repeat.
:::

::: answer chk:stbz-pole-placement
1. $F = \begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$ works: $I + F$ has the rows $(1, 0)$ and $(1, 1)$, so $[e_1, (I + F) e_1]$ has the columns $(1, 0)$ and $(1, 1)$ and the determinant $1$.
2. The root $-1$ is not controllable and stays. The polynomials are those with $p(-1) = 0$, that is $(s + 1)(s - c)$ with $c$ real.
3. The matrix $A + BK$ is real, so its characteristic polynomial has real coefficients.
:::

::: answer chk:stbz-stabilizable
1. No. The eigenvalues are $0$ and $1$, and at $\lambda = 1$ the matrix $[\lambda I - A, b]$ has the rows $(1, -1, 1)$ and $(0, 0, 0)$, so its rank is $1 < 2$.
2. $K = -(6 / T^2, 4 / T) = -(\tfrac32, 2)$, and $\det(sI - A - bK) = s^2 + 2 s + \tfrac32$.
3. Here $x_1' = x_1 + c e^{-t}$ gives $x_1(t) = (x_1^0 + c/2) e^t - (c/2) e^{-t}$, so $c = -2 x_1^0$. Then $x_1(t) = x_1^0 e^{-t}$ and $u(t) = -2 x_1(t)$, while $x_2(t) = x_2^0 e^{-t} \to 0$ for every control. So the law $u = Kx$ with $K = (-2, 0)$ gives this control for every start.
:::

::: answer chk:stbz-observer
1. $A - LC$ has the rows $(-l_1, 1)$ and $(-l_2, 0)$ and the polynomial $s^2 + l_1 s + l_2 = (s + 3)^2$, so $L = (6, 9)$.
2. The error $e = x - \hat x$ solves $e' = (A - LC) e$ with $e(0) = 0$, so $e = 0$ by uniqueness. Then $\hat x = x$ and $u = K \hat x = K x$.
3. If $Cx(t) = 0$ for all $t$ and $z(0) = 0$, then $z = 0$ solves $z' = GCx + Fz$, and the controller gives $u = Hz + JCx = 0$. So the free motion $x$ is part of a solution of the closed loop. From another $z(0)$ the controller would act, and $x$ would change.
:::

::: answer chk:stbz-static
1. $G(x) = -\tfrac12 x^2 - \tfrac14 x^4$, so $E = \tfrac12 v^2 + \tfrac12 x^2 + \tfrac14 x^4$.
2. For a cubic $s^3 + a_1 s^2 + a_2 s + a_3$ the conditions are $a_1, a_2, a_3 > 0$ and $a_1 a_2 > a_3$. Here $a_3 = -j > 0$ and $2 > -j$, so $S = (-2, 0)$.
3. Otherwise $v' = g(0) \ne 0$ at the origin, so the origin is not an equilibrium.
:::

::: answer chk:stbz-nonlinear
1. The linear part is $\theta'' = \theta - u$, so $\theta'' + k_2 \theta' + (k_1 - 1) \theta = 0$. The polynomial $s^2 + k_2 s + k_1 - 1 = (s + 2)^2$ gives $u = 5 \theta + 4 \theta'$.
2. The linear part is $A = 1$, $B = 0$. At $\lambda = 1$ the matrix $[\lambda - A, B] = [0, 0]$ has rank $0 < 1$, so part 2 of @thm:stbz-linearization applies.
3. Now $x' = -3x - z + d$ and $z' = x - r$, so $x^* = r$ and $z^* = d - 3r$. The matrix with the rows $(-3, -1)$ and $(1, 0)$ has the polynomial $s^2 + 3 s + 1$, which is Hurwitz.
:::

::: answer chk:stbz-lmi
1. $F = A + BK$ has the rows $(0, 1)$ and $(-1, -2)$. Put $P = \begin{bmatrix} p & q \\ q & r \end{bmatrix}$. The entries of $FP + PF^{\mathsf T} = -I$ give $2q = -1$, $r - p - 2q = 0$ and $-2q - 4r = -1$. So $P = \begin{bmatrix} \tfrac32 & -\tfrac12 \\ -\tfrac12 & \tfrac12 \end{bmatrix}$ and $Y = KP = (-\tfrac12, -\tfrac12)$.
2. Yes. The polynomial $s^2 - k_2 s - k_1$ is Hurwitz if and only if $k_1 < 0$ and $k_2 < 0$, and this quadrant is convex.
3. The matrix of the inequality is affine in $\beta_M$. A matrix on the segment is a convex combination of the two end matrices, and a convex combination of negative definite matrices is negative definite.
:::

## Exercises

::: solution exr:stbz-double-gains
$s^2 - k_2 s - k_1 = s^2 + 2 s + 2$ gives $K = (-2, -2)$. Then $x_1'' + 2 x_1' + 2 x_1 = 0$ with $x_1(0) = 1$ and $x_1'(0) = 0$, so $x_1 = e^{-t} (\cos t + \sin t)$, $x_2 = -2 e^{-t} \sin t$ and $u = x_2' = -2 e^{-t} (\cos t - \sin t)$.

Here $u' = 4 e^{-t} \cos t \ge 0$ on $[0, \pi/2]$, so $u$ rises from $u(0) = -2$ to $u(\pi/2) = 2 e^{-\pi/2}$, and $|u| \le 2$ there. For $t \ge \pi/2$ we have $|u| \le 2 \sqrt 2 \, e^{-\pi/2} < 0.6$. So the largest value of $|u|$ is $2$, at $t = 0$.
:::

::: solution exr:stbz-observer-double
$s^2 + l_1 s + l_2 = s^2 + 4 s + 8$ gives $L = (4, 8)$. The error solves $e_1' = -4 e_1 + e_2$ and $e_2' = -8 e_1$, so $e_1'' + 4 e_1' + 8 e_1 = 0$ with $e_1(0) = 1$ and $e_1'(0) = -4$. Hence $e_1 = e^{-2t} (\cos 2t - \sin 2t)$ and $e_2 = e_1' + 4 e_1 = -4 e^{-2t} \sin 2t$.
:::

::: solution exr:stbz-which-stabilizable
At $\lambda = 2$, $[\lambda I - A, b_1]$ has the rows $(1, 0, 0, 1)$, $(0, 0, 0, 0)$ and $(0, 0, 3, 1)$, of rank $2$. So $(A, b_1)$ is not stabilizable by @thm:stbz-stabilizable. For $b_2$ the rank is $3$ at $\lambda = 1$ and $\lambda = 2$, and it fails only at $\lambda = -1$. So $(A, b_2)$ is stabilizable, and the root $-1$ is fixed.

Take $K = (k_1, k_2, 0)$. The upper block has the polynomial $s^2 - (3 + k_1 + k_2) s + 2 + 2 k_1 + k_2$. For $(s + 1)(s + 2)$ we need $k_1 + k_2 = -6$ and $2 k_1 + k_2 = 0$, so $K = (6, -12, 0)$. Then $\det(sI - A - b_2 K) = (s + 1)^2 (s + 2)$.
:::

::: solution exr:stbz-free-mode
For each control, $x_1(t) = x_1(0) e^t$, so $|x(t)| \ge |x_1(0)| e^t \to \infty$. The control does not enter the equation of $x_1$. If $x_1(0) = 0$, then $x_1 = 0$, and $u = 0$ gives $x_2(t) = x_2(0) e^{-t} \to 0$. So the control can bring exactly the starts with $x_1(0) = 0$ to $0$.
:::

::: solution exr:stbz-ackermann-three
The columns of $\mathcal{C}(A, b)$ are $e_3$, $(0, 1, 1)$ and $(1, 2, 1)$. The row $w$ with $w \, \mathcal{C}(A, b) = e_3^{\mathsf T}$ is $w = (1, 0, 0)$. With $N = A - I$ we have $N^3 = 0$, so $(A + I)^3 = (2I + N)^3 = 8I + 12 N + 6 N^2$, with the rows $(8, 12, 6)$, $(0, 8, 12)$ and $(0, 0, 8)$. So $K = -w (A + I)^3 = (-8, -12, -6)$.

Check: $A + bK$ has the last row $(-8, -12, -5)$, and
$$ \det(sI - A - bK) = (s - 1) \big( (s - 1)(s + 5) + 12 \big) + 8 = (s - 1)(s^2 + 4 s + 7) + 8 , $$
and this is $s^3 + 3 s^2 + 3 s + 1 = (s + 1)^3$.
:::

::: solution exr:stbz-many-gains
Here $A + BK = K$, and $\det(sI - K) = s^2 - (\operatorname{tr} K) s + \det K$. Write $K = \begin{bmatrix} a & b \\ c & -2 - a \end{bmatrix}$. Then $\det K = 1$ means $(a + 1)^2 + bc = 0$. This is a surface in the three numbers $a$, $b$, $c$, so there are infinitely many gains.

Both matrices have $a = -1$ and $bc = 0$. The matrix $-I$ is similar only to itself, and the second matrix differs from $-I$. So the two closed loops are not similar, although they have the same polynomial.
:::

::: solution exr:stbz-fixed-eigenvalues
We have
$$ [\lambda I - A - BK, B] = [\lambda I - A, B] \begin{bmatrix} I & 0 \\ -K & I \end{bmatrix} , $$
and the right factor is invertible. So the ranks agree. By the first sentence of @thm:ctrb-hautus, the uncontrollable eigenvalues are the $\lambda$ at which this rank is less than $n$. So they are the same for both pairs.
:::

::: solution exr:stbz-double-root
@thm:stbz-ackermann holds for each real monic $p$, so $\det(sI - F) = p$ for $F = A + bK$. By @exr:stbz-fixed-eigenvalues the pair $(F, b)$ is controllable, so $F$ is similar to the companion matrix $A_c$ of $p$ by @thm:ctrb-companion. Delete the first column and the last row of $\mu I - A_c$. What remains is triangular with $-1$ on the diagonal, so $\operatorname{rank}(\mu I - A_c) = n - 1$. The eigenspace of $\mu$ has dimension $1$, but $\mu$ is a double root. So $F$ is not diagonalizable.
:::

::: solution exr:stbz-heated-room
The closed loop is $x' = (-\tfrac12 + 2 k_1) x + 2 k_2 z + d$ and $z' = x - r$. Its polynomial is $s^2 - (-\tfrac12 + 2 k_1) s - 2 k_2$. For $(s + 1)^2$ we need $k_1 = -\tfrac34$ and $k_2 = -\tfrac12$.

At the equilibrium $x^* = r$. Then $-\tfrac12 r + 2 u^* + d = 0$ gives $u^* = \tfrac14 r - \tfrac12 d$, and $u^* = k_1 r + k_2 z^*$ gives $z^* = d - 2r$. Since the closed loop is Hurwitz, the solution tends to this equilibrium for each $d$.
:::

::: solution exr:stbz-wrong-start
The error $e = x - \hat x$ solves $e' = (A - LC) e$ with $e(0) = (-1, 0)$. In the same way as in @exr:stbz-observer-double, $e_1 = (2t - 1) e^{-2t}$ and $e_2 = 4 t e^{-2t}$. The control is $u = K \hat x = Kx - Ke$, so
$$ x_1'' + 2 x_1' + x_1 = e_1 + 2 e_2 = (10 t - 1) e^{-2t} , \qquad x_1(0) = x_1'(0) = 0 . $$
The trial $(\alpha t + \beta) e^{-2t}$ gives $\alpha = 10$ and $\beta = 19$, and the starts fix the rest:
$$ x_1(t) = (10 t + 19) e^{-2t} + (9 t - 19) e^{-t} . $$
The control uses $\hat x$, not $x$, and $u(0) = K \hat x(0) = -1 \ne 0$. So the cart moves until the error dies out. A computation gives the largest $x_1$ as about $0.593$ m.
:::

::: solution exr:stbz-broom-force
By @eq:stbz-cart-poly and $(s + a)^4 = s^4 + 4a s^3 + 6a^2 s^2 + 4a^3 s + a^4$ we get $k_1 = a^4 / \lambda^2$, $k_2 = 4 a^3 / \lambda^2$, $k_3 = 6 a^2 + \lambda^2 + a^4 / \lambda^2$ and $k_4 = 4a + 4a^3 / \lambda^2$. A computation with Runge-Kutta steps of length $2 \cdot 10^{-4}$ on $[0, 12]$ gives the largest $|u|$ at $t = 0$ in each case, so it equals $u(0) = 0.1 \, k_3$:

| $a$ | $1$ | $2$ | $3$ | $4$ | $5$ |
| --- | --- | --- | --- | --- | --- |
| $\max \lvert u \rvert$ | $1.5912$ | $3.5441$ | $7.2067$ | $13.1906$ | $22.3520$ |

For large $a$ it grows like $0.1 \, a^4 / \lambda^2$. The largest distance of the cart from $0$ shrinks, from $0.994$ m for $a = 1$ to $0.186$ m for $a = 5$.
:::

::: solution exr:stbz-cubic-input
$\partial f / \partial x = 2x$ and $\partial f / \partial u = 3u^2$ vanish at the origin, so $A = 0$ and $B = 0$. The eigenvalue $0$ has real part $0$, and @thm:stbz-linearization says nothing.

Let $k$ be $C^1$ with $k(0) = 0$. Then there are $\rho \in (0, 1]$ and $c \ge 1$ with $|k(x)| \le c |x|$ for $|x| \le \rho$. So $x' = x^2 + k(x)^3 \ge x^2 - c^3 |x|^3 > 0$ for $0 < |x| < \delta$, with $\delta = \min(\rho, c^{-3})$. Let a solution start at $x_0 \in (0, \delta/2)$. On $[x_0, \delta/2]$ the function $x^2 - c^3 x^3$ has a minimum $m > 0$, so $x(t) \ge x_0 + m t$ while $x(t) \le \delta/2$. So the solution reaches $\delta/2$ for each $x_0 > 0$, and the origin is unstable.

The law $u = -(x^2 + x^3)^{1/3}$ is continuous, and it gives $x' = -x^3$. With $V = x^2$, $\dot V = -2 x^4 < 0$ for $x \ne 0$, so the origin is asymptotically stable by @thm:lyap-asymptotic. The law is not $C^1$ at $0$, since $k(x) / x$ is unbounded there.
:::

::: solution exr:stbz-mean-gain
Take $A = 0$, $B = I$, $K_1 = \begin{bmatrix} -1 & 4 \\ 0 & -1 \end{bmatrix}$ and $K_2 = \begin{bmatrix} -1 & 0 \\ 4 & -1 \end{bmatrix}$. Both are triangular with the double eigenvalue $-1$. Their mean has the rows $(-1, 2)$ and $(2, -1)$ and the eigenvalues $1$ and $-3$.

For one input and $n = 2$ the set of stabilizing gains is convex. For a controllable pair it is the intersection of two open half planes (@sec:stbz-lmi). If $b = 0$, it is empty or the whole plane. Otherwise use the coordinates of @thm:ctrb-decomposition. The controllable block of the closed loop is the number $a_{11} + b_1 \tilde k_1$, and the other root $a_{22}$ is fixed. So the set is a half plane if $a_{22} < 0$, and empty if not.
:::

::: solution exr:stbz-discrete
1. Here $x_k = F^k x_0$ with $F = A + bK$. If $F$ has an eigenvalue $\mu$ with $|\mu| \ge 1$ and an eigenvector $v$, then $F^k v = \mu^k v$ does not tend to $0$. So $F^k \operatorname{Re} v$ or $F^k \operatorname{Im} v$ does not tend to $0$. If all $|\mu| < 1$, write $F = S J S^{-1}$ in Jordan form. The entries of $J^k$ are $\binom{k}{j} \mu^{k-j}$, and these tend to $0$. A $K$ with all eigenvalues in the disc exists by @thm:stbz-pole-placement, whose proof is pure algebra.
2. Then $\chi_F(s) = s^n$, so $F^n = 0$ by the theorem of Cayley and Hamilton, and $x_n = F^n x_0 = 0$.
3. $\mathcal{C}(A, b)$ has the columns $(\tfrac12, 1)$ and $(\tfrac32, 1)$, with the determinant $-1$, and $e_2^{\mathsf T} \mathcal{C}(A, b)^{-1} = (1, -\tfrac12)$. With $p(A) = A^2$, which has the rows $(1, 2)$ and $(0, 1)$, we get $K = -(1, \tfrac32)$. Then $A + bK$ has the rows $(\tfrac12, \tfrac14)$ and $(-1, -\tfrac12)$, and its square is $0$.
:::

::: solution exr:stbz-varying-gain
The matrix $A + B G(t)$ is measurable and bounded on bounded intervals, so each start has exactly one solution on $[0, \infty)$ by @prop:fbck-linear. Since $B = \begin{bmatrix} B_1 \\ 0 \end{bmatrix}$, the lower block of the closed loop is $x_2' = A_{22} x_2$, whatever $G$ is.

Let $\lambda = \sigma + i \omega$ with $\sigma \ge 0$ and $A_{22} v = \lambda v$, $v = v_r + i v_i \ne 0$, with $v$ real if $\omega = 0$. Start at $x(0) = (0, v_r)$ if $v_r \ne 0$. Then $x_2(t) = \operatorname{Re}(e^{\lambda t} v) = e^{\sigma t} (\cos(\omega t) \, v_r - \sin(\omega t) \, v_i)$. If $\omega = 0$, $|x_2(t)| = e^{\sigma t} |v| \ge |v|$. If $\omega \ne 0$, then $v_r$ and $v_i$ are linearly independent, since a non-real $\lambda$ has no real eigenvector. The continuous function $\theta \mapsto |\cos \theta \, v_r - \sin \theta \, v_i|$ is then positive on $[0, 2\pi]$, so it has a minimum $m > 0$, and $|x_2(t)| \ge m$. So $x(t) \not\to 0$.
:::

::: solution exr:stbz-reduced-observer
1. Choose $N \in \mathbb{R}^{(n-p) \times n}$ such that $T = \begin{bmatrix} C \\ N \end{bmatrix}$ is invertible, and put $(y, w) = Tx$. Then $Cx = y$, and the blocks of $TAT^{-1}$ and $TB$ give the two equations.
2. Let $A_{22} v = \lambda v$ and $A_{12} v = 0$ with $v \ne 0$. Then $(0, v)$ is an eigenvector of $TAT^{-1}$ with output $0$. By @prop:obsv-hautus this contradicts the observability of $(CT^{-1}, TAT^{-1})$, which holds since $T$ only changes coordinates. So $(A_{12}, A_{22})$ is observable, and $M$ exists by @prop:stbz-observer.
3. Put $\varepsilon = w - \hat w$ and use $z = \hat w - M y = w - \varepsilon - M y$. Then
$$ \varepsilon' = (A_{22} - M A_{12}) \varepsilon + \big( A_{21} - M A_{11} + (A_{22} - M A_{12}) M - F \big) y . $$
So $F = A_{21} - M A_{11} + (A_{22} - M A_{12}) M$ gives $\varepsilon' = (A_{22} - M A_{12}) \varepsilon$, and $\varepsilon \to 0$.
4. Here $y = x_1$, $w = x_2$, $A_{11} = A_{21} = A_{22} = 0$, $A_{12} = 1$, $B_1 = 0$ and $B_2 = 1$. With $M = m > 0$ the observer is $z' = -m z - m^2 y + u$ and $\hat x_2 = z + m y$, and $\varepsilon' = -m \varepsilon$.
:::

::: solution exr:stbz-lean-double
Here $A + bK$ has the rows $(0, 1)$ and $(k_1, k_2)$, so $\det(sI - A - bK) = s (s - k_2) - k_1 = s^2 - k_2 s - k_1$. The proof first computes the matrix $A + bK$ entry by entry. Then it expands the determinant of $sI - (A + bK)$ by the rule for $2 \times 2$ matrices. Lean with Mathlib accepts this proof.

```lean
import Mathlib

open Matrix Polynomial

/-- The double integrator `x₁' = x₂`, `x₂' = u` with the law `u = k₁ x₁ + k₂ x₂`:
the closed loop `A + b K` has the characteristic polynomial `X² - k₂ X - k₁`. -/
theorem double_integrator_charpoly (k₁ k₂ : ℝ) :
    ((!![0, 1; 0, 0] : Matrix (Fin 2) (Fin 2) ℝ)
      + (!![0; 1] : Matrix (Fin 2) (Fin 1) ℝ) * !![k₁, k₂]).charpoly
      = X ^ 2 - C k₂ * X - C k₁ := by
  have h : (!![0, 1; 0, 0] : Matrix (Fin 2) (Fin 2) ℝ)
      + (!![0; 1] : Matrix (Fin 2) (Fin 1) ℝ) * !![k₁, k₂] = !![0, 1; k₁, k₂] := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp
  rw [h, Matrix.charpoly, Matrix.det_fin_two]
  simp
  ring
```
:::
