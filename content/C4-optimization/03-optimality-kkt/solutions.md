---
title: Solutions
---

## Check yourself

::: answer chk:kkt-problems
Minimize $-xy$ subject to $x + y - 4 \le 0$, $-x \le 0$ and $-y \le 0$. The feasible set is a closed triangle, so a minimizer exists by @prop:kkt-existence; it is $(2, 2)$. The objective $-xy$ has the Hessian with the rows $(0, -1)$ and $(-1, 0)$, which is indefinite, so the problem is not a convex program. The second problem minimizes $-\log x - \log y$, which is convex on the open quadrant, with an affine constraint. So it is a convex program on that set, with the same minimizer.
:::

::: answer chk:kkt-unconstrained
The gradient $(3x^2 - 3, \ 2y)$ is zero at $(1, 0)$ and $(-1, 0)$. The Hessian is the diagonal matrix with the entries $6x$ and $2$. At $(1, 0)$ the eigenvalues $6$ and $2$ are positive, so this is a strict local minimizer. At $(-1, 0)$ they are $-6$ and $2$, so this is a saddle point. The local minimizer is not global, since $f(x, 0) \to -\infty$ as $x \to -\infty$.
:::

::: answer chk:kkt-convex-set
Clipping $(2, -1, 0)$ to the box gives $(1, 0, 0)$. There $\nabla f = (-2, 2, 0)$. The first coordinate is at its upper bound with $-\partial_1 f = 2 \ge 0$, the second is at its lower bound with $-\partial_2 f = -2 \le 0$, and the third is at its lower bound with $-\partial_3 f = 0 \le 0$. So $-\nabla f \in N_C(x)$, and $(1, 0, 0)$ is the minimizer.
:::

::: answer chk:kkt-theorem
The constraint is $g = 2 - x - y \le 0$. Stationarity reads $(2x, 2y) + \lambda (-1, -1) = 0$. With $\lambda = 0$ the point is $(0, 0)$, which is not feasible. With an active constraint, $x = y = \lambda / 2$ and $x + y = 2$, so $x = y = 1$ and $\lambda = 2 \ge 0$. The minimizer is $(1, 1)$.
:::

::: answer chk:kkt-second-order
Stationarity at $(0, 0)$ reads $(0, 2) + \nu (0, -c) = 0$, so $\nu^* = 2/c$. The Hessian of the Lagrange function is the diagonal matrix with the entries $-2 + 2\nu^* = -2 + 4/c$ and $2$. The tangent space of the constraint is spanned by $(1, 0)$, so the reduced Hessian is $-2 + 4/c$. It is positive for $c < 2$, and the origin is then a strict local minimizer. On the constraint $y = x^2/c$, so $f = x^4/c^2 + (2/c - 1) x^2$. For $c = 2$ this is $x^4/4$, so the origin is still a strict minimizer, though the test is silent. For $c > 2$ it is not a minimizer.
:::

::: answer chk:kkt-convex
Every $x$ with $2 < x < 4$, for example $x = 3$, is a Slater point. At $x^* = 2$, stationarity reads $2 \cdot 2 + \lambda (2 \cdot 2 - 6) = 0$, so $\lambda^* = 2$. Then $x^2 + 1 + 2 (x - 2)(x - 4) = 3x^2 - 12x + 17 = 3 (x - 2)^2 + 5$, with the minimum $5$ at $x = 2$.
:::

::: answer chk:kkt-worked
By the symmetry $(x, y) \mapsto (y, x)$ of the triangle, the nearest point to $(-1, 3)$ is $(0, 1)$, with the multiplier $3$ for $x \ge 0$, $0$ for $y \ge 0$ and $2$ for $x + y \le 1$. For the total power $6$ all three channels are on: $3\nu - 7 = 6$ gives $\nu = \frac{13}{3} > 4$, and the powers are $(\frac{10}{3}, \frac73, \frac13)$.
:::

## Exercises

::: solution exr:kkt-disc-linear
Stationarity reads $(1, 1) + 2 \lambda (x, y) = 0$, so $\lambda \ne 0$, the constraint is active and $x = y = -1/(2\lambda)$. Then $x^2 + y^2 = 1$ gives $x = y = -1/\sqrt2$ and $\lambda = 1/\sqrt2$. The point $(1, 1)/\sqrt2$ would need $\lambda = -1/\sqrt2 < 0$. The disc is compact, so a minimizer exists. LICQ holds at every point, so the minimizer is a KKT point, and it is $-(1, 1)/\sqrt2$.
:::

::: solution exr:kkt-half-disc-active
Write $g_1 = x^2 + y^2 - 1$ and $g_2 = -y$. At $(1, 0)$ both are active, with the gradients $(2, 0)$ and $(0, -1)$. At $(0, 1)$ only $g_1$ is active, with the gradient $(0, 2)$. At $(0, 0)$ only $g_2$ is active, with the gradient $(0, -1)$. In each case the active gradients are linearly independent, so LICQ holds.
:::

::: solution exr:kkt-saddle-line
Yes. On the line $y = 0$, $f = x^2 \ge 0$, so $(0, 0)$ is even a strict global minimizer. The Hessian of $f$ is the diagonal matrix with the entries $2$ and $-2$, which is indefinite. But $\nabla f(0, 0) = 0$ gives $\nu^* = 0$, so $H$ is the Hessian of $f$, and the critical cone is the line $d_2 = 0$. There $d^{\mathsf T} H d = 2 d_1^2 > 0$ for $d \ne 0$, and part 2 of @thm:kkt-second-order applies.
:::

::: solution exr:kkt-triangle
Minimize $\frac12 (x - 2)^2 + \frac12 (y - 1)^2$ with $g_1 = -x$, $g_2 = -y$ and $g_3 = x + y - 1$. Try $(1, 0)$: $g_1$ is inactive, so $\lambda_1 = 0$, and stationarity reads $(-1, -1) + \lambda_2 (0, -1) + \lambda_3 (1, 1) = 0$. So $\lambda_3 = 1$ and $\lambda_2 = 0$. The problem is convex, so $(1, 0)$ is the minimizer. The constraint $y \ge 0$ is active with a zero multiplier: the point is the projection onto the line $x + y = 1$, which happens to land on the corner.
:::

::: solution exr:kkt-water-three
Stationarity is $-1/(\alpha_i + p_i) - \lambda_i + \eta = 0$ with $\eta = 1/\nu = \frac13$. For $i = 1, 2$, $\alpha_i + p_i = 3$ and $\lambda_i = 0$. For $i = 3$, $p_3 = 0$ and $\lambda_3 = \frac13 - \frac14 = \frac1{12} \ge 0$. The powers sum to $3$, and $\lambda_3 p_3 = 0$. The third channel gets power when $\nu > 4$, that is, when the total power exceeds $(4 - 1) + (4 - 2) = 5$.
:::

::: solution exr:kkt-price
The corner is $(x_\varepsilon, 1 + \varepsilon)$ with $x_\varepsilon = \sqrt{5 - (1 + \varepsilon)^2}$. There $(1, 2) = \lambda_1 (2x_\varepsilon, 2 + 2\varepsilon) + \lambda_2 (0, 1)$ gives $\lambda_1 = 1/(2 x_\varepsilon)$ and $\lambda_2 = 2 - (1 + \varepsilon)/x_\varepsilon$, both positive for small $\varepsilon$. So the corner is the minimizer, with the value $f(\varepsilon) = -x_\varepsilon - 2 (1 + \varepsilon)$. Its derivative is $(1 + \varepsilon)/x_\varepsilon - 2$, which is $\frac12 - 2 = -\frac32$ at $\varepsilon = 0$.
:::

::: solution exr:kkt-no-multiplier
The two discs of radius $1$ touch only at the origin, so the feasible set is $\{ (0, 0) \}$ and the origin is the minimizer. No point has both $g_i < 0$, so Slater's condition fails. At the origin, $\nabla g_1 = (-2, 0)$ and $\nabla g_2 = (2, 0)$, and stationarity $(1, 1) + \lambda_1 (-2, 0) + \lambda_2 (2, 0) = 0$ fails in the second coordinate.
:::

::: solution exr:kkt-mfcq-not-licq
The three gradients $(-1, 0)$, $(0, -1)$ and $(-1, -1)$ lie in $\mathbb{R}^2$, so they are dependent, and LICQ fails. The direction $d = (1, 1)$ gives the inner products $-1$, $-1$ and $-2$, so MFCQ holds. On the quadrant $f = x + 2y \ge 0 = f(0, 0)$, so the origin is a minimizer. Stationarity reads $(1, 2) = \lambda_1 (1, 0) + \lambda_2 (0, 1) + \lambda_3 (1, 1)$. Its solutions with $\lambda \ge 0$ are $\lambda = (1 - t, 2 - t, t)$ for $0 \le t \le 1$, a segment of multipliers.
:::

::: solution exr:kkt-entropy
With the multipliers $\eta$ and $\beta$ of the two equations, stationarity reads $\log p_i + 1 + \eta + \beta a_i = 0$, so $p_i = e^{-1 - \eta} e^{-\beta a_i}$, and $\sum_i p_i = 1$ gives $p_i = e^{-\beta a_i} / Z(\beta)$. The mean $m(\beta) = \sum_i a_i p_i$ has the derivative $-\sum_i (a_i - m(\beta))^2 p_i < 0$, since the $a_i$ are not all equal. It tends to $\max a_i$ as $\beta \to -\infty$ and to $\min a_i$ as $\beta \to +\infty$, so $m(\beta) = m$ for exactly one $\beta$. The objective is strictly convex on $p > 0$ and the constraints are affine, so this KKT point is the only minimizer.
:::

::: solution exr:kkt-portfolio-compute
Write $-w_i \le 0$ with the multiplier $\lambda_i$. Without active signs, the formula of @prop:kkt-markowitz gives $w \approx (-0.116, 0.483, 0.634)$, which is not feasible. With $w_1 = 0$ active, $w = (0, 0.25, 0.75)$ and $\lambda_1 \approx 0.108 \ge 0$, so this is the minimizer, with $\sigma \approx 0.320$. With $w_2 = 0$, $w = (0.125, 0, 0.875)$ is feasible but $\lambda_2 \approx -0.112 < 0$. With $w_3 = 0$, $w = (-0.75, 1.75, 0)$ is not feasible. With two or three active signs, four or five constraint rows lie in $\mathbb{R}^3$, so they are dependent and the system is singular for every $r$. A portfolio of one asset cannot have the return $0.13$ anyway.
:::

::: solution exr:kkt-frontier-compute
With short positions the risks lie on the hyperbola $\sigma^2 = (A r^2 - 2Br + C)/D$. With $w \ge 0$ the two frontiers agree on the grid points between $0.0661$ and $0.1223$, the returns where $w_3$ and $w_1$ of @prop:kkt-markowitz change sign. Outside, the frontier with signs lies strictly to the right: it uses assets 1 and 2 below $0.0661$ and assets 2 and 3 above $0.1223$.
:::

::: solution exr:kkt-lean-fermat
```lean
import Mathlib

theorem deriv_zero_of_isLocalMin (f : ℝ → ℝ) (a : ℝ) (h : IsLocalMin f a) :
    deriv f a = 0 :=
  h.deriv_eq_zero
```

If `f` is differentiable at `a`, Mathlib proves the claim by the argument of Fermat's rule. If not, `deriv f a` is $0$ by definition.
:::

::: solution exr:kkt-variational-proof
Let $x_k = x^* + t_k d_k \in S$ with $t_k \to 0$, $t_k > 0$ and $d_k \to d$. Then $x_k \to x^*$, so $f(x_k) \ge f(x^*)$ for large $k$. Differentiability gives $f(x_k) - f(x^*) = t_k \langle \nabla f(x^*), d_k \rangle + o(t_k) \ge 0$. Divide by $t_k$ and let $k \to \infty$ to get $\langle \nabla f(x^*), d \rangle \ge 0$.
:::

::: solution exr:kkt-licq-proof
By LICQ the rows $\nabla g_i(x)$, $i \in \mathcal{A}(x)$, and $\nabla h_j(x)$ have full rank, so $u$ exists. If $d = 0$ there is nothing to prove. Let $\varepsilon > 0$ and $v = d + \varepsilon u$. Then $\langle \nabla h_j(x), v \rangle = 0$, so @lem:lag-tangent-curves gives a $C^1$ curve $\gamma$ with $h(\gamma(t)) = 0$, $\gamma(0) = x$ and $\gamma'(0) = v$; for $p = 0$ take $\gamma(t) = x + tv$. For active $i$, $g_i(\gamma(t)) = t \langle \nabla g_i(x), v \rangle + o(t) \le -\varepsilon t + o(t) < 0$ for small $t > 0$, and the inactive $g_i$ stay negative. So $\gamma(t) \in S$, and $x_k = \gamma(1/k)$ shows $v \in T_S(x)$. Since $T_S(x)$ is closed, $d = \lim_{\varepsilon \to 0} v$ lies in it.
:::

::: solution exr:kkt-second-order-proof
Let $d \in \mathcal{C}(x^*, \lambda^*)$, $d \ne 0$, and let $E$ be the active $i$ with $\langle \nabla g_i(x^*), d \rangle = 0$. By LICQ the gradients of $g_i$, $i \in E$, and of all $h_j$ are independent, and $d$ is orthogonal to them, so @lem:lag-tangent-curves gives the curve $\gamma$. The other active $g_i$ have $\langle \nabla g_i(x^*), d \rangle < 0$, so they are negative on $\gamma(t)$ for small $t > 0$, and so are the inactive ones. So $\gamma(t) \in S$. If $\lambda^*_i > 0$, then $i \in E$ by the definition of the critical cone, so $\lambda^*_i g_i(\gamma(t)) = 0$ for all $i$, and $f(\gamma(t)) = \mathcal{L}(\gamma(t))$. Since $\nabla_x \mathcal{L}(x^*) = 0$, Taylor's formula gives $\mathcal{L}(y) = \mathcal{L}(x^*) + \frac12 (y - x^*)^{\mathsf T} H (y - x^*) + o(\lVert y - x^* \rVert^2)$. With $y = \gamma(t)$ and $(\gamma(t) - x^*)/t \to d$,
$$ 0 \le f(\gamma(t)) - f(x^*) = \tfrac12 t^2 d^{\mathsf T} H d + o(t^2) , $$
so $d^{\mathsf T} H d \ge 0$.
:::

::: solution exr:kkt-slater-equality
The set $\mathcal{G}$ of the triples is convex, since $g$ and $f$ are convex and $Ax - b$ is affine, and it does not meet the points $(0, 0, t)$ with $t < p^*$. By @prop:cvxs-disjoint-separation there is $(\lambda, \nu, \mu) \ne 0$ with $\langle \lambda, u \rangle + \langle \nu, v \rangle + \mu t \ge \mu p^*$ on $\mathcal{G}$. Increasing $u$ and $t$ shows $\lambda \ge 0$ and $\mu \ge 0$. Suppose $\mu = 0$. Then $\langle \lambda, g(x) \rangle + \langle \nu, Ax - b \rangle \ge 0$ for all $x$. At the Slater point this gives $\lambda = 0$. Then the affine function $\langle \nu, Ax - b \rangle$ is nonnegative on $\mathbb{R}^n$, so $A^{\mathsf T} \nu = 0$ and $\nu = 0$ by the independence of the rows, a contradiction. So $\mu > 0$. Divide by $\mu$ to get $f(x) + \langle \lambda, g(x) \rangle + \langle \nu, Ax - b \rangle \ge p^*$ for all $x$, and finish as in step 4 of the proof of @thm:kkt-convex-slater.
:::

::: solution exr:kkt-karush
1. Let $\gamma$ be the curve for $d$. Then $x_k = \gamma(1/k)$ lies in $S$, and $k(x_k - x^*) \to d$, so $d \in T_S(x^*)$. With @prop:kkt-tangent-linearized this gives $\mathcal{F}(x^*) = T_S(x^*)$. Steps 1 to 4 of the proof of @thm:kkt-licq use LICQ only through this equality, except for the uniqueness of the multipliers.
2. At the origin both $g_1 = -y$ and $g_2 = y - x^3$ are active, with the gradients $(0, -1)$ and $(0, 1)$. So $\mathcal{F}(0) = \{ d : d_2 = 0 \}$ contains $(-1, 0)$. A curve with this velocity has $x < 0$ for small $t > 0$, but $x^3 \ge y \ge 0$ on $S$, so $x \ge 0$ there.
:::

::: solution exr:kkt-kuhn-tucker
Minimize $-g(x)$ subject to $-F_k(x) \le 0$ with the multipliers $u_k$ and $-x_i \le 0$ with the multipliers $s_i$. Stationarity reads $-\nabla g(x) - \sum_k u_k \nabla F_k(x) - s = 0$, so $s = -\nabla_x \varphi$. The sign $s \ge 0$ becomes $\nabla_x \varphi \le 0$. Complementary slackness $s_i x_i = 0$ says that each term of $\langle x, \nabla_x \varphi \rangle$ vanishes; each term is $\le 0$, so this is the same as the sum being $0$. Since $\nabla_u \varphi = F(x)$, the remaining conditions are feasibility $F(x) \ge 0$, the sign $u \ge 0$ and complementary slackness $\langle u, F(x) \rangle = 0$, where again each term has one sign.
:::
