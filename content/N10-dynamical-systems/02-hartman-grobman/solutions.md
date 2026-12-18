---
title: Solutions
---

## Check yourself

::: answer chk:hgr-linear-maps
1. $\operatorname{diag}(2, 1)$ has the eigenvalue $1$ and is not hyperbolic. $\operatorname{diag}(3, \frac13)$ is hyperbolic, with $E^u$ the $x$-axis and $E^s$ the $y$-axis. The matrix with rows $(1, 1)$ and $(1, 0)$ has the eigenvalues $\phi = \frac{1 + \sqrt 5}{2}$ and $-1/\phi$, since $\mu^2 - \mu - 1 = 0$. It is hyperbolic, with $E^u$ spanned by $(\phi, 1)$ and $E^s$ spanned by $(-1/\phi, 1)$.
2. $\gamma = \log 4 / \log \frac12 = -2$. The curve through $(1, 1)$ is $y = 1/x^2$ for $x > 0$.
3. Its matrix has $\mu^2 = -\frac14$, so its eigenvalues are $\pm \frac i2$, of modulus $\frac12$. Since $A^2 = -\frac14 I$, every second step sends a point $z$ to $-z/4$: the orbit turns about the origin by alternate steps and shrinks by the factor $\frac12$ on average.
:::

::: answer chk:hgr-hyperbolic
1. The derivative at $0$ is $\operatorname{diag}(\frac12, 3)$, so $0$ is a saddle.
2. For $a = 0$ the map is $(1 + y, \, 0.3 x)$, with the one fixed point $(\frac{10}{7}, \frac37)$. The derivative has rows $(0, 1)$ and $(0.3, 0)$ and the eigenvalues $\pm \sqrt{0.3} = \pm 0.5477$, so the fixed point is a sink.
3. Yes: the eigenvalues $e^{-1}$ and $e^{-2}$ are less than $1$, as @prop:hgr-time-one predicts for a stable node.
:::

::: answer chk:hgr-theorem
1. The stable part of $T(u)$ is $u_s$ and $\Phi(u)_s$ evaluated at $f^{-1}(x)$, so $f^{-1}$ must be defined on all of $\mathbb{R}^n$, and continuous so that $T(u)$ is continuous.
2. Here $F = (y^2, 0)$, so $u_u = 0$. The second coordinate of $f^{-k}(x, y)$ is $y/2^k$, so $u_s = -\sum_{k \ge 1} 2^{-(k-1)} y^2 4^{-k} = -\frac{y^2}{4} \cdot \frac87 = -\frac{2y^2}{7}$. Thus $h(x, y) = (x - \frac27 y^2, \, y)$, and $h(f(x, y)) = (\frac x2 + y^2 - \frac87 y^2, \, 2y) = (\frac12 (x - \frac27 y^2), \, 2y)$.
3. Only $h = I$: by @lem:hgr-unique with $F = G = 0$ the solution $u = 0$ is the only bounded one.
:::

::: answer chk:hgr-flows
1. $h_s(\mathbf{0}) = e^{-sB} h(\varphi_s(\mathbf{0})) = e^{-sB} h(\mathbf{0}) = \mathbf{0}$, since $\mathbf{0}$ is an equilibrium.
2. Along a solution, $z = y + c x^2$ has $z' = 2y + x^2 - 2c x^2$, and $z' = 2z$ requires $1 - 2c = 2c$, so $c = \frac14$ and $h(x, y) = (x, y + x^2/4)$.
3. Yes. To show that $h_s - I$ is bounded it uses @eq:hgr-voc, which bounds $\varphi_s - e^{sB}$, and it uses that $\varphi_s$ is a homeomorphism for every $s$.
:::

::: answer chk:hgr-not-smooth
1. $h(x) = x^3$, since $(2x)^3 = 8x^3$.
2. $\frac19 = (\frac13)^2$ is a resonance of order $2$. The products $2^{-m_1} 3^{-m_2}$ with $m_1 + m_2 \ge 2$ never equal $\frac12$ or $\frac13$, so $\frac12$ and $\frac13$ are not resonant.
3. $h(f(x, y)) = (2x, \, 3y + x^2 + 4c x^2)$ and $A h(x, y) = (2x, \, 3y + 3c x^2)$, so $c = -1$.
:::

::: answer chk:hgr-periodic-orbits
1. $Df^2(p_0) = Df(p_1) Df(p_0) = \operatorname{diag}(\frac23, \frac34)$. The cycle is hyperbolic, and it attracts, although each factor is a saddle.
2. The multipliers are $1$, $e^{-0.4\pi} = 0.2846$ and $e^{-0.2\pi} = 0.5335$. The cycle is hyperbolic and attracting.
3. The flow moves the points of $\Gamma$ along $\Gamma$, and $\varphi_T$ fixes them all, so the tangent vector $\mathbf{f}(\mathbf{p})$ is an eigenvector for $1$. A map moves a periodic point by jumps, and there is no direction that the dynamics fixes.
:::

::: answer chk:hgr-koenigs
1. With $w = 1/x$ the map becomes $w \mapsto (w + 1)/\lambda$, and $w + \frac{1}{1 - \lambda}$ is multiplied by $1/\lambda$. So $\varphi(x) = \dfrac{(1 - \lambda) x}{1 - \lambda + x}$, which has $\varphi(0) = 0$, $\varphi'(0) = 1$ and $1/\varphi(f(x)) = 1/(\lambda \varphi(x))$.
2. Write $\varphi = x + 4x^2 + \frac{32}{3} x^3 + c x^4 + \cdots$. The coefficient of $x^4$ in $\varphi(f(x))$ is $4 \cdot 1 + \frac{32}{3} \cdot \frac34 + \frac{c}{16} = 12 + \frac{c}{16}$, from $f^2$, $f^3$ and $f^4$. Equating with $\frac c2$ gives $c = \frac{192}{7}$.
3. The formula divides by $\lambda^n$. For $\lambda = 0$ no conjugacy to $x \mapsto \lambda x = 0$ can exist, since $h \circ f = 0$ would make $h$ constant.
:::

## Exercises

::: solution exr:hgr-which-hyperbolic
The first matrix is hyperbolic, with $E^u$ the $x$-axis and $E^s$ the $y$-axis. The rotation by a right angle has the eigenvalues $\pm i$, and the shear has the double eigenvalue $1$; neither is hyperbolic. The fourth matrix has $\mu^2 - 3\mu + 1 = 0$, so $\mu = \frac{3 \pm \sqrt 5}{2}$, that is $2.618$ and $0.382$. It is hyperbolic, with $E^u$ spanned by $(\phi, 1)$ and $E^s$ spanned by $(1, -\phi)$, where $\phi = \frac{1 + \sqrt 5}{2}$. The last matrix is a rotation, with eigenvalues $0.6 \pm 0.8 i$ of modulus $1$, and is not hyperbolic.
:::

::: solution exr:hgr-three-by-three
The eigenvalue $3$ has the generalized eigenspace spanned by $e_1$ and $e_2$, and $\frac12$ has the eigenvector $e_3$. So $E^u = \operatorname{span}(e_1, e_2)$ and $E^s = \operatorname{span}(e_3)$. The orbit is $A^k x = (3^k + k 3^{k-1}, \, 3^k, \, 2^{-k})$ for all integers $k$. As $k \to \infty$ the first two coordinates grow like $k 3^{k-1}$ and $3^k$, and the third tends to $0$. As $k \to -\infty$ the first two tend to $0$ and the third grows like $2^{|k|}$. The point lies in neither subspace, and the orbit is unbounded in both directions, as part 3 of @prop:hgr-splitting says.
:::

::: solution exr:hgr-time-one-eigenvalues
If $B$ has the eigenvalues $\mu_1, \mu_2$, then $e^B$ has $e^{\mu_1}, e^{\mu_2}$, by the Jordan form or by @prop:hgr-time-one. Since $|e^\mu| = e^{\operatorname{Re} \mu}$, the modulus is $1$ exactly when $\operatorname{Re} \mu = 0$. The matrix $B$ with rows $(1, -1)$ and $(1, 1)$ has the eigenvalues $1 \pm i$, and $e^B = e \begin{pmatrix} \cos 1 & -\sin 1 \\ \sin 1 & \cos 1 \end{pmatrix}$ has the complex eigenvalues $e^{1 \pm i}$, of modulus $e$.
:::

::: solution exr:hgr-henon-fixed
For $a = 0.3$ and $b = 0.3$ the fixed points satisfy $0.3 x^2 + 0.7 x - 1 = 0$, so $x = (-0.7 \pm 1.3)/0.6$, that is $x = 1$ and $x = -\frac{10}{3}$. The fixed points are $(1, 0.3)$ and $(-\frac{10}{3}, -1)$. The derivative has trace $-0.6 x$ and determinant $-0.3$. At $(1, 0.3)$ the eigenvalues solve $\mu^2 + 0.6 \mu - 0.3 = 0$, so $\mu = -0.3 \pm \sqrt{0.39}$, that is $0.3245$ and $-0.9245$: a sink. At $(-\frac{10}{3}, -1)$ they solve $\mu^2 - 2\mu - 0.3 = 0$, so $\mu = 1 \pm \sqrt{1.3}$, that is $2.1402$ and $-0.1402$: a saddle. In general $a x^2 + 0.7 x - 1 = 0$ has a real root when $a = 0$, and for $a \ne 0$ when $0.49 + 4a \ge 0$. So $H$ has a fixed point exactly when $a \ge -0.1225$.
:::

::: solution exr:hgr-classify
Suppose first that $\lambda, \mu > 0$ and both are less than $1$. Choose $\alpha > 0$ with $\lambda^\alpha = \mu$, that is $\alpha = \log \mu / \log \lambda$, and let $h(x) = \operatorname{sign}(x) |x|^\alpha$. It is a homeomorphism of $\mathbb{R}$, and $h(\lambda x) = \lambda^\alpha h(x) = \mu h(x)$. The same formula works when both are greater than $1$, and when both are negative, since $h(\lambda x) = \operatorname{sign}(\lambda) |\lambda|^\alpha h(x)$ with $|\lambda|^\alpha = |\mu|$.

Conversely, let $h$ conjugate $x \mapsto \lambda x$ to $x \mapsto \mu x$. A homeomorphism of $\mathbb{R}$ is strictly monotone. If $h$ is increasing, $x \mapsto \mu x = h(\lambda h^{-1}(x))$ is increasing exactly when $\lambda > 0$, and the same holds when $h$ is decreasing, since then two reversals cancel. So $\lambda$ and $\mu$ have the same sign. A conjugacy maps orbits that tend to the fixed point $0$ to orbits that tend to $h(0) = 0$, since $0$ is the only fixed point of either map. So $|\lambda| < 1$ if and only if $|\mu| < 1$.
:::

::: solution exr:hgr-adapted-two
1. The characteristic polynomial is $\mu^2 - \mu + \frac12$, with roots $\frac{1 \pm i}{2}$ of modulus $\frac{1}{\sqrt 2}$, so $A$ is contracting. But $A e_2 = (1, 1)$ has length $\sqrt 2$, so the Euclidean operator norm is at least $\sqrt 2$.
2. $A(x, y) = (y, \, y - x/2)$, so $\lVert A(x, y) \rVert^2 = y^2 + (2y - x - y)^2 = y^2 + (y - x)^2 = x^2 - 2xy + 2y^2$, which is half of $x^2 + (2y - x)^2 = 2x^2 - 4xy + 4y^2$.
3. The vector $w = (1, \lambda)$ with $\lambda = \frac{1 + i}{2}$ is an eigenvector. Its real and imaginary parts $u = (1, \frac12)$ and $v = (0, \frac12)$ form a basis in which $A$ acts as $\frac12 \begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix}$, a rotation followed by the scaling $\frac{1}{\sqrt 2}$. The coordinates of $(x, y)$ in this basis are $(x, \, 2y - x)$, and the norm is the Euclidean norm of the coordinates.
:::

::: solution exr:hgr-planar-conjugacy
By @exr:hgr-classify, $h_1(x) = \operatorname{sign}(x) |x|^\alpha$ with $2^{-\alpha} = \frac13$, so $\alpha = \log 3 / \log 2 = 1.585$, conjugates $x/2$ to $x/3$. And $h_2(y) = \operatorname{sign}(y) |y|^\beta$ with $2^\beta = 5$, so $\beta = \log 5 / \log 2 = 2.322$, conjugates $2y$ to $5y$. Then $h(x, y) = (h_1(x), h_2(y))$ conjugates $\operatorname{diag}(\frac12, 2)$ to $\operatorname{diag}(\frac13, 5)$. Both exponents exceed $1$, so $h$ is differentiable at $0$ with $Dh(0) = 0$, and $h^{-1}$, with the exponents $1/\alpha$ and $1/\beta$, is not.
:::

::: solution exr:hgr-power-conjugacy
$h(x) = \operatorname{sign}(x) |x|^\alpha$ with $\alpha = \log 3 / \log 2$. Since $\alpha > 1$, $h(x)/x \to 0$, so $h'(0) = 0$. The inverse $\operatorname{sign}(y) |y|^{1/\alpha}$ has $|y|^{1/\alpha} / |y| \to \infty$ and is not differentiable at $0$. If $k$ is differentiable at $0$, then differentiating $k(x/2) = k(x)/3$ at $0$ gives $k'(0)/2 = k'(0)/3$, so $k'(0) = 0$.
:::

::: solution exr:hgr-koenigs-second
With $f = \lambda x + x^2$, $\varphi(f(x)) = \lambda x + (1 + a \lambda^2) x^2 + (2a\lambda + b \lambda^3) x^3 + O(x^4)$, and this must equal $\lambda x + \lambda a x^2 + \lambda b x^3 + O(x^4)$. So $a(\lambda - \lambda^2) = 1$ and $b(\lambda - \lambda^3) = 2a\lambda$, that is
$$ a = \frac{1}{\lambda (1 - \lambda)}, \qquad b = \frac{2}{\lambda (1 - \lambda)(1 - \lambda^2)} . $$
For $\lambda = \frac12$ these are $4$ and $2 / \frac{3}{16} = \frac{32}{3}$.
:::

::: solution exr:hgr-cycle-multipliers
1. The equation for $r$ does not involve $\theta$, and $r = 1$ is an equilibrium of it, so the unit circle is a periodic orbit of period $2\pi$. Every solution returns to the section after the time $2\pi$, so the Poincaré map is the time-$2\pi$ map $R$ of $r' = r - r^3$. The derivative of $r - r^3$ at $1$ is $-2$, so $R'(1) = e^{-4\pi}$ by @prop:hgr-time-one in dimension one. The multipliers are $1$ and $e^{-4\pi} = 3.5 \times 10^{-6}$.
2. In Cartesian coordinates the field is $(x(1 - r^2) - y, \, y(1 - r^2) + x)$, with divergence $2(1 - r^2) - 2r^2 = 2 - 4r^2$. On the circle it is $-2$, and $\exp \int_0^{2\pi} (-2) \, dt = e^{-4\pi}$.
3. The new multiplier is $e^{2\pi c}$. The cycle is hyperbolic when $c \ne 0$, and a saddle when $c > 0$.
:::

::: solution exr:hgr-saddle-unstable
By @thm:hgr-hartman-grobman there is a homeomorphism $h \colon U \to V$ with $h(p) = 0$ and $h \circ f = A \circ h$ on $U \cap f^{-1}(U)$. Take a closed ball $N \subseteq U$ about $p$, and a ball $D$ about $0$ in the adapted norm with $D \subseteq h(N)$. For every neighbourhood $W$ of $p$, the set $h(W \cap N)$ contains a point $z = (z_s, z_u)$ with $z_u \ne 0$. If $f^k(x)$ stayed in $N$ for all $k$, for $x = h^{-1}(z)$, then $h(f^k(x)) = A^k z$ for all $k$, and $\lVert (A^k z)_u \rVert \ge \lambda^{-k} \lVert z_u \rVert \to \infty$. But $h(N)$ is bounded, a contradiction.
:::

::: solution exr:hgr-adapted-necessary
1. If $A v = \mu v$ with $v \ne 0$, complex, apply the norm to the real and imaginary parts of $A^k v = \mu^k v$: they are bounded by $\lambda^k$ times a constant, so $|\mu|^k \le C \lambda^k$ for all $k$, and $|\mu| \le \lambda$.
2. For $A = \begin{pmatrix} \rho & 1 \\ 0 & \rho \end{pmatrix}$ with $0 < \rho < 1$, $A^k = \rho^k I + k \rho^{k-1} N$. A norm with $\lVert A x \rVert \le \rho \lVert x \rVert$ would give $\lVert A^k \rVert \le \rho^k$, while $\lVert A^k e_2 \rVert \ge c k \rho^{k-1}$ for a constant $c > 0$ by the equivalence of norms. So $\lambda = \rho$ is not allowed.
3. If $A = P D P^{-1}$ with $D$ diagonal over $\mathbb{C}$, then $\lVert x \rVert = \max_i |(P^{-1} x)_i|$ restricted to the real vectors gives $\lVert A x \rVert \le \rho \lVert x \rVert$ with $\rho$ the spectral radius. Doing this on $E^s$ and on $E^u$ separately gives $\lambda = \max(\rho_s, \rho_u)$.
:::

::: solution exr:hgr-continuous-dependence
With $F = 0$ the map $f$ is $A$ itself, and the operator of @eq:hgr-operator is $T_G(u)_s = A u_s \circ A^{-1} + G(I + u)_s \circ A^{-1}$ and $T_G(u)_u = A^{-1}(u_u \circ A - G(I + u)_u)$. It is a contraction with the constant $\kappa = \lambda + \delta$, since $\lambda(1 + \delta) \le \lambda + \delta$. For a fixed $u$, $\lVert T_G(u) - T_{G'}(u) \rVert_\infty \le \lVert G - G' \rVert_\infty$. Then
$$ \lVert u_G - u_{G'} \rVert_\infty = \lVert T_G(u_G) - T_{G'}(u_{G'}) \rVert_\infty \le \kappa \lVert u_G - u_{G'} \rVert_\infty + \lVert G - G' \rVert_\infty , $$
which gives the bound with $C = 1/(1 - \lambda - \delta)$.
:::

::: solution exr:hgr-resonant-family
1. The proof of @prop:hgr-no-c2 goes through with $2$ and $4$ replaced by $\lambda$ and $\lambda^2$. First order gives $L = \operatorname{diag}(a, d)$, since $\lambda \ne \lambda^2$. In second order the coefficient of $x^2$ in the second component is $d + \lambda^2 \alpha$ on the left and $\lambda^2 \alpha$ on the right, so $d = 0$.
2. The condition is $g(\lambda x) = \lambda^2 g(x) - x^2$ for $g(x) = c x^2 \log|x|$. Since $g(\lambda x) = \lambda^2 g(x) + c \lambda^2 \log \lambda \, x^2$, we need $c = -1/(\lambda^2 \log \lambda)$. As in @prop:hgr-no-c2, $g$ is $C^1$.
3. With $h(x, y) = (x, y + c x^2)$ the condition is $1 + c \lambda^2 = \mu c$, solved by $c = 1/(\mu - \lambda^2)$.
:::

::: solution exr:hgr-koenigs-repelling
Since $f'(0) \ne 0$, the inverse function theorem gives a $C^2$ inverse $g$ near $0$, with $g(0) = 0$ and $g'(0) = 1/\lambda$, and $0 < |1/\lambda| < 1$. By @thm:hgr-koenigs applied to $g$, $\varphi(x) = \lim (1/\lambda)^{-n} g^n(x) = \lim \lambda^n g^n(x)$ is a $C^1$ diffeomorphism with $\varphi \circ g = \varphi / \lambda$. Replacing $x$ by $f(x)$ gives $\varphi(x) = \varphi(f(x))/\lambda$. For $f(x) = 2x + x^2 = (1 + x)^2 - 1$, the function $\varphi(x) = \log(1 + x)$ satisfies $\varphi(f(x)) = 2 \log(1 + x)$, and to second order $\varphi(x) = x - \frac12 x^2$. By uniqueness it is Koenigs' function.
:::

::: solution exr:hgr-compute-grid
1. With the package `linearize`, `Saddle{Ls: 0.5, Lu: 3, F: ...}` and `Residual` on the grid give the largest errors $5 \times 10^{-5}$ for $n = 5$, $9 \times 10^{-8}$ for $n = 10$ and about $10^{-15}$ for $n = 15$; more terms change nothing.
2. The terms of the series are $F(f^k(z)) / \lambda_u^{k+1}$ and $\lambda_s^{k-1} F(f^{-k}(z))$, and $F$ vanishes outside the disc of radius $2$. For a point off the stable and unstable curves of $0$, the forward and backward orbits end up outside the disc for good, and both sums are finite. The grid points other than $0$ are of this kind, and $15$ terms cover them all, as the errors show. Near the two curves the orbits stay longer, and there the factor $|F(w)| \le 0.2 \lVert w \rVert^2$ still makes the terms smaller than the two rates.
3. Difference quotients give the Lipschitz constants $0.58$ for $0.2$ and $5.8$ for $2$. The first is already above $\frac12$, and the method still works, since the hypothesis of @lem:hgr-unique is sufficient but not necessary. With $2$ it fails: `Inverse` does not converge at about $190$ of the $441$ grid points, and the largest error of $h(f(z)) = A h(z)$ is about $3$.
:::

::: solution exr:hgr-lean
The determinant of a $2 \times 2$ matrix given by `!![a, b; c, d]` is $ad - bc$ (`Matrix.det_fin_two_of`), and its trace is $a + d$ (`Matrix.trace_fin_two_of`). For $A$ these are $2 \cdot \frac12 - 0 = 1$ and $2 + \frac12 = \frac52$, and `norm_num` closes both goals. The characteristic polynomial is $\mu^2 - \frac52 \mu + 1 = (\mu - 2)(\mu - \frac12)$. The definition is `noncomputable`, since the division of real numbers is. The file was checked against Mathlib.

```lean
import Mathlib

/-- The diagonal matrix with the entries 2 and 1/2. -/
noncomputable def hgrA : Matrix (Fin 2) (Fin 2) ℝ := !![2, 0; 0, 1 / 2]

theorem hgrA_det : hgrA.det = 1 := by
  rw [hgrA, Matrix.det_fin_two_of]
  norm_num

theorem hgrA_trace : hgrA.trace = 5 / 2 := by
  rw [hgrA, Matrix.trace_fin_two_of]
  norm_num

/-- The characteristic polynomial μ² - (5/2) μ + 1 vanishes at 2 and at 1/2. -/
theorem hgrA_roots :
    (2 : ℝ) ^ 2 - 5 / 2 * 2 + 1 = 0 ∧ (1 / 2 : ℝ) ^ 2 - 5 / 2 * (1 / 2) + 1 = 0 := by
  norm_num
```
:::

::: solution exr:hgr-hartman
1. Hartman's lemma concerns a map of the form $x \mapsto Ax + F(x)$ with $A$ hyperbolic and $F$ small with a small Lipschitz constant on all of $\mathbb{R}^n$, the setting that @prop:hgr-cutoff produces. It asserts a homeomorphism of the form $I + u$ with $u$ bounded that conjugates the map to $A$, as @lem:hgr-unique does.
2. Both arguments split $u$ into its stable and unstable parts and solve for each along forward or backward orbits. In @lem:hgr-unique the small Lipschitz constant makes the operator a contraction and makes $f$ invertible. The reader should check where it enters Hartman's estimates.
3. The passage from maps to flows in this chapter rests on uniqueness, as in @thm:hgr-flows; compare with the way Hartman obtains a conjugacy that commutes with the whole flow.
:::

::: solution exr:hgr-grobman
1. Grobman considers an autonomous system $\mathbf{x}' = B\mathbf{x} + \mathbf{g}(\mathbf{x})$ whose linear part has no eigenvalue with zero real part. He asserts that near the equilibrium a homeomorphism carries its solutions to those of the linear system.
2. These hypotheses say that $\mathbf{0}$ is a hyperbolic equilibrium, so @thm:hgr-flows gives the homeomorphism.
3. The equation $x' = x - x^3$ has the hyperbolic equilibrium $0$, with linear part $x' = x$. It has two more equilibria $\pm 1$, while $x' = x$ has only one, and a conjugacy of flows on all of $\mathbb{R}$ maps equilibria to equilibria. So the two flows are not conjugate on $\mathbb{R}$.
:::
