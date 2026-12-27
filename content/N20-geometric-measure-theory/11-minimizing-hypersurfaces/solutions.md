---
title: Answers and solutions
---

## Check yourself

::: answer chk:mnsr-opening
1. We need $1 - \sin \frac\theta2 = \frac12$, so $\theta = 60°$.
2. The triangle inequality $|a - b| < |a| + |b|$. It is strict, because $0 < \theta < 180°$, so the two directions are not opposite.
3. Both boundaries have infinite area then, and we cannot compare them. We compare only sets that differ in a bounded set.
:::

::: answer chk:mnsr-minimizers
1. It is no minimizer in $\mathbb{R}^2$, since $\emptyset$ is a competitor with perimeter $0$. In a small disc around a boundary point the boundary is an arc. We replace a part of this arc by its chord, which is shorter. So it is no minimizer there either.
2. Yes. If $W \Subset V$, then $W \Subset U$, and the competitors in $W$ are the same.
3. It uses the lower bounds of @prop:mnsr-density for $E_j$. The discs $E_j = B(\frac1j e_1, \frac1j)$ have $0 \in \partial E_j$ and $|E_j| \to 0$.
:::

::: answer chk:mnsr-graphs
1. A competitor in $\mathbb{R}^n$ may differ from $E$ near $\partial D \times \mathbb{R}$. There the field $X$ is not defined.
2. The weak equation @eq:mnsr-weak-equation. Here $u'$ is $-1$ for $x < 0$ and $1$ for $x > 0$. The integral is $\frac{1}{\sqrt2} \big( \int_0^\infty \varphi' - \int_{-\infty}^0 \varphi' \big) = -\sqrt2 \, \varphi(0)$, and this is not $0$ for all $\varphi$.
3. Over $(0, 0)$ we have $\nabla u = 0$ and $\nu = (0, 0, 1)$. Over $(\frac\pi4, 0)$ we have $\nabla u = (-1, 0)$ and $\nu = \frac{1}{\sqrt2} (1, 0, 1)$.
:::

::: answer chk:mnsr-epsilon
1. The normal is $\nu'$ at each boundary point, and the area of the boundary in the ball is $\omega_{n-1}$. So the excess is $\omega_{n-1} |\nu' - \nu|^2$. It is $0$ only for $\nu' = \nu$.
2. The bound for the mass. In $B(0, r)$ the cross has the length $4r$, and a line has the length $2r$. The quotient is $2$ for all $r$. The tilt excess is not small either: for one of the two lines as $T$ the other line has $|P_S - P_T|^2 = 2$.
3. No. It shows by contradiction that a number exists. The compactness theorem gives no speed of convergence.
:::

::: answer chk:mnsr-cones
1. The increase is $0$. The vector $y - x$ is tangent to the boundary, and the quotient is $\omega_{n-1}$ for all radii.
2. The boundary is a smooth graph in $Q \times \mathbb{R}$, so all points are regular. Each blow-up cone is a half-space with the normal of the surface at the point.
3. By part 1 of @thm:mnsr-cones it has no value less than $1$. A blow-down is a minimizing cone with the density $\Theta_\infty(E)$ at $0$. If it is not a half-space, then it is singular, and @exr:mnsr-density-gap gives $\Theta_\infty(E) \ge 1 + \varepsilon$. So there is no value between $1$ and $1 + \varepsilon$.
:::

::: answer chk:mnsr-dimension-reduction
1. For $n = N$ part 3 would say that $\mathcal{H}^s(\operatorname{sing}(E)) = 0$ for all $s > 0$. A set with this property can have limit points, for example $\{ 0 \} \cup \{ \frac1j \}$. Part 2 excludes them.
2. In the last step. From $\mathcal{H}^\sigma(\operatorname{sing}(C)) > 0$ with $\sigma > 0$ we get a point $p \ne 0$. For $\sigma = 0$ the set $\{ 0 \}$ has positive measure, and there may be no such point.
3. The hypothesis of the theorem can hold only for $N \le k$. So the method gives no better bound than $n - k$.
:::

::: answer chk:mnsr-low
1. No. The strip is no minimizer in the plane by @ex:mnsr-strip.
2. The set $C$ lies on one side of each ray. So each ray separates a sector in $C$ from a sector in the complement. After one turn we are back in the first sector, so the number of changes is even.
3. For all $n \ge 4$. For $n = 4$ the singular points are isolated, and for $n \ge 5$ a point has the dimension $0 \le n - 4$.
:::

::: answer chk:mnsr-almost
1. Yes. A set and its complement have the same perimeter, and $E^c \Delta F^c = E \Delta F$.
2. The repair must not change $F$ in the ball $B$. The ball can meet one of the two balls $B_i$, and then we use the other one.
3. No. We may suppose that the angle of $E$ at the corner is $\theta < 180°$, by answer 1. Let the sides be segments. A cut at the distance $t$ saves $s(\theta) \, t$, and it changes the area $\frac12 t^2 \sin \theta$. For small $t$ we have $s(\theta) \, t > \frac12 \Lambda t^2 \sin \theta$. For curved sides the saved length changes only by terms that are small against $t$.
:::

::: answer chk:mnsr-computing
1. All terms with a factor $u_x$ or $u_y$. The rest is $d_{xx} + d_{yy}$, so there Newton's method solves the equation of Laplace for the change.
2. Each side of length $t$ costs $\sqrt2 \, t$, and so does the chord, which is horizontal and has the length $\sqrt2 \, t$. The cut saves $\sqrt2 \, t$.
3. On the sides of $Q$ the function is not finite, so there are no data. Near them the derivatives have no bound, and the error of the central differences has none either.
:::

## Exercises

::: solution exr:mnsr-right-angle
The triangle has the area $a = \frac12 t^2$, so $t = \sqrt{2a}$. By @eq:mnsr-saved the cut saves $(2 - \sqrt2) \sqrt{2a} = 2(\sqrt2 - 1) \sqrt{a}$, which is about $0.82843 \sqrt a$.
:::

::: solution exr:mnsr-half-space
The field $X = \nu$ has the length $1$ and the divergence $0$, and it is equal to $\nu_H$ on $\partial H$. Let $F$ be a competitor in $W$ with $P(F; W) < \infty$ and $A = \overline{H \Delta F}$. Take $\zeta \in C_c^\infty(W)$ with $0 \le \zeta \le 1$ and $\zeta = 1$ near $A$. Since $\operatorname{div}(\zeta \nu) = 0$ on $A$, both sets give the same integral of $\operatorname{div}(\zeta \nu)$. So
$$ \int \zeta \, d|D1_H| = \int \zeta \, \nu \cdot \nu_F \, d|D1_F| \le \int \zeta \, d|D1_F| . $$
Outside $A$ the two measures agree. Hence $P(H; A) \le P(F; A)$, which is @eq:mnsr-compact-form.
:::

::: solution exr:mnsr-complement
If $F$ is a competitor for $E^c$ in $W$, then $F^c$ is one for $E$, because $E \Delta F^c = E^c \Delta F$. The perimeter does not change under complements. So $P(E^c; W) = P(E; W) \le P(F^c; W) = P(F; W)$. The condition @eq:mnsr-boundary does not change either.

The intersection is no minimizer in general. The strip of @ex:mnsr-strip is the intersection of two half-planes.
:::

::: solution exr:mnsr-saddle
We have $|\nabla u|^2 = 4x_1^2 + 4x_2^2 = 4s^2$ with $s = |x|$. So the area is
$$ 2\pi \int_0^\rho s \sqrt{1 + 4s^2} \, ds = \frac\pi6 \Big( (1 + 4\rho^2)^{3/2} - 1 \Big) = \pi\rho^2 + \pi\rho^4 + O(\rho^6) . $$
We used $(1 + q)^{3/2} = 1 + \frac32 q + \frac38 q^2 + O(q^3)$ with $q = 4\rho^2$.
:::

::: solution exr:mnsr-two-planes
The boundary loses two discs with the area $\omega_{n-1} R^{n-1}$ each. It gains the side of the cylinder, with the area $(n-1) \omega_{n-1} R^{n-2} d$. The perimeter falls if and only if $2R > (n-1) d$, that is
$$ \frac Rd > \frac{n-1}{2} . $$
So $E$ is no minimizer in $\mathbb{R}^n$. For $n = 2$ the condition $2R > d$ is the one of @ex:mnsr-strip with $L = 2R$.
:::

::: solution exr:mnsr-upper-bound
Let $B_\rho = B(x, \rho)$. By @eq:mnsr-cap-bound for $E$ and for its complement
$$ P(E; B_\rho) \le \mathcal{H}^{n-1}(E \cap \partial B_\rho) , \qquad P(E; B_\rho) \le \mathcal{H}^{n-1}(\partial B_\rho \setminus E) $$
for almost every $\rho < r$. The sum of the right sides is $n \omega_n \rho^{n-1}$. So $P(E; B_\rho) \le \frac12 n \omega_n \rho^{n-1}$. Let $\rho$ increase to $r$ along such radii. Then $P(E; B_\rho) \to P(E; B_r)$, because the balls $B_\rho$ fill $B_r$.

For $n = 2$ the bound is $\pi r$, half of the circle. A half-plane has the diameter $2r$.
:::

::: solution exr:mnsr-infinite-volume
If $\partial E = \emptyset$, then $\mathbb{R}^n$ is the union of the disjoint open sets $U_1$ and $U_0$ of Section 11.2. It is connected and $|E| > 0$, so $U_1 = \mathbb{R}^n$ and the complement of $E$ is a null set. If there is a point $x \in \partial E$, then $|E| \ge |E \cap B(x, r)| \ge c_n r^n$ for all $r > 0$ by @prop:mnsr-density. In both cases $|E| = \infty$.
:::

::: solution exr:mnsr-revolution
1. Let $g$ be smooth with compact support. The derivative of the area of $\rho + \varepsilon g$ at $\varepsilon = 0$ is
$$ 2\pi \int \Big( g \sqrt{1 + \rho'^2} + \frac{\rho \rho' g'}{\sqrt{1 + \rho'^2}} \Big) ds = 2\pi \int g \, \Big( \sqrt{1 + \rho'^2} - \Big( \frac{\rho \rho'}{\sqrt{1 + \rho'^2}} \Big)' \, \Big) ds . $$
So the bracket is $0$. We have $\big( \rho' (1 + \rho'^2)^{-1/2} \big)' = \rho'' (1 + \rho'^2)^{-3/2}$. So the bracket is $(1 + \rho'^2)^{-3/2} \big( (1 + \rho'^2)^2 - \rho'^2 (1 + \rho'^2) - \rho \rho'' \big)$, and this is $(1 + \rho'^2)^{-3/2} (1 + \rho'^2 - \rho\rho'')$. This gives the equation.

The function $q = \rho (1 + \rho'^2)^{-1/2}$ has the derivative $\rho' (1 + \rho'^2)^{-3/2} (1 + \rho'^2 - \rho\rho'') = 0$. So $q = a$ with a constant $a > 0$, and $\rho \ge a$. The equation gives $\rho'' = \frac{1 + \rho'^2}{\rho} = \frac{\rho}{a^2}$. So $\rho(s) = c_1 e^{s/a} + c_2 e^{-s/a}$. The condition $\rho^2 - a^2 \rho'^2 = a^2$ gives $4 c_1 c_2 = a^2$, and $\rho > 0$ gives $c_1, c_2 > 0$. With $c_1 = \frac a2 e^{-b/a}$ this is $\rho(s) = a \cosh \frac{s-b}{a}$. Each such function is a solution.

2. No. By @cor:mnsr-low a minimizer in $\mathbb{R}^3$ with a nonempty boundary is a half-space.
:::

::: solution exr:mnsr-arc
1. Let $g > 0$ be a solution. Multiply by $\sin \frac{\pi\varphi}{\theta}$ and integrate by parts twice. The boundary terms vanish, and $\lambda \int g \sin \frac{\pi\varphi}{\theta} = \frac{\pi^2}{\theta^2} \int g \sin \frac{\pi\varphi}{\theta}$. The integral is positive, so $\lambda = \frac{\pi^2}{\theta^2}$. For this $\lambda$ the solution is $g = c \sin \frac{\pi\varphi}{\theta}$ with $c > 0$.
2. In polar coordinates $\Delta u = r^{\alpha-2} (\alpha^2 g + g'')$. So $-g'' = \alpha^2 g$, and part 1 gives $\alpha = \pm\frac\pi\theta$. The degree is $1$ only for $\alpha = 1$, that is $\theta = \pi$. The function is then a multiple of the distance to the edge of the half-plane.
:::

::: solution exr:mnsr-plane
By @cor:mnsr-low $\operatorname{sing}(E) = \emptyset$. Near each point $\partial E$ is a graph over its tangent line, and the function is affine by @thm:mnsr-lipschitz-smooth. So near each of its points $\partial E$ is a segment. The set of the points of $\partial E$ on the line $l$ of such a segment, near which $\partial E$ is a part of $l$, is open and closed in $l$. So $l \subset \partial E$, and $\partial E$ is a union of lines. Two of them cannot meet, since the common point is not singular. So all lines are parallel.

Suppose that there are at least two lines. They do not accumulate, since each point of $\partial E$ has a neighborhood with one segment only. So two of them are neighbors, and the strip between them lies in $E$ or in the complement. We may suppose that it lies in $E$, because the complement of $E$ is a minimizer too. Let $d$ be its width. Remove from $E$ a rectangle of length $L > d$ in the closed strip. This saves $2L - 2d > 0$, as in @ex:mnsr-strip. This is a contradiction, so $\partial E$ is one line. The set $E$ lies on one side of it, and it is a half-plane.
:::

::: solution exr:mnsr-difference
Let $G(p) = \sqrt{1 + |p|^2}$ and $p_s = \nabla u + s \nabla w$. Then
$$ \nabla G(\nabla v) - \nabla G(\nabla u) = \int_0^1 \frac{d}{ds} \nabla G(p_s) \, ds = A \nabla w , \qquad A(z) = \int_0^1 D^2G(p_s(z)) \, ds . $$
The divergence of the left side is $0$, because $u$ and $v$ solve the equation. The matrix
$$ D^2G(p) = \frac{1}{\sqrt{1 + |p|^2}} \Big( I - \frac{p p^T}{1 + |p|^2} \Big) $$
is symmetric. Its eigenvalue in the direction $p$ is $(1 + |p|^2)^{-3/2}$, and it is $(1 + |p|^2)^{-1/2}$ orthogonal to $p$. So $A(z)$ is symmetric and positive definite.
:::

::: solution exr:mnsr-limit
1. Each compact set lies in $B(0, R_j)$ for large $j$. So @thm:mnsr-compactness with $U = \mathbb{R}^n$ gives a subsequence with a limit $E$, which is a minimizer in $\mathbb{R}^n$. By part 4 with $x_j = 0$ we have $0 \in \partial E$. So $|E \cap B(0, r)| \ge c_n r^n$ and $|B(0, r) \setminus E| \ge c_n r^n$ for all $r$, and both volumes are infinite.
2. The balls $E_j = B(\frac1j e_1, \frac1j)$ have $0 \in \partial E_j$ and $P(E_j) = n \omega_n j^{1-n} \to 0$. They converge to the empty set.
:::

::: solution exr:mnsr-ball-almost
The empty set is a competitor in a large ball, and $P(\emptyset) = 0 < P(B)$. So $B$ is no minimizer.

The field $X$ is Lipschitz with $|X| \le 1$, and $X = \nu_B$ on $\partial B$. Its divergence is $\frac n\rho$ for $|y| < \rho$ and $\frac{n-1}{|y|}$ for $|y| > \rho$. So $0 \le \operatorname{div} X \le \frac n\rho$ almost everywhere. Let $X_h$ be the convolution of $X$ with a mollifier. It is smooth with the same bounds, and $X_h \to X$ uniformly. Let $F$ be a competitor for $B$ in the ball $W$ with $P(F; W) < \infty$, and take $\zeta \in C_c^\infty(W)$ with $0 \le \zeta \le 1$ and $\zeta = 1$ near $\overline{B \Delta F}$. By @eq:fper-normal
$$ \int \zeta \, d|D1_F| - \int \zeta X_h \cdot \nu_B \, d|D1_B| \ge \int_F \operatorname{div}(\zeta X_h) \, dy - \int_B \operatorname{div}(\zeta X_h) \, dy . $$
The two sets differ only where $\zeta = 1$. So the right side is
$$ \int_{F \setminus B} \operatorname{div} X_h \, dy - \int_{B \setminus F} \operatorname{div} X_h \, dy \ge -\frac n\rho |B \setminus F| . $$
Let $h \to 0$. Then $\int \zeta \, d|D1_B| \le \int \zeta \, d|D1_F| + \frac n\rho |B \Delta F|$, and outside $\overline{B \Delta F}$ the two measures agree. This is @eq:mnsr-almost with $\Lambda = \frac n\rho$ for each radius.

For $F = \emptyset$ in a large ball @eq:mnsr-almost says $n \omega_n \rho^{n-1} \le \Lambda \omega_n \rho^n$, that is $\Lambda \ge \frac n\rho$.
:::

::: solution exr:mnsr-scherk-newton
The program gives the following largest errors.

| steps on a side | $L = 1$ | $L = 1.3$ | $L = 1.5$ |
| --- | --- | --- | --- |
| $8$ | $0.00069$ | $0.0101$ | $0.110$ |
| $16$ | $0.00018$ | $0.0036$ | $0.078$ |
| $32$ | $0.00005$ | $0.0009$ | $0.029$ |

Newton's method needs $4$, $5$ and $6$ steps for $\tau = 10^{-10}$. For $L = 1.3$ the last quotient of the errors is $3.94$, so the order $2$ is visible. For $L = 1.5$ the quotients are $1.4$ and $2.7$, and the grid is too coarse for the rule. The largest gradient is $\sqrt2 \tan L$, at the corners. It is $2.2$ for $L = 1$, $5.1$ for $L = 1.3$ and $19.9$ for $L = 1.5$. The higher derivatives, which decide the error of the differences, grow faster still. For $L \to \frac\pi2$ they have no bound.
:::

::: solution exr:mnsr-monotone
Let $B_r = B(0, r)$. By the theorem of Sard, applied to $|y|$ on $\partial E \setminus \{ 0 \}$, the sphere $\partial B_r$ meets $\partial E$ transversally for almost every $r$. We take such an $r$, and we may ask that $p$ is differentiable at $r$. Then $\Gamma = \partial E \cap \partial B_r$ is a compact smooth hypersurface of the sphere. Let $F$ agree with $E$ outside $B_r$, and in $B_r$ let it be the cone $\{ sy : y \in E \cap \partial B_r, \, 0 < s < 1 \}$. On both sides of the sphere $F$ has the trace $E \cap \partial B_r$. So the sphere carries no perimeter of $F$. The boundary in $B_r$ is the cone over $\Gamma$, and its area is
$$ P(F; B_r) = \int_0^r \Big( \frac sr \Big)^{n-2} \mathcal{H}^{n-2}(\Gamma) \, ds = \frac{r}{n-1} \, \mathcal{H}^{n-2}(\Gamma) . $$
The set $F$ is a competitor, so $p(r) \le P(F; B_r)$.

Let $\nabla^T |y|$ be the tangential gradient on $\partial E$. Its length is at most $1$. The coarea formula on the part of $\partial E$ where it is not $0$ gives
$$ p(\sigma) - p(\rho) \ge \int_\rho^\sigma \int_{\partial E \cap \partial B_r} \frac{1}{\big| \nabla^T |y| \big|} \, d\mathcal{H}^{n-2} \, dr \ge \int_\rho^\sigma \mathcal{H}^{n-2}(\partial E \cap \partial B_r) \, dr . $$
So $p'(r) \ge \mathcal{H}^{n-2}(\partial E \cap \partial B_r)$ for almost every $r$. Together $p \le \frac{r}{n-1} p'$.

By @prop:mnsr-density $p > 0$. The function $\log p$ does not decrease, so for $\rho < \sigma$
$$ \log p(\sigma) - \log p(\rho) \ge \int_\rho^\sigma \frac{p'}{p} \, dr \ge (n-1) \log \frac\sigma\rho . $$
This says that $\rho^{1-n} p(\rho) \le \sigma^{1-n} p(\sigma)$.
:::

::: solution exr:mnsr-density-gap
By part 1 of @thm:mnsr-cones $\Theta(E, x) \ge 1$. Suppose that there is no such $\varepsilon$. Then there are minimizers $E_j$ in open sets $U_j \subset \mathbb{R}^n$ and points $x_j \in \operatorname{sing}(E_j)$ with $\Theta(E_j, x_j) \to 1$. Let $C_j$ be a blow-up cone of $E_j$ at $x_j$. By @lem:mnsr-singular-limits it is a singular minimizing cone, and $P(C_j; B(0, s)) = \Theta(E_j, x_j) \, \omega_{n-1} s^{n-1}$ for all $s > 0$.

By @thm:mnsr-compactness a subsequence of $C_j$ converges to a minimizer $C$ in $\mathbb{R}^n$. We have $0 \in \operatorname{sing}(C)$ by @lem:mnsr-singular-limits. For all $s$ except countably many $P(C; \partial B(0, s)) = 0$, and so $P(C; B(0, s)) = \lim_j P(C_j; B(0, s)) = \omega_{n-1} s^{n-1}$. Hence $\Theta(C, 0) = 1$, and $0$ is a regular point of $C$ by @cor:mnsr-regular-cone. This is a contradiction. If $\mathbb{R}^n$ has no singular minimizer, then there is nothing to show, and each $\varepsilon$ works.
:::

::: solution exr:mnsr-lean
```lean
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Tactic

theorem cut_saves (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : -1 < c) :
    Real.sqrt (a ^ 2 + b ^ 2 - 2 * a * b * c) < a + b := by
  rw [Real.sqrt_lt' (by positivity)]
  nlinarith [mul_pos (mul_pos ha hb) (by linarith : (0 : ℝ) < 1 + c)]
```
The proof compares squares: $(a + b)^2 - (a^2 + b^2 - 2abc) = 2ab(1 + c) > 0$. With $c = \cos \theta$ the left side is the length of the chord between the points at the distances $a$ and $b$ on the two rays. So each cut through a corner with $0 < \theta < 180°$ saves something, also with different distances.
:::

::: solution exr:mnsr-plane-of-singular-points
1. By part 2 of @thm:mnsr-dimension-reduction $\operatorname{sing}(C)$ has no limit point. It is invariant under dilations, so it contains no point except $0$, and $\operatorname{sing}(C) = \{ 0 \}$. We use @lem:mnsr-product twice: $E$ is a minimizer, and $\operatorname{sing}(E) = \{ 0 \} \times \mathbb{R}^2$. In the closed unit ball this is a disc, and its measure is $\pi$. The dimension is $2 = (N + 2) - N$. So the bound is attained.
2. The set $E$ does not change under translations by $(0, q)$ and under dilations. So $E_{(0,q),r} = E$ for all $r$, and the only blow-up cone is $E$. The points $(y, q)$ with $y \ne 0$ are regular, so there the blow-up cone is the half-space $\{ (z, q') : z \cdot \nu_C(y) < 0 \}$.
3. The point $0$ is a null set for $\mathcal{H}^2$. So by @lem:mnsr-content there is a $p \in \operatorname{sing}(K)$ with $p \ne 0$ and a blow-up cone $K^*$ at $p$ with $\mathcal{H}^2(\operatorname{sing}(K^*)) > 0$. By @lem:mnsr-split, after a rotation, $K^* = K' \times \mathbb{R}$ and $\operatorname{sing}(K^*) = \operatorname{sing}(K') \times \mathbb{R}$, where $K'$ is a minimizing cone in $\mathbb{R}^{N+1}$. If $\mathcal{H}^1(\operatorname{sing}(K')) = 0$, then @eq:mnsr-product-cover with $\sigma = 2$ gives $\mathcal{H}^2(\operatorname{sing}(K^*)) = 0$. So $\mathcal{H}^1(\operatorname{sing}(K')) > 0$, and there is a point $q \ne 0$ in $\operatorname{sing}(K')$. By @lem:mnsr-split a blow-up cone of $K'$ at $q$ is $C' \times \mathbb{R}$ with a singular minimizing cone $C'$ in $\mathbb{R}^N$. The same radii at the point $(q, 0)$ of $K^* = K' \times \mathbb{R}$ give the blow-up cone $C' \times \mathbb{R} \times \mathbb{R} = C' \times \mathbb{R}^2$.
4. If $\operatorname{sing}(K) = \{ 0 \}$, then there is no point $p \ne 0$, and the blow-up at $0$ is $K$ again. No step makes the dimension smaller.
:::
