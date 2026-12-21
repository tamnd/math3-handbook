---
title: Exercises
---

::: exercise exr:lyap-scalar {level=1}
For each equation compute $\dot V$ for $V = x^2$. Find an interval about $0$ on which $V$ is a strict Lyapunov function, and say what @thm:lyap-asymptotic and @prop:lyap-sublevel give.

1. $x' = -x^3$.
2. $x' = -x + x^3$.
3. $x' = -\sin x$.
:::

::: exercise exr:lyap-vdot {level=1}
Compute $\dot V$ for $V = x_1^2 + x_2^2$ along each field, and decide what the theorems of Sections 10.2 and 10.3 say about the origin.

1. $x_1' = -x_1 + x_2$, $x_2' = -x_1 - x_2$.
2. $x_1' = x_2$, $x_2' = -x_1$.
3. $x_1' = -x_1^3 + x_2$, $x_2' = -x_1 - x_2^3$.
:::

::: exercise exr:lyap-equation-practice {level=1}
Let $A = \begin{pmatrix} -1 & 1 \\ 0 & -2 \end{pmatrix}$.

1. Solve $A^{\mathsf T} P + PA = -I$ for a symmetric $P$ by comparing entries.
2. Check that $P$ is positive definite.
3. Compute $\dot V$ for $V = \mathbf{x}^{\mathsf T} P \mathbf{x}$ along $\mathbf{x}' = A\mathbf{x}$, and check that it equals $-\lVert \mathbf{x} \rVert^2$.
:::

::: exercise exr:lyap-gradient-check {level=1}
A $C^1$ field $(f_1, f_2)$ on $\mathbb{R}^2$ is a gradient field exactly when $\partial f_1 / \partial x_2 = \partial f_2 / \partial x_1$.

1. Show that $x_1' = -2 x_1 - x_2$, $x_2' = -x_1 - 2 x_2$ is a gradient system, and find $V$.
2. Show that $x_1' = -x_1 + x_2$, $x_2' = -x_1 - x_2$ is not a gradient system.
3. Find a Hamiltonian $H$ for the saddle $x_1' = x_1$, $x_2' = -x_2$. Why does @prop:lyap-hamiltonian not make the origin stable?
:::

::: exercise exr:lyap-cubic-friction {level=2}
Consider $x_1' = x_2$, $x_2' = -x_1 - x_2^3$ from @ex:lyap-center-cubic, with $V = x_1^2 + x_2^2$ and $\dot V = -2 x_2^4$.

1. Use @cor:lyap-lasalle-asymptotic to show that $\mathbf{0}$ is asymptotically stable.
2. Use @thm:lyap-lasalle with the disks $V \le c$ to show that every solution tends to $\mathbf{0}$.
3. Do the same for $x_1' = x_2$, $x_2' = -x_1^3 - x_2$ with $V = \frac12 x_1^4 + x_2^2$.
:::

::: exercise exr:lyap-basin-open {level=2}
Let $\mathbf{p}$ be asymptotically stable, with every solution from $B_\eta$ tending to $\mathbf{p}$.

1. Let $\boldsymbol{\xi} \in \mathcal{A}(\mathbf{p})$. Show that $\varphi_T(\boldsymbol{\xi}) \in B_\eta$ for some $T \ge 0$, and use @prop:dep-flow-continuous to show that a ball about $\boldsymbol{\xi}$ lies in $\mathcal{A}(\mathbf{p})$.
2. Show that $\mathcal{A}(\mathbf{p})$ is path connected.
3. Show that $\mathcal{A}(\mathbf{p})$ is not all of $\mathbb{R}$ for $x' = x - x^3$ and $\mathbf{p} = 1$, and find it.
:::

::: exercise exr:lyap-exponential {level=2}
In the setting of @cor:lyap-linearization, let $0 < \mu \le \nu$ be the smallest and the largest eigenvalue of $P$, so that $\mu \lVert \mathbf{y} \rVert^2 \le V \le \nu \lVert \mathbf{y} \rVert^2$.

1. Choose $c > 0$ with $\{ V \le c \} \subseteq B_\rho$. Show that a solution that starts in $\{ V \le c \}$ stays there.
2. Use $\dot V \le -\frac12 \lVert \mathbf{y} \rVert^2$ to show $V(\mathbf{x}(t)) \le V(\boldsymbol{\xi}) e^{-t / (2\nu)}$.
3. Deduce $\lVert \mathbf{x}(t) - \mathbf{p} \rVert \le \sqrt{\nu / \mu} \, \lVert \boldsymbol{\xi} - \mathbf{p} \rVert \, e^{-t / (4\nu)}$.
4. Compute the rate $1/(4\nu)$ for the pendulum of @ex:lyap-pendulum-quadratic, and compare it with the real part of the eigenvalues.
:::

::: exercise exr:lyap-pendulum-level {level=2}
Prove a part of the computation of @ex:lyap-pendulum-quadratic. Write $\mathbf{f}(\mathbf{x}) = A\mathbf{x} + \mathbf{g}(\mathbf{x})$ with $\mathbf{g}(\mathbf{x}) = (0, x_1 - \sin x_1)$.

1. Show $\dot V = -\lVert \mathbf{x} \rVert^2 + (x_1 + 4 x_2)(x_1 - \sin x_1)$.
2. Use $|x_1 - \sin x_1| \le |x_1|^3 / 6$ to show $\dot V \le -\lVert \mathbf{x} \rVert^2 \big( 1 - \frac56 \lVert \mathbf{x} \rVert^2 \big)$.
3. The smaller eigenvalue of $P$ is about $1.6096$. Show that each ellipse $V \le c$ with $c < 1.93$ lies in the basin of $\mathbf{0}$.
:::

::: exercise exr:lyap-circle-outside {level=2}
Complete @ex:lyap-lasalle-circle for a point $\boldsymbol{\xi}$ with $r^2 = \xi_1^2 + \xi_2^2 \ge 2$.

1. Show that $r^2$ does not increase along the solution and stays at least $1$.
2. Let $c = V(\boldsymbol{\xi})$. Show that $\Omega = \{ V \le c \}$ is a closed disk, and find $E$ and $M$ for it.
3. Conclude that the solution tends to the unit circle.
:::

::: exercise exr:lyap-source {level=2}
Let $\mathbf{p}$ be an equilibrium, and suppose that every eigenvalue of $A = D\mathbf{f}(\mathbf{p})$ has a positive real part.

1. Apply @thm:lyap-equation to $-A$ to find a positive definite $P$ with $A^{\mathsf T} P + PA = I$.
2. As in the proof of @cor:lyap-linearization, show that $V = (\mathbf{x} - \mathbf{p})^{\mathsf T} P (\mathbf{x} - \mathbf{p})$ has $\dot V \ge \frac12 \lVert \mathbf{x} - \mathbf{p} \rVert^2$ on a ball about $\mathbf{p}$.
3. Conclude with @thm:lyap-chetaev that $\mathbf{p}$ is unstable.
4. Apply this to the origin of the van der Pol equation $x_1' = x_2$, $x_2' = -x_1 + (1 - x_1^2) x_2$.
:::

::: exercise exr:lyap-compute {level=2 compute=true}
The reversed van der Pol system is $x_1' = -x_2$, $x_2' = x_1 + (x_1^2 - 1) x_2$. Use the Go package `lyapunov` or your own programs.

1. Solve the Lyapunov equation of the linearization at $\mathbf{0}$ with $Q = I$.
2. Find the largest level $c$ such that $\dot V < 0$ on the ellipses $V = c'$ for $0 < c' < c$, and compute the area of the ellipse $V \le c$.
3. Estimate the basin of $\mathbf{0}$ with @alg:lyap-basin on a grid of $121 \times 121$ points in $[-3, 3]^2$, and estimate its area.
4. Plot the points of the grid that are attracted. What does the edge of the basin look like?
:::

::: exercise exr:lyap-lean {level=2 lean=true}
Let $x, y \colon \mathbb{R} \to \mathbb{R}$ solve $x' = -x$, $y' = -y$, given as `HasDerivAt x (-x t) t` and `HasDerivAt y (-y t) t` for all `t`. Prove in Lean that $V(t) = x(t)^2 + y(t)^2$ has the derivative $-2 V(t)$, and that $V$ is antitone.
:::

::: lean exr:lyap-lean
:::

::: exercise exr:lyap-basin-exact {level=3}
Consider the system @eq:lyap-basin-system, $x_1' = -x_1 + x_1^2 x_2$, $x_2' = -x_2$, from @ex:lyap-basin.

1. Let $\xi_1 \ne 0$. Show that $u = 1/x_1$ solves $u' = u - \xi_2 e^{-t}$ while $x_1 \ne 0$, and that $u(t) = C e^t + \frac12 \xi_2 e^{-t}$ with $C = 1/\xi_1 - \frac12 \xi_2$.
2. Show that $x_1(t) \to 0$ when $\xi_1 \xi_2 < 2$.
3. Let $\xi_1 \xi_2 > 2$. Show that $x_1$ blows up at the time $\frac12 \ln \frac{\xi_1 \xi_2}{\xi_1 \xi_2 - 2}$.
4. Let $\xi_1 \xi_2 = 2$. Find the solution, and show that the hyperbola $x_1 x_2 = 2$ consists of two orbits.
5. Conclude that $\mathcal{A}(\mathbf{0}) = \{ x_1 x_2 < 2 \}$, and check that the region $\Omega_{c^*}$ of @ex:lyap-basin lies in it.
:::

::: exercise exr:lyap-sylvester {level=3}
Let $L(P) = A^{\mathsf T} P + PA$ on the $n \times n$ matrices.

1. For $A = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$, compute $L(P)$ for a symmetric $P$. Show that $L(P) = 0$ exactly for the multiples of $I$, and that $L(P) = -I$ has no solution.
2. Let $A^{\mathsf T} \mathbf{u} = \lambda \mathbf{u}$ and $A^{\mathsf T} \mathbf{w} = \mu \mathbf{w}$, with complex vectors $\mathbf{u}, \mathbf{w} \ne \mathbf{0}$. Show that $L(\mathbf{u} \mathbf{w}^{\mathsf T}) = (\lambda + \mu) \mathbf{u} \mathbf{w}^{\mathsf T}$.
3. Deduce that $L$ is not invertible when $A$ has two eigenvalues with the sum $0$, for example $\pm i\omega$ or $\pm 1$.
4. Let $A$ be diagonalizable. Show that the eigenvalues of $L$ are the sums $\lambda_i + \lambda_j$ of eigenvalues of $A$, and that $L$ is invertible when no such sum is $0$.
:::

::: exercise exr:lyap-cubic-blowup {level=3}
Consider $x_1' = -x_2 + x_1^3$, $x_2' = x_1 + x_2^3$ from @ex:lyap-cubic-unstable, with $V = x_1^2 + x_2^2$ and $V(\boldsymbol{\xi}) = v_0 > 0$.

1. Show $V^2 \le 2(x_1^4 + x_2^4) \le 2V^2$, so that $V^2 \le \dot V \le 2 V^2$ along solutions.
2. Show that $\frac{d}{dt} \frac{1}{V} \le -1$, and deduce that the solution cannot exist for $t \ge 1/v_0$.
3. Show in the same way that it exists for $0 \le t < 1/(2 v_0)$.
4. Conclude with @thm:exu-blowup that $\lVert \mathbf{x}(t) \rVert \to \infty$ at a time between $1/(2 v_0)$ and $1/v_0$.
:::

::: exercise exr:lyap-krasovskii {level=3}
Let $\mathbf{f}$ be of class $C^1$ on $\mathbb{R}^n$ with $\mathbf{f}(\mathbf{0}) = \mathbf{0}$, and suppose that $D\mathbf{f}(\mathbf{x}) + D\mathbf{f}(\mathbf{x})^{\mathsf T} + I$ is negative semidefinite for every $\mathbf{x}$.

1. Show $\mathbf{x}^{\mathsf T} \mathbf{f}(\mathbf{x}) = \int_0^1 \mathbf{x}^{\mathsf T} D\mathbf{f}(s\mathbf{x}) \mathbf{x} \, ds \le -\frac12 \lVert \mathbf{x} \rVert^2$, and deduce $\lVert \mathbf{f}(\mathbf{x}) \rVert \ge \frac12 \lVert \mathbf{x} \rVert$.
2. Let $V = \lVert \mathbf{f} \rVert^2$. Show that $\dot V = \mathbf{f}^{\mathsf T} \big( D\mathbf{f} + D\mathbf{f}^{\mathsf T} \big) \mathbf{f} \le -V$.
3. Use @prop:lyap-sublevel to show that $\mathbf{0}$ is globally asymptotically stable.
4. Check the condition for $x_1' = -2 x_1 + x_2 - x_1^3$, $x_2' = x_1 - 2 x_2 - x_2^3$.
:::

::: exercise exr:lyap-lyapunov-paper {level=4 source=lyapunov1992}
Lyapunov's thesis [@lyapunov1992] has two methods. The second method uses functions $V$ of the deviations $x_1, \dots, x_n$ from a motion.

1. Find his definition of a stable motion, and compare it with @def:lyap-stable. What plays the role of $\mathbf{p}$, and what is his "perturbed motion"?
2. Find his theorem on stability with a function $V$ whose derivative has the opposite sign or vanishes, and his theorem on asymptotic stability. Compare their hypotheses with @thm:lyap-stability and @thm:lyap-asymptotic.
3. Find his first theorem on instability, and compare it with the simplest case of @thm:lyap-chetaev.
4. Find his result on linear systems with constant coefficients and a quadratic form $V$. Compare it with @thm:lyap-equation.
:::

::: exercise exr:lyap-lasalle-paper {level=4 source=lasalle1960}
LaSalle [@lasalle1960] proves that a bounded solution along which $V$ does not increase tends to the largest invariant set in the set where $\dot V = 0$.

1. Find this theorem, and write its hypotheses in the notation of @thm:lyap-lasalle.
2. Let the solution through $\boldsymbol{\xi}$ stay for $t \ge 0$ in a compact set $K \subseteq U$ on which $\dot V \le 0$. Show that the closure $\Omega$ of $\{ \varphi_t(\boldsymbol{\xi}) : t \ge 0 \}$ is compact and positively invariant, and deduce LaSalle's conclusion from @thm:lyap-lasalle.
3. Explain how he uses the theorem to estimate a region of attraction, and compare with @prop:lyap-sublevel.
4. Take $x_1' = x_2$, $x_2' = -x_1 + x_1^3 - x_2$ with $E = \frac12 x_2^2 + \frac12 x_1^2 - \frac14 x_1^4$. Show that every solution with $|x_1| < 1$ and $E < \frac14$ tends to $\mathbf{0}$.
:::
