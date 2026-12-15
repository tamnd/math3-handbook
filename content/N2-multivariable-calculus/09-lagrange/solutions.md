---
title: Solutions
---

## Check yourself

::: answer chk:lag-curve
1. $f(\cos t, \sin t) = \cos t + \sin t = \sqrt2 \sin(t + \pi/4)$. The largest value is $\sqrt2$, at $t = \pi/4$, the point $(1, 1)/\sqrt2$. The smallest value is $-\sqrt2$, at $t = 5\pi/4$, the point $-(1, 1)/\sqrt2$.
2. $\nabla f = (1, 1)$ and $\nabla g = (2, 0)$. They are not on one line. The tangent direction at $(1, 0)$ is $(0, 1)$, and $\nabla f \cdot (0, 1) = 1 > 0$, so $f$ grows when we move up the circle, counterclockwise.
:::

::: answer chk:lag-theorem
1. The ellipse is compact and $\nabla g = (2x, 8y)$ is zero only at the origin, which is not on it. The equations are $1 = 2\lambda x$ and $2 = 8\lambda y$, so $x = 1/(2\lambda)$ and $y = 1/(4\lambda)$. The constraint gives $1/(4\lambda^2) + 1/(4\lambda^2) = 8$, so $\lambda = \pm\tfrac14$. For $\lambda = \tfrac14$ the point is $(2, 1)$ with $f = 4$; for $\lambda = -\tfrac14$ it is $(-2, -1)$ with $f = -4$. The largest value is 4 and the smallest is $-4$.
2. Now $1/(2\lambda^2) = c$, so $\lambda = 1/\sqrt{2c}$ at the maximum, the point is $(\sqrt{2c}/2, \sqrt{2c}/4)$, and $M(c) = \sqrt{2c}$. Then $M'(c) = 1/\sqrt{2c}$, which is $\tfrac14$ at $c = 8$, the multiplier of part 1.
:::

::: answer chk:lag-several
1. The equations are $(1, 0, 0) = \lambda (2x, 2y, 2z) + \mu (0, 1, 1)$. The last two give $2\lambda y = 2\lambda z = -\mu$. If $\lambda = 0$, the first gives $1 = 0$, so $\lambda \ne 0$ and $y = z$. The plane gives $y = z = \tfrac12$, and the sphere gives $x^2 = \tfrac12$. The largest value of $x$ is $1/\sqrt2$, at $(1/\sqrt2, \tfrac12, \tfrac12)$, and the smallest is $-1/\sqrt2$.
2. The gradients $(2x, 2y, 2z)$ and $(0, 1, 1)$ are dependent only if $x = 0$ and $y = z$. Then the plane gives $y = z = \tfrac12$, and $x^2 + y^2 + z^2 = \tfrac12 \ne 1$. So no such point lies on the circle.
:::

::: answer chk:lag-applications
1. By @prop:lag-am-gm with $n = 3$, $xyz \le \big((x + y + z)/3\big)^3 = 8$, with equality at $(2, 2, 2)$. So the largest value is 8.
2. The matrix is $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$, with the eigenvalues 3 and 1 and the eigenvectors $(1, 1)$ and $(1, -1)$. By @prop:rayleigh-quotient-extremum the largest value is 3, at $\pm(1, 1)/\sqrt2$, and the smallest is 1, at $\pm(1, -1)/\sqrt2$.
:::

::: answer chk:lag-inequality
1. Inside, $\nabla(xy) = (y, x) = \mathbf{0}$ only at the origin, where $f = 0$. It is a saddle point: $f > 0$ on the line $y = x$ and $f < 0$ on the line $y = -x$. On the edge, @ex:lag-circle gives the largest value 1 at $\pm(1, 1)$ and the smallest value $-1$ at $\pm(1, -1)$. These are the extreme values on the disc.
2. At $(1, 1)$ the equations $(1, 1) = \lambda (2, 2)$ give $\lambda = \tfrac12 \ge 0$, as @prop:lag-boundary-sign requires at a maximum. At the minimum points $\lambda = -\tfrac12 \le 0$.
:::

## Exercises

::: solution exr:lag-practice
1. The equations are $2xy = 2\lambda x$ and $x^2 = 2\lambda y$. If $x = 0$, then $y = \pm\sqrt3$ and $f = 0$. If $x \ne 0$, then $y = \lambda$ and $x^2 = 2y^2$, so $3y^2 = 3$ and $y = \pm 1$, $x = \pm\sqrt2$, $f = 2y$. The largest value is 2, at $(\pm\sqrt2, 1)$, and the smallest is $-2$, at $(\pm\sqrt2, -1)$.
2. The equations say $(1, -2, 2) = 2\lambda (x, y, z)$, so the point is a multiple of $(1, -2, 2)$, whose length is 3. The points of the sphere are $\pm(1, -2, 2)$. The largest value is $f(1, -2, 2) = 9$ and the smallest is $-9$.
3. As in @ex:lag-quartic: the largest value is $\sqrt2$, at $(\pm 2^{-1/4}, \pm 2^{-1/4})$, and the smallest is 1, at $(\pm 1, 0)$ and $(0, \pm 1)$.
:::

::: solution exr:lag-ellipse-distance
Minimize and maximize $f = x^2 + y^2$. The set $x^2 + xy + y^2 = 3$ is closed, and it is bounded since $x^2 + xy + y^2 \ge \tfrac12 (x^2 + y^2)$. The gradient $(2x + y, x + 2y)$ is zero only at the origin. The equations $2x = \lambda (2x + y)$ and $2y = \lambda (x + 2y)$ give, after we multiply the first by $y$ and the second by $x$ and subtract, $0 = \lambda (y^2 - x^2)$. Here $\lambda \ne 0$, since otherwise $x = y = 0$. So $y = x$ or $y = -x$. If $y = x$, then $3x^2 = 3$, the points are $\pm(1, 1)$ and the distance is $\sqrt2$. If $y = -x$, then $x^2 = 3$, the points are $\pm(\sqrt3, -\sqrt3)$ and the distance is $\sqrt6$. So the nearest points are $\pm(1, 1)$ and the farthest are $\pm(\sqrt3, -\sqrt3)$.
:::

::: solution exr:lag-can
The area is $A = 2\pi r^2 + 2\pi r h$ and the constraint is $\pi r^2 h = V$, with $r, h > 0$. On the constraint, $A \ge 2\pi r h = 2V/r$ and $A \ge 2\pi r^2$, so $A$ is large when $r$ is small or large. Fix one can with area $A_0$. The cans with $A \le A_0$ have $r$ in a closed interval $[r_0, r_1]$ with $r_0 > 0$, and $h = V/(\pi r^2)$, so they form a compact set, and $A$ has a smallest value there. It is the smallest value of all.

The equations are $4\pi r + 2\pi h = \lambda \cdot 2\pi r h$ and $2\pi r = \lambda \pi r^2$. The second gives $\lambda = 2/r$, and then the first gives $4\pi r + 2\pi h = 4\pi h$, so $h = 2r$.
:::

::: solution exr:lag-two-constraints-practice
The curve is closed and bounded, and the gradients $(1, 1, 1)$ and $(0, 2y, 2z)$ are independent on it, since $y = z = 0$ is not on the cylinder. The equations $(1, 2, 0) = \lambda (1, 1, 1) + \mu (0, 2y, 2z)$ give $\lambda = 1$, $2\mu y = 1$ and $2\mu z = -1$. So $z = -y$, and the cylinder gives $y = \pm\sqrt2$. The plane gives $x = 1 - y - z = 1$. The largest value is $1 + 2\sqrt2$, at $(1, \sqrt2, -\sqrt2)$, and the smallest is $1 - 2\sqrt2$, at $(1, -\sqrt2, \sqrt2)$.
:::

::: solution exr:lag-weighted-am-gm
Fix $s > 0$ and let $P(\mathbf{x}) = x_1^{w_1} \cdots x_n^{w_n}$ on the compact set $T$ of points with $x_i \ge 0$ and $w_1 x_1 + \dots + w_n x_n = s$. It is continuous there, positive at $(s, \dots, s)$, and 0 when some $x_i = 0$. So its largest value is at a point $\mathbf{a}$ with all $a_i > 0$. There $\partial_i P = w_i P / x_i$ and $\nabla g = (w_1, \dots, w_n)$, so $w_i P(\mathbf{a})/a_i = \lambda w_i$ and all $a_i$ are equal to $P(\mathbf{a})/\lambda$. The constraint gives $a_i = s$, and $P(\mathbf{a}) = s^{w_1 + \dots + w_n} = s$. So $P \le s$ on $T$, with equality only at $\mathbf{a}$. Take $s = w_1 x_1 + \dots + w_n x_n$.
:::

::: solution exr:lag-plane-distance
Minimize $f(\mathbf{x}) = \lVert \mathbf{x} - \mathbf{p} \rVert^2$ on the hyperplane. A smallest value exists, as for the parabola in @sec:lag-applications: restrict to the compact set of points of the hyperplane in a closed ball around $\mathbf{p}$ that meets it. The gradient of $g = \mathbf{a} \cdot \mathbf{x}$ is $\mathbf{a} \ne \mathbf{0}$. The equation $2(\mathbf{x} - \mathbf{p}) = \lambda \mathbf{a}$ says $\mathbf{x} = \mathbf{p} + t\mathbf{a}$ with $t = \lambda/2$. The constraint gives $\mathbf{a} \cdot \mathbf{p} + t \lVert \mathbf{a} \rVert^2 = b$, so $t = (b - \mathbf{a} \cdot \mathbf{p}) / \lVert \mathbf{a} \rVert^2$. This is the only candidate, and the distance is $|t| \lVert \mathbf{a} \rVert = |\mathbf{a} \cdot \mathbf{p} - b| / \lVert \mathbf{a} \rVert$. For $\mathbf{p} = \mathbf{0}$ it is $|b| / \lVert \mathbf{a} \rVert$, as in @prop:rn-distance-hyperplane.
:::

::: solution exr:lag-snell
1. The piece above the line has length $a / \cos\theta_1$ and the piece below has length $b / \cos\theta_2$, so $T = a/(v_1 \cos\theta_1) + b/(v_2 \cos\theta_2)$, with $\theta_1, \theta_2$ in $(-\pi/2, \pi/2)$. The path crosses the line at $x = a \tan\theta_1$ and ends at $x = a\tan\theta_1 + b\tan\theta_2$, so the constraint is $a\tan\theta_1 + b\tan\theta_2 = d$.
2. The equations are
$$ \frac{a \sin\theta_1}{v_1 \cos^2\theta_1} = \frac{\lambda a}{\cos^2\theta_1} , \qquad \frac{b \sin\theta_2}{v_2 \cos^2\theta_2} = \frac{\lambda b}{\cos^2\theta_2} , $$
so $\sin\theta_1 / v_1 = \lambda = \sin\theta_2 / v_2$. The gradient of the constraint, $(a/\cos^2\theta_1, b/\cos^2\theta_2)$, is never zero, and $T$ tends to infinity when an angle tends to $\pm\pi/2$, so a least time exists and satisfies these equations.
:::

::: solution exr:lag-entropy
1. $\partial_i H = -\ln p_i - 1$ and $\nabla g = (1, \dots, 1)$. So $-\ln p_i - 1 = \lambda$ for all $i$, all $p_i$ are equal, and $p_i = 1/n$. There $H = -n \cdot \tfrac1n \ln \tfrac1n = \ln n$.
2. The function $t \ln t$ tends to 0 as $t \to 0^+$, so the extended $H$ is continuous on the compact set $T_n$ of points with $p_i \ge 0$ and $\sum p_i = 1$, and it has a largest value there. For $n = 1$ the set is one point and $H = 0 = \ln 1$. Let $n \ge 2$. At a point with $p_j = 0$, $H$ is the entropy of the other $n - 1$ numbers, so by induction $H \le \ln(n - 1) < \ln n$. Since $H(1/n, \dots, 1/n) = \ln n$, the largest value is at a point with all $p_i > 0$, where part 1 applies. So the largest value is $\ln n$.
:::

::: solution exr:lag-multiplier-rate
1. The equations $(1, 1) = 2\lambda (x, y)$ give $x = y$, so $x = y = \sqrt{c/2}$ at the maximum, $M(c) = 2\sqrt{c/2} = \sqrt{2c}$, and $\lambda = 1/(2x) = 1/\sqrt{2c}$. Indeed $M'(c) = 1/\sqrt{2c}$.
2. The equations $(y, x) = \lambda (1, 1)$ give $x = y = c/2$, so $M(c) = c^2/4$ and $\lambda = c/2$. Indeed $M'(c) = c/2$. The maximum exists since $xy$ is continuous on the closed segment $x, y \ge 0$, $x + y = c$, and 0 at its ends.
:::

::: solution exr:lag-disc-practice
Inside, $\nabla f = (2x, 1 - 2y) = \mathbf{0}$ only at $(0, \tfrac12)$, with $f = \tfrac14$. The Hessian is $\begin{pmatrix} 2 & 0 \\ 0 & -2 \end{pmatrix}$, so this is a saddle point. On the circle, $2x = 2\lambda x$ and $1 - 2y = 2\lambda y$.

- If $x = 0$, then $y = \pm 1$. At $(0, 1)$, $f = 0$ and $\lambda = -\tfrac12$. At $(0, -1)$, $f = -2$ and $\lambda = -\tfrac32$.
- If $\lambda = 1$, then $1 - 2y = 2y$, so $y = \tfrac14$ and $x = \pm\sqrt{15}/4$, with $f = \tfrac{15}{16} - \tfrac{1}{16} + \tfrac14 = \tfrac98$.

The largest value is $\tfrac98$, at $(\pm\sqrt{15}/4, \tfrac14)$, with $\lambda = 1 \ge 0$. The smallest value is $-2$, at $(0, -1)$, with $\lambda = -\tfrac32 \le 0$. The point $(0, 1)$ has $\lambda < 0$, so it can only be a candidate for a minimum, and its value 0 is not the smallest.
:::

::: solution exr:lag-second-eigenvalue
1. The set is closed and bounded, so $\lambda_2$ exists. The gradients of $\mathbf{x} \cdot \mathbf{x}$ and $\mathbf{x} \cdot \mathbf{v}_1$ are $2\mathbf{x}$ and $\mathbf{v}_1$. They are dependent only if $\mathbf{x}$ is a multiple of $\mathbf{v}_1$, which is impossible for a unit vector orthogonal to $\mathbf{v}_1$.
2. By @thm:lagrange-several-constraints, $2A\mathbf{u} = 2\mu \mathbf{u} + \nu \mathbf{v}_1$. By @prop:rayleigh-quotient-extremum, $A\mathbf{v}_1 = \lambda_1 \mathbf{v}_1$, so $\mathbf{v}_1 \cdot A\mathbf{u} = A\mathbf{v}_1 \cdot \mathbf{u} = \lambda_1 \mathbf{v}_1 \cdot \mathbf{u} = 0$. Take the dot product of the equation with $\mathbf{v}_1$: $0 = 0 + \nu$. So $A\mathbf{u} = \mu \mathbf{u}$, and $\mu = \mathbf{u} \cdot A\mathbf{u} = \lambda_2$.
3. $Q = 4x^2 + 2xy + 4y^2 + 2z^2$. The largest value on the sphere is $\lambda_1 = 5$, at $\mathbf{v}_1 = (1, 1, 0)/\sqrt2$. On the vectors with $x + y = 0$, write $\mathbf{x} = (t, -t, s)$ with $2t^2 + s^2 = 1$. Then $Q = 6t^2 + 2s^2 = 3(2t^2) + 2s^2 \le 3$, with equality when $s = 0$. So $\lambda_2 = 3$, at $\mathbf{u} = \pm(1, -1, 0)/\sqrt2$, and indeed $A\mathbf{u} = 3\mathbf{u}$.
:::

::: solution exr:lag-degenerate
1. On the curve, $(x - 1)^3 = y^2 \ge 0$, so $x \ge 1$ and $f \ge x^2 \ge 1$. Equality holds only at $(1, 0)$, which lies on the curve.
2. The equations are $2x = 3\lambda (x - 1)^2$ and $2y = -2\lambda y$. The second gives $y = 0$ or $\lambda = -1$. If $y = 0$, the curve gives $x = 1$, and the first equation reads $2 = 0$. If $\lambda = -1$, the first equation is $3x^2 - 4x + 3 = 0$, which has no real root since $16 - 36 < 0$.
3. At $(1, 0)$, $\nabla g = \mathbf{0}$, so $\mu = 0$ and $\lambda = 1$ work. In general: if $\nabla g(\mathbf{a}) = \mathbf{0}$, take $\mu = 0$ and $\lambda = 1$. If not, @thm:lagrange-one-constraint gives $\lambda$ with $\nabla f = \lambda \nabla g$, and $\mu = 1$ works. This form is due to Fritz John (1948), and it is the form in which Mathlib states the theorem.
:::

::: solution exr:lag-lean
First show that `ν ≠ 0`. If `ν = 0`, then `μ ≠ 0`, and the equation becomes `μ • g' = 0`, so `g' = 0`, which is false. Then divide by `ν`: from `ν • f' = -(μ • g')` we get `f' = -(μ / ν) • g'`. This proof was checked with Mathlib:

```lean
import Mathlib.Analysis.Calculus.LagrangeMultipliers

example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E]
    {f g : E → ℝ} {a : E} {f' g' : StrongDual ℝ E}
    (hext : IsLocalExtrOn f {x | g x = g a} a)
    (hg : HasStrictFDerivAt g g' a) (hf : HasStrictFDerivAt f f' a) (hg0 : g' ≠ 0) :
    ∃ c : ℝ, f' = c • g' := by
  obtain ⟨μ, ν, hne, h⟩ := hext.exists_multipliers_of_hasStrictFDerivAt_1d hg hf
  have hν : ν ≠ 0 := by
    rintro rfl
    have hμ : μ ≠ 0 := by
      intro hμ
      exact hne (by simp [hμ])
    rw [zero_smul, add_zero] at h
    exact hg0 ((smul_eq_zero.mp h).resolve_left hμ)
  refine ⟨-(μ / ν), ?_⟩
  have h2 : ν • f' = -(μ • g') := eq_neg_of_add_eq_zero_right h
  calc f' = ν⁻¹ • (ν • f') := by rw [smul_smul, inv_mul_cancel₀ hν, one_smul]
    _ = -(μ / ν) • g' := by
      rw [h2, smul_neg, smul_smul, div_eq_inv_mul]
      exact (neg_smul _ _).symm
```

The number `c = -(μ / ν)` is the multiplier $\lambda$. In $\mathbb{R}^n$, the linear map `f'` is $\mathbf{v} \mapsto \nabla f(\mathbf{a}) \cdot \mathbf{v}$, so `f' = c • g'` says $\nabla f(\mathbf{a}) = \lambda \nabla g(\mathbf{a})$.
:::

::: solution exr:lag-second-order
1. Let $\varphi(t) = f(\boldsymbol{\gamma}(t))$. By the chain rule twice, $\varphi''(0) = \mathbf{v} \cdot H_f(\mathbf{a}) \mathbf{v} + \nabla f(\mathbf{a}) \cdot \boldsymbol{\gamma}''(0)$. In the same way, $g(\boldsymbol{\gamma}(t)) = c$ gives $0 = \mathbf{v} \cdot H_g(\mathbf{a}) \mathbf{v} + \nabla g(\mathbf{a}) \cdot \boldsymbol{\gamma}''(0)$. Subtract $\lambda$ times the second from the first. The terms with $\boldsymbol{\gamma}''(0)$ cancel, since $\nabla f(\mathbf{a}) = \lambda \nabla g(\mathbf{a})$, and $H_f - \lambda H_g = H_L$.
2. $\varphi'(0) = \nabla f(\mathbf{a}) \cdot \mathbf{v} = \lambda \nabla g(\mathbf{a}) \cdot \mathbf{v} = 0$, since $\nabla g(\mathbf{a}) \cdot \mathbf{v}$ is the derivative of $g(\boldsymbol{\gamma}(t)) = c$. So $\varphi'(0) = 0$ and $\varphi''(0) < 0$, and the second derivative test of N1 gives a strict local maximum.
3. Here $\lambda = \tfrac12$, $H_f = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, $H_g = 2I$, so $H_L = \begin{pmatrix} -1 & 1 \\ 1 & -1 \end{pmatrix}$. The velocity is $\mathbf{v} = (-1, 1)$, and $\mathbf{v} \cdot H_L \mathbf{v} = -4$. Directly, $f(\boldsymbol{\gamma}(t)) = 2\cos(\pi/4 + t)\sin(\pi/4 + t) = \sin(\pi/2 + 2t) = \cos 2t$, whose second derivative at 0 is $-4$.
:::

::: solution exr:lag-isoperimetric-polygon
1. The set of angles is compact, so $A$ has a largest value. If some $\theta_j = 0$, then another $\theta_k$ is positive; moving a small amount $\varepsilon$ from $\theta_k$ to $\theta_j$ changes $2A$ at the rate $\cos 0 - \cos\theta_k > 0$, so $A$ grows. If some $\theta_j = \pi$, then, since $n \ge 3$, another $\theta_k$ is less than $\pi$, and we may take it positive by the first case. Moving $\varepsilon$ from $\theta_j$ to $\theta_k$ changes $2A$ at the rate $-\cos\pi + \cos\theta_k = 1 + \cos\theta_k > 0$. So the largest value is at a point with all $\theta_i$ in $(0, \pi)$, an open set, and the theorem of Lagrange gives $\tfrac12 \cos\theta_i = \lambda$ for all $i$. The cosine is one-to-one on $(0, \pi)$, so all $\theta_i$ are equal to $2\pi/n$.
2. The centre and the $i$-th side form a triangle with height $r$ and base $2r\tan\alpha_i$, so its area is $r^2 \tan\alpha_i$ and the side has length $2r\tan\alpha_i$. Add over $i$. Then $p^2 = 4r^2 (\sum \tan\alpha_i)^2$, so $p^2 / (4 \sum \tan\alpha_i) = r^2 \sum \tan\alpha_i = A$.
3. Let $F_0 = n \tan(\pi/n)$, the value at the equal angles. The points of the set where $F \le F_0$ and all $\alpha_i \ge 0$ form a compact set: $F \le F_0$ keeps each $\alpha_i$ at most $\arctan F_0 < \pi/2$. So $F$ has a smallest value there. If some $\alpha_j = 0$, another $\alpha_k$ is positive, and moving $\varepsilon$ from $\alpha_k$ to $\alpha_j$ changes $F$ at the rate $1 - 1/\cos^2\alpha_k < 0$; so the smallest value is at a point with all $\alpha_i > 0$. The theorem of Lagrange gives $1/\cos^2\alpha_i = \lambda$ for all $i$, and $1/\cos^2$ is one-to-one on $(0, \pi/2)$, so all $\alpha_i = \pi/n$ and $F \ge n\tan(\pi/n)$. By part 2, $A \le p^2/(4n\tan(\pi/n))$, with equality only when all $\alpha_i$ are equal, which is the regular polygon.
4. $\tan x > x$ for $0 < x < \pi/2$, since the derivative of $\tan x - x$ is $\tan^2 x > 0$. With $x = \pi/n$ this gives $n \tan(\pi/n) > \pi$, so $A < p^2/(4\pi)$, the area of the circle with perimeter $p$. And $n \tan(\pi/n) = \pi \cdot \tan x / x$ with $x = \pi/n \to 0$, which tends to $\pi$.
:::

::: hint exr:lag-second-eigenvalue
For part 2, the theorem of Lagrange with two constraints gives $2A\mathbf{u} = 2\mu\mathbf{u} + \nu\mathbf{v}_1$. Take the dot product with $\mathbf{v}_1$ to show $\nu = 0$.
:::

::: hint exr:lag-degenerate
For part 2, the second equation forces $y = 0$ or $\lambda = -1$; try both. For part 3, split into the cases $\nabla g(\mathbf{a}) = \mathbf{0}$ and $\nabla g(\mathbf{a}) \ne \mathbf{0}$.
:::

::: hint exr:lag-lean
Get `μ` and `ν` from the Mathlib theorem with `obtain`. Prove `ν ≠ 0` by contradiction with `smul_eq_zero`, and then take `c = -(μ / ν)`.
:::

::: hint exr:lag-second-order
The chain rule gives $\frac{d}{dt} f(\boldsymbol{\gamma}(t)) = \nabla f(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t)$. Differentiate once more with the product rule; the derivative of $\nabla f(\boldsymbol{\gamma}(t))$ is $H_f(\boldsymbol{\gamma}(t)) \boldsymbol{\gamma}'(t)$.
:::

::: hint exr:lag-isoperimetric-polygon
In parts 1 and 3, first push the extreme point away from the edge of the set of angles by moving a little angle from one side to another and computing the rate of change. Inside, the equations of Lagrange say that $\cos\theta_i$, or $1/\cos^2\alpha_i$, is the same for all $i$.
:::
