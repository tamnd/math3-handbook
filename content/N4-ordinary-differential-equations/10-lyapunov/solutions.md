---
title: Solutions
---

## Check yourself

::: answer chk:lyap-stability
1. Every solution of $x' = 0$ is constant, so $|x(t) - 0| = |\xi|$ for all $t$, and $\delta = \varepsilon$ works. So $0$ is stable. It is not asymptotically stable, since no solution with $\xi \ne 0$ tends to $0$.
2. The solution is $x(t) = \xi / (1 - t\xi)$. For $\xi > 0$ it tends to $\infty$ as $t \to 1/\xi$, however small $\xi$ is. So no $\delta$ works for $\varepsilon = 1$, and $0$ is unstable. For $\xi < 0$ the solution exists for all $t \ge 0$ and $|x(t)| = |\xi| / (1 + t|\xi|) \to 0$.
3. The solution is $(\xi_1 e^{at}, \xi_2 e^{-t})$. It is stable for $a \le 0$ and asymptotically stable for $a < 0$. For $a = 0$ the points $(\xi_1, 0)$ are equilibria, so the origin does not attract them.
:::

::: answer chk:lyap-functions
1. $\dot V = 2x \cdot (-x^3) = -2x^4 \le 0$, and $V$ is positive except at $0$. So $V$ is a Lyapunov function on $\mathbb{R}$, and $0$ is stable.
2. $\dot V = 2 x_1 x_2 + 2 x_2 (-x_1) = 0$, so $V$ is a Lyapunov function, and $\mathbf{0}$ is stable. It is not asymptotically stable: $V$ is constant along each solution, so a solution with $V(\boldsymbol{\xi}) > 0$ stays on its circle.
3. $\dot V = 2 x_1 (-x_1 + x_2) - 2a x_2^2 = -2 (x_1^2 - x_1 x_2 + a x_2^2)$. The form $x_1^2 - x_1 x_2 + a x_2^2$ is not negative when $1 - 4a \le 0$. So every $a \ge \frac14$ works, for example $a = 1$.
:::

::: answer chk:lyap-asymptotic
1. $\dot V = -2 x_1^2 - 2 x_2^2 + 2 x_1 x_2^2$. At $(2, 3)$ it is $-8 - 18 + 36 = 10 > 0$, so $V$ is not strict on $\mathbb{R}^2$. With $x_1 = r\cos\theta$ and $x_2 = r\sin\theta$, $x_1 x_2^2 \le r^3 \cdot \frac{2}{3\sqrt3}$, the largest value of $\cos\theta \sin^2\theta$. So $\dot V < 0$ for $0 < r^2 < \frac{27}{4}$.
2. The equilibria are $0$ and $\pm 1$. By the phase line, solutions in $(-1, 1)$ tend to $0$, and solutions with $|\xi| > 1$ move away from $0$. So the basin is $(-1, 1)$.
3. The solution through a second equilibrium $\mathbf{q}$ is constant, so it does not tend to $\mathbf{p}$.
:::

::: answer chk:lyap-linear
1. For a diagonal $A$ with the entries $a_i$, the left side of the equation has the entries $2 a_i p_{ii}$ on the diagonal and $(a_i + a_j) p_{ij}$ off it. So $P = \operatorname{diag}(\frac12, \frac16)$.
2. The eigenvalues of $A$ are $a$ and $-1$. By @thm:lyap-equation a positive definite solution exists exactly when $a < 0$. For $a = 1$ the equation has no solution at all, since $a + (-1) = 0$ (@exr:lyap-sylvester).
3. Transpose the equation: $P^{\mathsf T}$ solves $A^{\mathsf T} P^{\mathsf T} + P^{\mathsf T} A = -Q^{\mathsf T} = -Q$. If the solution is unique, then $P^{\mathsf T} = P$.
:::

::: answer chk:lyap-lasalle
1. $\dot V = 0$ everywhere, so $E$ is the whole disk. Each circle about $\mathbf{0}$ is an orbit, so the disk is invariant, and $M$ is the whole disk. The theorem says only that solutions stay near the disk, which we knew.
2. $\varphi_t(\boldsymbol{\xi}) = (\xi_1 e^{-t}, \xi_2 e^{-2t}) \to \mathbf{0}$, so $\omega(\boldsymbol{\xi}) = \{ \mathbf{0} \}$.
3. $\dot V = 2 x_1 x_2 + 2 x_2 (-x_1 - x_2) = -2 x_2^2$, so $Z$ is the $x_1$ axis. On an orbit in $Z$, $x_2 = 0$ for all $t$, so $x_2' = -x_1 = 0$. The only such orbit is $\{ \mathbf{0} \}$, and $\mathbf{0}$ is asymptotically stable.
:::

::: answer chk:lyap-gradient-hamiltonian
1. The first is the gradient system of $V = x_1^2 + 2 x_2^2$. The second is not, since $\partial f_1 / \partial x_2 = 1$ and $\partial f_2 / \partial x_1 = -1$. It is the Hamiltonian system of $H = \frac12 (x_1^2 + x_2^2)$.
2. $H = \frac12 x_2^2 + \frac12 x_1^2 - \frac13 x_1^3$ gives $\partial H / \partial x_2 = x_2$ and $-\partial H / \partial x_1 = -x_1 + x_1^2$. The equilibria are $\mathbf{0}$ and $(1, 0)$. At $\mathbf{0}$ the Hessian is $I$, a strict minimum, so $\mathbf{0}$ is stable. At $(1, 0)$ the Hessian is $\operatorname{diag}(-1, 1)$, and with $u = x_1 - 1$ the linearization is $u' = x_2$, $x_2' = u$, with the eigenvalues $\pm 1$, so $(1, 0)$ is unstable.
3. No. The linearization is minus the Hessian, a symmetric matrix, and its eigenvalues are real.
:::

::: answer chk:lyap-instability
1. $\dot V = 2x \cdot x^3 = 2x^4 > 0$ for $x \ne 0$, and $V > 0$ near $0$. By the simplest case of @thm:lyap-chetaev, $0$ is unstable.
2. $\dot V = 2 x_1 \cdot x_1 - 2 x_2 \cdot (-x_2) = 2 (x_1^2 + x_2^2)$. Take $G = \{ \mathbf{x} \in B_1 : |x_1| > |x_2| \}$. There $V > 0$ and $\dot V > 0$, and on its boundary in $B_1$, $|x_1| = |x_2|$ and $V = 0$.
3. In the second and fourth quadrants $V = uv < 0$, so condition 2 fails there.
:::

## Exercises

::: solution exr:lyap-scalar
1. $\dot V = -2x^4$, strict on $\mathbb{R}$. Each set $V \le c$ is the compact interval $[-\sqrt c, \sqrt c]$, so by @prop:lyap-sublevel every solution tends to $0$.
2. $\dot V = -2x^2 (1 - x^2)$, strict on $(-1, 1)$. For $c < 1$ the interval $[-\sqrt c, \sqrt c]$ lies in the basin, so $(-1, 1)$ does.
3. $\dot V = -2x \sin x$, strict on $(-\pi, \pi)$, since $x \sin x > 0$ for $0 < |x| < \pi$. The intervals $[-\sqrt c, \sqrt c]$ with $c < \pi^2$ show that $(-\pi, \pi)$ lies in the basin.
:::

::: solution exr:lyap-vdot
1. $\dot V = 2 x_1 (-x_1 + x_2) + 2 x_2 (-x_1 - x_2) = -2 (x_1^2 + x_2^2)$. The function is strict on $\mathbb{R}^2$, and the origin is globally asymptotically stable.
2. $\dot V = 0$. The origin is stable by @thm:lyap-stability and not asymptotically stable, since every solution stays on its circle.
3. $\dot V = -2 x_1^4 + 2 x_1 x_2 - 2 x_1 x_2 - 2 x_2^4 = -2 (x_1^4 + x_2^4)$. The function is strict on $\mathbb{R}^2$, and the origin is globally asymptotically stable.
:::

::: solution exr:lyap-equation-practice
1. With $P = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$,
$$ A^{\mathsf T} P + PA = \begin{pmatrix} -2a & a - 3b \\ a - 3b & 2b - 4c \end{pmatrix} . $$
Setting it equal to $-I$ gives $a = \frac12$, $b = \frac16$ and $c = \frac13$.
2. $a = \frac12 > 0$ and $\det P = \frac16 - \frac{1}{36} = \frac{5}{36} > 0$, so $P$ is positive definite by @thm:positive-definite-tests.
3. $\dot V = 2 \mathbf{x}^{\mathsf T} P A \mathbf{x} = \mathbf{x}^{\mathsf T} (A^{\mathsf T} P + PA) \mathbf{x} = -\lVert \mathbf{x} \rVert^2$.
:::

::: solution exr:lyap-gradient-check
1. $\partial f_1 / \partial x_2 = -1 = \partial f_2 / \partial x_1$. The field is $-\nabla V$ for $V = x_1^2 + x_1 x_2 + x_2^2$.
2. $\partial f_1 / \partial x_2 = 1$ and $\partial f_2 / \partial x_1 = -1$.
3. $H = x_1 x_2$, since $\partial H / \partial x_2 = x_1$ and $-\partial H / \partial x_1 = -x_2$. The origin is a saddle point of $H$, not a strict extremum, so the proposition does not apply.
:::

::: solution exr:lyap-cubic-friction
1. $Z$ is the $x_1$ axis. On an orbit in $Z$, $x_2 = 0$ for all $t$, so $x_2' = -x_1 = 0$. So only $\{ \mathbf{0} \}$ lies in $Z$.
2. Each disk $V \le c$ is compact and positively invariant by @prop:lyap-sublevel. Its set $E$ is the segment of the $x_1$ axis in it, and $M = \{ \mathbf{0} \}$ as in part 1. By @thm:lyap-lasalle every solution tends to $\mathbf{0}$.
3. $\dot V = 2 x_1^3 x_2 + 2 x_2 (-x_1^3 - x_2) = -2 x_2^2$. On an orbit in $\{ x_2 = 0 \}$, $x_2' = -x_1^3 = 0$, so $x_1 = 0$. The sets $V \le c$ are compact, and parts 1 and 2 go through.
:::

::: solution exr:lyap-basin-open
1. Since $\varphi_t(\boldsymbol{\xi}) \to \mathbf{p}$, there is a $T$ with $\varphi_T(\boldsymbol{\xi}) \in B_\eta$. The domain of the flow is open and the flow is continuous on it, so there is a ball $B$ about $\boldsymbol{\xi}$ with $\varphi_T(\boldsymbol{\zeta})$ defined and in $B_\eta$ for $\boldsymbol{\zeta} \in B$. Then $\varphi_t(\boldsymbol{\zeta}) = \varphi_{t - T}(\varphi_T(\boldsymbol{\zeta})) \to \mathbf{p}$, so $B \subseteq \mathcal{A}(\mathbf{p})$.
2. The path $t \mapsto \varphi_t(\boldsymbol{\xi})$, $0 \le t \le T$, joins $\boldsymbol{\xi}$ to a point of $B_\eta$ inside the basin, since the basin is invariant. The ball $B_\eta$ is path connected. So any two points of the basin are joined by a path in it.
3. The equilibria are $0$ and $\pm 1$. By the phase line solutions with $\xi > 0$ tend to $1$, and the others do not. So $\mathcal{A}(1) = (0, \infty)$.
:::

::: solution exr:lyap-exponential
1. On $B_\rho$, $\dot V \le 0$. A solution that leaves $\{ V \le c \}$ would have a first time with $V > c$ inside $B_\rho$, where $V$ does not increase. This is the argument of @prop:lyap-sublevel.
2. $\dot V \le -\frac12 \lVert \mathbf{y} \rVert^2 \le -V / (2\nu)$. So $\frac{d}{dt} \big( e^{t/(2\nu)} V \big) \le 0$, and the bound follows.
3. $\mu \lVert \mathbf{x}(t) - \mathbf{p} \rVert^2 \le V(\mathbf{x}(t)) \le V(\boldsymbol{\xi}) e^{-t/(2\nu)} \le \nu \lVert \boldsymbol{\xi} - \mathbf{p} \rVert^2 e^{-t/(2\nu)}$. Take square roots.
4. The eigenvalues of $P$ are $\frac{17}{8} \pm \frac{\sqrt{17}}{8}$, so $\nu \approx 2.640$ and $1/(4\nu) \approx 0.095$. The eigenvalues of $A$ have the real part $-\frac14$. The bound is correct but slow, since $Q = I$ does not fit the decay of this system.
:::

::: solution exr:lyap-pendulum-level
1. By the proof of @cor:lyap-linearization with $\mathbf{p} = \mathbf{0}$, $\dot V = -\lVert \mathbf{x} \rVert^2 + 2 \mathbf{x}^{\mathsf T} P \mathbf{g}$. The second entry of $P\mathbf{x}$ is $\frac12 x_1 + 2 x_2$, so $2 \mathbf{x}^{\mathsf T} P \mathbf{g} = (x_1 + 4 x_2)(x_1 - \sin x_1)$.
2. $|x_1 + 4 x_2| \le 5 \lVert \mathbf{x} \rVert$ and $|x_1 - \sin x_1| \le \lVert \mathbf{x} \rVert^3 / 6$, so the second term is at most $\frac56 \lVert \mathbf{x} \rVert^4$.
3. So $\dot V < 0$ for $0 < \lVert \mathbf{x} \rVert^2 < \frac65$. On the ellipse $V \le c$, $\lVert \mathbf{x} \rVert^2 \le c / 1.6096$, which is less than $\frac65$ for $c < 1.9315$. The ellipse is compact, and @prop:lyap-sublevel puts it in the basin.
:::

::: solution exr:lyap-circle-outside
1. $\frac{d}{dt} r^2 = 2 x_2^2 (1 - r^2) \le 0$ while $r^2 \ge 1$. The unit circle is invariant, so a solution outside it cannot reach it, by uniqueness. So $r^2$ does not increase and stays above $1$.
2. $c = (r^2 - 1)^2 \ge 1$, and $V \le c$ means $r^2 \le 1 + \sqrt c$, a closed disk. It is compact and positively invariant, since $\dot V \le 0$. $E$ is the unit circle together with the segment of the $x_1$ axis in the disk. On the axis only the origin is an orbit, so $M$ is the circle together with the origin.
3. The distance from the solution to $M$ tends to $0$, and the solution stays at the distance at least $1$ from the origin. So its distance to the circle tends to $0$.
:::

::: solution exr:lyap-source
1. The eigenvalues of $-A$ have negative real parts, so $(-A)^{\mathsf T} P + P(-A) = -I$ has a positive definite solution $P$. This is $A^{\mathsf T} P + PA = I$.
2. With $\mathbf{f}(\mathbf{x}) = A\mathbf{y} + \mathbf{g}(\mathbf{x})$, $\dot V = \lVert \mathbf{y} \rVert^2 + 2 \mathbf{y}^{\mathsf T} P \mathbf{g} \ge \big( 1 - 2 \lVert P \rVert \omega(r) \big) \lVert \mathbf{y} \rVert^2$. Choose $\rho$ with $\omega(\rho) < 1/(4 \lVert P \rVert)$.
3. $V(\mathbf{p}) = 0$, $V > 0$ elsewhere, and $\dot V > 0$ on $B_\rho$ except at $\mathbf{p}$. Take $G = B_\rho$ without $\mathbf{p}$. Condition 3 holds, since the only boundary point of $G$ in $B_\rho$ is $\mathbf{p}$.
4. $A = \begin{pmatrix} 0 & 1 \\ -1 & 1 \end{pmatrix}$ has the eigenvalues $\frac12 (1 \pm i\sqrt3)$, so the origin is unstable.
:::

::: solution exr:lyap-compute
1. $A = \begin{pmatrix} 0 & -1 \\ 1 & -1 \end{pmatrix}$, with the eigenvalues $\frac12 (-1 \pm i\sqrt3)$, and $P = \begin{pmatrix} 3/2 & -1/2 \\ -1/2 & 1 \end{pmatrix}$.
2. `LargestLevel` gives $c \approx 2.30$. The ellipse has the area $\pi c / \sqrt{\det P} = \pi c / \sqrt{5/4} \approx 6.46$.
3. About $37.5\%$ of the grid points are attracted, an area of about $13.5$.
4. The attracted points fill a rounded region about the origin, about twice as large as the ellipse. Its edge is a closed curve, the periodic orbit of the van der Pol equation run backwards in time. Chapter 12 studies such orbits.
:::

::: solution exr:lyap-lean
By the chain rule, $V' = 2 x x' + 2 y y' = -2x^2 - 2y^2$. In Lean, `HasDerivAt.pow` and `HasDerivAt.add` give the derivative, and `ring` matches the form. The function $V$ has a derivative that is not positive, so it is antitone by `antitone_of_hasDerivAt_nonpos`, and after `show` states the sign condition, `nlinarith` checks it. The file was checked against Mathlib.

```lean
theorem lyap_deriv (x y : ℝ → ℝ) (t : ℝ)
    (hx : HasDerivAt x (-x t) t) (hy : HasDerivAt y (-y t) t) :
    HasDerivAt (fun t => x t ^ 2 + y t ^ 2) (-2 * (x t ^ 2 + y t ^ 2)) t := by
  have h := (hx.pow 2).add (hy.pow 2)
  convert h using 1
  push_cast
  ring

theorem lyap_antitone (x y : ℝ → ℝ)
    (hx : ∀ t, HasDerivAt x (-x t) t) (hy : ∀ t, HasDerivAt y (-y t) t) :
    Antitone (fun t => x t ^ 2 + y t ^ 2) := by
  apply antitone_of_hasDerivAt_nonpos (fun t => lyap_deriv x y t (hx t) (hy t))
  intro t
  show -2 * (x t ^ 2 + y t ^ 2) ≤ 0
  nlinarith [sq_nonneg (x t), sq_nonneg (y t)]
```
:::

::: solution exr:lyap-basin-exact
1. $u' = -x_1' / x_1^2 = (x_1 - x_1^2 x_2) / x_1^2 = u - x_2$, and $x_2 = \xi_2 e^{-t}$. The function $C e^t + \frac12 \xi_2 e^{-t}$ solves this linear equation, and $u(0) = 1/\xi_1$ fixes $C$.
2. Let $\xi_1 \xi_2 < 2$. Then $C = (2 - \xi_1 \xi_2) / (2 \xi_1) \ne 0$. A zero of $u$ needs $e^{2t} = -\xi_2 / (2C) = \xi_1 \xi_2 / (\xi_1 \xi_2 - 2)$. For $0 \le \xi_1 \xi_2 < 2$ the right side is not positive, and for $\xi_1 \xi_2 < 0$ it lies in $(0, 1)$, which gives $t < 0$. So $u$ has no zero for $t \ge 0$, and $|u| \ge |C| e^t - \frac12 |\xi_2| \to \infty$. Hence $x_1 = 1/u \to 0$. For $\xi_1 = 0$, $x_1 = 0$ for all $t$.
3. Now $C$ and $\xi_1$ have opposite signs, and $\frac12 \xi_2$ has the sign of $\xi_1$. So $u$ has a zero where $e^{2t} = -\xi_2 / (2C) = \xi_1 \xi_2 / (\xi_1 \xi_2 - 2)$, and $x_1 = 1/u$ tends to $\pm\infty$ there.
4. $C = 0$, so $x_1 = \xi_1 e^t$ and $x_2 = \xi_2 e^{-t}$, with $x_1 x_2 = 2$ for all $t$. Each branch of the hyperbola is one orbit, on which $x_1 \to \pm\infty$.
5. Parts 2 to 4 give $\mathcal{A}(\mathbf{0}) = \{ x_1 x_2 < 2 \}$. On $\Omega_{c^*}$, $x_1^2 + x_2^2 \le c^*$, so $|x_1 x_2| \le \frac12 c^* = 8/(3\sqrt3) \approx 1.54 < 2$.
:::

::: solution exr:lyap-sylvester
1. With $P = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$, $L(P) = \begin{pmatrix} -2b & a - c \\ a - c & 2b \end{pmatrix}$. This is $0$ exactly when $b = 0$ and $a = c$. It equals $-I$ only if $-2b = -1$ and $2b = -1$, which is impossible.
2. $A^{\mathsf T} \mathbf{u} \mathbf{w}^{\mathsf T} = \lambda \mathbf{u} \mathbf{w}^{\mathsf T}$, and $\mathbf{u} \mathbf{w}^{\mathsf T} A = \mathbf{u} (A^{\mathsf T} \mathbf{w})^{\mathsf T} = \mu \mathbf{u} \mathbf{w}^{\mathsf T}$.
3. $A^{\mathsf T}$ has the same eigenvalues as $A$. If $\lambda + \mu = 0$, then the nonzero matrix $\mathbf{u} \mathbf{w}^{\mathsf T}$ lies in the kernel of $L$, extended to complex matrices. Its real and imaginary parts are real matrices in the kernel, and one of them is not $0$.
4. If $A$ is diagonalizable, so is $A^{\mathsf T}$, with a basis $\mathbf{u}_1, \dots, \mathbf{u}_n$ of eigenvectors. The $n^2$ matrices $\mathbf{u}_i \mathbf{u}_j^{\mathsf T}$ form a basis of the complex $n \times n$ matrices, and by part 2 they are eigenvectors of $L$ with the eigenvalues $\lambda_i + \lambda_j$. When no sum is $0$, $L$ is invertible on the complex matrices, and hence on the real ones.
:::

::: solution exr:lyap-cubic-blowup
1. $(x_1^2 + x_2^2)^2 = x_1^4 + x_2^4 + 2 x_1^2 x_2^2$, and $0 \le 2 x_1^2 x_2^2 \le x_1^4 + x_2^4$. So $\frac12 V^2 \le x_1^4 + x_2^4 \le V^2$, and $\dot V = 2(x_1^4 + x_2^4)$ lies between $V^2$ and $2V^2$.
2. $V > 0$ along the solution, and $\frac{d}{dt} \frac1V = -\dot V / V^2 \le -1$. So $\frac{1}{V(t)} \le \frac{1}{v_0} - t$, which is not positive for $t \ge 1/v_0$.
3. $\frac{d}{dt} \frac1V \ge -2$, so $\frac{1}{V(t)} \ge \frac{1}{v_0} - 2t$, and $V(t) \le v_0 / (1 - 2 v_0 t)$ is bounded on each interval $[0, t_1]$ with $t_1 < 1/(2v_0)$. By @thm:exu-blowup the solution exists there.
4. The right end $T$ of the maximal interval lies in $[1/(2v_0), 1/v_0]$. By @thm:exu-blowup the solution leaves every compact set as $t \to T$, and since $V$ increases, $V \to \infty$.
:::

::: solution exr:lyap-krasovskii
1. $\mathbf{f}(\mathbf{x}) = \int_0^1 D\mathbf{f}(s\mathbf{x}) \mathbf{x} \, ds$ since $\mathbf{f}(\mathbf{0}) = \mathbf{0}$. For each matrix $B$, $\mathbf{x}^{\mathsf T} B \mathbf{x} = \frac12 \mathbf{x}^{\mathsf T} (B + B^{\mathsf T}) \mathbf{x}$, and the hypothesis gives $\mathbf{x}^{\mathsf T} D\mathbf{f}(s\mathbf{x}) \mathbf{x} \le -\frac12 \lVert \mathbf{x} \rVert^2$. By the inequality of Cauchy and Schwarz, $\lVert \mathbf{x} \rVert \lVert \mathbf{f}(\mathbf{x}) \rVert \ge \frac12 \lVert \mathbf{x} \rVert^2$.
2. $\nabla V = 2 D\mathbf{f}^{\mathsf T} \mathbf{f}$, so $\dot V = 2 \mathbf{f}^{\mathsf T} D\mathbf{f} \, \mathbf{f} = \mathbf{f}^{\mathsf T} (D\mathbf{f} + D\mathbf{f}^{\mathsf T}) \mathbf{f} \le -\lVert \mathbf{f} \rVert^2$.
3. By part 1, $V(\mathbf{x}) \ge \frac14 \lVert \mathbf{x} \rVert^2$, so $V$ is positive except at $\mathbf{0}$, and $\{ V \le c \}$ is closed and lies in the ball of radius $2\sqrt c$. By part 2, $\dot V < 0$ except at $\mathbf{0}$. So every $\Omega_c$ lies in the basin, and their union is $\mathbb{R}^n$.
4. $D\mathbf{f} + D\mathbf{f}^{\mathsf T} + I = \begin{pmatrix} -3 - 6 x_1^2 & 2 \\ 2 & -3 - 6 x_2^2 \end{pmatrix}$ has a negative trace and the determinant $(3 + 6x_1^2)(3 + 6x_2^2) - 4 \ge 5$, so it is negative definite.
:::

::: solution exr:lyap-lyapunov-paper
1. Lyapunov studies a given motion of a mechanical system and the perturbed motions that start near it. The variables $x_1, \dots, x_n$ are the deviations of a perturbed motion from the given one, so the given motion is $\mathbf{x} = \mathbf{0}$, our $\mathbf{p}$. The motion is stable if for every bound on the deviations there are bounds on the initial deviations that keep them within it for all later times, which is @def:lyap-stable.
2. His functions $V$ are definite, which is condition 1 of @def:lyap-function. The stability theorem asks that the derivative along the equations of the perturbed motion has the opposite sign or vanishes, which is condition 2. For asymptotic stability he asks that the derivative be definite of the opposite sign, as for a strict Lyapunov function. He allows equations with coefficients that depend on time, so he also asks for bounds on $V$ that hold for all times.
3. His theorem asks for a $V$ whose derivative is definite and which takes values of the sign of the derivative at points arbitrarily near $\mathbf{0}$. This is the simplest case after @thm:lyap-chetaev, with $G$ the set where $V$ has this sign.
4. Take a linear system with constant coefficients whose characteristic roots have negative real parts. He shows that for each given quadratic form $W$ there is a quadratic form $V$ with the derivative $W$, and that $V$ is definite when $W$ is. With $W = -\mathbf{x}^{\mathsf T} Q \mathbf{x}$ and $V = \mathbf{x}^{\mathsf T} P \mathbf{x}$ this is the step from 1 to 2 in @thm:lyap-equation.
:::

::: solution exr:lyap-lasalle-paper
1. In our notation: $V$ is of class $C^1$, a solution $\varphi_t(\boldsymbol{\xi})$ is bounded for $t \ge 0$, and $V$ does not increase along it, because $\dot V \le 0$ on a region that contains it. The conclusion is that the solution tends to the largest invariant set in $\{ \dot V = 0 \}$.
2. $\Omega$ is closed and lies in $K$, so it is compact. Let $\mathbf{q} = \lim \varphi_{s_k}(\boldsymbol{\xi})$ be a point of $\Omega$, and let $t \ge 0$ be in $J(\mathbf{q})$. By @prop:dep-flow-continuous and @thm:exu-flow, $\varphi_t(\mathbf{q}) = \lim \varphi_{t + s_k}(\boldsymbol{\xi}) \in \Omega$. So the solution through $\mathbf{q}$ stays in $K$, it exists for all $t \ge 0$ by @thm:exu-blowup, and $\Omega$ is positively invariant. Since $\dot V \le 0$ on $\Omega \subseteq K$, @thm:lyap-lasalle applies. Its set $M$ lies in the largest invariant subset of $\{ \mathbf{x} \in K : \dot V(\mathbf{x}) = 0 \}$, so the solution tends to that set.
3. Take a bounded region $\{ V < \ell \}$ on which $\dot V \le 0$, around an equilibrium where $V$ has its minimum. Solutions that start in it stay in it, so they are bounded, and if the largest invariant set in $\{ \dot V = 0 \}$ is the equilibrium, they tend to it. So the region lies in the region of attraction. This is @prop:lyap-sublevel without the strict sign of $\dot V$.
4. $\dot E = x_2 (-x_1 + x_1^3 - x_2) + (x_1 - x_1^3) x_2 = -x_2^2 \le 0$. For $c < \frac14$ let $\Omega = \{ |x_1| < 1, E \le c \}$. Where $|x_1| = 1$, $E \ge \frac14$, so $\Omega$ is closed and bounded, and a solution in $\Omega$ cannot reach the lines $|x_1| = 1$. On an orbit in $\{ x_2 = 0 \}$ inside $\Omega$, $x_2' = -x_1 + x_1^3 = 0$, so $x_1 = 0$. Thus $M = \{ \mathbf{0} \}$, and every solution that starts in $\Omega$ tends to $\mathbf{0}$. Each point with $|x_1| < 1$ and $E < \frac14$ lies in such a set.
:::
