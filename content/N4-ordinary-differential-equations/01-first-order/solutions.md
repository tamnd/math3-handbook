---
title: Solutions
---

## Check yourself

::: answer chk:foe-models
1. The models of cooling and mixing are linear. All four are separable, since in each of them $f$ depends only on the state. The falling body and the population are not linear.
2. For $v > v_T$ the integral is $\frac{v_T}{2} \ln \frac{v + v_T}{v - v_T}$, and the solution is $v(t) = v_T \coth\big( gt/v_T + c \big)$, with $\coth c = 2$, that is $c = \frac12 \ln 3$. The speed decreases to $v_T$ and does not reach it, since $\coth > 1$ on $(0, \infty)$.
3. Here $T - 200 = -190 e^{-kt}$, and $T(4) = 50$ gives $e^{-4k} = 150/190 = 15/19$. So $T(8) = 200 - 190 (15/19)^2 = 200 - 118.4 = 81.6^\circ$.
:::

::: answer chk:foe-isoclines
1. The isocline of slope $c$ is the line $y = t + c$, of slope $1$. The isocline of slope $1$ is $y = t + 1$, and along it the field has the slope of the line itself. So $y = t + 1$ is the solution that is a straight line.
2. For $\beta(t) = t^2$ we have $\beta' = 2t$ and $f(t, \beta) = t^2 - t^2 = 0$. So $\beta' > f(t, \beta)$ for $t > 0$, and $\beta$ is an upper fence. A solution $y = at^2 + bt + c$ needs $2at + b = (a - 1)t^2 + bt + c$ for all $t$, so $a = 1$, $b = 2a = 2$ and $c = b = 2$. The solution is $t^2 + 2t + 2$.
3. The slope $y^2 - t$ is negative where $y^2 < t$, that is to the right of the parabola $t = y^2$, between its two halves $y = \pm\sqrt{t}$. There the solutions decrease.
:::

::: answer chk:foe-exact
1. Here $M = y \cos t + 2t$ and $N = \sin t - 1$, so $M_y = \cos t = N_t$, and the equation is exact on the plane. A potential is $F = y \sin t + t^2 - y$.
2. Here $M_y = 1$ and $N_t = 2$, so $(N_t - M_y)/M = 1/y$ depends only on $y$, and case 2 of @prop:foe-integrating-factor gives $\mu = y$ for $y > 0$. The equation $y^2 + (2ty - y^2 e^y) y' = 0$ is exact, with the potential $F = t y^2 - (y^2 - 2y + 2) e^y$.
3. The level $F = 1$ is the graph of a function of $t$ on the whole line, since $y \mapsto F(t, y)$ is increasing from $-\infty$ to $\infty$. It avoids the origin, where $F = 0$. Away from the origin $N = t^2 + 3y^2 > 0$, so by the implicit function theorem this function is differentiable and solves the equation for all $t$.
:::

::: answer chk:foe-substitutions
1. With $v = y/t$, @eq:foe-homogeneous-v reads $t v' = 1$, so $v = \ln|t| + C$ and $y = t \ln|t| + Ct$. As a linear equation, $y' - y/t = 1$ has the integrating factor $1/t$, and $(y/t)' = 1/t$ gives the same answer.
2. It is a Bernoulli equation with $n = 3$, so $w = y^{-2}$ satisfies $w' - 2w = -2t$.
3. Both sides vanish for $y = 1$. Here $q_1 + 2 q_2 y_1 = -2 + 2 = 0$ and $q_2 = 1$, so @eq:foe-riccati-known is $v' = -1$, $v = C - t$, and $y = 1 + 1/(C - t)$. The equation is $y' = (y - 1)^2$, and these are its separable solutions.
:::

::: answer chk:foe-phase-line
1. The equilibria are $k\pi$ with $k$ an integer, and $f'(k\pi) = \cos k\pi = (-1)^k$. So the even multiples of $\pi$ are sources and the odd ones are sinks. The arrows point up on $(0, \pi)$ and down on $(\pi, 2\pi)$, and the pattern repeats with the period $2\pi$.
2. The equilibria are $0$ and $1$. At $1$, $f'(1) = -1$, a sink. At $0$, $f'(0) = 0$ and the test fails. Since $f = y^2(1 - y) > 0$ on both sides of $0$ near it, the solutions below $0$ go up to $0$ and the solutions above $0$ go up and away: $0$ is semistable.
3. No. The value $0.1$ is below the source $0.2$, so the population decreases and reaches $0$ in finite time.
:::

::: answer chk:foe-bifurcations
1. The equilibria solve $y^2 - 2y + r = 0$, so $y = 1 \pm \sqrt{1 - r}$. For $r < 1$ there are two, a sink $1 - \sqrt{1 - r}$ and a source $1 + \sqrt{1 - r}$, and for $r > 1$ none, with all arrows up. The only bifurcation value is $r = 1$, a saddle-node bifurcation.
2. The equilibria are $y = \ln r$ for $r > 0$, and there are none for $r \le 0$. So $r = 0$ is a bifurcation value. But it is not a saddle-node bifurcation at a point of the plane: $f_y = -e^y$ never vanishes, and as $r$ decreases to $0$ the one sink $\ln r$ goes to $-\infty$ in place of meeting a source.
3. For $r = 1$ the equilibria are $-1$, $0$ and $1$, and $0$ is a source. The value $-0.1$ lies in $(-1, 0)$, where $f < 0$, so $y(t) \to -1$.
:::

::: answer chk:foe-numerics
1. Here $s_1 = 0$, $s_2 = s_3 = 1$ and $s_4 = 2$, so $y_1 = \tfrac16 (0 + 2 + 2 + 2) = 1 = 1^2$. The right side depends only on $t$, so the step is Simpson's rule, which is exact for polynomials of degree at most $3$.
2. The factor is $1 - h + h^2/2 - h^3/6 + h^4/24$, the Taylor polynomial of $e^{-h}$ of degree $4$. It is positive for all $h$, and it is less than $1$ exactly for $0 < h < 2.785$. For larger $h$ the computed values grow, although the solution decays.
3. For a method of order $4$ the error of the second run is about $1/16$ of the error of the first, so the difference $0.0001$ is about $15$ times the error of the second run. The error of $2.4513$ is about $0.0001/15 \approx 7 \cdot 10^{-6}$.
:::

## Exercises

::: solution exr:foe-classify
1. Riccati, with $q_0 = t^2$, $q_1 = 0$ and $q_2 = 1$.
2. Linear.
3. Separable, since $y' = t(y + y^3)$, and Bernoulli with $n = 3$.
4. Exact, since $M_y = 1 = N_t$, and linear, since $y' = -(y + 2t)/(t + 1)$. A potential is $F = ty + t^2 + y$.
5. Homogeneous, since the right side is $(1 + v)/(1 - v)$ with $v = y/t$.

For equation 2, the integrating factor is $(100 + t)^4$, and $\big( (100 + t)^4 x \big)' = (100 + t)^4$. So $(100 + t)^4 x = (100 + t)^5/5 + C$, and $x(0) = 0$ gives $C = -100^5/5$:
$$ x(t) = \frac{100 + t}{5} - \frac{100^5}{5 (100 + t)^4} . $$
The concentration $x/(100 + t)$ tends to $\tfrac15$, the concentration of the inflow.
:::

::: solution exr:foe-isoclines-linear
The isocline of slope $c$ is the line $y = t - c$. The isocline of slope $1$ is $y = t - 1$, a line of slope $1$, so it is a solution. Above it the slope is less than $1$, and below it the slope is more than $1$, so the solutions approach it from both sides. The formula gives $y = t - 1 + Ce^{-t}$, and the difference $Ce^{-t}$ from the line goes to $0$.
:::

::: solution exr:foe-sine
The equilibria in $[-2\pi, 2\pi]$ are $-2\pi, -\pi, 0, \pi, 2\pi$. Since $f'(k\pi) = (-1)^k$, the points $\pm\pi$ are sinks and $0, \pm 2\pi$ are sources. The solution with $y(0) = 1$ increases to $\pi$. The one with $y(0) = 3$ increases to $\pi$ as well, since $3 < \pi$. For $y(0) = -4$ we have $-2\pi < -4 < -\pi$ and $\sin(-4) > 0$, so the solution increases to $-\pi$.
:::

::: solution exr:foe-cooling
Let $t$ be in hours from midnight. Then $T - 20 = 10 e^{-kt}$, and $T(1) = 28$ gives $e^{-k} = 0.8$, so $k = \ln 1.25 = 0.2231$. The temperature $37^\circ$ means $10 e^{-kt} = 17$, so $t = -\ln 1.7/k = -2.38$. Death was about $2$ hours and $23$ minutes before midnight, at about $21{:}37$.
:::

::: solution exr:foe-solve-exact
Here $M_y = e^{ty} + ty e^{ty} = N_t$, so the equation is exact on the plane. With $(t_0, y_0) = (0, 0)$, @eq:foe-rectangle-potential gives
$$ F(t, y) = \int_0^t 2s \, ds + \int_0^y \big( t e^{ts} + 2s \big) ds = t^2 + e^{ty} - 1 + y^2 . $$
The solution with $y(0) = 1$ satisfies $e^{ty} + t^2 + y^2 = 2$. It is a function of $t$ as long as $N = t e^{ty} + 2y \ne 0$. Along the level curve, $N = 0$ at the two points $(\pm 1.0936, \mp 0.3663)$, found by Newton's method on the two equations $F = 2$ and $N = 0$. So the solution exists on $(-1.0936, 1.0936)$, where its tangent becomes vertical at both ends. The level set is a closed curve, since $t^2 + y^2 \le 2$ on it.
:::

::: solution exr:foe-mu-t
Here $M_y - N_t = 2y - y = y$, and $(M_y - N_t)/N = 1/t$ depends only on $t$. So $\mu'/\mu = 1/t$ and $\mu = t$. The equation $(t^3 + t y^2 + t^2) + t^2 y \, y' = 0$ is exact, with the potential
$$ F = \frac{t^4}{4} + \frac{t^2 y^2}{2} + \frac{t^3}{3} . $$
The value at $(1, 1)$ is $\frac14 + \frac12 + \frac13 = \frac{13}{12}$. So
$$ y = \frac{1}{t} \sqrt{\frac{13}{6} - \frac{t^4}{2} - \frac{2t^3}{3}} , $$
on the interval around $t = 1$ where the root is positive.
:::

::: solution exr:foe-bernoulli-solve
Here $n = 2$, and $w = 1/y$ solves $w' - w/t = -t$. The factor $1/t$ gives $(w/t)' = -1$, so $w = t(C - t)$ and
$$ y = \frac{1}{t (C - t)} . $$
The condition $y(1) = y_0$ gives $C = 1 + 1/y_0 > 1$. The solution goes to infinity as $t \to C$, so for no $y_0 > 0$ does it exist on all of $[1, \infty)$. It exists on $[1, 1 + 1/y_0)$. The zero solution, which the substitution misses, exists for all $t$.
:::

::: solution exr:foe-homogeneous
Here $F(v) = v^2 + 2v$, and @eq:foe-homogeneous-v is $t v' = v^2 + v$. The roots of $v^2 + v = 0$ give the rays $y = 0$ and $y = -t$. For other solutions, partial fractions give
$$ \ln \Big| \frac{v}{v + 1} \Big| = \ln t + c , \qquad \frac{v}{v + 1} = Ct , \qquad v = \frac{Ct}{1 - Ct} , $$
so $y = Ct^2/(1 - Ct)$. The value $y(1) = 1$ gives $C = \frac12$, and $y = t^2/(2 - t)$ goes to infinity as $t \to 2$.
:::

::: solution exr:foe-riccati-t
For $y = t$ both sides equal $1$. Here $q_0 = 1 - t^2$, $q_1 = 0$ and $q_2 = 1$, so @eq:foe-riccati-known is $v' = -2tv - 1$. The factor $e^{t^2}$ gives $(e^{t^2} v)' = -e^{t^2}$, so
$$ v(t) = e^{-t^2} \Big( C - \int_0^t e^{s^2} ds \Big) , \qquad y = t + \frac{e^{t^2}}{C - \int_0^t e^{s^2} ds} . $$
The solution with $y(0) = 0$ is $y = t$ itself, which the formula reaches only as $C \to \infty$. The solution with $y(0) = 1$ has $C = 1$. It goes to infinity at the point $t^*$ where $\int_0^{t^*} e^{s^2} ds = 1$. Since $t \le \int_0^t e^{s^2} ds \le t e^{t^2}$, we get $t^* \le 1$, and $t^* e^{t^{*2}} \ge 1$, which gives $t^* \ge 0.652$. Simpson's rule gives $t^* = 0.795$.
:::

::: solution exr:foe-transcritical
The equilibria are $0$ and $r$, and $f_y = r - 2y$ is $r$ at $0$ and $-r$ at $r$. For $r < 0$, $0$ is a sink and $r$ is a source. For $r > 0$, $0$ is a source and $r$ is a sink. For $r = 0$ the equation is $y' = -y^2$, and $0$ is semistable. The diagram is the two lines $y = 0$ and $y = r$, crossing at the origin, each full on one side and dashed on the other. So $r = 0$ is a bifurcation value. @prop:foe-saddle-node does not apply, since $f_r = y = 0$ at $(0, 0)$.

With $\varepsilon$, the equilibria solve $y^2 - ry - \varepsilon = 0$, with the discriminant $r^2 + 4\varepsilon$. For $\varepsilon > 0$ it is positive for all $r$, there are always two simple equilibria, and @lem:foe-no-bifurcation shows that there is no bifurcation. For $\varepsilon < 0$ the discriminant vanishes at $r = \pm 2\sqrt{-\varepsilon}$, where $y = r/2$, $f_{yy} = -2$ and $f_r = y \ne 0$. So these are two saddle-node bifurcations, and there are no equilibria for $|r| < 2\sqrt{-\varepsilon}$.
:::

::: solution exr:foe-exact-test-proof
The second integral is $\int_{y_0}^y N(t, s) \, ds$, and the first does not depend on $y$. So $F_y = N(t, y)$ by the fundamental theorem of calculus. For $F_t$, the first integral gives $M(t, y_0)$. In the second, $N_t$ is continuous on the rectangle, so we may differentiate under the integral sign:
$$ \begin{aligned} F_t(t, y) &= M(t, y_0) + \int_{y_0}^y N_t(t, s) \, ds \\ &= M(t, y_0) + \int_{y_0}^y M_y(t, s) \, ds = M(t, y_0) + M(t, y) - M(t, y_0) = M(t, y) . \end{aligned} $$
The segments of the path stay in $R$, since $R$ is a rectangle. On a set of another shape they may leave it, and then the Poincaré lemma is needed.
:::

::: solution exr:foe-continuous-f
1. For $0 \le t \le 1$, $y' = -2(1 - t) = -2\sqrt{(1 - t)^2}$, since $1 - t \ge 0$. For $t > 1$ both sides are $0$. At $t = 1$ both one-sided derivatives are $0$.
2. The function $f(y) = -2\sqrt{|y|}$ is not Lipschitz near $0$, since $f(y)/y \to -\infty$ as $y \to 0^+$. The proof uses the Lipschitz condition twice: in part 1, where the uniqueness of solutions makes a solution through an equilibrium constant, and in part 3, where it makes $G$ go to infinity. Here $G(z) = \int_1^z ds/(-2\sqrt{s}) = 1 - \sqrt{z}$ tends to the finite value $1$ as $z \to 0$, the time at which the solution arrives.
3. The function $0$ and the function of part 1 both solve the equation and both vanish at $t = 1$.
:::

::: solution exr:foe-monotone
First let $a < b$ in $J$ with $y(a) = y(b)$. We show that $y$ is constant on $[a, b]$. If not, $y$ has a value on $[a, b]$ above $y(a)$ or below it; take the first case, and let $y$ have its maximum on $[a, b]$ at $m$, with $Y = y(m) > y(a)$. For $c$ with $y(a) < c < Y$, let $p$ be the last time in $[a, m]$ with $y(p) = c$. Then $y > c$ on $(p, m]$, so $f(c) = y'(p) \ge 0$. Let $q$ be the first time in $[m, b]$ with $y(q) = c$. Then $y > c$ on $[m, q)$, so $f(c) = y'(q) \le 0$. So $f = 0$ on $(y(a), Y)$, and on $(y(a), Y]$ by continuity. Fix one such $c$ and its time $p$. On $(p, m)$ the values of $y$ lie in $(c, Y]$, so $y' = f(y) = 0$ there, and $y(p) = y(m)$, that is $c = Y$, which is false.

Now let $y$ be not monotone. Then there are $t_1 < t_2 < t_3$ with $y(t_2)$ above both $y(t_1)$ and $y(t_3)$, or below both. In the first case, a value $c$ strictly between $\max(y(t_1), y(t_3))$ and $y(t_2)$ is taken at a time $a \in (t_1, t_2)$ and at a time $b \in (t_2, t_3)$, by the intermediate value theorem. By the first part $y$ is constant on $[a, b]$, which contains $t_2$, but $y(t_2) \ne c$. The second case is the same.
:::

::: solution exr:foe-normal-form
1. At $(1, 0)$: $f = 1 - 0 - 1 = 0$, $f_y = -1 + e^{-y} = 0$, $f_{yy} = -e^{-y} = -1$ and $f_r = 1$. By @prop:foe-saddle-node, $\rho''(0) = 1 > 0$, so $\rho$ has a minimum, and there are two equilibria for $r > 1$ and none for $r < 1$.
2. With $e^{-y} = 1 - y + y^2/2 - \dots$, the equation is $f = (r - 1) - y^2/2 + O(y^3)$. So $f = 0$ gives $y \approx \pm\sqrt{2(r - 1)}$.
3. For $r = 1.02$ part 2 gives $\pm 0.2$. Newton's method for $y + e^{-y} = 1.02$ from $\pm 0.3$ gives $0.2069$ and $-0.1935$. The difference from $\pm 0.2$ comes from the term $y^3/6$, which shifts both roots up by about $y^2/6 \approx 0.007$.
:::

::: solution exr:foe-bernoulli-history
Divide by $y^n$: $a y^{-n} \, dy = y^{1 - n} p \, dx + b q \, dx$. With $v = y^{1 - n}$ we have $dv = (1 - n) y^{-n} \, dy$, so
$$ \frac{a \, dv}{1 - n} = v p \, dx + b q \, dx , $$
a linear equation for $v$. With $P = \int p \, dx$, the integrating factor $e^{-(1 - n)P/a}$ gives
$$ v = e^{(1 - n)P/a} \Big( C + \frac{(1 - n) b}{a} \int e^{-(1 - n)P/a} q \, dx \Big) . $$
For the second method, put $y = uv$ into the equation: $a (u \, dv + v \, du) = uv p \, dx + b u^n v^n q \, dx$. Choose $v$ with $a \, dv = v p \, dx$, that is $v = e^{P/a}$. Then $a v \, du = b u^n v^n q \, dx$, which is the separable equation $a u^{-n} du = b v^{n - 1} q \, dx$. Both methods give the same solutions.
:::

::: solution exr:foe-riccati-history
1. With $y = v/t$, $y' = v'/t - v/t^2$, and the equation $y' = y^2 - 2/t^2$ becomes $t v' = v^2 + v - 2 = (v + 2)(v - 1)$. In the variable $s = \ln t$ this is $dv/ds = (v + 2)(v - 1)$, which is separable. The constant solutions $v = 1$ and $v = -2$ give $y = 1/t$ and $y = -2/t$. For the others, $\frac13 \ln |(v - 1)/(v + 2)| = s + c$, so
$$ \frac{v - 1}{v + 2} = C t^3 , \qquad y = \frac{1 + 2Ct^3}{t (1 - Ct^3)} . $$
2. For $m = 0$ the equation $y' = a y^2 + b$ is separable. If $ab > 0$, then $y = \sqrt{b/a} \, \tan\big( a \sqrt{b/a} \, (t - t_0) \big)$. If $ab < 0$, then $y = -\sqrt{-b/a} \, \tanh\big( a \sqrt{-b/a} \, (t - t_0) \big)$, and there are the constant solutions $\pm\sqrt{-b/a}$ and the solutions with $\coth$ in place of $\tanh$.
3. Here $q_0 = b t^m$, $q_1 = 0$ and $q_2 = a$, so @eq:foe-riccati-second is $u'' + ab \, t^m u = 0$. For $m = 1$, $a = 1$ and $b = -1$ it is Airy's equation $u'' = tu$ of @ex:foe-airy, which belongs to the running example $y' = y^2 - t$.
:::

::: solution exr:foe-pitchfork-compute
For part 1, a sign change of $f(r, \cdot)$ between two grid points brackets a zero, and bisection finds it. The zero $0$ is a sign change for every $r$, also for $r = 0$, where $f = -y^3$. A grid of $y$ that does not contain $0$ as a grid point avoids a zero on the grid. The method finds $0$ for each $r$ and $\pm\sqrt{r}$ for $r > 0$, and the sign of $f_y$ marks $0$ dashed for $r > 0$.

For part 2, each solution tends to a sink, so the end values sit on the sinks only. A source is reached only from an initial value exactly on it. Near $r = 0$ the approach is slow: at $r = 0$ the solutions decay like $t^{-1/2}$, and for small $r \ne 0$ the rate is $|r|$ at $0$ and $2r$ at $\pm\sqrt{r}$. So at $t = 50$ the end values near the origin are spread out in a band.

For $y' = ry + y^3 - y^5$, the nonzero equilibria solve $y^4 - y^2 - r = 0$, so $y^2 = \big( 1 \pm \sqrt{1 + 4r} \big)/2$. For $-\frac14 < r < 0$ both values are positive, and there are four nonzero equilibria: the outer pair are sinks and the inner pair are sources, and $0$ is a sink. So two sinks and the sink $0$ coexist exactly for $-\frac14 < r < 0$. At $r = -\frac14$ the outer and inner pairs meet in two saddle-node bifurcations, and at $r = 0$ the inner pair meets $0$ in a subcritical pitchfork. If $r$ increases slowly from $-1$, the state stays at $0$ until $r = 0$ and then jumps to an outer branch. If $r$ then decreases, the state stays on the outer branch down to $r = -\frac14$ and then jumps to $0$. This is the hysteresis of @sec:foe-bifurcations.
:::

::: solution exr:foe-lean
The lemma `hasDerivAt_id'` gives the derivative $1$ of $s \mapsto s$, and `HasDerivAt.const_mul`, `HasDerivAt.exp` and `HasDerivAt.mul` are the rules for a constant factor, for $\exp$ of a function and for a product. The tactic `convert h using 1` reduces each statement to an equation between the two derivatives, and `ring` proves it.

```lean
open Real

example (t : ℝ) :
    HasDerivAt (fun s : ℝ => Real.exp (2 * s)) (2 * Real.exp (2 * t)) t := by
  have h := ((hasDerivAt_id' t).const_mul 2).exp
  convert h using 1
  ring

example : (fun s : ℝ => Real.exp (2 * s)) 0 = 1 := by simp

example (c t : ℝ) :
    HasDerivAt (fun s : ℝ => c * Real.exp (2 * s)) (2 * (c * Real.exp (2 * t))) t := by
  have h := (((hasDerivAt_id' t).const_mul 2).exp).const_mul c
  convert h using 1
  ring

example (t : ℝ) :
    HasDerivAt (fun s : ℝ => Real.exp (-s) * Real.exp s) 0 t := by
  have h := ((hasDerivAt_neg t).exp).mul (Real.hasDerivAt_exp t)
  convert h using 1
  ring
```

The last example also follows from $e^{-t} e^t = 1$, a constant. The point of the exercise is the product rule, which the proof of @prop:foe-integrating-factor uses in the form $(\mu y)' = \mu' y + \mu y'$.
:::
