---
title: Exercises
---

::: exercise exr:harm-conjugates {level=1}
Find a harmonic conjugate, and a holomorphic $f$ with $\operatorname{Re} f = u$, for each function.

1. $u = x^2 - y^2 + 3xy$ on $\mathbb{C}$.
2. $u = e^{-y} \sin x$ on $\mathbb{C}$.
3. $u = \frac{y}{x^2 + y^2}$ on $\mathbb{C} \setminus \{0\}$.
:::

::: exercise exr:harm-poisson-trig {level=1}
Find the Poisson integrals of $g(t) = \cos^3 t$ and $g(t) = \sin t \cos t$ as polynomials in $x$ and $y$. Check that each is harmonic.
:::

::: exercise exr:harm-mean-x2y2 {level=1}
Let $u = x^2 - y^2$ and $a = \alpha + i\beta$. Compute the mean of $u$ over the circle $|z - a| = r$ by direct integration, and check that it is $u(a)$ for each $r > 0$.
:::

::: exercise exr:harm-abs-cos {level=2}
Solve the Dirichlet problem in the disc with the boundary values $g(\theta) = |\cos \theta|$, as a series. Use $|\cos t| = \frac{2}{\pi} + \frac{4}{\pi} \sum_{k \ge 1} \frac{(-1)^{k + 1}}{4k^2 - 1} \cos 2kt$. Find $u(0)$ and $u(1/2)$ to three digits.
:::

::: exercise exr:harm-unbounded {level=2}
1. Show that $u = \operatorname{Im} z$ and $u = \operatorname{Im}(-1/z)$ are harmonic on $\mathbb{H}$, continuous up to the real axis (without $0$ for the second), and $0$ on it. So the Dirichlet problem on an unbounded region can have many solutions.
2. Let $u$ be bounded and harmonic on $\mathbb{H}$, continuous on its closure, and $0$ on $\mathbb{R}$. Use @thm:harm-schwarz-reflection and @cor:harm-liouville to show that $u = 0$.
:::

::: exercise exr:harm-half-plane {level=2}
Use @prop:harm-half-plane to find the bounded harmonic function on $\mathbb{H}$ with the boundary values $g(t) = \frac{1}{1 + t^2}$. Hint: $g = \operatorname{Re} \frac{i}{t + i}$, and $\frac{i}{z + i}$ is holomorphic and bounded on $\mathbb{H}$.
:::

::: exercise exr:harm-source-vortex {level=2}
1. Let $\Phi = \operatorname{Log} z$ on the slit plane. Show that the velocity @eq:harm-velocity is $z/|z|^2$, and that it extends to $\mathbb{C} \setminus \{0\}$. Find the streamlines, and show that the flux of the velocity out of each circle $|z| = r$ is $2\pi$. This flow is a source.
2. Do the same for $\Phi = -i \operatorname{Log} z$. Show that the velocity is $iz/|z|^2$, that the streamlines are circles, and that the circulation $\oint v \cdot T \, ds$ around $|z| = r$ is $2\pi$. This flow is a vortex.
:::

::: exercise exr:harm-step {level=2}
Prove @eq:harm-step. Use the Fourier series $g(t) = \frac{1}{2} + \frac{2}{\pi} \sum_{k \text{ odd}} \frac{\sin kt}{k}$ in @eq:harm-poisson-series, and the series $\operatorname{Log} \frac{1 + z}{1 - z} = 2 \sum_{k \text{ odd}} \frac{z^k}{k}$ for $|z| < 1$. Then show that $\operatorname{Arg} \frac{1 + z}{1 - z} = \arctan \frac{2r \sin\theta}{1 - r^2}$.
:::

::: exercise exr:harm-schwarz-example {level=2}
Let $g(t) = \frac{1}{5 - 4\cos t}$. Show that $g = \frac{1}{3} P_{1/2}$. Find the holomorphic $f$ on a neighbourhood of $\bar{\mathbb{D}}$ with $\operatorname{Re} f = g$ on the circle and $f(0)$ real, first from @prop:harm-schwarz-formula and then from @eq:harm-kernel-complex.
:::

::: exercise exr:harm-poisson-proof {level=3}
This exercise proves @thm:harm-poisson-formula from the Cauchy integral formula. Let $f$ be holomorphic on $D(0, R)$ with $R > 1$, and let $0 < |z| < 1$.

1. Put $z^* = 1/\bar z$. Show that $\oint_{|\zeta| = 1} \frac{f(\zeta)}{\zeta - z^*} \, d\zeta = 0$.
2. Show that for $|\zeta| = 1$,
$$ \frac{1}{\zeta - z} - \frac{1}{\zeta - z^*} = \frac{1}{\zeta} \cdot \frac{1 - |z|^2}{|\zeta - z|^2} . $$
3. Conclude that $f(z) = \frac{1}{2\pi} \int_0^{2\pi} \frac{1 - |z|^2}{|e^{it} - z|^2} f(e^{it}) \, dt$, and deduce @eq:harm-poisson for $u = \operatorname{Re} f$.
:::

::: exercise exr:harm-dirichlet-proof {level=3}
Let $g$ have the period $2\pi$, be bounded, and be continuous except at finitely many jumps in $[0, 2\pi)$.

1. Show that $P[g]$ is harmonic on $\mathbb{D}$.
2. Adapt the proof of @thm:harm-dirichlet-disc to show that $P[g](z) \to g(\theta_0)$ as $z \to e^{i\theta_0}$ when $g$ is continuous at $\theta_0$.
3. At a jump $\theta_0$ with one-sided limits $g(\theta_0^-)$ and $g(\theta_0^+)$, show that $P[g](re^{i\theta_0}) \to \frac{1}{2} \big( g(\theta_0^-) + g(\theta_0^+) \big)$ as $r \to 1$. Hint: subtract a multiple of the function of @eq:harm-step, turned by $\theta_0$.
:::

::: exercise exr:harm-harnack-proof {level=3}
Let $u \ge 0$ be harmonic on $D(a, R)$.

1. Use @thm:harm-harnack to show that $|\nabla u(a)| \le \frac{2}{R} u(a)$. Hint: compare $u(a + he)$ with $u(a)$ for a unit vector $e$ and small $h > 0$.
2. Show that the constant $2$ is the best possible, with the function $\operatorname{Re} \frac{1 + z}{1 - z}$ on $\mathbb{D}$.
3. Deduce @cor:harm-liouville again: a positive harmonic function on $\mathbb{C}$ has gradient $0$.
:::

::: exercise exr:harm-reflection-proof {level=3}
1. Let $f$ be holomorphic on an open set $W$, and let $W^* = \{ \bar z : z \in W \}$. Show with difference quotients that $z \mapsto \overline{f(\bar z)}$ is holomorphic on $W^*$.
2. Prove part 2 of @thm:harm-schwarz-reflection a second way, with [[morera-theorem]]. Show first that $\oint_{\partial T} F(z) \, dz = 0$ for a triangle $T \subseteq U$ with one side on $I$. Move this side up by $\varepsilon$, and use the uniform continuity of $F$ on compact sets.
:::

::: exercise exr:harm-perron {level=4 source=perron1923}
A continuous $v$ on an open set $U$ is subharmonic when each $a \in U$ has a radius $\rho_a$ with $v(a) \le \frac{1}{2\pi} \int_0^{2\pi} v(a + re^{it}) \, dt$ for $0 < r < \rho_a$. Let $U$ be a bounded region and $g$ continuous on $\partial U$.

1. Show that a subharmonic function satisfies the maximum principle, and that the maximum of two subharmonic functions is subharmonic.
2. Let $v$ be subharmonic and $\bar D(a, r) \subseteq U$. Replace $v$ on $D(a, r)$ by the Poisson integral of its values on the circle. Show that the new function is subharmonic and not smaller than $v$.
3. Let $\mathcal{P}$ be the set of subharmonic $v$ on $U$ with $\limsup_{z \to \zeta} v(z) \le g(\zeta)$ for $\zeta \in \partial U$, and put $u = \sup_{v \in \mathcal{P}} v$. Use parts 1 and 2 and @thm:harm-harnack-principle to show that $u$ is harmonic. This is Perron's method.
4. Let $U = D'(0, 1)$, $g = 0$ on the unit circle and $g(0) = 1$. Show that $u = 0$, so that the Dirichlet problem has no solution. Hint: for $v \in \mathcal{P}$ and $\varepsilon > 0$, apply the maximum principle to $v + \varepsilon \log |z|$.
:::

::: exercise exr:harm-harnack-removable {level=4 source=harnack1887}
Let $u$ be harmonic and bounded on the punctured disc $D'(0, 1)$.

1. Let $w$ solve the Dirichlet problem on $D(0, 1/2)$ with the boundary values of $u$, and put $h = u - w$ on $0 < |z| \le 1/2$. For $\varepsilon > 0$ show that $h + \varepsilon \log(2|z|) \le 0$, with the maximum principle on the annuli $\delta < |z| < 1/2$.
2. Let $\varepsilon \to 0$, and do the same for $-h$. Conclude that $u = w$, so that $u$ extends to a harmonic function on $D(0, 1)$.
3. Show that $\log |z|$ does not extend. Which hypothesis fails?
:::

::: exercise exr:harm-compute {level=2 compute=true}
1. With `examples/N5/poisson` or your own program, compute the Poisson integral of $|\cos t|$ at $z = 0.5$ with $N = 16$, $64$ and $256$. Compare with @exr:harm-abs-cos. How fast does the error fall, and why is it slower than for a trigonometric polynomial?
2. Solve the same problem by relaxation with $m = 20$, $40$ and $80$, and compare the value at the node $z = 0.5$ with the Poisson integral.
:::

::: exercise exr:harm-lean {level=2 lean=true}
Mathlib states the mean value property as `InnerProductSpace.HarmonicOnNhd.circleAverage_eq`. If $f$ is harmonic on a neighbourhood of `closedBall c |R|`, then `circleAverage f c R = f c`. Use it to show that for two harmonic functions $u$ and $w$ on such a neighbourhood, the circle average of $u - w$ is $u(c) - w(c)$.
:::

::: lean exr:harm-lean
:::
