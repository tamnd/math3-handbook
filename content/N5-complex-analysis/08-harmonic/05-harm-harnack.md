---
title: Harnack's inequality
---

A positive harmonic function cannot vary much over a disc. Its values are pinned to the value at the centre, with bounds that depend only on the distance from the centre.

## The inequality

::: theorem thm:harm-harnack (Harnack's inequality)
Let $u$ be harmonic on $D(a, R)$ with $u \ge 0$. Then for $|z - a| = r < R$,
$$ \frac{R - r}{R + r} \, u(a) \le u(z) \le \frac{R + r}{R - r} \, u(a) . $$ {#eq:harm-harnack}
:::

::: proof
Let $r < \rho < R$. The function $w \mapsto u(a + \rho w)$ is harmonic on a neighbourhood of $\bar{\mathbb{D}}$. Write $z = a + re^{i\theta}$ and apply @thm:harm-poisson-formula at the point $(r/\rho) e^{i\theta}$:
$$ u(z) = \frac{1}{2\pi} \int_0^{2\pi} P_{r/\rho}(\theta - t) \, u(a + \rho e^{it}) \, dt . $$
By part 1 of @prop:harm-kernel-properties, $\frac{\rho - r}{\rho + r} \le P_{r/\rho} \le \frac{\rho + r}{\rho - r}$. The values of $u$ are not negative, so we may put these bounds in the integral. The mean of $u$ over the circle is $u(a)$ by @thm:harm-mean-value. So $\frac{\rho - r}{\rho + r} u(a) \le u(z) \le \frac{\rho + r}{\rho - r} u(a)$. Let $\rho \to R$.
:::

::: lean thm:harm-harnack
:::

This is **Harnack's inequality**. The bounds are sharp. The function $u(z) = P_r(\theta)$ for $z = re^{i\theta}$, that is $\operatorname{Re} \frac{1 + z}{1 - z}$, is positive and harmonic on $\mathbb{D}$ with $u(0) = 1$. It meets the upper bound on the positive real axis and the lower bound on the negative real axis. @fig:harm-harnack shows the bounds.

::: figure fig:harm-harnack {fig=n5-harm-harnack width=0.6}
The Harnack bounds $\frac{1 - |x|}{1 + |x|}$ and $\frac{1 + |x|}{1 - |x|}$ for $-0.8 \le x \le 0.8$ on the real axis, for positive harmonic functions on $\mathbb{D}$ with $u(0) = 1$ (solid). Between them lie $u = 1 + \frac{x}{2}$ (dotted) and $u = \operatorname{Re} \frac{1 + z}{1 - z}$ (dashed), which meets the upper bound for $x > 0$ and the lower bound for $x < 0$.
:::

## A Liouville theorem

::: corollary cor:harm-liouville (Liouville's theorem for harmonic functions)
A harmonic function on $\mathbb{C}$ that is bounded below is constant. So is a harmonic function on $\mathbb{C}$ that is bounded above.
:::

::: proof
Let $u \ge -c$. Then $u + c \ge 0$ is harmonic on each disc $D(0, R)$. For fixed $z$ with $|z| = r$, @eq:harm-harnack gives $\frac{R - r}{R + r}(u(0) + c) \le u(z) + c \le \frac{R + r}{R - r}(u(0) + c)$ for all $R > r$. As $R \to \infty$ both bounds tend to $u(0) + c$, so $u(z) = u(0)$. For a function bounded above, apply this to $-u$.
:::

::: lean cor:harm-liouville
:::

There is a second proof. On $\mathbb{C}$, $u = \operatorname{Re} f$ for an entire $f$ (@thm:harm-conjugate-exists). If $u \ge -c$, then $|e^{-f}| = e^{-u} \le e^{c}$, so $e^{-f}$ is a bounded entire function. By [[liouville-theorem]] it is constant, and then $u$ is constant.

## Harnack's principle

Harnack's inequality controls increasing sequences of harmonic functions.

::: theorem thm:harm-harnack-principle (Harnack's principle) {lean="none: Mathlib has no theorem on locally uniform limits of harmonic functions; the proof is long"}
Let $U$ be a region and $u_1 \le u_2 \le \cdots$ harmonic functions on $U$. Then either $u_n \to \infty$ locally uniformly on $U$, or $u_n$ converges locally uniformly on $U$ to a harmonic function.
:::

::: proof
For $m \ge n$ the function $u_m - u_n$ is harmonic and not negative. Let $\bar D(a, 2\rho) \subseteq U$. For $|z - a| \le \rho$ @eq:harm-harnack, with $R = 2\rho$ and $r \le \rho$, gives
$$ \tfrac{1}{3} \big( u_m(a) - u_n(a) \big) \le u_m(z) - u_n(z) \le 3 \big( u_m(a) - u_n(a) \big) . $$
Let $A$ be the set of points $a \in U$ where $\lim u_n(a)$ is finite. If $a \in A$, the right inequality shows that $(u_n)$ is uniformly Cauchy on $\bar D(a, \rho)$, so $A$ is open. If $a \notin A$, the left inequality with $n = 1$ shows that $u_m \to \infty$ uniformly on $\bar D(a, \rho)$, so $U \setminus A$ is open. Since $U$ is connected, $A = U$ or $A$ is empty.

Each compact set is covered by finitely many discs $D(a, \rho)$ of this kind, so the convergence, to a finite limit or to $\infty$, is locally uniform. In the first case let $u$ be the limit, and let $\bar D(a, \rho) \subseteq U$. By @thm:harm-poisson-formula on this disc, each $u_n$ is the Poisson integral of its values on the circle. These converge uniformly, so $u$ is the Poisson integral of its own values on the circle. By @eq:harm-herglotz, $u$ is harmonic on $D(a, \rho)$.
:::

This is **Harnack's principle**. It is the analogue for harmonic functions of the fact from N1 that a bounded increasing sequence of numbers converges. The bound at one point is enough. The proof also shows that a locally uniform limit of harmonic functions is harmonic.

Perron's method for the Dirichlet problem on a general region (@exr:harm-perron) rests on Harnack's principle. It takes the upper envelope of a family of functions that lie below the boundary values, and the principle shows that the envelope is harmonic.

::: check chk:harm-harnack
1. Let $u$ be positive and harmonic on $\mathbb{D}$ with $u(0) = 2$. Give bounds for $u(1/2)$.
2. Show that $\log |z|$ on $\mathbb{C} \setminus \{0\}$ is bounded neither above nor below. Why does @cor:harm-liouville not apply?
3. Let $u_n(z) = \operatorname{Re} \sum_{k = 0}^{n} z^k / 2^k$ on $\mathbb{D}$. Is the sequence increasing? Find the limit.
:::
