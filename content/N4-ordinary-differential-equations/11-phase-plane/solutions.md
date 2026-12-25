---
title: Solutions
---

## Check yourself

::: answer chk:phpl-portraits
1. The equilibria have $y = 0$ and $x(x - 1) = 0$, so they are $(0, 0)$ and $(1, 0)$. The Jacobian matrix is $\begin{pmatrix} 0 & 1 \\ -1 + 2x & 0 \end{pmatrix}$. At $(1, 0)$ the eigenvalues are $\pm 1$, a saddle. At $(0, 0)$ they are $\pm i$. The system is conservative with $V = \frac12 x^2 - \frac13 x^3$ and $V''(0) = 1 > 0$, so $(0, 0)$ is a center by @cor:phpl-minimum.
2. No. If the solution passes the point $\mathbf{p}$ at two times, it is periodic, and after the second passage it repeats the arc it ran after the first. So near $\mathbf{p}$ the orbit is one arc with the tangent $\mathbf{f}(\mathbf{p})$, not two crossing arcs. A figure eight is possible only through an equilibrium, and then it consists of three orbits, as in @fig:phpl-potential.
3. $\mathbf{f}(\frac12, 1) = (1, \frac12 - \frac18 - \frac14) = (1, \frac18)$, to the right and slightly up.
:::

::: answer chk:phpl-nullclines
1. The nullcline of $x'$ is the parabola $y = x^2$ and that of $y'$ is the line $x = 2$. They meet at $(2, 4)$, the only equilibrium.
2. Above both lines $x + 2y > 3$ and $x + y > 2$, so $x' < 0$ and $y' < 0$: the field points down and to the left.
3. $\mathbf{f}(2, 5) = \mathbf{0}$. If $\mathbf{x}(t) \to \mathbf{p}$, then $\mathbf{x}' = \mathbf{f}(\mathbf{x}) \to \mathbf{f}(\mathbf{p})$, and a derivative with a nonzero limit would make $\mathbf{x}$ unbounded.
:::

::: answer chk:phpl-conservative
1. $V'(x) = x - x^3$, so $V(x) = \frac12 x^2 - \frac14 x^4$. The equilibria are $(0, 0)$ and $(\pm 1, 0)$. Since $V''(x) = 1 - 3x^2$, the point $(0, 0)$ is a center by @cor:phpl-minimum, and $(\pm 1, 0)$ are saddles with the eigenvalues $\pm\sqrt2$ by @thm:phpl-energy.
2. All orbits near a stable focus converge to it, and $E$ is constant along them, so $E$ would equal $E(\mathbf{p})$ on a whole neighbourhood of $\mathbf{p}$. Then $\partial E / \partial y = y$ would vanish on an open set, which is false. The symmetry of @thm:phpl-energy gives a second reason: it would turn the stable focus into an unstable one.
3. $V(x) = 2x^2 + \frac14 x^4$ has $V''(0) = 4$, so the small oscillations have the period $2\pi / \sqrt4 = \pi$.
:::

::: answer chk:phpl-lotka-volterra
1. Here $a = 3$, $b = 1$, $c = 2$ and $d = \frac12$, so $\mathbf{p} = (c/d, a/b) = (4, 3)$. The average of $y$ along each cycle is $3$.
2. At a maximum $x' = 0$, so $y = a/b$. On the cycle $x$ increases while $y < a/b$ and decreases while $y > a/b$, so the maximum is the point of the cycle on the line $y = a/b$ to the right of $\mathbf{p}$.
3. $H(x, y) = \varphi(x) + \psi(y)$ with $\varphi(x) = d x - c \log x \ge \varphi(c/d)$ and $\psi(y) = b y - a \log y \to \infty$ as $y \to 0$. If $y(t) \to 0$, then $H(x(t), y(t)) \to \infty$, but $H$ is constant along the solution.
:::

::: answer chk:phpl-index
1. $\mathbf{f}(\gamma(s)) = (\cos 2\pi s, -\sin 2\pi s)$ has the continuous angle $-2\pi s$, so the index is $-1$.
2. $0$. If the index were not $0$, @cor:phpl-index-disc would give a zero of $\mathbf{f}$ in $D$.
3. At no point of $\gamma$ do $\mathbf{f}$ and $\mathbf{g}$ point in opposite directions, since then $\mathbf{f} \cdot \mathbf{g} < 0$. So part 2 of @thm:phpl-index-homotopy applies.
:::

::: answer chk:phpl-equilibrium-index
1. $\det \begin{pmatrix} 2 & 1 \\ 1 & -3 \end{pmatrix} = -7 < 0$, so the index is $-1$ by @prop:phpl-index-types.
2. No. By @thm:phpl-orbit-encloses a closed orbit surrounds equilibria whose indices add up to $1$, but sums of indices of saddles are $0$, $-1$ or $-2$.
3. Each has the index $\pm 1$. With $n_+$ of index $+1$ and $n_-$ of index $-1$, $n_+ + n_- = 3$ and $n_+ - n_- = 1$, so exactly one is a saddle.
:::

::: answer chk:phpl-dulac
1. No. The divergence is $3x^2 + 3y^2$, which is $\ge 0$ and vanishes only at $\mathbf{0}$, so $B = 1$ is a Dulac function on the plane and @thm:phpl-dulac applies.
2. $x' = y$, $y' = x$ is $-\nabla V$ for $V(x, y) = -x y$. The system $x' = y$, $y' = -x$ is not a gradient system: from $-V_x = y$ and $-V_y = -x$ we would get $V_{xy} = -1$ and $V_{yx} = 1$. It also has closed orbits, which a gradient system cannot have.
3. With $e = 0$, @ex:phpl-dulac-lv gives $\operatorname{div}(B\mathbf{f}) = 0$ everywhere. So $B$ is not a Dulac function, since the divergence vanishes on open sets.
:::

## Exercises

::: solution exr:phpl-nullclines-three
1. The nullcline of $x'$ is the line $y = x$, and that of $y'$ is the pair of lines $x = \pm 1$. The equilibria are $(1, 1)$ and $(-1, -1)$. Below the line $y = x$ the field has $x' > 0$, above it $x' < 0$. In the strip $|x| < 1$ it has $y' > 0$, outside it $y' < 0$. The three vertical bands and the line $y = x$ make six regions, with all four combinations of signs.
2. The nullclines are $y = 0$ and $y = -x$, which meet only at the equilibrium $\mathbf{0}$. In the four regions the signs of $(x', y')$ are: $(+, -)$ for $y > 0$, $y > -x$; $(+, +)$ for $y > 0$, $y < -x$; $(-, +)$ for $y < 0$, $y < -x$; and $(-, -)$ for $y < 0$, $y > -x$.
3. $x' = 0$ on the axis $x = 0$ and on the line $x + y = 1$, and $y' = 0$ on the axis $y = 0$ and on the line $x = \frac12$. The equilibria are $(0, 0)$, $(1, 0)$ and $(\frac12, \frac12)$. In the open quadrant $x' > 0$ below the line $x + y = 1$ and $x' < 0$ above it, and $y' > 0$ for $x > \frac12$ and $y' < 0$ for $x < \frac12$.
:::

::: solution exr:phpl-pendulum-energy
1. $\frac{d}{dt}\big( \frac12 y^2 - \cos x \big) = y y' + x' \sin x = -y \sin x + y \sin x = 0$.
2. $E = \frac12 - 1 = -\frac12$. At the turning point $y = 0$, so $\cos a = \frac12$ and $a = \frac{\pi}{3}$.
3. It goes over the top when it reaches $x = \pi$ with $y \ne 0$, that is when $E > E(\pi, 0) = 1$, so when $\frac12 y(0)^2 - 1 > 1$, or $|y(0)| > 2$. The separatrices lie on the level $E = 1$, as in @fig:phpl-opening.
:::

::: solution exr:phpl-saddle-index
1. $\mathbf{f}(\gamma(s)) = (\cos 2\pi s, -\sin 2\pi s) = (\cos(-2\pi s), \sin(-2\pi s))$. The angle $-2\pi s$ is continuous and changes by $-2\pi$, so the index is $-1$.
2. $\mathbf{f}(\gamma(s)) = (\sin 2\pi s, \cos 2\pi s) = (\cos(\frac{\pi}{2} - 2\pi s), \sin(\frac{\pi}{2} - 2\pi s))$. The angle changes by $-2\pi$, so the index is $-1$.
3. The Jacobian matrices $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ and $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ both have the determinant $-1$, and @prop:phpl-index-types gives $-1$.
:::

::: solution exr:phpl-duffing-hand
1. $V'(x) = x^3 - x$, so $V(x) = \frac14 x^4 - \frac12 x^2$, a double well with $V(\pm 1) = -\frac14$ and a hump $V(0) = 0$. The equilibria are $(0, 0)$, a saddle since $V''(0) = -1$, and $(\pm 1, 0)$, centers since $V''(\pm 1) = 2$.
2. The energy is $E = \frac12 y^2 - \frac12 x^2 + \frac14 x^4$. The level $E = 0$ is the figure eight $y^2 = x^2 - \frac12 x^4$. It consists of the saddle and two orbits that leave the saddle and return to it, one in $x > 0$ and one in $x < 0$, and it meets the $x$-axis at $0$ and $\pm\sqrt2$.
3. For $-\frac14 < E < 0$ the level set has two closed curves, one around each center: the ball oscillates in one well. For $E > 0$ it is one closed curve around all three equilibria: the ball rolls over the hump from one well to the other and back. The level $E = -\frac14$ consists of the two centers.
4. The program shows the same picture. With the damping the closed orbits open into spirals that end at the foci $(\pm 1, 0)$, and the figure eight breaks into the four separatrices of @fig:phpl-duffing.
:::

::: solution exr:phpl-lv-averages
1. Here $a = 4$, $b = 2$, $c = 3$, $d = 1$, so $\mathbf{p} = (3, 2)$ and $H(x, y) = x - 3 \log x + 2 y - 4 \log y$.
2. By @thm:phpl-lotka-volterra the averages are $c/d = 3$ and $a/b = 2$ for every cycle, since the proof only uses that $\log x$ and $\log y$ return to their values after one period.
3. The Jacobian matrix at $\mathbf{p}$ is $\begin{pmatrix} 4 - 2y & -2x \\ y & x - 3 \end{pmatrix} = \begin{pmatrix} 0 & -6 \\ 2 & 0 \end{pmatrix}$, with the eigenvalues $\pm i\sqrt{12}$. The small cycles have periods close to $2\pi / \sqrt{12} = 1.8138$. The cycle through $(4, 2)$ has the period $1.8259$, computed with Runge-Kutta.
4. $\frac1T \int_0^T \frac{x'}{x} \, dt = \frac{\log x(T) - \log x(0)}{T} = 0$, and $\frac{x'}{x} = 4 - 2y$. So $4 - 2 \cdot \frac1T \int_0^T y \, dt = 0$, and the average of $y$ is $2$.
:::

::: solution exr:phpl-dulac-find
1. $\operatorname{div} \mathbf{f} = \frac{\partial y}{\partial x} + \frac{\partial}{\partial y}(-x - y + x^2 + y^2) = -1 + 2y$. It changes sign on the line $y = \frac12$, so $B = 1$ is not a Dulac function on the plane.
2. $\operatorname{div}(e^{kx} \mathbf{f}) = k e^{kx} y + e^{kx}(-1 + 2y) = e^{kx}\big( (k + 2) y - 1 \big)$. For $k = -2$ this is $-e^{-2x} < 0$ everywhere.
3. So $B = e^{-2x}$ is a Dulac function on the plane, and there is no closed orbit by @thm:phpl-dulac. The equilibria are $(0, 0)$ and $(1, 0)$. The Jacobian matrix $\begin{pmatrix} 0 & 1 \\ -1 + 2x & -1 + 2y \end{pmatrix}$ has the trace $-1$ and the determinant $1$ at $(0, 0)$, with the eigenvalues $\frac{-1 \pm i\sqrt3}{2}$, a stable focus. At $(1, 0)$ the determinant is $-1$, a saddle.
:::

::: solution exr:phpl-small-period
1. With $e = \frac12 \omega^2 a^2$, @eq:phpl-period gives $T = 2 \int_{-a}^a \frac{dx}{\omega \sqrt{a^2 - x^2}} = \frac{2}{\omega} \big[ \arcsin \frac{x}{a} \big]_{-a}^{a} = \frac{2\pi}{\omega}$.
2. With $e = \frac14 a^4$, $2(e - V) = \frac12 (a^4 - x^4)$, and $x = a u$ gives $T = 2 \int_{-a}^a \frac{\sqrt2 \, dx}{\sqrt{a^4 - x^4}} = \frac{2\sqrt2}{a} \int_{-1}^1 \frac{du}{\sqrt{1 - u^4}} = \frac{4\sqrt2}{a} \int_0^1 \frac{du}{\sqrt{1 - u^4}}$. The integral is $1.3110$, so $T = 7.4163 / a$. The period of small oscillations tends to $\infty$.
3. Take $V(0) = 0$. Then $2V(x) = x^2 q(x)$ with $q(x) = 2 \int_0^1 (1 - s) V''(s x) \, ds$, which is of class $C^1$ with $q(0) = \omega^2$. So $w(x) = x \sqrt{q(x)}$ is of class $C^1$ near $0$, with $w'(0) = \omega$ and $w^2 = 2V$. Let the orbit with the energy $e$ turn at $a_- < 0 < a_+$. The substitution $w(x) = \sqrt{2e} \sin\varphi$ gives $dx = \sqrt{2e} \cos\varphi \, d\varphi / w'(x)$ and $\sqrt{2e - w^2} = \sqrt{2e} \cos\varphi$, so
$$ T = 2 \int_{-\pi/2}^{\pi/2} \frac{d\varphi}{w'(x(\varphi))} . $$
As $a \to 0$, $e \to 0$ and $x(\varphi) \to 0$ uniformly, so $T \to 2\pi / w'(0) = 2\pi / \omega$. In part 2 $V''(0) = 0$, so the hypothesis fails, and the limit $\infty$ is what $2\pi/\omega$ suggests for $\omega = 0$.
:::

::: solution exr:phpl-index-higher
1. On the unit circle $\bar z^2 = e^{-2 i \varphi}$, whose angle $-2\varphi$ changes by $-4\pi$. The index is $-2$.
2. $z^n = e^{i n \varphi}$ has the index $n$, and $\bar z^n$ has the index $-n$. So every integer is the index of an equilibrium.
3. $\mathbf{f}(\cos\varphi, \sin\varphi) = (\cos^2\varphi, -\sin\varphi)$ has a first component $\ge 0$, and it is $(0, \mp 1)$ only at $\varphi = \pm\frac{\pi}{2}$. So its angle stays in $[-\frac{\pi}{2}, \frac{\pi}{2}]$, and its change is $0$. The index is $0$. Near $\mathbf{0}$ the field points to the right everywhere off the $y$-axis, and towards the $x$-axis. On the left the orbits come in as at a node, and on the right they leave as at a saddle: the point is a saddle-node.
4. For $n \ge 2$ and in part 3, $\det D\mathbf{f}(\mathbf{0}) = 0$, so @prop:phpl-index-types does not apply. For $n = 1$ the determinants are $1$ and $-1$, and the indices agree with it.
:::

::: solution exr:phpl-lienard
1. $\operatorname{div} \mathbf{f} = -g(x) < 0$, so $B = 1$ is a Dulac function on the plane, and @thm:phpl-dulac rules out closed orbits.
2. The only equilibrium is $\mathbf{0}$, so by @thm:phpl-orbit-encloses a closed orbit surrounds it. The divergence is $1 - 3y^2$, which is positive on the strip $|y| < 1/\sqrt3$. The strip is convex, so the inside of every simple closed curve in it lies in it, and @thm:phpl-dulac with $B = 1$ shows that no closed orbit lies in the strip.
3. Differentiate Rayleigh's equation. Since $\big( (1 - x'^2) x' \big)' = (1 - 3x'^2) x''$, the function $v = x'$ satisfies $v'' - (1 - 3v^2) v' + v = 0$. With $u = \sqrt3 \, v$ this is $u'' - (1 - u^2) u' + u = 0$, the van der Pol equation with $\mu = 1$.
:::

::: solution exr:phpl-compute
1. For the damped pendulum the equilibria are $(k\pi, 0)$. The Jacobian matrix is $\begin{pmatrix} 0 & 1 \\ -\cos x & -\frac12 \end{pmatrix}$. At $(2k\pi, 0)$ the eigenvalues are $-\frac14 \pm 0.9682 i$, stable foci. At $((2k + 1)\pi, 0)$ they are $0.7808$ and $-1.2808$, saddles, with the eigenvectors $(1, 0.7808)$ and $(1, -1.2808)$.
2. The nullclines are $y = 0$ for $x'$ and $y = -2 \sin x$ for $y'$. The unstable separatrices of the saddle $(\pi, 0)$ end at the foci $(0, 0)$ and $(2\pi, 0)$: the energy $\frac12 y^2 - \cos x$ starts at $1$ on them and decreases, so they cannot reach the next saddle. The stable separatrices come in from above on the left and from below on the right. Each orbit ends at the focus of the strip between two neighbouring stable separatrices of the saddles.
3. `Index` gives $1$ for a circle of radius $0.5$ around each focus and $-1$ around each saddle.
4. The stable separatrix of $(\pi, 0)$ that comes in from the upper left crosses the $y$-axis at $y = 3.0885$. Below it the orbits through $(0, y_0)$ spiral into $(0, 0)$, above it they pass $x = \pi$ and spiral into $(2\pi, 0)$. So the pendulum goes over the top for $y_0 > 3.0885$, compared with $y_0 > 2$ without friction.
:::

::: solution exr:phpl-lean
Write $H(t) = \frac12 y(t)^2 - \cos x(t)$. The rule for powers gives the derivative $2 y(t) \cdot (-\sin x(t)) / 2$ of the first term, and the chain rule the derivative $-\sin x(t) \cdot y(t)$ of $\cos x(t)$. The difference is $0$, which `simp` and `ring` check. A function on $\mathbb{R}$ with the derivative $0$ everywhere is constant, `is_const_of_deriv_eq_zero`. The file was checked against Mathlib.

```lean
open Real

theorem pendulum_energy_deriv (x y : ℝ → ℝ) (t : ℝ)
    (hx : HasDerivAt x (y t) t) (hy : HasDerivAt y (-Real.sin (x t)) t) :
    HasDerivAt (fun s => y s ^ 2 / 2 - Real.cos (x s)) 0 t := by
  have h := ((hy.pow 2).div_const 2).sub hx.cos
  convert h using 1
  simp
  ring

theorem pendulum_energy_const (x y : ℝ → ℝ)
    (hx : ∀ t, HasDerivAt x (y t) t) (hy : ∀ t, HasDerivAt y (-Real.sin (x t)) t) (t : ℝ) :
    y t ^ 2 / 2 - Real.cos (x t) = y 0 ^ 2 / 2 - Real.cos (x 0) := by
  have h : ∀ s, HasDerivAt (fun s => y s ^ 2 / 2 - Real.cos (x s)) 0 s :=
    fun s => pendulum_energy_deriv x y s (hx s) (hy s)
  exact is_const_of_deriv_eq_zero (fun s => (h s).differentiableAt) (fun s => (h s).deriv) t 0
```
:::

::: solution exr:phpl-lv-logistic
1. In $Q$, $y' = 0$ needs $x = c/d$, and then $x' = 0$ needs $a - e c/d - b y = 0$. So $\mathbf{p} = (x^*, y^*)$ with $x^* = c/d$ and $y^* = \frac{a d - c e}{b d} > 0$.
2. Since $a = e x^* + b y^*$ and $c = d x^*$, the system is $x' = x\big( -e(x - x^*) - b(y - y^*) \big)$, $y' = d \, y (x - x^*)$. So
$$ \frac{d}{dt} H = d \Big( 1 - \frac{x^*}{x} \Big) x' + b \Big( 1 - \frac{y^*}{y} \Big) y' = -d e (x - x^*)^2 - d b (x - x^*)(y - y^*) + b d (y - y^*)(x - x^*) , $$
which is $-d e (x - x^*)^2$.
3. $H$ is a sum of a function of $x$ and a function of $y$, each of which tends to $\infty$ at $0$ and at $\infty$. So the set $K = \{ H \le H(x(0), y(0)) \}$ is a compact subset of $Q$. By part 2, $H$ does not increase, so the solution stays in $K$ for $t \ge 0$, and @thm:exu-blowup shows that it exists for all $t \ge 0$.
4. Along a closed orbit with the period $T$, $0 = H(T) - H(0) = -d e \int_0^T (x - x^*)^2 \, dt$, so $x \equiv x^*$. Then $x' = 0$ gives $y \equiv y^*$, and the orbit is the equilibrium, not a closed orbit.
:::

::: solution exr:phpl-fta
1. On $|z| = R$ with $R > 1$, $|p(z) - z^n| \le \sum_{k < n} |a_k| R^k \le R^{n-1} \sum_{k < n} |a_k| < R^n = |z^n|$.
2. By part 1 the fields $p$ and $z^n$ never point in opposite directions on the circle, so they have the same index by part 2 of @thm:phpl-index-homotopy. The index of $z^n$ is $n$, since $(R e^{i\varphi})^n$ has the angle $n\varphi$.
3. The index $n$ is not $0$, so $p$ has a zero in the disc of radius $R$ by @cor:phpl-index-disc.
4. The zeros are $\pm i$. As a map of the plane, $z \mapsto p(z)$ has at $z_0$ the Jacobian matrix of multiplication by $p'(z_0)$, with the determinant $|p'(z_0)|^2 = |2 z_0|^2 = 4 > 0$. So both zeros have the index $+1$, and their sum $2$ is the index $n = 2$ of the large circle.
:::

::: solution exr:phpl-orbit-count
1. Let $\Gamma$ have the period $T$, and let $\gamma(s) = \mathbf{x}(-sT)$. Then $\gamma$ runs counterclockwise, and $\mathbf{f}(\gamma(s)) = \mathbf{x}'(-sT) = -\gamma'(s)/T$. Multiplying a curve by $-1$ does not change its winding number, so $I_{\mathbf{f}}(\gamma)$ is the winding number of $\gamma'$, which is $1$ by @lem:phpl-hopf.
2. By @thm:phpl-orbit-encloses the indices inside add up to $1$, and each is $\pm 1$ by @prop:phpl-index-types. So $n_+ - n_- = 1$, and $n_+ + n_- = 2 n_- + 1$ is odd.
3. The centers $(\pm 1, 0)$ have the index $+1$ and the saddle $(0, 0)$ the index $-1$. A closed orbit surrounds exactly one center and nothing else, or all three equilibria. These are the orbits with $E < 0$ and with $E > 0$ in @exr:phpl-duffing-hand.
4. The equilibria are $(\pm 1, 0)$. At $(1, 0)$ the Jacobian matrix is $\operatorname{diag}(2, -2)$, a saddle of index $-1$. At $(-1, 0)$ it is $\operatorname{diag}(-2, -2)$, a node of index $+1$. So a closed orbit would surround $(-1, 0)$ and not $(1, 0)$. But on the line $x = -1$ the field is $(0, -2y)$, so the line is made of orbits, and a closed orbit around $(-1, 0)$ would have to cross it. So there is no closed orbit. Directly: $x$ solves $x' = x^2 - 1$ by itself, so it is monotone and cannot be periodic unless it is constant.
:::

::: solution exr:phpl-dulac-annulus
1. Let $\Gamma \subset D$ be a closed orbit. The closed disc $\lVert \mathbf{x} - \mathbf{c} \rVert \le r_1$ is connected and does not meet $\Gamma$, so it lies inside $\Gamma$ or outside it. The set $\lVert \mathbf{x} - \mathbf{c} \rVert \ge r_2$ is connected, unbounded and does not meet $\Gamma$, so it lies outside. If the disc also lay outside, the inside of $\Gamma$ would lie in $D$, and the proof of @thm:phpl-dulac on the inside of $\Gamma$ would give a contradiction. So the disc lies inside $\Gamma$.
2. Let $\Gamma_1 \ne \Gamma_2$ be closed orbits in $D$. They are disjoint, and by part 1 both surround the hole, so they bound a ring $A \subset D$. Green's theorem on $A$ gives
$$ \iint_A \operatorname{div}(B\mathbf{f}) \, dx \, dy = \pm \oint_{\Gamma_1} B (f \, dy - g \, dx) \pm \oint_{\Gamma_2} B (f \, dy - g \, dx) . $$
Along an orbit $dx = f \, dt$ and $dy = g \, dt$, so $f \, dy - g \, dx = 0$ and the right side is $0$. The integrand on the left is continuous, has one sign and is not identically $0$ on the open set $A$, so the left side is not $0$, a contradiction.
3. A closed orbit in $r > 1/\sqrt2$ is compact, so it lies in a ring $1/\sqrt2 < r < r_2$. There $\operatorname{div} \mathbf{f} = 2 - 4r^2 < 0$, so $B = 1$ is a Dulac function, and by part 2 the ring has at most one closed orbit. The unit circle is one.
:::

::: solution exr:phpl-hopf
1. Off the diagonal and off $(0, 1)$, $F$ is continuous, since $\gamma$ is injective on $[0, 1)$ and so $\gamma(t) \ne \gamma(s)$. Near a point $(s_0, s_0)$, $\gamma(t) - \gamma(s) = \int_s^t \gamma'(u) \, du = (t - s)\big( \gamma'(s_0) + o(1) \big)$, so $F(s, t) \to \gamma'(s_0)/\lVert \gamma'(s_0) \rVert$. Near $(0, 1)$ use the period: $\gamma(t) - \gamma(s) = \gamma(t - 1) - \gamma(s) = (t - 1 - s)\big( \gamma'(0) + o(1) \big)$ with $t - 1 - s < 0$, so $F \to -\gamma'(0)/\lVert \gamma'(0) \rVert$.
2. On the diagonal $F(s, s) = \gamma'(s)/\lVert \gamma'(s) \rVert$, which has the same winding number as $\gamma'$. Let $\alpha$ be the diagonal path and $\beta$ the path along the two sides. Run $\alpha$ and then $\beta$ backwards; this is a closed curve $\sigma$ in $T$. The homotopy $\lambda \sigma$, $0 \le \lambda \le 1$, stays in the convex set $T$ and ends at the constant curve $(0, 0)$. By @thm:phpl-index-homotopy the winding number of $F \circ \sigma$ about $\mathbf{0}$ is that of a constant curve, $0$. So the changes of angle along $\alpha$ and along $\beta$ are equal.
3. $F(0, t)$ is the direction from the lowest point $\gamma(0)$ to $\gamma(t)$, so its second coordinate is $\ge 0$. It starts at $\gamma'(0)/\lVert \gamma'(0) \rVert = (1, 0)$ and ends at $F(0, 1) = (-1, 0)$. A continuous angle in the closed upper half plane changes by exactly $\pi$. On the second side $F(s, 1) = (\gamma(0) - \gamma(s))/\lVert \gamma(0) - \gamma(s) \rVert$ has a second coordinate $\le 0$ and runs from $(-1, 0)$ to $F(1, 1) = (1, 0)$: again a change of $\pi$. The total is $2\pi$, so the winding number is $1$.
4. If $\gamma$ runs clockwise, $\tilde\gamma(s) = \gamma(1 - s)$ runs counterclockwise and has the winding number $1$. Since $\tilde\gamma'(s) = -\gamma'(1 - s)$ runs through the directions of $\gamma'$ backwards, turned by $\pi$, the winding number of $\gamma'$ is $-1$.
:::

::: solution exr:phpl-volterra-paper
1. Volterra's equations are $x' = x(a - b y)$ for the prey and $y' = y(-c + d x)$ for the predators. Here $a$ is the growth rate of the prey without predators, $c$ the death rate of the predators without prey, and $b$, $d$ the rates of the encounters.
2. The law of the periodic cycle says that the populations vary periodically, with a period that depends only on the constants and the initial values. The law of the conservation of the averages says that the averages over a period are independent of the initial values. They are the first statement of @thm:phpl-lotka-volterra and @eq:phpl-lv-averages.
3. The new system is $x' = x(a - \varepsilon - b y)$, $y' = y(-c - \varepsilon + d x)$, again of the form of @def:phpl-lotka-volterra, with $a - \varepsilon > 0$ and $c + \varepsilon$ in place of $a$ and $c$. By @eq:phpl-lv-averages the averages are $(c + \varepsilon)/d$ and $(a - \varepsilon)/b$.
4. During the war $\varepsilon$ was smaller. By part 3 the average of the predators rose and that of the prey fell, so the share of the predators in the catches rose, as D'Ancona had found.
:::

::: solution exr:phpl-lotka-paper
1. Lotka's host plays the part of the prey $x$ and the parasite that of the predator $y$. The constant $a$ is the rate of increase of the hosts without parasites, $c$ the rate of decrease of the parasites without hosts. The constant $b$ is the rate at which parasites destroy hosts, and $d$ the rate at which hosts feed parasites.
2. Separating the variables gives $\frac{a - b y}{y} \, dy = \frac{-c + d x}{x} \, dx$. Integration gives $a \log y - b y = -c \log x + d x + \text{const}$, which is $H(x, y) = \text{const}$.
3. With $x = c/d + u$ and $y = a/b + v$, the linear equations are $u' = -\frac{b c}{d} v$ and $v' = \frac{a d}{b} u$. So $u'' = -a c \, u$, with the period $2\pi / \sqrt{a c}$.
4. For @ex:phpl-lv-numbers, $a c = 2$ and $2\pi/\sqrt2 = 4.4429$. The periods $4.4455$ to $5.3754$ grow with the size of the cycle, so the period of small oscillations is only the limit for small cycles.
:::
