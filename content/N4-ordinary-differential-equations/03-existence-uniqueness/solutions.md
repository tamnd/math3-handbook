---
title: Solutions
---

## Check yourself

::: answer chk:exu-ivp
1. With $x_1 = y$ and $x_2 = y'$: $x_1' = x_2$ and $x_2' = tx_1 - x_2^3$. So $\mathbf{f}(t, \mathbf{x}) = (x_2, \, tx_1 - x_2^3)$ and $D_{\mathbf{x}}\mathbf{f} = \begin{bmatrix} 0 & 1 \\ t & -3x_2^2 \end{bmatrix}$.
2. Not on $\mathbb{R}^2$: for $t \ne 0$, $|f(t, x) - f(t, 0)|/|x| = |t|/\sqrt{|x|} \to \infty$ as $x \to 0$, and each neighbourhood of a point $(t, 0)$ contains such $t$. On the open set $x > 0$ the function is of class $C^1$, so it is locally Lipschitz there by @prop:exu-c1-lipschitz.
3. $\partial f/\partial x = t\cos(tx)$ has $|t\cos(tx)| \le 2$ on the strip, so $L = 2$ by the mean value theorem.
:::

::: answer chk:exu-local
1. On the box $|t| \le 2$, $|y| \le r$ the bound is $M = 1 + r^2$, so $h = \min(2, r/(1 + r^2))$. For $r = 1$ this is $h = 1/2$. The function $r/(1 + r^2)$ has its maximum $1/2$ at $r = 1$, so $r = 1$ gives the largest $h$. The true solution $\tan t$ lives on $(-\pi/2, \pi/2)$.
2. @lem:exu-uniqueness needs only that both functions solve @eq:exu-system in $U$ and agree at one time. The ball is used only to construct the solution, not to compare it with others.
3. The function $3y^{2/3}$ is not locally Lipschitz in $y$ near $y = 0$: $|f(y) - f(0)|/|y| = 3|y|^{-1/3} \to \infty$ as $y \to 0$.
:::

::: answer chk:exu-maximal
1. $y = 1/(1 + t)$ on $(-1, \infty)$. As $t \to -1$ from the right, $y \to \infty$.
2. Let $\mathbf{z}$ be the maximal solution through $(t_1, \mathbf{x}(t_1))$. Since $\mathbf{x}$ is a solution through this point, @thm:exu-maximal gives that $\mathbf{x}$ is a restriction of $\mathbf{z}$. In particular $t_0$ lies in the interval of $\mathbf{z}$ and $\mathbf{z}(t_0) = \mathbf{x}_0$, so $\mathbf{z}$ is a solution of the problem at $t_0$ and is a restriction of $\mathbf{x}$. So the two are equal.
3. If $\omega_+$ were in the interval, then $(\omega_+, \mathbf{x}(\omega_+)) \in U$, and @thm:exu-picard-lindelof gives a solution through this point on an interval about $\omega_+$. By @lem:exu-gluing it continues $\mathbf{x}$ past $\omega_+$, which contradicts maximality.
:::

::: answer chk:exu-blowup
1. Yes. The right side is of class $C^1$ and $|x\cos x + \sin t| \le 1 + |x|$, so @prop:exu-linear-growth applies with $a = b = 1$.
2. Separation gives $-1/(2y^2) = t - 1/2$, so $y = 1/\sqrt{1 - 2t}$ on $(-\infty, 1/2)$, and $y \to \infty$ as $t \to 1/2$.
3. $\omega_+ = \infty$. If $\omega_+$ were finite, @cor:exu-blowup-strip would give $\lVert \mathbf{x}(t) \rVert \to \infty$ as $t \to \omega_+$.
:::

::: answer chk:exu-peano
1. $y = 0$ and $y = t|t|/4$. For the second, $y' = |t|/2 = \sqrt{|y|}$. The function equal to $0$ for $t \le 0$ and to $t^2/4$ for $t > 0$ is a third.
2. Yes, $\int_0^1 dr/r^2 = \infty$. But $\lVert \mathbf{f}(t, \mathbf{x}) - \mathbf{f}(t, \mathbf{y}) \rVert \le \lVert \mathbf{x} - \mathbf{y} \rVert^2$ makes the derivative of $\mathbf{f}(t, \cdot)$ zero at each point, so on a strip $\mathbf{f}$ depends only on $t$. The modulus $r^2$ gives nothing new.
3. The solution through $(0, 1)$ is $(t + 1)^3$, which is positive for $t > -1$. On the half plane $y > 0$ the right side is locally Lipschitz, so forward in time the solution is unique and the methods follow it. The solutions split only where they touch $y = 0$, which this one does at $t = -1$, in the past.
:::

::: answer chk:exu-flow
1. $\varphi_t(\xi) = \tan(t + \arctan \xi)$ on $J(\xi) = (-\pi/2 - \arctan \xi, \, \pi/2 - \arctan \xi)$. For $s \in J(\xi)$ the number $s + \arctan \xi$ lies in $(-\pi/2, \pi/2)$, so $\arctan \varphi_s(\xi) = s + \arctan \xi$ and $\varphi_t(\varphi_s(\xi)) = \tan(t + s + \arctan \xi) = \varphi_{t + s}(\xi)$.
2. If $\mathbf{x}(0) = \mathbf{y}(5)$, then $t \mapsto \mathbf{y}(t + 5)$ is a solution of the autonomous system with the same value at $0$ as $\mathbf{x}$. By uniqueness $\mathbf{y}(t) = \mathbf{x}(t - 5)$: the second solution is the first one delayed by $5$, and the two have the same orbit.
3. The equilibria are $0$ and $1$. The orbits are $\{0\}$, $\{1\}$, $(-\infty, 0)$, $(0, 1)$ and $(1, \infty)$. An interval is invariant exactly when it is a union of orbits, that is when each of its finite ends is $0$ or $1$: for example $(0, 1)$, $[0, 1]$, $(0, \infty)$ and $\mathbb{R}$.
:::

::: answer chk:exu-time-change
1. $\nabla H \cdot \mathbf{f} = 2x \cdot (-y(1 + x^2)) + 2y \cdot x(1 + x^2) = 0$. The field is the rotation $(-y, x)$ times $g = 1 + x^2 > 0$, so by @prop:exu-time-change the orbits are those of the rotation: the origin and the circles about it, run through counterclockwise.
2. $x' = 1$ has the solutions $\xi + t$ on $\mathbb{R}$. The solutions of $x' = e^x$ are $x = -\log(e^{-\xi} - t)$, which blow up at $t = e^{-\xi}$. Both systems have the single orbit $\mathbb{R}$.
3. $u - \log u \ge 1$ for $u > 0$, with equality only at $u = 1$. So $H(x, y) \ge 2$, with equality only when $x = y = 1$.
:::

## Exercises

::: solution exr:exu-quadratic-t
For $c = 0$ the solution is $y = 0$ on $\mathbb{R}$. For $c \ne 0$, separation gives $-1/y = t^2 - 1/c$, so $y = c/(1 - ct^2)$. For $c < 0$ the denominator $1 + |c|t^2$ is positive, and the solution lives on $\mathbb{R}$. For $c > 0$ the maximal interval is $(-1/\sqrt{c}, 1/\sqrt{c})$, and $y \to \infty$ at both ends. So the solution exists on $\mathbb{R}$ exactly when $c \le 0$.
:::

::: solution exr:exu-abs-lipschitz
By the triangle inequality, $||y| - |z|| \le |y - z|$, a Lipschitz condition with $L = 1$. For $c > 0$ the function $ce^t$ is positive and solves $y' = y = |y|$. For $c < 0$ the function $ce^{-t}$ is negative and solves $y' = -y = |y|$. For $c = 0$ the solution is $0$. By @thm:exu-maximal these are the only solutions, and they live on $\mathbb{R}$.
:::

::: solution exr:exu-flow-scalar
For $x' = x$: $\varphi_t(\xi) = e^t\xi$, and $\varphi_t(\varphi_s(\xi)) = e^te^s\xi = \varphi_{t + s}(\xi)$. The equilibrium is $0$, and the orbits are $\{0\}$, $(0, \infty)$ and $(-\infty, 0)$.

For $x' = -x + 1$: $\varphi_t(\xi) = 1 + (\xi - 1)e^{-t}$, and $\varphi_t(\varphi_s(\xi)) = 1 + (\xi - 1)e^{-s}e^{-t} = \varphi_{t + s}(\xi)$. The equilibrium is $1$, and the orbits are $\{1\}$, $(1, \infty)$ and $(-\infty, 1)$.
:::

::: solution exr:exu-tan-interval
$y = \tan(t - t_0 + \arctan y_0)$ on $(t_0 - \pi/2 - \arctan y_0, \, t_0 + \pi/2 - \arctan y_0)$, an interval of length $\pi$. For the box about $(t_0, 0)$ with $|y| \le r$, $M = 1 + r^2$ and $h \le r/(1 + r^2) \le 1/2$, with equality for $r = 1$ and $a \ge 1/2$. So the theorem gives an interval of length $1$, against the true length $\pi$.
:::

::: solution exr:exu-t2-y2
Let $y$ be a maximal solution on $(\omega_-, \omega_+)$, and let $\omega_+ > 1$. For $t \ge 1$, $y' = t^2 + y^2 \ge 1 + y^2$, so $(\arctan y)' = y'/(1 + y^2) \ge 1$ on $[1, \omega_+)$. Then $\arctan y(t) \ge \arctan y(1) + t - 1 > -\pi/2 + t - 1$, and since $\arctan y(t) < \pi/2$, $t < 1 + \pi$ for each $t \in [1, \omega_+)$. So $\omega_+ \le 1 + \pi$. For $t \le -1$ the same bound gives $\arctan y(t) \le \arctan y(-1) + t + 1 < \pi/2 + t + 1$, and $\arctan y(t) > -\pi/2$ gives $t > -1 - \pi$. So $\omega_- \ge -1 - \pi$, and the maximal interval lies in $(-1 - \pi, 1 + \pi)$. In particular no solution lives on $\mathbb{R}$.
:::

::: solution exr:exu-sin-global
The right side is of class $C^1$, so locally Lipschitz, and $|\sin x + t| \le 1 + |t|$. By @prop:exu-linear-growth with $a(t) = 1 + |t|$ and $b = 0$, each maximal solution lives on $\mathbb{R}$. If two solutions met at a time $\tau$, @lem:exu-uniqueness would make them equal on $\mathbb{R}$, so they would have the same value at $0$. The same holds for $\sin(x^2) + t^3$, with $a(t) = 1 + |t|^3$.
:::

::: solution exr:exu-flow-matrix
By @thm:lsys-exp-solution, $t \mapsto e^{tA}\boldsymbol{\xi}$ is the solution with the value $\boldsymbol{\xi}$ at $0$, and it is defined on $\mathbb{R}$. So $J(\boldsymbol{\xi}) = \mathbb{R}$ and $\varphi_t(\boldsymbol{\xi}) = e^{tA}\boldsymbol{\xi}$. Now @eq:exu-group says $e^{tA}e^{sA}\boldsymbol{\xi} = e^{(t + s)A}\boldsymbol{\xi}$ for all $\boldsymbol{\xi}$, and so $e^{tA}e^{sA} = e^{(t + s)A}$.

The proof of @thm:exu-flow uses only that $t \mapsto e^{tA}\boldsymbol{\xi}$ solves $\mathbf{x}' = A\mathbf{x}$ with the value $\boldsymbol{\xi}$ at $0$, and the uniqueness of @lem:exu-uniqueness. So it needs the derivative $\frac{d}{dt}e^{tA} = Ae^{tA}$, and nothing else about the exponential. The proof of @prop:lsys-exp-derivative in Chapter 2 used @eq:lsys-group, so with that proof the argument goes in a circle. With the derivative of the series term by term, as in A1 (@thm:linear-ode), it is a second proof.
:::

::: solution exr:exu-log-lipschitz
1. Let $d = |y - z|$. The function $f$ is odd, so it is enough to take $0 \le z < y \le e^{-2}$. If $z = 0$, $|f(y) - f(z)| = d\log(1/d)$. If $z > 0$, then $f'(s) = \log(1/s) - 1$ lies in $(0, \log(1/s)]$ for $0 < s \le e^{-2}$, so
$$ |f(y) - f(z)| \le \int_z^y \log(1/s) \, ds \le \int_0^d \log(1/s) \, ds = d\log(1/d) + d , $$
because $\log(1/s)$ decreases and the interval $[z, y]$ has length $d$. Since $d \le e^{-2}$, $\log(1/d) \ge 2$, and the bound is at most $2d\log(1/d)$. If $y > 0 > z$, then $|y|, |z| \le d \le 2e^{-2} < e^{-1}$. The function $u\log(1/u)$ increases on $(0, e^{-1})$, so $|f(y) - f(z)| \le |f(y)| + |f(z)| \le 2d\log(1/d)$. In all cases the bound $3d\log(1/d)$ holds.
2. Let $\omega(r) = 3r\log(1/r)$ for $0 < r \le e^{-1}$, $\omega(0) = 0$, and $\omega(r) = 3e^{-1}$ for $r > e^{-1}$. It is continuous and increasing, and $\int_0^1 dr/\omega(r) = \infty$ by the computation after @def:exu-osgood-condition. By part 1, $f$ satisfies the Osgood condition with $\omega$ on $U = \mathbb{R} \times (-e^{-2}, e^{-2})$. Let $y$ be a solution with $y(t_1) = 0$. The set of times where $y = 0$ is closed. Near each of its points $y$ stays in $(-e^{-2}, e^{-2})$, and @thm:exu-osgood gives $y = 0$ there, so the set is also open. So it is the whole interval.
3. For $y > 0$, $u = \log y$ satisfies $u' = y'/y = -\log y = -u$, so $u = e^{-t}\log y_0$ and $y = y_0^{e^{-t}}$. This is positive and defined for all $t$, and it tends to $y_0^0 = 1$ as $t \to \infty$. By uniqueness on the half plane $y > 0$ it is the maximal solution.
:::

::: solution exr:exu-sqrt-nonunique
On $y > 0$ the solutions are $(t - b)^2/4$ for $t > b$, and on $y < 0$ they are $-(a - t)^2/4$ for $t < a$. For $y(0) = 0$ the solutions are, for each $a \le 0 \le b$,
$$ y(t) = -\tfrac14 (a - t)^2 \ (t < a) , \qquad 0 \ (a \le t \le b) , \qquad \tfrac14 (t - b)^2 \ (t > b) , $$
with the cases $a = -\infty$ or $b = \infty$, where a piece is missing. The pieces meet with the value $0$ and the derivative $0$.

For $y(0) = -1$ the formula $-(a - t)^2/4 = -1$ at $t = 0$ gives $a = 2$. On the half plane $y < 0$ the right side is locally Lipschitz. A solution $z$ with $z(0) = -1$ is increasing, so it stays below $-1$ for $t < 0$. Forward, let $T$ be the supremum of the times $t \le 2$ with $z < 0$ on $[0, t]$. On $[0, T)$, $z = -(2 - t)^2/4$ by uniqueness, and if $T < 2$ then $z(T) = -(2 - T)^2/4 < 0$, which contradicts the choice of $T$. So the solution on $(-\infty, 2)$ is unique. At $t = 2$ it reaches $0$, and it can stay at $0$ until any time $b \ge 2$ and then follow $(t - b)^2/4$. This gives infinitely many solutions on $\mathbb{R}$.
:::

::: solution exr:exu-hard-spring
The system is $x' = y$, $y' = -x - x^3$. Then $\nabla H \cdot \mathbf{f} = (x + x^3)y + y(-x - x^3) = 0$. Since $H \ge \frac12 (x^2 + y^2)$, each level set is bounded, and it is closed as the preimage of a point. So each solution stays in a compact set, and by @cor:exu-blowup-strip it exists for all $t$. The growth condition fails: $\lVert \mathbf{f}(x, 0) \rVert = |x + x^3|$ is not bounded by $a + b|x|$. The first integral does what @prop:exu-linear-growth can not do.
:::

::: solution exr:exu-blowup-compute
With $w = 1/y$, $w' = -y'/y^2 = -(y^2 - t)/y^2 = -1 + tw^2$. A program solves for $y$ with a fixed step until $|y|$ passes $1$, then solves for $w$ from $1/y$. The blow-up time is the zero of $w$, which the program finds by linear interpolation between two steps where $w$ changes sign. With the step $10^{-4}$ the results are:

| $y(0)$ | blow-up time |
|---|---|
| $1$ | $1.1073$ |
| $0.8$ | $1.6461$ |
| $0.75$ | $2.0917$ |
| $0.73$ | $3.0527$ |

As $y(0)$ decreases to $0.7290$, the blow-up time grows without bound. The solution from $0.7290$ is the accent curve of @fig:foe-opening, which follows $y = \sqrt{t}$ for all time, and the solutions below it do not blow up. The step $10^{-4}$ and the step $5 \cdot 10^{-5}$ give the same four digits.
:::

::: solution exr:exu-lean
```lean
open Set

theorem exu_unique (f g : ℝ → ℝ) (b : ℝ)
    (hf : ∀ t, HasDerivAt f (f t) t) (hg : ∀ t, HasDerivAt g (g t) t)
    (h0 : f 0 = g 0) : EqOn f g (Icc 0 b) :=
  ODE_solution_unique (v := fun _ y => y) (K := 1)
    (fun _ => LipschitzWith.id)
    (fun t _ => (hf t).continuousAt.continuousWithinAt)
    (fun t _ => (hf t).hasDerivWithinAt)
    (fun t _ => (hg t).continuousAt.continuousWithinAt)
    (fun t _ => (hg t).hasDerivWithinAt)
    h0

example (f : ℝ → ℝ) (b : ℝ) (hf : ∀ t, HasDerivAt f (f t) t) (h1 : f 0 = 1) :
    EqOn f Real.exp (Icc 0 b) :=
  exu_unique f Real.exp b hf (fun t => Real.hasDerivAt_exp t) (by simp [h1])
```
The field is $v(t, y) = y$, which is Lipschitz with the constant $1$ for each $t$. The theorem asks for continuity on $[0, b]$ and a right derivative at each point of $[0, b)$, and both follow from the derivative on $\mathbb{R}$. For $\exp$ the derivative is `Real.hasDerivAt_exp`, and `simp` proves $f(0) = \exp 0$ from $f(0) = 1$.
:::

::: solution exr:exu-comparison
1. While $y \ge 1$, $y' \ge y^2 > 0$, so $y$ increases, and it stays at least $b \ge 1$ on $[t_0, \omega_+)$. There $(-1/y)' = y'/y^2 \ge 1$, so $0 < 1/y(t) \le 1/b - (t - t_0)$. Hence $t - t_0 < 1/b$ for all $t \in [t_0, \omega_+)$, and $\omega_+ \le t_0 + 1/b$.
2. Here $|(\arctan y)'| = |y'|/(1 + y^2) \le 1$, so $|\arctan y(t)| \le \arctan|b| + (t - t_0)$ for $t \ge t_0$. If $\omega_+ < t_0 + \pi/2 - \arctan|b|$, then $|\arctan y| \le \pi/2 - \varepsilon$ on $[t_0, \omega_+)$ for some $\varepsilon > 0$, and $y$ is bounded there. This contradicts @cor:exu-blowup-strip.
3. Here $y^2 \le f \le 1 + y^2$ and $b = 1$, so $\pi/4 \le \omega_+ \le 1$. A numerical solution gives $\omega_+ \approx 0.7937$.
:::

::: solution exr:exu-bounded-global
1. If $\omega_+ < \infty$, @cor:exu-blowup-strip gives $\lVert \mathbf{x}(t) \rVert \to \infty$ as $t \to \omega_+$, so $\mathbf{x}$ is not bounded on $[0, \omega_+)$.
2. $\mathbf{x}'(t) = \mathbf{f}(\mathbf{x}(t)) \to \mathbf{f}(\mathbf{p})$. If a component $c = f_i(\mathbf{p})$ is not $0$, then $|x_i'(t)| \ge |c|/2$ with the sign of $c$ for $t \ge T$. So $|x_i(t) - x_i(T)| \ge |c|(t - T)/2 \to \infty$, and $\mathbf{x}$ does not converge.
3. $x' = -y$, $y' = x$ with the solution $(\cos t, \sin t)$.
:::

::: solution exr:exu-periodic
The function $\mathbf{y}(t) = \mathbf{x}(t + T)$ is a maximal solution on $(\omega_- - T, \omega_+ - T)$, and $\mathbf{y}(t_1) = \mathbf{x}(t_2) = \mathbf{x}(t_1)$. By @thm:exu-maximal the two maximal solutions are equal, with the same interval. So $\omega_+ - T = \omega_+$, which forces $\omega_+ = \infty$, and in the same way $\omega_- = -\infty$. So $\mathbf{x}$ lives on $\mathbb{R}$ and $\mathbf{x}(t + T) = \mathbf{x}(t)$. Each $t$ is $s + kT$ with $s \in [t_1, t_2)$ and $k \in \mathbb{Z}$, so the orbit is $\mathbf{x}([t_1, t_2])$, a closed curve since $\mathbf{x}(t_1) = \mathbf{x}(t_2)$.

The periods $p$, with $\mathbf{x}(t + p) = \mathbf{x}(t)$ for all $t$, form a subgroup $P$ of $\mathbb{R}$. It is closed, since $\mathbf{x}$ is continuous, and it contains $T$. Let $p_0$ be the infimum of its positive elements. If $p_0 = 0$, $P$ contains arbitrarily small positive elements, so it is dense, and being closed it is $\mathbb{R}$. Then $\mathbf{x}(t) = \mathbf{x}(0)$ for all $t$. If $\mathbf{x}$ is not constant, then $p_0 > 0$, and $p_0 \in P$ since $P$ is closed. This is the smallest period.
:::

::: solution exr:exu-sublevel
1. Let $H(\boldsymbol{\xi}) \le c$ and let $\mathbf{x}$ be the solution with $\mathbf{x}(0) = \boldsymbol{\xi}$. Then $\frac{d}{dt}H(\mathbf{x}(t)) = \nabla H \cdot \mathbf{f} \le 0$, so $H(\mathbf{x}(t)) \le c$ for $t \in [0, \omega_+)$. So $\{ H \le c \}$ is positively invariant. It is compact, so $\mathbf{x}$ is bounded on $[0, \omega_+)$, and @cor:exu-blowup-strip gives $\omega_+ = \infty$.
2. Let $\lVert \boldsymbol{\xi} \rVert \le R$, and let $\lVert \mathbf{x}(t_1) \rVert > R$ for some $t_1 > 0$. Let $s$ be the last time in $[0, t_1]$ with $\lVert \mathbf{x}(s) \rVert \le R$. Then $\lVert \mathbf{x}(s) \rVert = R$ and $\lVert \mathbf{x}(t) \rVert > R$ on $(s, t_1]$. But $r(t) = \lVert \mathbf{x}(t) \rVert^2$ has $r'(s) = 2\mathbf{x}(s) \cdot \mathbf{f}(\mathbf{x}(s)) < 0$, so $r(t) < R^2$ for $t$ a little larger than $s$, a contradiction.
3. $\mathbf{x} \cdot \mathbf{f} = x(-x + y^2) + y(-y - xy) = -x^2 - y^2 < 0$ for $(x, y) \ne \mathbf{0}$. Part 2 gives the positive invariance of each ball. Part 1 with $H = x^2 + y^2$ gives the global existence for $t \ge 0$.
:::

::: solution exr:exu-osgood-paper
1. For $a, b > 0$, concavity and $\omega(0) = 0$ give $\omega(a) \ge \frac{a}{a + b}\omega(a + b)$ and $\omega(b) \ge \frac{b}{a + b}\omega(a + b)$, so $\omega(a + b) \le \omega(a) + \omega(b)$. For $a \ge b$ this gives $0 \le \omega(a) - \omega(b) \le \omega(a - b)$. Then $|f(y) - f(z)| \le \omega(||y| - |z||) \le \omega(|y - z|)$, since $\omega$ increases.
2. Let $F(y) = \int_0^y dr/\omega(r)$ for $y \ge 0$. It is finite, continuous and strictly increasing, with $F(0) = 0$ and $F' = 1/\omega$ on $(0, \infty)$. Let $y$ be its inverse on $[0, F(\infty))$, and $y = 0$ for $t < 0$. Then $F(y(t)) = t$ gives $y' = \omega(y)$ for $t > 0$. At $t = 0$ the mean value theorem gives $y(t)/t = \omega(y(c))$ for some $c \in (0, t)$, which tends to $0 = \omega(0)$. So $y$ solves $y' = \omega(|y|)$, $y(0) = 0$, and it is positive for $t > 0$.
3. $\int_0^1 r^{-\alpha} \, dr = \infty$ exactly when $\alpha \ge 1$. For $\alpha > 1$ the condition forces $\mathbf{f}$ to be constant in $\mathbf{x}$, as in Check yourself. So among the powers only $\alpha = 1$, the Lipschitz condition, is useful, and for $\alpha < 1$ part 2 gives two solutions.
:::

::: solution exr:exu-lindelof-paper
Let $\varphi_0 = y_0$ and $\varphi_{k+1}(t) = y_0 + \int_{t_0}^t f(s, \varphi_k(s)) \, ds$ on $|t - t_0| \le h$. If $\varphi_k$ stays in the rectangle, then $|\varphi_{k+1}(t) - y_0| \le M|t - t_0| \le Mh \le b$, so $\varphi_{k+1}$ stays in it too. For $k = 0$, $|\varphi_1(t) - \varphi_0(t)| \le M|t - t_0|$. If the bound holds for $k$, then
$$ |\varphi_{k+2}(t) - \varphi_{k+1}(t)| \le L \left| \int_{t_0}^t \frac{M L^k |s - t_0|^{k+1}}{(k + 1)!} \, ds \right| = \frac{M L^{k+1} |t - t_0|^{k+2}}{(k + 2)!} . $$
The series $\sum_k M L^k h^{k+1}/(k + 1)! = (M/L)(e^{Lh} - 1)$ converges. By the M-test the iterates converge uniformly on $[t_0 - h, t_0 + h]$ to a continuous $\varphi$. Since $|f(s, \varphi_k(s)) - f(s, \varphi(s))| \le L|\varphi_k(s) - \varphi(s)|$, the integrals converge too, and $\varphi$ solves the integral equation on the whole interval.

In N3 the weighted norm $\lVert \cdot \rVert_K$ with $K > L$ makes the Picard map a contraction with the constant $L/K$ on the whole interval. The factorial does the same work in another way: the $k$-th iterate of the map has the Lipschitz constant $(Lh)^k/k!$, which is less than $1$ for large $k$.
:::
