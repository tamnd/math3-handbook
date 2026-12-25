---
title: Answers and solutions
---

## Check yourself

::: answer chk:scon-opening
1. It is $\{ \lvert x \rvert = 1, \, 0 < \lvert y \rvert < 1 \}$, the product of a circle and a disk without its center. The area is $2\pi \cdot \pi = 2\pi^2$. The formula gives the same: $(2\pi)^2 \int_0^1 v \, dv = 2 \pi^2$.
2. The weight $(uv)^k$ is multiplied by $\lambda^{2k}$ and the length by $\lambda$. The surface $M_\gamma$ has the dimension $2k + 1$, so its area scales in the same way.
3. The cost is $\int_0^1 v \, dv = \frac12$. This is more than $0.4714$. So this segment does not beat the diagonal.
:::

::: answer chk:scon-second-variation
1. The principal curvatures are $\frac1R$ around the axis and $0$ along it. So $H = \frac1R$ and $\lvert A \rvert^2 = \frac{1}{R^2}$.
2. There $A = 0$, so the left side of @eq:scon-stability is $0$.
3. Here $n = 6$, so it is stable if and only if $c \le \frac94$.
:::

::: answer chk:scon-simons-identity
1. On the sphere $\nu = x$ is the outer normal. The gradient of $x_j$ along the sphere is $e_j - x_j x$, so $\delta_i x_j = e_i \cdot e_j - x_i x_j$. Hence $\Delta x_j = - \delta_i (x_i x_j) = -(\delta_i x_i) x_j = -(n-1) x_j$, and $\lvert A \rvert^2 = n - 1$. For a general $H$ the proof gives $\Delta \nu_j = \delta_j H - \lvert A \rvert^2 \nu_j$. On the sphere $H$ is constant, so the new term is $0$.
2. The derivative in the radial direction is $\delta_1 A_{1b} = - \frac1r A_{1b}$, and $A_{1b} = 0$ because $\nu$ is constant on each ray.
3. The left side is $0$, so $\lvert \nabla A \rvert^2 = \lvert A \rvert^4$, a constant too.
:::

::: answer chk:scon-stable-cones
1. Only in the use of @lem:scon-cone-gradient. The inequality @eq:scon-difference holds for every stable minimal hypersurface and every Lipschitz function $\rho$ with compact support.
2. It must be larger than $\bigl( \frac{n-5}{2} \bigr)^2 = \frac94$. We have only $2$.
3. Here $\frac{5-n}{2} = -1$. We need $-1 < a < \sqrt2$ and $-\sqrt2 < b < -1$. For example $a = 0$ and $b = -1.2$.
:::

::: answer chk:scon-regularity
1. Then the theorem on dimension reduction applies in this dimension $k$ with $N = k$, and it says that the singular set of the cone is discrete. So the cone is smooth away from the vertex, and this is what @thm:scon-stable-cones needs.
2. It is $0$, since the dimension is at most $n - 8 < n - 7$.
3. By part 2 the set $\operatorname{sing} E$ has no limit point. It is a cone. A point $x \ne 0$ in it would give the whole ray through $x$, and each point of the ray is a limit point.
:::

::: answer chk:scon-simons-cone
1. The sign of $\operatorname{div} \xi$. Near the cone it is positive in $E$ and negative outside. The right side of @eq:scon-flux is then not bounded by $C \varepsilon^{n-1}$.
2. The cutoff function $\zeta_\varepsilon$ removes a ball. The error is the integral of $\lvert \nabla \zeta_\varepsilon \rvert$, at most $\frac{C}{\varepsilon} \cdot \varepsilon^n$, and it tends to $0$.
3. Here $s = 1$, $p = 0$ and $\lvert \nabla f \rvert = 1$. So $\operatorname{div} \xi = 1 \cdot 1 \cdot 3 = 3$. In fact $\xi = \frac{x}{\lvert x \rvert}$ on $y = 0$, and in $\mathbb{R}^4$ this field has the divergence $3$ there.
:::

::: answer chk:scon-bernstein
1. If $x_n < u(x')$, then $x_n - t < u(x')$. So $E - te \subset E$ for all $t > 0$. Scaling changes only $t$, and an inclusion up to null sets is kept by a limit in $L^1_{\mathrm{loc}}$.
2. The normal is $\nu = e_1$, so $w = \nu \cdot e = 0$. This is Case 2.
3. The matrix $B$ then has no positive lower bound for its eigenvalues, and $v$ need not be bounded. The theorem of Liouville needs both.
:::

::: answer chk:scon-recent
1. Without the vertex it is not complete, since a ray reaches the vertex in finite time. With the vertex it is not a smooth hypersurface.
2. The product $M \times \mathbb{R}^2$. It is complete, minimal and not a hyperplane. If $w > 0$ solves $\Delta w + \lvert A \rvert^2 w = 0$ on $M$, the same function works on the product (@exr:scon-graphs-stable). For the surfaces of @fig:scon-foliation there is a second reason: the product bounds a minimizer by @lem:mnsr-product.
3. The results of Mazet, of Hong, Li and Wang, and of Chodosh, Mantoulidis, Schulze and Wang.
:::

::: answer chk:scon-computing
1. Each path is a polygon in the quarter plane that ends on an axis, and its cost is computed exactly up to rounding. So it is one of the curves of the infimum.
2. No. It shows only that no path on this grid is cheaper. Step 4 finds a curve with the cost $0.28281$.
3. By @eq:scon-eigenvalue $\lambda_1(R) = 4 - 5 + \bigl( \frac{\pi}{\log R} \bigr)^2$. This is negative for $\log R > \pi$, that is, $R > e^\pi = 23.14$.
:::

## Exercises

::: solution exr:scon-torus-cone
Here $k = 1$ and $2 \omega_2 = 2\pi$. The part in the unit ball belongs to the diagonal with $0 < t < \frac{1}{\sqrt2}$. By @prop:scon-weight the area is
$$ 4\pi^2 \int_0^{1/\sqrt2} t^2 \sqrt2 \, dt = 4 \pi^2 \cdot \frac{\sqrt2}{3 \cdot 2 \sqrt2} = \frac{2\pi^2}{3} = 6.5797 . $$
A flat disk of dimension three has the area $\frac{4\pi}{3} = 4.1888$, and the quotient is $\frac\pi2$.
:::

::: solution exr:scon-cylinder-sphere
For the sphere all $n - 1$ principal curvatures are $\frac1R$ with the outer normal. So $H = \frac{n-1}{R}$ and $\lvert A \rvert^2 = \frac{n-1}{R^2}$.

On the cylinder the outer normal at $(x, y)$ is $\bigl( \frac{x}{R}, 0 \bigr)$. In the $p$ directions of the sphere its derivative is $\frac1R$ times the direction, and in the $q$ directions of $\mathbb{R}^q$ it is $0$. So $H = \frac pR$ and $\lvert A \rvert^2 = \frac{p}{R^2}$.
:::

::: solution exr:scon-plane
Let $r = \lvert x \rvert$. The function is of class $C^1_c$, and $A = 0$. The gradient has the length $4 r (1 - r^2)$. With $\tau = r^2$
$$ Q(\varphi) = 2\pi \int_0^1 16 r^2 (1 - r^2)^2 \, r \, dr = 16 \pi \int_0^1 \tau (1 - \tau)^2 \, d\tau = \frac{16 \pi}{12} = \frac{4\pi}{3} . $$
The area of the graph of $t \varphi$ over the unit disk is $\int \sqrt{1 + t^2 \lvert \nabla \varphi \rvert^2}$. Its second derivative at $t = 0$ is $\int \lvert \nabla \varphi \rvert^2$, the same number.
:::

::: solution exr:scon-diagonal-cost
The diagonal costs $\int_0^1 t^{2k} \sqrt2 \, dt = \frac{\sqrt2}{2k+1}$. On the segment $u = 1$, so it costs $\int_0^1 v^k \, dv = \frac{1}{k+1}$. The diagonal is cheaper if and only if $\sqrt2 (k+1) < 2k+1$, that is, $\sqrt2 - 1 < (2 - \sqrt2) k$, or $k > \frac{1}{\sqrt2}$. This holds for every $k \ge 1$.
:::

::: solution exr:scon-catenoid-unstable
The profile is the curve with the distance $\cosh t$ from the axis at the height $t$. Its curvature is $\frac{\cosh t}{(1 + \sinh^2 t)^{3/2}} = \frac{1}{\cosh^2 t}$. The normal of the surface makes with the horizontal plane an angle whose cosine is $\frac{1}{\cosh t}$. So the principal curvature in the direction of the circle is $\frac{1}{\cosh t} \cdot \frac{1}{\cosh t}$. The profile bends away from the axis and the circle bends toward it, so the two curvatures have opposite signs. Hence $H = 0$ and $\lvert A \rvert^2 = \frac{2}{\cosh^4 t}$.

The derivatives of the parametrization in $t$ and $\alpha$ are orthogonal, and both have the length $\cosh t$. So the area element is $\cosh^2 t \, dt \, d\alpha$. For a function $\varphi$ of $t$ only, $\lvert \nabla \varphi \rvert^2 = \frac{\varphi'^2}{\cosh^2 t}$ and
$$ Q(\varphi) = 2\pi \int_{\mathbb{R}} \varphi'^2 - \frac{2}{\cosh^2 t} \, \varphi^2 \, dt . $$
Let $\varphi = 1$ for $\lvert t \rvert \le 1$, $\varphi = 2 - \lvert t \rvert$ for $1 \le \lvert t \rvert \le 2$ and $\varphi = 0$ elsewhere. The first term gives $2$. The second is at least $\int_{-1}^1 \frac{2}{\cosh^2 t} \, dt = 4 \tanh 1 = 3.046$. So $Q(\varphi) < 0$. The function is Lipschitz with compact support, and Section 12.2 allows such functions in the test. The catenoid is not stable.
:::

::: solution exr:scon-graphs-stable
Let $\varphi \in C_c^1(M)$ and $\eta = \varphi / w$. Then $\nabla \varphi = \eta \nabla w + w \nabla \eta$ and
$$ \lvert \nabla \varphi \rvert^2 = w^2 \lvert \nabla \eta \rvert^2 + \eta^2 \lvert \nabla w \rvert^2 + 2 w \eta \, \nabla w \cdot \nabla \eta = w^2 \lvert \nabla \eta \rvert^2 + \nabla w \cdot \nabla (w \eta^2) . $$
An integration by parts gives $\int_M \nabla w \cdot \nabla (w \eta^2) = - \int_M w \eta^2 \Delta w = \int_M \lvert A \rvert^2 \varphi^2$. So $Q(\varphi) = \int_M w^2 \lvert \nabla \eta \rvert^2 \ge 0$.

The graph of a solution $u$ is a hypersurface of class $C^\infty$ by @thm:mnsr-graph-minimizes and @thm:mnsr-lipschitz-smooth, and it is minimal. The function $w = \nu \cdot e_n = \frac{1}{\sqrt{1 + \lvert \nabla u \rvert^2}}$ with the upper normal is positive. It satisfies the equation by @eq:scon-translation.
:::

::: solution exr:scon-product-cone
The points are $r (a \sigma, b \tau)$ with $r > 0$, $\sigma \in S^p$ and $\tau \in S^q$. The field $\nu = (b \sigma, -a \tau)$ is a unit field. It is orthogonal to the ray, since $ab - ab = 0$, and to the directions of both spheres. In the direction of the first sphere a change $\dot\sigma$ moves the point by $r a \dot\sigma$ and the normal by $b \dot\sigma$. So there are $p$ principal curvatures $\frac{b}{ra}$. In the same way there are $q$ principal curvatures $-\frac{a}{rb}$, and one is $0$. So
$$ H = \frac1r \Bigl( \frac{p b}{a} - \frac{q a}{b} \Bigr) , $$
and $H = 0$ if and only if $p b^2 = q a^2$. With $a^2 + b^2 = 1$ this gives $a = \sqrt{\frac{p}{p+q}}$ and $b = \sqrt{\frac{q}{p+q}}$.
:::

::: solution exr:scon-product-curvature
By the last solution $\lvert A \rvert^2 = \frac{1}{r^2} \bigl( p \frac{b^2}{a^2} + q \frac{a^2}{b^2} \bigr)$. For the minimal cone $\frac{b^2}{a^2} = \frac qp$. So the bracket is $q + p$.
:::

::: solution exr:scon-seven
Here $n = p + q + 2 = 8$ and $c = p + q = 6$. Since $6 \le \frac{25}{4}$, all five cones are stable by @prop:scon-cone-stability: $(p, q) = (1, 5), (2, 4), (3, 3), (4, 2), (5, 1)$.

The answer does not show which of them have least area. Stability compares the cone only with small changes away from the vertex. For $p = q = 3$ the field of Section 12.6 gives the least area. For the other cones this field is not a calibration, and stability alone does not decide the question.
:::

::: solution exr:scon-hardy
On each ray let $\varphi = r^{(3-n)/2} \psi(\log r)$. The computation before @eq:scon-radial gives $\int \varphi_r^2 \, r^{n-2} dr = \int \psi'^2 + \frac{(n-3)^2}{4} \psi^2 \, ds$, and $\int \frac{\varphi^2}{r^2} \, r^{n-2} dr = \int \psi^2 \, ds$. Since $\lvert \nabla \varphi \rvert \ge \lvert \varphi_r \rvert$, an integration over $\Sigma$ gives the inequality.

*Best constant.* Take $\psi(s/L)$ that does not depend on $\sigma$. The quotient of the two integrals is $\frac{(n-3)^2}{4} + L^{-2} \frac{\int \psi'^2}{\int \psi^2}$, and this tends to $\frac{(n-3)^2}{4}$ for $L \to \infty$.

*Equality.* It needs $\psi' = 0$ on almost every ray, so $\psi$ is constant there. The support is compact, so $\psi = 0$.

The power is $r^{(3-n)/2}$, where $\psi$ is constant. It is not allowed as a test function, since $\int \frac{\varphi^2}{r^2}$ diverges at $0$ and at $\infty$ like $\int \frac{dr}{r}$.
:::

::: solution exr:scon-catenoid-identity
Choose the axes at a point so that $\nu = e_3$ and $e_1$, $e_2$ are principal directions. Then $A_{11} = \kappa$, $A_{22} = -\kappa$ and $A_{12} = 0$. Let $\alpha = \delta_1 A_{11}$ and $\beta = \delta_2 A_{22}$. The derivative of $A_{ii} = 0$, with $\delta_c A_{33} = 0$ from Step 2 of the proof of @thm:scon-simons-identity, gives $\delta_1 A_{22} = - \alpha$ and $\delta_2 A_{11} = -\beta$. By the equation of Codazzi the order of the indices does not matter. So among the eight entries four are $\pm \alpha$ and four are $\pm \beta$, and $\lvert \nabla A \rvert^2 = 4 (\alpha^2 + \beta^2)$.

The two components of $\frac12 \nabla \lvert A \rvert^2$ are $\kappa \delta_1 A_{11} - \kappa \delta_1 A_{22} = 2 \kappa \alpha$ and $-2 \kappa \beta$. We divide by $\lvert A \rvert = \sqrt2 \, \lvert \kappa \rvert$ and get $\bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2 = 2 (\alpha^2 + \beta^2)$. This is the claim.

*The catenoid.* Write $S = \frac{1}{\cosh t}$ and $T = \tanh t$. Then $S' = -ST$ and $T' = S^2$. We have $\lvert A \rvert = \sqrt2 S^2$. By @exr:scon-catenoid-unstable $\lvert \nabla f \rvert^2 = S^2 f'^2$ and $\Delta f = S^2 f''$ for a function $f$ of $t$. So $\lvert \nabla A \rvert^2 = 2 S^2 \bigl( 2 \sqrt2 S^2 T \bigr)^2 = 16 S^6 T^2$. Also $(S^4)' = -4 S^4 T$ and $(S^4)'' = 16 S^4 T^2 - 4 S^6$. So
$$ \frac12 \Delta \lvert A \rvert^2 = S^2 (S^4)'' = 16 S^6 T^2 - 4 S^8 = \lvert \nabla A \rvert^2 - \lvert A \rvert^4 . $$
:::

::: solution exr:scon-log-cutoff
Subtract a constant, so that $u(0) = 0$. The graph $M$ is closed in $\mathbb{R}^3$, stable by @exr:scon-graphs-stable, and the boundary of a minimizer by @thm:mnsr-graph-minimizes. So $\mathcal{H}^2(M \cap B(0, \rho)) \le C \rho^2$ for all $\rho$ by @prop:mnsr-density.

The function $\varphi$ is Lipschitz with compact support in $M$. Since $\lvert \nabla r \rvert \le 1$ on $M$, we have $\lvert \nabla \varphi \rvert \le \frac{1}{r \log R}$ for $R < r < R^2$ and $\nabla \varphi = 0$ elsewhere. Divide the ring into the rings $2^i R \le r < 2^{i+1} R$ with $0 \le i \le \frac{\log R}{\log 2}$. Each of them gives at most
$$ \frac{1}{(2^i R)^2 \log^2 R} \cdot C (2^{i+1} R)^2 = \frac{4C}{\log^2 R} . $$
So the stability inequality gives
$$ \int_{M \cap B(0, R)} \lvert A \rvert^2 \le \int_M \lvert \nabla \varphi \rvert^2 \le \frac{4C}{\log^2 R} \Bigl( \frac{\log R}{\log 2} + 1 \Bigr) . $$
The right side tends to $0$ for $R \to \infty$. Hence $A = 0$ and $\nu$ is constant on the connected surface $M$. The gradient of $u$ is determined by $\nu$, so it is constant.
:::

::: solution exr:scon-least-cost
The program `GridLeast` with the reach $6$ gives these costs:

| $N$ | $k = 1$ | $k = 2$ | $k = 3$ |
|---|---|---|---|
| $20$ | $0.46298$ | $0.28284$ | $0.20203$ |
| $40$ | $0.46282$ | $0.28284$ | $0.20203$ |
| $80$ | $0.46279$ | $0.28284$ | $0.20203$ |

For $k = 1$ the equation of the curve gives $0.46268$. The differences are $0.00030$, $0.00014$ and $0.00011$. They do not go to $0$ if only $N$ grows, because a path uses only finitely many directions. The reach must grow too. For $k = 2$ the grid returns the diagonal, and the curve is cheaper by $0.00003$. For $k = 3$ the diagonal is the best.
:::

::: solution exr:scon-field-three
For $k = 3$ the bracket in @eq:scon-divergence-field is $3 s^2 - 12 p = 3 (s^2 - 4p) = 3 (u^2 - v^2)^2$. We multiply by $(u^2 - v^2) s$.

Near a point of the cone other than $0$ the function $\lvert \nabla f \rvert$ is positive and smooth. So $\operatorname{div} \xi$ vanishes there like the third power of the distance to the cone, and it changes its sign on the cone.
:::

::: solution exr:scon-exponents
Let $m = \frac{5-n}{2}$. If $a > m > b$ with $a < \sqrt2$ and $b > -\sqrt2$, then $-\sqrt2 < m < \sqrt2$. This is $\lvert n - 5 \rvert < 2\sqrt2$. If $-\sqrt2 < m < \sqrt2$, then $a = \frac{m + \sqrt2}{2}$ and $b = \frac{m - \sqrt2}{2}$ have the properties.

The inequality $n - 2 > \frac{(n-3)^2}{4}$ is $4n - 8 > n^2 - 6n + 9$, that is, $n^2 - 10 n + 17 < 0$, or $(n-5)^2 < 8$. This is the same condition.
:::

::: solution exr:scon-field-fails
For $k = 2$ the bracket in @eq:scon-divergence-field is $2 s^2 - 9p$. With $\tau = \frac{u^2}{v^2}$ it is $v^4 \bigl( 2 (\tau+1)^2 - 9 \tau \bigr) = v^4 (2\tau - 1)(\tau - 2)$. It is negative if and only if $\frac12 < \tau < 2$. So the sign is wrong for $\frac{1}{\sqrt2} < \frac{\lvert x \rvert}{\lvert y \rvert} < \sqrt2$, except on the cone, where the divergence is $0$. Outside this region the sign is right.

No other field can repair the proof. Suppose that a unit field of class $C^1$ on $\mathbb{R}^6 \setminus \{0\}$ is the outer normal on the cone and has $\operatorname{div} \le 0$ in $E$ and $\ge 0$ outside. Then the proof of @thm:scon-simons shows that $E$ is a perimeter minimizer. But this is false by @cor:scon-sharp.
:::

::: solution exr:scon-lean
The difference of the two sides, times $4$, is $4n - 8 - (n-3)^2 = (n - 3)(7 - n) + 4$. For $3 \le n \le 7$ the product is at least $0$, so the difference is positive. For $n = 8$ the claim would be $6 > \frac{25}{4}$, which is false.

```lean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Basic.Real.Basic

/-- The cone over a product of spheres fails the stability test for `3 ≤ n ≤ 7`. -/
theorem scon_test (n : ℝ) (h3 : 3 ≤ n) (h7 : n ≤ 7) : (n - 3) ^ 2 / 4 < n - 2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h3) (sub_nonneg.mpr h7)]

/-- For `n = 8` the test is passed. -/
theorem scon_test_eight : ¬ ((8 - 3 : ℝ) ^ 2 / 4 < 8 - 2) := by
  norm_num
```
:::

::: solution exr:scon-ssy
Let $m = n - 1$.

*Part 1.* At a point with $A \ne 0$ choose the axes so that $\nu = e_n$ and the matrix of $A$ is diagonal with the entries $\kappa_a$. For indices less than $n$ let $D_{ca} = \delta_c A_{aa}$. Then $\lvert A \rvert \, \delta_c \lvert A \rvert = \sum_a \kappa_a D_{ca}$, so by the inequality of Cauchy and Schwarz $\bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2 \le \sum_{c, a} D_{ca}^2$.

The derivative of $A_{ii} = 0$ gives $D_{cc} = - \sum_{a \ne c} D_{ca}$, since $\delta_c A_{nn} = 0$. So $D_{cc}^2 \le (m-1) \sum_{a \ne c} D_{ca}^2$, and
$$ \bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2 \le m \, Z, \qquad Z = \sum_{c} \sum_{a \ne c} D_{ca}^2 . $$
In $\lvert \nabla A \rvert^2$ the entries $\delta_c A_{ab}$ with $a = b$ give $\sum_{c,a} D_{ca}^2$. For $a \ne b$ the equation of Codazzi gives $\delta_a A_{ab} = D_{ba}$ and $\delta_b A_{ab} = D_{ab}$. So the entries with $a \ne b$ and $c \in \{a, b\}$ give $2Z$. Hence $\lvert \nabla A \rvert^2 \ge \bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2 + 2Z \ge \bigl( 1 + \frac2m \bigr) \bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2$.

*Part 2.* Let $h = \sqrt{\lvert A \rvert^2 + \delta}$ as in the proof of @prop:scon-cone-inequality. The inequality @eq:scon-difference does not use that $M$ is a cone. Where $A \ne 0$ we have $\lvert \nabla h \rvert \le \bigl\lvert \nabla \lvert A \rvert \bigr\rvert$, and where $A = 0$ we have $\nabla h = 0$. So part 1 and @eq:scon-difference with $\rho = \zeta^2$ give
$$ \frac2m \int_M \lvert \nabla h \rvert^2 \zeta^4 \le \int_M h^2 \lvert \nabla \zeta^2 \rvert^2 = 4 \int_M h^2 \zeta^2 \lvert \nabla \zeta \rvert^2 . $$
Now we test the stability with $\varphi = h \zeta^2$:
$$ \int_M \lvert A \rvert^2 h^2 \zeta^4 \le 2 \int_M \lvert \nabla h \rvert^2 \zeta^4 + 8 \int_M h^2 \zeta^2 \lvert \nabla \zeta \rvert^2 \le (4m + 8) \int_M h^2 \zeta^2 \lvert \nabla \zeta \rvert^2 . $$
Let $\delta \to 0$ and use the inequality of Cauchy and Schwarz on the right:
$$ \int_M \lvert A \rvert^4 \zeta^4 \le (4m + 8) \Bigl( \int_M \lvert A \rvert^4 \zeta^4 \Bigr)^{1/2} \Bigl( \int_M \lvert \nabla \zeta \rvert^4 \Bigr)^{1/2} . $$
So the claim holds with $C = 16 (m+2)^2 = 16 (n+1)^2$. By the approximation in Section 12.2 it holds also for Lipschitz functions $\zeta \ge 0$ with compact support in $M$.

*Part 3.* Let $\zeta = 1$ for $r \le R$, $\zeta = 2 - \frac rR$ for $R \le r \le 2R$ and $\zeta = 0$ for $r \ge 2R$. Since $M$ is closed, $\zeta$ has compact support in $M$. Also $\lvert \nabla \zeta \rvert \le \frac1R$, so
$$ \int_{M \cap B(0, R)} \lvert A \rvert^4 \le \frac{C'}{R^4} \, \mathcal{H}^{n-1}(M \cap B(0, 2R)) \le C'' R^{n-5} . $$
For $n \le 4$ this tends to $0$ for $R \to \infty$, so $A = 0$. On a component $M'$ the normal is constant, so $M'$ lies in a hyperplane $P$ and is open in it. The set $M'$ is also closed: a limit point $x$ of $M'$ lies in $M$, and a connected neighborhood of $x$ in $M$ meets $M'$. So $M' = P$.
:::
