---
title: Solutions
---

## Check yourself

::: answer chk:lzn-equilibria
1. The equilibria solve $y = 0$ and $x - x^3 = 0$. They are $(0, 0)$, $(1, 0)$ and $(-1, 0)$.
2. $E' = x_2 x_2' + \sin x_1 \, x_1' = x_2 (-\sin x_1) + \sin x_1 \, x_2 = 0$.
3. $I' = \beta I (S - \rho)$ with $\rho = 0.2 / 0.5 = 0.4$. So $I$ grows while $S > 0.4$.
:::

::: answer chk:lzn-linearization
1. The Jacobian matrix of $(\sin x + y, x y - y)$ is $\begin{pmatrix} \cos x & 1 \\ y & x - 1 \end{pmatrix}$, which is $\begin{pmatrix} 1 & 1 \\ 0 & -1 \end{pmatrix}$ at the origin. The linearization is $y_1' = y_1 + y_2$, $y_2' = -y_2$, a saddle.
2. At $(0, 0)$ the matrix is $\begin{pmatrix} 0 & 1 \\ -1 & -3 \end{pmatrix}$, with $T = -3$, $D = 1$ and $T^2 - 4D = 5 > 0$. It is a stable node.
3. $A = \operatorname{diag}(-1, 1)$, so $D\varphi_t(\mathbf{0}) = e^{tA} = \operatorname{diag}(e^{-t}, e^t)$.
:::

::: answer chk:lzn-attracting
1. Yes. The Jacobian matrix at the origin is $\operatorname{diag}(-1, -2)$, so $\alpha = -1$, and the theorem gives every rate $\mu < 1$.
2. $e^{tA}(0, 1) = (4t e^{-t}, e^{-t})$, with the squared length $g(t) = (16 t^2 + 1) e^{-2t}$. From $g'(t) = -2 e^{-2t} (16 t^2 - 16 t + 1)$ the maximum for $t \ge 0$ is at $t = \frac12 + \frac{\sqrt3}{4} \approx 0.933$, where the length is $1.520$.
3. The Jacobian matrix at $(1, 1)$ is $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, with the eigenvalues $\pm i$. Their real parts are $0$, not negative.
:::

::: answer chk:lzn-hartman-grobman
1. At $(2k\pi, 0)$ the eigenvalues are $\pm i$, so these are not hyperbolic. At $((2k + 1)\pi, 0)$ they are $\pm 1$, and these saddles are hyperbolic.
2. Yes for the first pair: the proof of @prop:lzn-one-dimension works for $f(x) = -x^3$, since $T(x) = \frac{1}{2x^2} - \frac{1}{2\delta^2}$ still tends to $\infty$ as $x \to 0$. No for the second pair: a conjugacy maps solutions that tend to the equilibrium to solutions that tend to it, and for $x' = x$ there are none besides $0$.
3. The eigenvalues are $3$, with the eigenvector $(1, 1)$, and $-1$, with $(1, -1)$. So $E^u$ is the line through $(1, 1)$ and $E^s$ the line through $(1, -1)$.
:::

::: answer chk:lzn-stable-manifold
1. Every solution tends to $\mathbf{0}$, so $W^s(\mathbf{0}) = \mathbb{R}^2$. Every solution other than $\mathbf{0}$ is unbounded as $t \to -\infty$, so $W^u(\mathbf{0}) = \{ \mathbf{0} \}$.
2. By the solution formula of @sec:lzn-hartman-grobman, exactly those with $y_0 = -x_0^2/3$.
3. The stable manifold of $\mathbf{f}$ is the unstable manifold of $-\mathbf{f}$. In forward time for $\mathbf{f}$ the solutions near the stable manifold move away from it, so a small error grows. In forward time for $-\mathbf{f}$ they move toward it, so the error stays small.
:::

::: answer chk:lzn-nonhyperbolic
1. Yes. $V' = 2x(-y - x^3) + 2y(x - y^3) = -2(x^4 + y^4) \le -(x^2 + y^2)^2$, so $V' \le -V^2$ and $V(t) \le V_0 / (1 + V_0 t) \to 0$. The linearization is a center, which does not decide.
2. At $t = 1/(2 \varepsilon r_0^2) = \frac12$.
3. For example $x' = -x^3$, $y' = -y$.
:::

::: answer chk:lzn-bifurcations
1. For $r < 0$ there are the two equilibria $(\pm\sqrt{-r}, 0)$, with the Jacobian matrices $\operatorname{diag}(\pm 2\sqrt{-r}, -1)$: $(\sqrt{-r}, 0)$ is a saddle and $(-\sqrt{-r}, 0)$ a stable node. For $r = 0$ there is one, $\mathbf{0}$, which is not hyperbolic. For $r > 0$ there are none.
2. The radius is $\sqrt{0.25} = 0.5$ and the period is $2\pi$, since $\theta' = 1$.
3. The equilibrium stays hyperbolic, and by @thm:lzn-hartman-grobman the flow near it is conjugate to a linear stable focus. A periodic orbit near the equilibrium would be mapped to a periodic orbit of the linear focus, and there is none.
:::

## Exercises

::: solution exr:lzn-jacobians
1. The equilibria are $(0, 0)$ and $(\pm 1, 0)$, and the Jacobian matrix is $\begin{pmatrix} 0 & 1 \\ 1 - 3x^2 & 0 \end{pmatrix}$. At $(0, 0)$ it has the eigenvalues $\pm 1$, a saddle. At $(\pm 1, 0)$ it is $\begin{pmatrix} 0 & 1 \\ -2 & 0 \end{pmatrix}$, with the eigenvalues $\pm i\sqrt2$, a center.
2. If $x = 0$, then $y = 0$. If $x \ne 0$, then $y = 2 - x$ and $y(x - 1) = 0$, which gives $(2, 0)$ and $(1, 1)$. The Jacobian matrix is $\begin{pmatrix} 2 - 2x - y & -x \\ y & x - 1 \end{pmatrix}$. At $(0, 0)$ it is $\operatorname{diag}(2, -1)$, a saddle. At $(2, 0)$ it is $\begin{pmatrix} -2 & -2 \\ 0 & 1 \end{pmatrix}$, with the eigenvalues $-2$ and $1$, a saddle. At $(1, 1)$ it is $\begin{pmatrix} -1 & -1 \\ 1 & 0 \end{pmatrix}$, with the eigenvalues $(-1 \pm i\sqrt3)/2$, a stable focus.
3. The equilibria have $y = x$ and $x = x^2$, so they are $(0, 0)$ and $(1, 1)$. The Jacobian matrix is $\begin{pmatrix} -2x & 1 \\ 1 & -1 \end{pmatrix}$. At $(0, 0)$ it has $D = -1$ and the eigenvalues $(-1 \pm \sqrt5)/2$, a saddle. At $(1, 1)$ it has $T = -3$, $D = 1$ and the eigenvalues $(-3 \pm \sqrt5)/2$, a stable node.
:::

::: solution exr:lzn-damped-pendulum
The Jacobian matrix at $(k\pi, 0)$ is $\begin{pmatrix} 0 & 1 \\ -\cos k\pi & -c \end{pmatrix}$. For odd $k$ it is $\begin{pmatrix} 0 & 1 \\ 1 & -c \end{pmatrix}$ with $D = -1$, a saddle for every $c \ge 0$, so hyperbolic. For even $k$ it is $\begin{pmatrix} 0 & 1 \\ -1 & -c \end{pmatrix}$ with $T = -c$, $D = 1$ and $T^2 - 4D = c^2 - 4$. For $c = 0$ it is a center, not hyperbolic. For $0 < c < 2$ it is a stable focus, for $c = 2$ a stable degenerate node with the double eigenvalue $-1$, and for $c > 2$ a stable node; these are hyperbolic.
:::

::: solution exr:lzn-hyperbolic
1. The Jacobian matrix at $\mathbf{0}$ is $\operatorname{diag}(-1, -2)$. It is hyperbolic, and the origin is conjugate to a stable node; it attracts all nearby solutions.
2. The matrix is $\begin{pmatrix} 0 & 1 \\ 0 & -1 \end{pmatrix}$, with the eigenvalues $0$ and $-1$. Not hyperbolic.
3. The matrix at $(1, 1)$ is $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, with the eigenvalues $\pm i$. Not hyperbolic.
4. The matrix is $\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$, with $D = -1$, so a saddle with the eigenvalues $(1 \pm \sqrt5)/2$. Hyperbolic: near $\mathbf{0}$ the flow is conjugate to a linear saddle, and @thm:lzn-stable-manifold gives a stable and an unstable curve through $\mathbf{0}$.
:::

::: solution exr:lzn-lotka-volterra
1. The equilibria are $(0, 0)$ and $(c/d, a/b)$. The Jacobian matrix is $\begin{pmatrix} a - b y & -b x \\ d y & -c + d x \end{pmatrix}$, which is $\operatorname{diag}(a, -c)$ at $(0, 0)$, a saddle, and $\begin{pmatrix} 0 & -bc/d \\ ad/b & 0 \end{pmatrix}$ at $(c/d, a/b)$.
2. The second matrix has the trace $0$ and the determinant $ac > 0$, so the eigenvalues $\pm i\sqrt{ac}$.
3. $H' = \big( d - \frac{c}{x} \big) x (a - by) + \big( b - \frac{a}{y} \big) y (-c + dx) = (dx - c)(a - by) + (by - a)(dx - c) = 0$.
:::

::: solution exr:lzn-competition-rates
1. The Jacobian matrix is $\begin{pmatrix} 1 - 2x - ay & -ax \\ -by & 1 - bx - 2y \end{pmatrix}$. At $(0, 0)$ it is the identity, an unstable node. At $(1, 0)$ it is $\begin{pmatrix} -1 & -a \\ 0 & 1 - b \end{pmatrix}$, a stable node for $b > 1$ and a saddle for $b < 1$. At $(0, 1)$ it is $\begin{pmatrix} 1 - a & 0 \\ -b & -1 \end{pmatrix}$, a stable node for $a > 1$ and a saddle for $a < 1$.
2. An interior equilibrium solves $x + ay = 1$, $bx + y = 1$, so $x^* = (1 - a)/(1 - ab)$ and $y^* = (1 - b)/(1 - ab)$. Both are positive exactly when $1 - a$ and $1 - b$ have the sign of $1 - ab$.
3. With $1 - x^* - a y^* = 0$ and $1 - b x^* - y^* = 0$ the matrix is $\begin{pmatrix} -x^* & -a x^* \\ -b y^* & -y^* \end{pmatrix}$, with the trace $-(x^* + y^*)$ and the determinant $x^* y^* (1 - ab)$.
4. For $a = b = \frac12$, $(x^*, y^*) = (\frac23, \frac23)$ with $T = -\frac43$ and $D = \frac13$, and $T^2 - 4D = \frac49 > 0$: a stable node, so the species can live together. For $a = b = 2$, $(x^*, y^*) = (\frac13, \frac13)$ with $D = -\frac13$: a saddle. Then $(1, 0)$ and $(0, 1)$ are stable nodes, and one species dies out, as in @fig:lzn-competition.
:::

::: solution exr:lzn-sir-threshold
1. As in @ex:lzn-sir, $I + S - \rho \ln S = C$ with $C = I_0 + S_0 - \rho \ln S_0$. Since $S$ decreases and $I' = \beta I (S - \rho)$, $I$ is largest where $S = \rho$, so $I_{\max} = C - \rho + \rho \ln \rho$.
2. $S$ decreases and is positive, so it has a limit $S_\infty \ge 0$. $R = 1 - S - I$ increases and is bounded, so $I$ has a limit too, and $R' = \gamma I$ is integrable, so $I(t) \to 0$. If $S_\infty$ were $0$, then $-\rho \ln S \to \infty$ would contradict $I + S - \rho \ln S = C$ with $I \ge 0$. So $S_\infty > 0$, and the first integral gives $S_\infty - \rho \ln S_\infty = C$.
3. Here $\rho = 0.4$ and $C = 1 - 0.4 \ln 0.99 = 1.00402$. Then $I_{\max} = C - 0.4 + 0.4 \ln 0.4 = 0.2375$. Newton's method on $s - 0.4 \ln s - C$ from $s = 0.05$ gives $S_\infty = 0.1059$.
:::

::: solution exr:lzn-stable-manifold
1. $x = x_0 e^t$, and $y' = -y + x_0^2 e^{2t}$ gives $y = \big( y_0 - \frac{x_0^2}{3} \big) e^{-t} + \frac{x_0^2}{3} e^{2t}$.
2. The solution tends to $\mathbf{0}$ as $t \to \infty$ exactly when $x_0 = 0$: the stable set is the $y$-axis. It tends to $\mathbf{0}$ as $t \to -\infty$ exactly when $y_0 = x_0^2/3$: the unstable set is the parabola $y = x^2/3$. The eigenvector lines of $\operatorname{diag}(1, -1)$ are the axes. The $y$-axis is $E^s$ itself, and the parabola is tangent to the $x$-axis $E^u$ at $\mathbf{0}$.
3. With $v = y + c x^2$, $v' = -y + x^2 + 2c x^2$, which is $-v = -y - c x^2$ for $c = -\frac13$. So $\mathbf{h}(x, y) = (x, y - x^2/3)$.
:::

::: solution exr:lzn-hopf-polar
1. $w = r^{-2}$ satisfies $w' = -2 r^{-3} r' = -2\mu w + 2$, so $w = \frac1\mu + \big( r_0^{-2} - \frac1\mu \big) e^{-2\mu t}$ and
$$ r(t)^2 = \frac{\mu}{1 + (\mu / r_0^2 - 1) e^{-2\mu t}} \to \mu . $$
2. The circle $r = \sqrt{-\mu}$ is a periodic orbit. With $r' = r(\mu + r^2)$, $r$ decreases for $r < \sqrt{-\mu}$ and increases for $r > \sqrt{-\mu}$. Inside, $r \to 0$ by @thm:foe-phase-line. Outside, $w = r^{-2}$ satisfies $w' = -2\mu w - 2$, which reaches $0$ in finite time, so $r$ blows up.
3. For $\mu > 0$, $r' > 0$ for all $r > 0$, and every solution other than $\mathbf{0}$ blows up in finite time. There is no periodic orbit near $\mathbf{0}$, and the nearby solutions leave.
:::

::: solution exr:lzn-saddle-node
1. $y = y_0 e^{-t}$, and $x = x_0 / (1 + x_0 t)$.
2. For $x_0 \ge 0$ the solution exists for all $t \ge 0$ and tends to $\mathbf{0}$. For $x_0 < 0$ it reaches $-\infty$ at $t = 1/|x_0|$. So the stable set is the closed half-plane $x \ge 0$, and the points $(x_0, 0)$ with small $x_0 < 0$ have unbounded solutions.
3. All orbits approach the $x$-axis. On the right they move to $\mathbf{0}$, on the left away from it. For $r > 0$ the node $(\sqrt r, 0)$ attracts from the right and the saddle $(-\sqrt r, 0)$ separates; for $r < 0$ every solution moves to the left.
:::

::: solution exr:lzn-flow-derivative
From $\varphi_t(x_0, y_0) = \big( x_0 e^{-t}, (y_0 + \frac{x_0^2}{3}) e^t - \frac{x_0^2}{3} e^{-2t} \big)$,
$$ D\varphi_t(x_0, y_0) = \begin{pmatrix} e^{-t} & 0 \\ \frac{2x_0}{3} (e^t - e^{-2t}) & e^t \end{pmatrix} . $$
At $x_0 = 0$ it is $\operatorname{diag}(e^{-t}, e^t) = e^{tA}$. At $(1, 0)$ the solution has $x(t) = e^{-t}$, and $D\mathbf{f}(\varphi_t(1, 0)) = \begin{pmatrix} -1 & 0 \\ 2e^{-t} & 1 \end{pmatrix}$. The diagonal entries of $X$ solve $X_{11}' = -X_{11}$ and $X_{22}' = X_{22}$. The entry $c(t) = \frac23 (e^t - e^{-2t})$ must solve $c' = 2e^{-t} X_{11} + c = 2e^{-2t} + c$: indeed $c' = \frac23 e^t + \frac43 e^{-2t} = 2e^{-2t} + c$, and $c(0) = 0$.
:::

::: solution exr:lzn-compute
1. The Jacobian matrix is $\begin{pmatrix} 0 & 1 \\ 1 & -0.1 \end{pmatrix}$, with the eigenvalues $\lambda_{u,s} = (-0.1 \pm \sqrt{4.01})/2$, that is $\lambda_u = 0.951249$ and $\lambda_s = -1.051249$. The eigenvectors $(1, \lambda)$ normalized are $\mathbf{v}_u = (0.72455, 0.68923)$ and $\mathbf{v}_s = (0.68923, -0.72455)$.
2. With $\varepsilon = 10^{-6}$ and $h = 0.001$ the branch reaches its first largest $x = 1.3688$, where $H = -0.0592$, then turns back to a smallest $x = 0.4730$, and spirals into the sink $(1, 0)$. The value of $H$ decreases along it, since $H' = -0.1 y^2$.
3. The branch crosses $y = 0$ at $x = -1.4631$, then at $x = 1.5784$, then at $x = -1.7007$. In backward time it spirals outward around both sinks.
4. For $\delta = 0$ the computed branch returns to the saddle, and its largest $x$ agrees with $\sqrt2 = 1.41421$. The tests of the package check this to within $10^{-4}$, and $H = 0$ along the branch to within $10^{-9}$.
:::

::: solution exr:lzn-lean
The first theorem builds the derivative from the pieces: `hasFDerivAt_snd` for the first component, and the chain rule `HasDerivAt.comp_hasFDerivAt` with `Real.hasDerivAt_sin` and `hasFDerivAt_fst` for the second, where $\cos 0 = 1$ removes the factor. `HasFDerivAt.prodMk` puts the two components together. The second theorem evaluates `fderiv` with `HasFDerivAt.fderiv` and `simp`. The file was checked against Mathlib.

```lean
open ContinuousLinearMap

/-- The pendulum field (x1, x2) ↦ (x2, -sin x1) has at the origin the derivative
(y1, y2) ↦ (y2, -y1), the linear field with matrix [[0, 1], [-1, 0]]. -/
theorem pendulum_hasFDerivAt :
    HasFDerivAt (fun p : ℝ × ℝ => (p.2, -Real.sin p.1))
      ((snd ℝ ℝ ℝ).prod (-(fst ℝ ℝ ℝ))) ((0 : ℝ), (0 : ℝ)) := by
  have h1 : HasFDerivAt (fun p : ℝ × ℝ => Real.sin p.1)
      (Real.cos ((0 : ℝ), (0 : ℝ)).1 • fst ℝ ℝ ℝ) ((0 : ℝ), (0 : ℝ)) :=
    (Real.hasDerivAt_sin _).comp_hasFDerivAt _ hasFDerivAt_fst
  simp only [Real.cos_zero, one_smul] at h1
  exact HasFDerivAt.prodMk hasFDerivAt_snd h1.neg

theorem pendulum_jacobian (y : ℝ × ℝ) :
    fderiv ℝ (fun p : ℝ × ℝ => (p.2, -Real.sin p.1)) ((0 : ℝ), (0 : ℝ)) y = (y.2, -y.1) := by
  rw [pendulum_hasFDerivAt.fderiv]
  simp
```
:::

::: solution exr:lzn-quadratic-form
1. By @lem:lzn-adapted with $\varepsilon = -\alpha/2$ and the equivalence of norms, $|e^{tA}| \le C e^{\alpha t / 2}$, and the same holds for $e^{tA^\mathsf{T}} = (e^{tA})^\mathsf{T}$. So the integrand is bounded by $C^2 e^{\alpha t}$, and the integral converges. $P$ is symmetric, and $\mathbf{y}^\mathsf{T} P \mathbf{y} = \int_0^\infty |e^{tA}\mathbf{y}|^2 \, dt > 0$ for $\mathbf{y} \ne \mathbf{0}$. Finally
$$ A^\mathsf{T} P + P A = \int_0^\infty \frac{d}{dt} \big( e^{tA^\mathsf{T}} e^{tA} \big) dt = \Big[ e^{tA^\mathsf{T}} e^{tA} \Big]_0^\infty = -I . $$
2. $\frac{d}{dt} V = \mathbf{y}^\mathsf{T}(A^\mathsf{T} P + PA)\mathbf{y} + 2 \mathbf{y}^\mathsf{T} P \mathbf{r}(\mathbf{y}) \le -|\mathbf{y}|^2 + 2 \lVert P \rVert \, |\mathbf{y}| \, |\mathbf{r}(\mathbf{y})|$, which is at most $-\frac12 |\mathbf{y}|^2$ where $|\mathbf{r}(\mathbf{y})| \le |\mathbf{y}| / (4 \lVert P \rVert)$. With $p_1 |\mathbf{y}|^2 \le V \le p_2 |\mathbf{y}|^2$, where $p_1, p_2 > 0$ are the extreme eigenvalues of $P$, this gives $V' \le -V/(2p_2)$, so $V(t) \le e^{-t/(2p_2)} V(0)$ while the solution stays in the region. The first-exit argument of @thm:lzn-attracting applies to a level set of $V$ inside the region and gives the theorem with $\mu = 1/(4 p_2)$ and $C = \sqrt{p_2/p_1}$.
3. With $P = \begin{pmatrix} a & b \\ b & c \end{pmatrix}$, $A^\mathsf{T} P + PA = \begin{pmatrix} -2a & 4a - 2b \\ 4a - 2b & 8b - 2c \end{pmatrix} = -I$ gives $a = \frac12$, $b = 1$, $c = \frac92$. Its determinant is $\frac54 > 0$.
:::

::: solution exr:lzn-unstable-not-stable
Let $E_+$ be the sum of the generalized eigenspaces of the eigenvalues with positive real part and $E_-$ that of the others, real subspaces invariant under $A$ with $\mathbb{R}^n = E_+ \oplus E_-$ (@thm:jor-decomposition). Let $\beta > 0$ be the least positive real part. By @lem:lzn-adapted, applied to $-A$ on $E_+$ and to $A$ on $E_-$, there are inner products with $(A\mathbf{u}, \mathbf{u})_* \ge \frac34 \beta |\mathbf{u}|_*^2$ on $E_+$ and $(A\mathbf{v}, \mathbf{v})_* \le \frac14 \beta |\mathbf{v}|_*^2$ on $E_-$. Use $|\mathbf{u} + \mathbf{v}|_*^2 = |\mathbf{u}|_*^2 + |\mathbf{v}|_*^2$ on $\mathbb{R}^n$. Write $\mathbf{y} = \mathbf{x} - \mathbf{p} = \mathbf{u} + \mathbf{v}$ and choose $\delta$ such that the components of $\mathbf{r}(\mathbf{y})$ have $|\cdot|_* \le \frac{\beta}{8} |\mathbf{y}|_*$ for $|\mathbf{y}|_* \le \delta$. For $V = |\mathbf{u}|_*^2 - |\mathbf{v}|_*^2$,
$$ V' \ge \tfrac32 \beta |\mathbf{u}|_*^2 - \tfrac12 \beta |\mathbf{v}|_*^2 - \tfrac{\beta}{2} |\mathbf{y}|_*^2 = \beta |\mathbf{u}|_*^2 - \beta |\mathbf{v}|_*^2 = \beta V $$
while $|\mathbf{y}|_* \le \delta$. Take a start $\mathbf{y}_0 \in E_+$, arbitrarily small. Then $V > 0$ at the start, and $V(t) \ge e^{\beta t} V(0)$ as long as $|\mathbf{y}|_* \le \delta$. Since $V \le |\mathbf{y}|_*^2 \le \delta^2$ there, the solution must leave the set $|\mathbf{y}|_* \le \delta$.
:::

::: solution exr:lzn-sinks-conjugate
1. $B = -I + 4J$ with $J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, and $-I$ commutes with $J$. So $e^{tB} = e^{-t} e^{4tJ} = e^{-t} R(4t)$.
2. $|\mathbf{h}(\mathbf{y})| = |\mathbf{y}|$, so $\mathbf{h}$ is continuous at $\mathbf{0}$, and it is continuous elsewhere. Its inverse is $\mathbf{z} \mapsto R(4 \ln |\mathbf{z}|)\mathbf{z}$, also continuous. And $\mathbf{h}(e^{-t}\mathbf{y}) = R(-4\ln|\mathbf{y}| + 4t) e^{-t} \mathbf{y} = e^{-t} R(4t) \mathbf{h}(\mathbf{y})$.
3. If $\mathbf{h}$ were differentiable at $\mathbf{0}$, then $\mathbf{h}(s\mathbf{e}_1)/s$ would converge as $s \to 0^+$. But $\mathbf{h}(s\mathbf{e}_1)/s = R(-4 \ln s)\mathbf{e}_1$ turns around the unit circle infinitely often.
:::

::: solution exr:lzn-unstable-manifold
1. $y = y_0 e^t$ and $x = \big( x_0 - \frac{y_0^2}{3} \big) e^{-t} + \frac{y_0^2}{3} e^{2t}$. As $t \to -\infty$ the solution tends to $\mathbf{0}$ exactly when $x_0 = y_0^2/3$: the unstable set is $x = y^2/3$. As $t \to \infty$ it tends to $\mathbf{0}$ exactly when $y_0 = 0$: the stable set is the $x$-axis.
2. Reversing time gives $x' = x - y^2$, $y' = -y$, and the new names $X = y$, $Y = x$ give $X' = -X$, $Y' = Y - X^2$. This is @eq:lzn-planar-saddle with $\lambda = \mu = 1$, $g = 0$ and $h = -X^2$. The function $h$ is not globally Lipschitz, so the proposition needs the cut-off $h \circ \boldsymbol{\pi}$ on a square $|\mathbf{z}| \le r$ with $4r \le \frac14$, where the Lipschitz constant of $h$ is $2r$. The formula for $\psi$ gives $\psi(\xi) = \int_0^\infty e^{-s} \xi^2 e^{-2s} \, ds = \xi^2/3$.
3. $\mathbf{h}(x, y) = (x - y^2/3, y)$: with $u = x - y^2/3$, $u' = -x + y^2 - \frac23 y^2 = -u$.
:::

::: solution exr:lzn-hartman-paper
1. The lemma asks that $A$ be invertible without eigenvalues of modulus $1$, and that $\mathbf{F}$ be bounded, continuous and Lipschitz with a small constant. If $\lambda$ is an eigenvalue of $A$, then $e^\lambda$ is an eigenvalue of $e^A$ (@thm:jor-decomposition puts $A$ in triangular blocks), with $|e^\lambda| = e^{\operatorname{Re} \lambda} \ne 1$ when $\operatorname{Re}\lambda \ne 0$.
2. Replace $\mathbf{r}$ by $\mathbf{r} \circ \boldsymbol{\pi}$ with the radial projection onto a small ball. The new field is globally Lipschitz with a constant close to that of $A$, and its time-$1$ map is $e^A \mathbf{x} + \mathbf{F}(\mathbf{x})$, where $\mathbf{F}(\mathbf{x}) = \int_0^1 e^{(1 - s)A} \mathbf{r}(\boldsymbol{\pi}(\varphi_s(\mathbf{x}))) \, ds$ by variation of constants. $\mathbf{F}$ is bounded, and its Lipschitz constant is small when the ball is small, by @thm:cmap-dependence.
3. $\mathbf{H}(\varphi_t(\mathbf{x})) = \int_0^1 e^{-sA} \mathbf{h}(\varphi_{s + t}(\mathbf{x})) \, ds = e^{tA} \int_t^{t + 1} \mathbf{g}(u) \, du$ with $\mathbf{g}(u) = e^{-uA} \mathbf{h}(\varphi_u(\mathbf{x}))$. Since $\mathbf{h}(\varphi_{u + 1}(\mathbf{x})) = e^A \mathbf{h}(\varphi_u(\mathbf{x}))$, $\mathbf{g}$ has the period $1$, and the integral over $[t, t + 1]$ equals the integral over $[0, 1]$, which is $\mathbf{H}(\mathbf{x})$. If $\mathbf{h} = I + \mathbf{u}$ with a bounded $\mathbf{u}$, then $\mathbf{H} = I + \mathbf{U}$ with $\mathbf{U}(\mathbf{x}) = \int_0^1 e^{-sA} \big( \varphi_s(\mathbf{x}) - e^{sA}\mathbf{x} + \mathbf{u}(\varphi_s(\mathbf{x})) \big) ds$, which is bounded since $\varphi_s(\mathbf{x}) - e^{sA}\mathbf{x}$ is bounded for $0 \le s \le 1$ by variation of constants. $\mathbf{H}$ conjugates the time-$1$ maps as well, so $\mathbf{H} = \mathbf{h}$ by uniqueness.
4. No. A conjugacy $\mathbf{h}$ that is differentiable at $\mathbf{0}$ with an invertible derivative $M$ would give $M e^{-t} = e^{tB} M$ after differentiation of $\mathbf{h}(e^{-t}\mathbf{y}) = e^{tB}\mathbf{h}(\mathbf{y})$ at $\mathbf{y} = \mathbf{0}$. Then $e^{tB} = e^{-t} I$, which is false. So the eigenvalues of the linearization are invariants of smooth conjugacy, and only topological conjugacy can identify a node with a focus.
:::

::: solution exr:lzn-kermack-paper
1. With constant rates their equations are $\frac{dx}{dt} = -\kappa x y$, $\frac{dy}{dt} = \kappa x y - l y$ and $\frac{dz}{dt} = l y$. These are @eq:lzn-sir for numbers instead of fractions, with $\beta = \kappa$ times the population and $\gamma = l$. The threshold density is $l / \kappa$, which corresponds to $\rho = \gamma/\beta$.
2. For $I_0 \to 0$ the equation is $S_\infty - \rho \ln S_\infty = S_0 - \rho \ln S_0$. Write $S = \rho(1 + u)$. Then $S - \rho \ln S = \rho \big( 1 + u - \ln(1 + u) \big) - \rho \ln \rho = \rho \big( 1 + \frac{u^2}{2} - \frac{u^3}{3} + \dots \big) - \rho\ln\rho$. To second order this is even in $u$, so $u_\infty \approx -u_0$, that is $S_\infty \approx \rho - n$ for $S_0 = \rho + n$ with small $n$.
3. $\int_0^\infty 890 \operatorname{sech}^2(0.2 t - 3.4) \, dt = \frac{890}{0.2} \big[ \tanh(0.2t - 3.4) \big]_0^\infty = 4450 (1 + \tanh 3.4) \approx 8890$.
:::
