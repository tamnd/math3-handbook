---
title: Exercises
---

::: exercise exr:lyct-cubic-rate {level=1}
Consider $x' = -x^3$ on $\mathbb{R}$.

1. Show that $|\varphi_t(x)| \le 1 / \sqrt{2t}$ for all $x$ and all $t > 0$. So after the time $t$ each solution is below the same bound, whatever its start.
2. Find the time that the solution from $x = 1$ needs to reach $0.01$, and compare it with the time for $x' = -x$.
:::

::: exercise exr:lyct-which-k {level=1}
Which of these functions on $[0, \infty)$ are of class $\mathcal{K}$, and which are of class $\mathcal{K}_\infty$? (a) $r^{1/3}$. (b) $1 - e^{-r}$. (c) $r - \sin r$. (d) $r (1 + \cos r)$.
:::

::: exercise exr:lyct-clf-square {level=1}
For $x' = x^2 + u$ on $\mathbb{R}$, show that $V = \frac12 x^2$ is a control Lyapunov function. Compute Sontag's law @eq:lyct-sontag and the closed loop, and decide whether $V$ has the small control property.
:::

::: exercise exr:lyct-disk-three {level=1}
Let $h = 1 - |x|^2$ on $\mathbb{R}^2$, so that $C = \{ h \ge 0 \}$ is the closed unit disk. Use @thm:lyct-nagumo to decide whether $C$ is positively invariant for each system.

1. $x_1' = -x_2$, $x_2' = x_1$.
2. $x_1' = -x_1 + x_2^2$, $x_2' = -x_2$.
3. $x_1' = x_2$, $x_2' = -x_1 + x_2$.
:::

::: exercise exr:lyct-spikes {level=2}
1. Build a continuous function $g \colon [0, \infty) \to [0, \infty)$ such that $\int_0^t g$ has a finite limit as $t \to \infty$, while $g(k) = k$ for each integer $k \ge 2$. Use triangles of height $k$ about the points $k$.
2. Show that a function $g \ge 0$ with a bounded derivative and a convergent integral tends to $0$.
:::

::: exercise exr:lyct-iss-product {level=2}
Show that $x' = -x^3 + xu$ on $\mathbb{R}$ is input-to-state stable. Find $\chi$ and $\alpha$ for @eq:lyct-iss-lyapunov with $V = \frac12 x^2$, and the function $\gamma$ that the proof of @thm:lyct-iss gives with $\alpha_1(r) = \alpha_2(r) = \frac12 r^2$. Compare it with the equilibrium for a constant input $u = s > 0$.
:::

::: exercise exr:lyct-small-input {level=2}
Consider $x' = -x + xu$ on $\mathbb{R}$, which is not input-to-state stable.

1. Show that $|x(t)| \le e^{-t/2} |x(0)|$ for each admissible control with $|u(t)| \le \frac12$ for almost every $t$.
2. Show that no such bound holds for the inputs with $|u| \le 1$.
3. Explain why the bound in part 1 needs no term $\gamma(\lVert u \rVert_t)$.
:::

::: exercise exr:lyct-swing-sharp {level=2}
Part 4 of @thm:lyct-swing-up bounds the law by $(4/3)^{3/2} k$, after it drops the factor $|\cos \theta|$. Show that the bound is sharp: find a state with $-2 \le E \le 0$ at which $|k E \theta' \cos \theta| = (4/3)^{3/2} k$.
:::

::: exercise exr:lyct-square-brockett {level=2}
Consider $x_1' = x_2^2$, $x_2' = u$ on $\mathbb{R}^2$.

1. Show that the map $(x, u) \mapsto (x_2^2, u)$ does not send a neighbourhood of $(0, 0)$ onto a neighbourhood of $0$, and conclude from @thm:lyct-brockett that no locally Lipschitz law $k$ with $k(0) = 0$ makes the origin asymptotically stable.
2. Show the stronger claim that no admissible control steers a start with $x_1(0) > 0$ to the origin, even in the limit $t \to \infty$.
3. Is the linear part at the origin controllable?
:::

::: exercise exr:lyct-swing-compute {level=2 compute=true}
Use the law of @ex:lyct-swing-weak, with the switch to $u = 2\theta + 2\theta'$ in the set $Q$. Start near rest at the bottom, at $\theta = \pi$ and $\theta' = 0.1$. With Runge-Kutta steps of size $0.001$, find for $k = 0.12$ and for $k = 0.06$ the time when the state enters $Q$ and the largest $|u|$ before it. Check that the energy increases at each step before the switch, and compare the largest $|u|$ with part 4 of @thm:lyct-swing-up.
:::

::: exercise exr:lyct-backstep-double {level=2}
Apply @thm:lyct-backstepping to $x_1' = x_2$, $x_2' = u$, with $V = \frac12 x_1^2$, $\alpha(x_1) = -a x_1$ and the constants $a > 0$ and $c > 0$.

1. Find the law and the characteristic polynomial $s^2 + ps + q$ of the closed loop.
2. Find $a$ and $c$ that give the double root $-2$.
3. Show that the pairs $(p, q)$ that backstepping can give are exactly those with $1 < q \le 1 + p^2 / 4$ and $p > 0$. So it cannot give the double root $-\frac12$.
:::

::: exercise exr:lyct-cascade-slow {level=3}
Consider the cascade $x' = -x + xz$, $z' = -z^3$ on $\mathbb{R}^2$. The first part is not input-to-state stable, as Section 5.4 shows for $x' = -x + xu$.

1. Solve the system: show that $x(t) = x(0) \exp(-t + I(t))$, where $I(t) = (\sqrt{1 + 2 z_0^2 t} - 1) / z_0$ for $z_0 = z(0) \ne 0$.
2. Show that $|I(t)| \le \sqrt{2t}$ and that $|x(t)| \le \sqrt e \, |x(0)|$ for all $t \ge 0$.
3. Prove that the origin is globally asymptotically stable. So the hypothesis of input-to-state stability in @thm:lyct-cascade is sufficient but not necessary.
:::

::: exercise exr:lyct-bounded-damping {level=3}
For @eq:lyct-affine, let $V$ satisfy the hypotheses of @prop:lyct-damping, and use the bounded law
$$ u = -\frac{b(x)^{\mathsf T}}{\sqrt{1 + |b(x)|^2}} . $$

1. Show that $|u| < 1$ and that the law is of class $C^1$.
2. Prove that the origin is globally asymptotically stable for the closed loop. The proposition does not apply to this law, so give the proof.
3. For the oscillator $x_1' = x_2$, $x_2' = -x_1 + u$ with $V = \frac12 |x|^2$, show that $|x(t)| \ge |x(0)| - t$. Conclude that the closed loop is not globally exponentially stable: no $C$ and $\mu > 0$ give $|x(t)| \le C e^{-\mu t} |x(0)|$ for all starts.
:::

::: exercise exr:lyct-cubic-error {level=3}
The origin of $x' = -x^3$ is globally asymptotically stable but not exponentially stable.

1. Let $\gamma > 0$. Solve $x' = -x^3 + \gamma x$ with the substitution $y = 1/x^2$, and show that each solution with $x(0) \ne 0$ tends to $\sqrt\gamma$ or to $-\sqrt\gamma$.
2. Let $\delta > 0$. Show that each solution of $x' = -x^3 + \delta$ tends to $\delta^{1/3}$.
3. Explain why part 2 of @prop:lyct-robust would give a limit at most $M \delta$ with a constant $M$, and why this bound fails here for small $\delta$.
:::

::: exercise exr:lyct-wall {level=3}
A mass on a line has the position $x$ and the speed $v$, with $x' = v$, $v' = u$ and $|u| \le 1$. A wall stands at $x = 0$, and the mass must keep $x \ge 0$. Let
$$ S = \{ (x, v) : x \ge 0 , \ v \ge 0 \} \cup \{ (x, v) : v < 0 , \ x \ge \tfrac12 v^2 \} . $$

1. Show that from each start outside $S$ each control gives $x(t) < 0$ at some time.
2. Give a control that keeps $x(t) \ge 0$ for all $t \ge 0$ from each start in $S$. Check the case $v \ge 0$ apart.
3. Show that $h(x, v) = x$ is not a control barrier function in the sense of @def:lyct-cbf, for any open set $D$ and any $\alpha$, even when $u$ may take all real values.
:::

::: exercise exr:lyct-clf-square-plus {level=3}
Let $V$ be a control Lyapunov function for @eq:lyct-affine, and let $W = V + V^2$.

1. Show that $W$ is a control Lyapunov function. Use $1 + 2V > 0$.
2. Show that $W$ has the small control property if $V$ has it.
3. Show that Sontag's laws of $V$ and of $W$ differ in general, and compute both for $x' = x + u$ with $V = \frac12 x^2$.
:::

::: exercise exr:lyct-lean-sontag {level=2 lean=true}
Let $a$ and $b$ be real numbers with $b \ne 0$, and put $k = -(a + \sqrt{a^2 + b^4}) / b$, the scalar form of @eq:lyct-sontag. In Lean with Mathlib, prove that $a + bk = -\sqrt{a^2 + b^4}$, that $a + bk < 0$, and that $(a + bk)^2 = a^2 + b^4$. Use `Real.sqrt_pos` and `Real.sq_sqrt`.
:::

## Talk about it

- The swing-up law needs about $138$ units of time for the weak motor, in the units of @eq:lyct-pendulum. Which part of the law would you change to make it faster, and what would you lose?
- A Lyapunov function for the model also serves for a slightly different system, as @prop:lyct-robust shows. How would you decide how large the error of a real model is?
- The safety filter changes the nominal law only near the edge of the safe set. When is this a good design, and when would you prefer a law that plans ahead?
