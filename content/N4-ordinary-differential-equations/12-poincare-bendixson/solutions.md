---
title: Solutions
---

## Check yourself

::: answer chk:pbt-cycles
1. The circles $r = 1$ and $r = 2$, where $r' = 0$. For $0 < r < 1$ we have $r' < 0$, for $1 < r < 2$ we have $r' > 0$, and for $r > 2$ again $r' < 0$. So the solutions move away from $r = 1$ on both sides, which repels, and towards $r = 2$ on both sides, which attracts.
2. If $\mathbf{x}(t)$ is a periodic solution, so is $c \, \mathbf{x}(t)$ for every $c > 0$. So every neighbourhood of a periodic orbit contains other periodic orbits, and none of them is a limit cycle.
3. $E = \frac12 (x^2 + y^2)$ has $E' = \mu (1 - x^2) y^2$, which is $1 \cdot (1 - 4) \cdot 1 = -3$ at $(2, 1)$. The energy decreases.
:::

::: answer chk:pbt-limit-sets
1. The solution is $(\cos t, \sin t)$, so $\omega(\boldsymbol{\xi})$ is the unit circle.
2. Every solution $(x_0 e^{-t}, y_0 e^{t})$ exists for all $t \ge 0$. If $y_0 \ne 0$ it leaves every bounded set and $\omega(\boldsymbol{\xi})$ is empty. If $y_0 = 0$ it tends to $\mathbf{0}$, and $\omega(\boldsymbol{\xi}) = \{ \mathbf{0} \}$.
3. No. The solution then lies in a compact set, and by @thm:pbt-limit-set its limit set is connected, which a set of two points is not.
:::

::: answer chk:pbt-theorem
1. Its limit set contains equilibria: the four corners of the square are in it.
2. A periodic orbit. The closure of the orbit is a compact set in the plane, so @thm:pbt-poincare-bendixson applies, and no equilibrium can lie in the limit set.
3. The solution $(1 + t, 0)$ lies in no compact set, and its $\omega$-limit set is empty.
:::

::: answer chk:pbt-transversals
1. For the first system $\mathbf{f}(s, 0) = (0, -s)$, which is $\mathbf{0}$ at the end $s = 0$ of the closed segment, so it is not a transversal. The segment $\{ (s, 0) : a < s < 2 \}$ with $a > 0$ is one. For $x' = x$, $y' = y$ the field $(s, 0)$ is parallel to the segment, so it is not a transversal.
2. Through the equilibria. There $\mathbf{f} = \mathbf{0}$, and $\mathbf{n} \cdot \mathbf{f} = 0$ for every $\mathbf{n}$. Through every other point there is one, as shown after @def:pbt-transversal.
3. If $\mathbf{x}(t^*) = \mathbf{x}(\sigma)$ with $\sigma \in [t_1, t_2]$, then by uniqueness $\mathbf{x}(t^* - r) = \mathbf{x}(\sigma - r)$. For small $r > 0$ this point lies on the arc unless $\sigma = t_1$, but it is not on $C$ by the choice of $t^*$. So the only point of the arc that the solution can reach again is $\mathbf{q}_1$, which also lies on the segment.
:::

::: answer chk:pbt-trapping
1. On the circle $r = 2$, $r' = 2(1 - 4) < 0$, so the field points strictly into the disc, and it is a trapping region by @lem:pbt-boundary. Its only equilibrium is $\mathbf{0}$, with the Jacobian matrix $\begin{pmatrix} 1 & -1 \\ 1 & 1 \end{pmatrix}$ of trace $2$ and determinant $2$, so it repels. The hypotheses hold, and the theorem finds the unit circle.
2. The annulus contains no equilibrium, so no limit set of a solution in it can contain one.
3. $dE/dt = -x F(x) = -2 \cdot \big( \frac83 - 2 \big) = -\frac43$. The energy decreases.
:::

::: answer chk:pbt-poincare-map
1. One turn multiplies the distance by about $0.2$. Since $0.2^k = 10^{-6}$ for $k = 6 / \log_{10} 5 \approx 8.6$, it takes about $9$ turns.
2. The divergence of $J \nabla H = (H_y, -H_x)$ is $H_{yx} - H_{xy} = 0$, so the integral is $0$ and $P'(0) = 1$. This fits the families of closed orbits of such systems.
3. $(3 - 2\ln 2) \cdot 5 = 8.07$, which is $3.54$ below $11.61$. The correction $7.014 \cdot 5^{-1/3} = 4.10$ brings it to $12.17$.
:::

::: answer chk:pbt-next
1. With $a = 2/3$ the solution returns to its start when both $t$ and $\frac23 t$ are integers, first at $t = 3$. So each orbit is periodic with the period $3$, and $\omega(\boldsymbol{\xi})$ is the orbit of $\boldsymbol{\xi}$.
2. The step that uses the Jordan curve theorem in @thm:pbt-monotone. A closed curve on the torus need not separate it, so the solution can return to the transversal on either side of its earlier crossings.
3. The forced pendulum is not autonomous. As an autonomous system it has the time as a third variable, and in three dimensions the theorem does not hold.
:::

## Exercises

::: solution exr:pbt-polar-cycle
The radius is constant where $r' = 0$, so the periodic orbits are the circles $r = 1$, $r = 2$ and $r = 3$. The sign of $r'$ is positive on $(0, 1)$, negative on $(1, 2)$, positive on $(2, 3)$ and negative on $(3, \infty)$. So the solutions move towards $r = 1$ and $r = 3$ from both sides, and these two cycles attract, while they move away from $r = 2$ on both sides, and this cycle repels. For $|\boldsymbol{\xi}| = \frac52$ the radius increases to $3$, so $\omega(\boldsymbol{\xi})$ is the circle $r = 3$. Backwards in time it decreases to $2$, so $\alpha(\boldsymbol{\xi})$ is the circle $r = 2$.
:::

::: solution exr:pbt-linear-omega
All solutions exist for all $t$. Each limit set of $\mathbf{0}$ is $\{ \mathbf{0} \}$; let $\boldsymbol{\xi} = (x_0, y_0) \ne \mathbf{0}$.

1. The solution $(x_0 e^{-t}, y_0 e^{-2t})$ tends to $\mathbf{0}$, so $\omega(\boldsymbol{\xi}) = \{ \mathbf{0} \}$. As $t \to -\infty$ it leaves every bounded set, so $\alpha(\boldsymbol{\xi})$ is empty.
2. The orbit is the circle of radius $|\boldsymbol{\xi}|$, run with period $2\pi$, and $\omega(\boldsymbol{\xi}) = \alpha(\boldsymbol{\xi})$ is this circle.
3. The solution is $(x_0 e^{t}, y_0 e^{-t})$. $\omega(\boldsymbol{\xi}) = \{ \mathbf{0} \}$ if $x_0 = 0$ and is empty otherwise. $\alpha(\boldsymbol{\xi}) = \{ \mathbf{0} \}$ if $y_0 = 0$ and is empty otherwise.
4. In polar coordinates $r' = -r$ and $\theta' = 1$, so $r = r_0 e^{-t}$. Thus $\omega(\boldsymbol{\xi}) = \{ \mathbf{0} \}$ and $\alpha(\boldsymbol{\xi})$ is empty.
:::

::: solution exr:pbt-is-transversal
1. With $\mathbf{v} = (1, 0)$ and $\mathbf{n} = (0, 1)$ we get $\mathbf{n} \cdot \mathbf{f}(s, 1) = -s - 1$. It has no zero on $[-c, c]$ exactly when $c < 1$. So the segment is a transversal for $0 < c < 1$.
2. Here $\mathbf{n} \cdot \mathbf{f}(s, 0) = -\sin s$. The closure of the first segment contains the equilibrium $(0, 0)$, so it is not a transversal. On $[\frac12, 1]$ we have $\sin s > 0$, so the second one is.
3. $\mathbf{f}(s, 0) = (0, -s)$. On a closed segment $[a, b]$ with $0 < a$ it is nowhere parallel to $(1, 0)$, and with $\mathbf{n} = (0, -1)$ we have $\mathbf{n} \cdot \mathbf{f} = s > 0$. So the orbits cross from $y > 0$ to $y < 0$, downward, and run clockwise around $\mathbf{0}$.
:::

::: solution exr:pbt-annulus
1. $r r' = x x' + y y' = x^2 + y^2 - (x^2 + y^2)(x^2 + 2y^2) = r^2 - r^4 (1 + \sin^2 \theta)$, and $r^2 \theta' = x y' - y x' = x^2 + y^2$, since the cubic terms cancel: $-x y (x^2 + 2y^2) + y x (x^2 + 2y^2) = 0$.
2. Since $1 \le 1 + \sin^2 \theta \le 2$, on the circle $r = \frac12$ we have $r' \ge \frac12 (1 - \frac12) > 0$, and on the circle $r = 2$ we have $r' \le 2 (1 - 4) < 0$. So the field points strictly into $K = \{ \frac12 \le r \le 2 \}$, which is a trapping region by @lem:pbt-boundary. Since $\theta' = 1$, $K$ has no equilibrium. By @thm:pbt-poincare-bendixson, $\omega(\boldsymbol{\xi})$ is a periodic orbit for every $\boldsymbol{\xi} \in K$.
3. At the point of a periodic orbit where $r$ is smallest, $r' = 0$, so $r^2 (1 + \sin^2 \theta) = 1$ and $r = (1 + \sin^2 \theta)^{-1/2} \ge 1/\sqrt2$. At the point where $r$ is largest, also $r' = 0$, and $r \le 1$. So the orbit lies in $1/\sqrt2 \le r \le 1$.
:::

::: solution exr:pbt-polar-map
1. The radial equation is logistic, with the solution $r(t) = \big( 1 + (r_0^{-1} - 1) e^{-t} \big)^{-1}$. Since $\theta' = 1$, the return time is $2\pi$, and
$$ P(r_0) = \big( 1 + (r_0^{-1} - 1) e^{-2\pi} \big)^{-1} . $$
2. The denominator decreases in $r_0$, so $P$ increases. $P(r_0) = r_0$ means $(r_0^{-1} - 1)(1 - e^{-2\pi}) = 0$, so $r_0 = 1$. The derivative is $P'(r_0) = e^{-2\pi} r_0^{-2} \big( 1 + (r_0^{-1} - 1) e^{-2\pi} \big)^{-2}$, which is $e^{-2\pi}$ at $r_0 = 1$.
3. With $\partial r / \partial x = x/r$, the divergence is $2(1 - r) - x^2/r - y^2/r = 2 - 3r$, which is $-1$ on the unit circle. @eq:pbt-multiplier gives $P'(1) = e^{-2\pi}$.
:::

::: solution exr:pbt-multiplier
1. The derivative of the flow of $r' = r h(r)$ with respect to $r_0$ solves the linear equation $u' = \big( h(r) + r h'(r) \big) u$, $u(0) = 1$, along the solution. At $r = \rho$ the coefficient is $\rho h'(\rho)$, and the return time is $2\pi$, so $P'(\rho) = e^{2\pi \rho h'(\rho)}$.
2. The field is $x' = x h(r) - y$, $y' = y h(r) + x$. The divergence is $2h(r) + x h'(r) \frac{x}{r} + y h'(r) \frac{y}{r} = 2h(r) + r h'(r)$. On $r = \rho$ it equals $\rho h'(\rho)$, and its integral over the period $2\pi$ gives part 1.
3. $h(r) = (1 - r^2)(r^2 - 4)$ has $h'(r) = -2r(r^2 - 4) + 2r(1 - r^2)$, so $h'(1) = 6$ and $h'(2) = -12$. The multipliers are $e^{12\pi}$ for $r = 1$, which repels, and $e^{-48\pi}$ for $r = 2$, which attracts.
:::

::: solution exr:pbt-connected
Write $\mathbf{f} = J \nabla H - \varepsilon H \nabla H$ with $\nabla H = \big( -\frac{2x}{1 + y^2}, -\frac{2y (1 - x^2)}{(1 + y^2)^2} \big)$.

1. On the line $x = 1$ we have $H = 0$ and $H_y = 0$, so $\mathbf{f} = (H_y, -H_x) = (0, \frac{2}{1 + y^2})$. The function $(1, y(t))$ with $y + y^3/3 = 2t + c$ is a solution, and $y$ runs through all of $\mathbb{R}$, so the line is one orbit. The line $x = -1$ is one orbit run downward. A solution that starts in $S$ cannot reach these lines, since it would then be one of these orbits, so $S$ is invariant.
2. $\frac{d}{dt} H = \nabla H \cdot J \nabla H - \varepsilon H \lVert \nabla H \rVert^2 = -\varepsilon H \lVert \nabla H \rVert^2$. The vectors $J \nabla H$ and $\nabla H$ are orthogonal and have the same length, so $\mathbf{f} = \mathbf{0}$ only where $\nabla H = \mathbf{0}$. In $S$ this means $x = 0$ and $y = 0$.
3. In $S$, $0 < H < 1$ except at $\mathbf{0}$, where $H = 1$. Along the solution $H$ decreases, so it has a limit $h \le H(\boldsymbol{\xi}) < 1$. If $\mathbf{q} \in \omega(\boldsymbol{\xi}) \cap S$, then $H = h$ on the whole orbit of $\mathbf{q}$, which lies in $\omega(\boldsymbol{\xi})$ by invariance. So $\frac{d}{dt} H = 0$ there, $\nabla H(\mathbf{q}) = \mathbf{0}$, and $\mathbf{q} = \mathbf{0}$, which contradicts $H(\mathbf{0}) = 1 > h$.
4. By part 3, $\omega(\boldsymbol{\xi})$ lies in $\bar S \setminus S$, the union of the two lines. A point $(1, y_0)$ lies in it if the solution passes closer and closer to it at later and later times. The loops come within any distance of the line $x = 1$ along stretches that reach ever larger $|y|$, so this holds for every $y_0$, and in the same way on $x = -1$. The limit set is not connected, but the solution is not bounded, so @thm:pbt-limit-set does not apply.
:::

::: solution exr:pbt-torus
1. If $\{ j a \} = \{ k a \}$ with $j < k$, then $(k - j) a$ is an integer and $a$ is rational.
2. The $N + 1$ numbers $\{ k a \}$, $0 \le k \le N$, lie in the $N$ intervals $[\frac{i}{N}, \frac{i + 1}{N})$, so two of them, $\{ j a \}$ and $\{ k a \}$ with $j < k$, lie in the same one. Let $m = k - j \ge 1$. Then $\{ m a \}$ equals $\{ k a \} - \{ j a \}$ or $1 + \{ k a \} - \{ j a \}$, so it lies in $[0, \frac1N)$ or in $(1 - \frac1N, 1)$. It is not $0$ by part 1.
3. Let $\delta = \{ m a \} \in (0, \frac1N)$. The numbers $\{ i m a \} = i \delta$, $0 \le i < 1/\delta$, run through $[0, 1)$ with steps of size $\delta$, so every interval of length $\frac1N$ contains one of them. If $\{ m a \} = 1 - \delta$, the numbers $\{ i m a \} = 1 - i \delta$ do the same. As $N$ is arbitrary, the set is dense. The numbers $\{ k a \}$ with $k \ge K$ are the numbers $\{ K a \} + \{ k a \}$ modulo $1$, a rotation of the same set, so they are dense too. Now let $(u, v)$ be a point of the torus and $\boldsymbol{\xi} = (\theta_1, \theta_2)$. Take $\tau \in [0, 1)$ with $\theta_1 + \tau \equiv u$. At the times $t = \tau + k$ the solution is at $(u, \theta_2 + \tau a + k a)$, and for infinitely many $k$ the second coordinate comes within any given distance of $v$ modulo $1$. So $(u, v) \in \omega(\boldsymbol{\xi})$.
:::

::: solution exr:pbt-glycolysis-corners
1. On the left side $x' = a y$ vanishes only at $(0, 0)$. On the top $y' = -x^2 b/a$ vanishes only at $(0, b/a)$. On the slanted side $(x + y)' = b - x$ vanishes only at $(b, b/a)$. On the vertical side $x = x_c$, the derivative $x' = -x_c + y (a + x_c^2)$ vanishes only at the top $(x_c, y_c)$ with $y_c = x_c / (a + x_c^2)$. On the bottom $y' = b > 0$.
2. At $(0, 0)$ the field is $(0, b)$, and $x'' = -x' + a y' + 2 x x' y + x^2 y' = a b > 0$ there. So $y \approx b t$ and $x \approx \frac12 a b t^2$, inside $K$. At $(0, b/a)$, $x' = b > 0$ and $y' = 0$. Differentiating $y' = b - a y - x^2 y$ gives $y'' = -a y' - 2 x x' y - x^2 y' = 0$ and $y''' = -a y'' - 2 x'^2 y - 4 x x' y' - 2 x x'' y - x^2 y'' = -2 b^2 \cdot \frac{b}{a} < 0$. So $y(t) = \frac{b}{a} - \frac{b^3}{3a} t^3 + O(t^4)$ falls below the top while $x$ grows, inside $K$. At $(b, b/a)$ the field is $\frac{b^3}{a} (1, -1)$, along the slanted side, and $(x + y)'' = -x' < 0$, so $x + y$ falls below $b + b/a$ while $x$ grows past $b$ and $y$ falls below $b/a$. At $(x_c, y_c)$, $x' = 0$ and $y' = b - y_c (a + x_c^2) = b - x_c < 0$. Then $x'' = -x' + y' (a + x^2) + 2 x x' y = (b - x_c)(a + x_c^2) < 0$, so $x$ falls below $x_c$, and $y$ falls below $y_c$ with $(x + y)' < 0$. In each case the solution stays in $K$ for small $t > 0$, and @lem:pbt-boundary applies.
3. The point solves $x + x / (a + x^2) = b + b/a = 8.1$. At $x = 7.9$ the left side is $8.0264 < 8.1$, and at $x = 8$ it is $8.1248 > 8.1$. Bisection gives $x_c = 7.9748$ and $y_c = 0.1252$.
:::

::: solution exr:pbt-compute
With @alg:pbt-poincare-map on the positive $x$ axis, steps $h$ from $0.004$ for $\mu \le 1$ down to $0.0005$ for $\mu = 10$, and the secant method on $P(s) - s$:

| $\mu$ | $s^*$ | $T$ | $(3 - 2\ln 2)\mu$ | $\int_0^T \operatorname{div} \mathbf{f}$ |
|---|---|---|---|---|
| $0.1$ | $2.0001$ | $6.2871$ | $0.161$ | $-0.629$ |
| $0.5$ | $2.0025$ | $6.3807$ | $0.807$ | $-3.240$ |
| $1$ | $2.0086$ | $6.6633$ | $1.614$ | $-7.059$ |
| $2$ | $2.0199$ | $7.6299$ | $3.227$ | $-18.18$ |
| $5$ | $2.0215$ | $11.612$ | $8.069$ | $-85.45$ |
| $10$ | $2.0143$ | $19.078$ | $16.137$ | $-311.8$ |

1. For small $\mu$ the period is close to $2\pi = 6.2832$, and for large $\mu$ it approaches $(3 - 2\ln 2)\mu$ slowly: at $\mu = 10$ the leading term misses by $2.94$, or $15\%$.
2. The largest value of $x$ is taken where $x' = y = 0$, so it is $s^*$, and by the symmetry the largest $|x|$ is $s^*$ too. It stays within $0.022$ of $2$ for all these $\mu$.
3. For $\mu \le 2$ a central difference of $P$ with $\delta = 10^{-3}$ gives the same numbers as the integral to three digits. For $\mu = 5$ and $\mu = 10$ the multiplier $e^{-85}$ or $e^{-312}$ is far below the rounding error of $P$, and the difference quotient returns rounding noise; only the integral gives the multiplier.
:::

::: solution exr:pbt-lean
The radial field vanishes at $r = 1$, which `norm_num` checks. The derivative of a constant is $0$, `hasDerivAt_const`, and rewriting the target with the first theorem finishes the second. For the limit set, `mem_omegaLimit_iff_frequently` says that $\mathbf{p}$ lies in `omegaLimit atTop ϕ {p}` when every neighbourhood $n$ of $\mathbf{p}$ meets $\varphi_t(\{ \mathbf{p} \})$ for arbitrarily large $t$. Here $\varphi_t(\mathbf{p}) = \mathbf{p} \in n$ for every $t$. The file was checked against Mathlib.

```lean
import Mathlib

open Filter Topology

theorem radial_field_one : (1 : ℝ) * (1 - 1 ^ 2) = 0 := by norm_num

theorem radius_one_solves (t : ℝ) :
    HasDerivAt (fun _ : ℝ => (1 : ℝ)) ((1 : ℝ) * (1 - 1 ^ 2)) t := by
  rw [radial_field_one]
  exact hasDerivAt_const t 1

theorem fixed_mem_omegaLimit {α : Type*} [TopologicalSpace α]
    (ϕ : ℝ → α → α) (p : α) (h : ∀ t, ϕ t p = p) :
    p ∈ omegaLimit atTop ϕ {p} := by
  rw [mem_omegaLimit_iff_frequently]
  intro n hn
  refine Frequently.of_forall fun t => ⟨p, rfl, ?_⟩
  show ϕ t p ∈ n
  rw [h t]
  exact mem_of_mem_nhds hn
```
:::

::: solution exr:pbt-semistable
1. $r' = 0$ at $r = 1$, so the unit circle is a periodic orbit. For $0 < r < 1$, $r' > 0$ and $r$ increases to a limit $\le 1$, which must be a zero of $r(1 - r)^2$, so it is $1$. For $r_0 > 1$, $r' \ge r_0 (r_0 - 1)^2 > 0$ as long as $r \ge r_0$, so $r$ increases without bound.
2. Here $h(r) = (1 - r)^2$ and $h'(1) = 0$, so $P'(1) = e^0 = 1$ by @exr:pbt-multiplier. The divergence $2h + r h' = 2(1 - r)^2 - 2r(1 - r)$ vanishes on $r = 1$, so @eq:pbt-multiplier also gives $1$.
3. It is a limit cycle, since the annulus $\frac12 < r < 2$ contains no other periodic orbit. It is not attracting, since solutions starting outside it leave every bounded set. It is not repelling, since solutions starting inside it approach it.
:::

::: solution exr:pbt-omega-intersection
Write $T_s = \{ \varphi_t(\boldsymbol{\xi}) : t \ge s \}$.

1. If $\varphi_{t_k}(\boldsymbol{\xi}) \to \mathbf{q}$ with $t_k \to \infty$, then for each $s$ all but finitely many of these points lie in $T_s$, so $\mathbf{q} \in \overline{T_s}$. Conversely, if $\mathbf{q} \in \overline{T_k}$ for each integer $k$, there is a $t_k \ge k$ with $|\varphi_{t_k}(\boldsymbol{\xi}) - \mathbf{q}| < 1/k$, so $\mathbf{q} \in \omega(\boldsymbol{\xi})$.
2. An intersection of closed sets is closed.
3. The tails of $\varphi_s(\boldsymbol{\xi})$ are $T_{s + s'}$, $s' \ge 0$. Since the tails decrease, the intersection of the closures of $T_u$ over $u \ge s$ equals that over $u \ge 0$.
4. If the solution of $\boldsymbol{\xi}$ lies in $K$ for all $t \le 0$, then $\alpha(\boldsymbol{\xi})$ is a nonempty, compact, connected and invariant subset of $K$, and $\operatorname{dist}(\varphi_t(\boldsymbol{\xi}), \alpha(\boldsymbol{\xi})) \to 0$ as $t \to -\infty$. The solution of $\mathbf{y}' = -\mathbf{f}(\mathbf{y})$ from $\boldsymbol{\xi}$ is $\mathbf{y}(t) = \varphi_{-t}(\boldsymbol{\xi})$, which lies in $K$ for $t \ge 0$. Its $\omega$-limit set is $\alpha(\boldsymbol{\xi})$, and the orbits of the two fields are the same sets, so @thm:pbt-limit-set for $-\mathbf{f}$ gives the statement.
:::

::: solution exr:pbt-encloses
1. Take any $\boldsymbol{\xi} \in K$. Its solution stays in $K$, and $\omega(\boldsymbol{\xi}) \subseteq K$ contains no equilibrium, so it is a periodic orbit $\Gamma$ by @thm:pbt-poincare-bendixson.
2. By @thm:phpl-orbit-encloses the inside of $\Gamma$ contains an equilibrium, which is not in $K$. The set $\{ r > b \}$ is connected, unbounded and disjoint from $\Gamma$, so it lies outside $\Gamma$. So the equilibrium lies in the disc $r < a$. This disc is connected and disjoint from $\Gamma$, and it meets the inside of $\Gamma$, so it lies inside $\Gamma$.
3. By @exr:phpl-dulac-annulus with $B = 1$ on the ring $D = \{ a' < r < b' \}$, for $a'$ slightly below $a$ and $b'$ slightly above $b$ where the divergence is still negative, $D$ contains at most one closed orbit. Part 1 gives one.
:::

::: solution exr:pbt-saddle-square
Let $\mathbf{f} = J \nabla H - \varepsilon H \nabla H$ with $H = \sin x \sin y$. Its derivative is $D\mathbf{f} = J D^2 H - \varepsilon (H D^2 H + \nabla H \nabla H^{\mathsf{T}})$.

1. Each side of $Q$ is a union of orbits: the corners are equilibria and the open sides are orbits, as shown after @eq:pbt-saddle-cycle. A solution that starts on the boundary stays on it, and @lem:pbt-boundary shows that the compact set $Q$ is a trapping region.
2. At $\mathbf{c}$, $\nabla H = \mathbf{0}$, $H = 1$ and $D^2 H = -I$, so $D\mathbf{f} = -J + \varepsilon I = \begin{pmatrix} \varepsilon & -1 \\ 1 & \varepsilon \end{pmatrix}$, with the eigenvalues $\varepsilon \pm i$: a repelling focus. At $(0, 0)$, $H = 0$, $\nabla H = \mathbf{0}$ and $D^2 H = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, so $D\mathbf{f} = J D^2 H = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, a saddle. At the other corners $D^2 H = \pm \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, so they are saddles too.
3. Inside $Q$, $\frac{d}{dt} H = -\varepsilon H \lVert \nabla H \rVert^2 < 0$ away from $\mathbf{c}$. On a periodic orbit $H$ would return to its value, which is impossible for a strictly decreasing function. The boundary consists of equilibria and of orbits that are not closed.
4. The corners are equilibria in $Q$ that do not repel, so @thm:pbt-trapping does not apply.
:::

::: solution exr:pbt-lienard-apply
1. $g(x) = \mu (x^4 - 1)$ is even and $h(x) = x$ is odd and positive for $x > 0$. $G(x) = \mu (x^5/5 - x) = \mu x (x^4/5 - 1)$ is negative on $(0, a)$ with $a = 5^{1/4}$. On $(a, \infty)$ it is positive, increasing since $G' = g > 0$ for $x > 1$, and it tends to $\infty$. By @prop:pbt-lienard there is exactly one periodic orbit.
2. The Rayleigh system is $x' = y$, $y' = -x + (1 - y^2) y$. By @exr:phpl-lienard, along its solutions $u = \sqrt3 \, y$ and $w = u'$ solve the van der Pol system with $\mu = 1$. The map $(x, y) \mapsto (u, w) = \big( \sqrt3 \, y, \sqrt3 (-x + (1 - y^2) y) \big)$ is a diffeomorphism of the plane, with the inverse $y = u/\sqrt3$ and $x = (1 - y^2) y - w/\sqrt3$, and it fixes $\mathbf{0}$. It takes orbits to orbits. So the uniqueness and attraction of the van der Pol cycle carry over to the Rayleigh equation.
3. $G(x) = x^5/5 - \frac53 x^3 + 4x = x \big( \frac15 z^2 - \frac53 z + 4 \big)$ with $z = x^2$. The quadratic has the discriminant $\frac{25}{9} - \frac{16}{5} = -\frac{19}{45} < 0$, so it is positive, and $G > 0$ on $(0, \infty)$, with no sign change. There is no positive zero $a$, and the hypotheses fail. In this case there is no periodic orbit at all: in the Liénard plane $E = \frac12 (x^2 + y^2)$ has $E' = -x G(x) \le 0$, with equality only on the $y$ axis, so $E$ cannot return to its value along a closed orbit.
:::

::: solution exr:pbt-bendixson-paper
1. Bendixson considers a half integral curve that stays in a bounded region. He shows that its limit points form a closed integral curve when no singular point is among them. When there are finitely many singular points, the limit set can also consist of singular points joined by integral curves. These are @thm:pbt-poincare-bendixson and @cor:pbt-general. His $X$ and $Y$ are continuous with continuous first partial derivatives, weaker than the analytic functions of Poincaré.
2. He takes a segment that the curves cross in one direction, as in @def:pbt-transversal. He closes an arc of the curve between two crossings with a piece of the segment and argues that the curve cannot come back into the bounded part. He treats the separation of the plane by this closed curve as known, as was usual at the time; the first rigorous proof of the Jordan curve theorem, by Veblen, appeared in 1905.
3. His criterion says that if $\frac{\partial X}{\partial x} + \frac{\partial Y}{\partial y}$ keeps one sign and is not identically $0$ in a simply connected region, there is no closed integral curve in it. The proof is Green's theorem applied to the region inside the curve. @thm:phpl-dulac is this criterion for the field $B \mathbf{f}$, and Bendixson's case is $B = 1$.
:::

::: solution exr:pbt-vanderpol-paper
1. Van der Pol writes $\ddot v - \varepsilon (1 - v^2) \dot v + v = 0$ for a triode circuit, after scaling the voltage and the time. This is @eq:pbt-van-der-pol with $x = v$ and $\mu = \varepsilon$. The parameter measures the strength of the nonlinear damping, which feeds energy in at small amplitude and takes it out at large amplitude, against the restoring force of the oscillating circuit.
2. The isocline of slope $k$ is the curve $-x + (1 - x^2) y = k y$, that is $y = x / (1 - x^2 - k)$. For $k = 0$ it is $y = x / (1 - x^2)$, with asymptotes at $x = \pm 1$, and the isocline of infinite slope is the $x$ axis. Drawing short strokes of slope $k$ on these curves for $k = 0, \pm 1, \pm 2$ and following them from $(0.5, 0)$ and $(3, 0)$ gives a closed curve through $(\pm 2.01, 0)$ close to @fig:pbt-opening.
3. For large $\varepsilon$ he finds that the period grows in proportion to $\varepsilon$, the time of relaxation, and draws the slow build-ups and fast jumps of @fig:pbt-relaxation. The leading term $(3 - 2\ln 2)\mu$ gives $8.07$ for $\mu = 5$ and $16.14$ for $\mu = 10$, against the computed $11.61$ and $19.08$. With the correction $7.014 \, \mu^{-1/3}$ of @sec:pbt-poincare-map the estimates are $12.17$ and $19.39$, which miss by $5\%$ and $1.6\%$.
:::
