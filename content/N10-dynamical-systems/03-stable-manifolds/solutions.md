---
title: Solutions
---

## Check yourself

::: answer chk:stm-stable-sets
1. From $(2, 4)$: $(1, 1)$, $(\frac12, \frac14)$, $(\frac14, \frac1{16})$, with $y - x^2 = 0$ all along. From $(2, 3)$: $(1, -1)$, $(\frac12, -\frac{15}4)$, $(\frac14, -\frac{127}{16})$, with $y - x^2 = -1, -2, -4, -8$.
2. A sink $p$ has a neighbourhood $U$ whose points all tend to $p$ (@prop:hgr-sink). A point lies in $W^s(p)$ if and only if some $f^k(x)$ lies in $U$, so $W^s(p) = \bigcup_k f^{-k}(U)$, a union of open sets.
3. $f'(x) = \frac12 + \frac32 x^2 > 0$ and $f(x) \to \pm\infty$ as $x \to \pm\infty$, so $f$ is a diffeomorphism. Its fixed points solve $x^3 = x$: they are $0$, a sink with $f'(0) = \frac12$, and $\pm 1$, sources with $f'(\pm 1) = 2$. Since $f(x) - x = \frac12 x(x^2 - 1)$, orbits in $(0, 1)$ decrease to $0$ and orbits in $(1, \infty)$ increase to $\infty$, and symmetrically for negative $x$. So $W^s(0) = (-1, 1)$, $W^u(1) = (0, \infty)$ and $W^u(-1) = (-\infty, 0)$.
:::

::: answer chk:stm-graph-transform
1. The point $ma + a$, with $ma \in E^s$ and $a \in E^u$, goes to $\frac m2 a + 2a$, which is $\frac m4 c + c$ for $c = 2a$. So $\Gamma\sigma(c) = \frac m4 c$, and the iterates are $\frac{m}{4^k} c$; the graphs converge to $E^u$.
2. With the maximum norm, $\lVert v \rVert = \max(\lVert v_s \rVert, \lVert v_u \rVert)$, and $\lVert v_s \rVert \le \lVert v_u \rVert$ in $C^u$.
3. $\sigma_1(x) = -\frac x8 + \frac78 x^2$ and $\sigma_2(x) = -\frac{x}{32} + \frac{63}{64} x^2$. By induction $\sigma_k(x) = -\frac{x}{2 \cdot 4^k} + (1 - 8^{-k}) x^2$, which tends to $x^2$ uniformly on bounded sets.
:::

::: answer chk:stm-smoothness
1. $A$ maps the point $a + Pa$ to $A_u a + A_s P a$, which is $c + A_s P A_u^{-1} c$ for $c = A_u a$. So $A_* P = A_s P A_u^{-1}$ and $(A_*)^j P = A_s^j P A_u^{-j}$, whose norm is at most $\lambda^{2j} \lVert P \rVert$.
2. If $\mu < 0$, the point $f(a)$ lies on the other side of $p$ from $a$, and the segment from $a$ to $f(a)$ passes near $p$ across $E^s$. The map $f \circ f$ has the eigenvalue $\mu^2 > 1$ along the same direction and keeps each branch on its side.
3. The parabola has slope $2x = 0$ at $0$, so it is tangent to the $x$-axis, which is $E^s$ for the derivative $\operatorname{diag}(\frac12, 2)$. The global unstable manifold is the $y$-axis, by @prop:stm-parabola.
:::

::: answer chk:stm-perron
1. The unstable part of $x_{k+1} = A x_k + F(x_k)$ gives $(x_k)_u = A_u^{-1} (x_{k+1})_u - A_u^{-1} F_u(x_k)$. Applying this again to $(x_{k+1})_u$,
$$ (x_k)_u = A_u^{-2} (x_{k+2})_u - A_u^{-2} F_u(x_{k+1}) - A_u^{-1} F_u(x_k) . $$
After $m$ steps the first term is $A_u^{-m} (x_{k+m})_u$, which tends to $0$ for a bounded orbit, and the sum becomes the last term of @eq:stm-sum.
2. Here $A_s = \frac12$, $A_u = 2$, $F_s = 0$ and $F_u(x, y) = x^2$. So $x_k = \xi / 2^k$ and $y_k = -\sum_{j \ge 0} 2^{-(j+1)} \xi^2 4^{-(k+j)} = -\frac47 \xi^2 4^{-k}$. The stable set is the parabola $y = -\frac47 x^2$, and the orbits on it satisfy $y_k = -\frac47 x_k^2$.
3. If $(x_{k+m})_u$ is unbounded, $A_u^{-m} (x_{k+m})_u$ need not tend to $0$, and the step that drops it breaks. Indeed the sum in @eq:stm-sum may diverge.
:::

::: answer chk:stm-periodic-orbits
1. $W^s(\Gamma)$ is the plane $z = 0$ without the origin, where $r \to 1$ and $z$ stays $0$. $W^u(\Gamma)$ is the cylinder $r = 1$, where $z = z_0 e^{0.1 t} \to 0$ as $t \to -\infty$. Since $\theta' = 1$ does not depend on $r$, the point $(r, \theta, 0)$ has the asymptotic phase $(1, \theta, 0)$.
2. No. By @thm:dep-liouville the product of the two nontrivial multipliers is $\exp \int_0^T \operatorname{div} F > 0$, so they have the same sign. Both manifolds are annuli when the multipliers are positive and Möbius bands when they are negative.
3. The Poincaré map is linear, so the crossing is $(-e^{-0.4\pi} \cdot 0.1, \, -e^{0.2\pi} \cdot 0.1) = (-0.02846, -0.18745)$ in the coordinates $(u, z)$.
:::

::: answer chk:stm-homoclinic
1. The stable and unstable manifolds of a saddle of a planar flow are orbits. If they meet at a point, the orbit through that point lies in both, and both curves are tangent there to the vector field. Their tangent lines coincide, so they do not span the plane.
2. With $u = \tanh t$, $du = \operatorname{sech}^2 t \, dt$, and the integral is $\int_{-1}^1 u^2 \, du = \frac23$.
3. $\gamma / \delta > \frac{4 \cosh \pi}{3\sqrt2 \, \pi \cdot 2} = 1.7394$.
:::

::: answer chk:stm-center
1. The eigenvalues are $-1$ and $0$, so $E^c$ is the $y$-axis. Put $x = h(y) = c y^2 + d y^4 + \cdots$ in $h'(y) y^3 = -h(y) + y^2$: the coefficient of $y^2$ gives $c = 1$, and that of $y^4$ gives $2c = -d$. So $h(y) = y^2 - 2y^4 + \cdots$, and the reduced equation $y' = y^3$ shows that the origin is unstable.
2. On $x > 0$ the curves $y = C e^{1/x}$ that carry the solutions are unbounded as $x \to 0^+$ unless $C = 0$. By local invariance backwards in time, a centre manifold over a small interval $(0, x_0]$ contains the arc of such a curve through each of its points. It is also the graph of a function that tends to $0$ at $0$. So $C = 0$.
3. Yes. $E^u = 0$, and the reduced equation $x' = x^2$ has $0$ unstable, since solutions with $x > 0$ move away. So the origin is unstable.
:::

## Exercises

::: solution exr:stm-linear-sets
For $\operatorname{diag}(3, \frac13)$, $W^u(0)$ is the $x$-axis and $W^s(0)$ the $y$-axis. The second matrix has the eigenvalues $\frac{3 \pm \sqrt5}{2}$, that is $2.618$ and $0.382$, with the eigenvectors $(1, \frac{\sqrt5 - 1}{2})$ and $(1, -\frac{1 + \sqrt5}{2})$. $W^u(0)$ is the line through the first and $W^s(0)$ the line through the second. The third matrix is a sink: $W^s(0) = \mathbb{R}^2$ and $W^u(0) = \{ 0 \}$.
:::

::: solution exr:stm-conjugate-sets
1. If $f^k(x) \to p$, then $g^k(h(x)) = h(f^k(x)) \to h(p)$ by the continuity of $h$. The converse uses $h^{-1}$, which conjugates $g$ to $f$. The unstable sets follow from $h \circ f^{-1} = g^{-1} \circ h$.
2. $h(f(x, y)) = (2x, \, \frac12 y + x^2 - 4c x^2)$ and $A h(x, y) = (2x, \, \frac12 y - \frac c2 x^2)$. They agree when $1 - 4c = -\frac c2$, that is $c = \frac27$.
3. For $A$, $W^s(0)$ is the $y$-axis and $W^u(0)$ the $x$-axis. Their preimages under $h$ are $W^s(0) = \{ x = 0 \}$ and $W^u(0) = \{ y = \frac27 x^2 \}$.
:::

::: solution exr:stm-henon-tangents
$DH(p_+)$ has the rows $(-2.8 \cdot 0.6314, 1) = (-1.7678, 1)$ and $(0.3, 0)$, with the eigenvalues $\lambda_u = -1.9237$ and $\lambda_s = 0.1559$. From the second row an eigenvector for $\lambda$ is $(1, 0.3 / \lambda)$: $(1, -0.1559)$ for $\lambda_u$ and $(1, 1.9237)$ for $\lambda_s$. Since $\lambda_u \lambda_s = -0.3$, the two slopes are $-\lambda_s$ and $-\lambda_u$. The tangent lines at $p_+ = (0.6314, 0.1894)$ are
$$ W^u : \ y - 0.1894 = -0.1559 \, (x - 0.6314) , \qquad W^s : \ y - 0.1894 = 1.9237 \, (x - 0.6314) , $$
and the stable line is the steeper one.
:::

::: solution exr:stm-flow-sets
On $y = c x^2$, $y' = 2c x x' = -2c x^2$, while the system asks for $y' = y + x^2 = (c + 1) x^2$. So $c = -\frac13$. Let $w = y + \frac13 x^2$. Then $w' = y + x^2 - \frac23 x^2 = w$, so $w = w_0 e^t$. A solution tends to $0$ only if $w_0 = 0$, and on $w = 0$ we have $x = \xi e^{-t} \to 0$ and $y = -\frac13 x^2 \to 0$. So $W^s(0)$ is the parabola $y = -\frac13 x^2$. Backwards, $x = \xi e^{-t}$ is unbounded unless $\xi = 0$, and on the $y$-axis $y = y_0 e^t \to 0$ as $t \to -\infty$. So $W^u(0)$ is the $y$-axis.
:::

::: solution exr:stm-cone-check
1. $A(v_u, v_s) = (3 v_u, \frac12 v_s)$ and $|\frac12 v_s| \le \frac12 |v_u| = \frac16 |3 v_u|$. In the Euclidean norm, $|Av|^2 \ge 9 v_u^2$ and $|v|^2 = v_u^2 + v_s^2 \le 2 v_u^2$, so $|Av| \ge \frac{3}{\sqrt2} |v|$.
2. The image of $(v_u, v_s)$ is $(3v_u + 0.1 v_s, \, 0.1 v_u + 0.5 v_s)$. With $t = v_s / v_u \in [-1, 1]$ the ratio of the two parts is $|0.1 + 0.5t| / |3 + 0.1t|$, which is largest at $t = 1$. So $\gamma' = \frac{0.6}{3.1} = \frac{6}{31} = 0.1935$.
:::

::: solution exr:stm-invariance-maps
1. The graph is invariant when $f(x, \sigma(x)) = (2x, \frac12 \sigma(x) + x^3)$ lies on it, that is $\sigma(2x) = \frac12 \sigma(x) + x^3$. For $\sigma = c x^3$ this reads $8c = \frac c2 + 1$, so $c = \frac{2}{15}$. Let $w = y - \frac{2}{15} x^3$. Then $w \circ f = \frac12 y + x^3 - \frac{16}{15} x^3 = \frac12 w$, so $w(f^{-k}(z)) = 2^k w(z)$, and a backward orbit tends to $0$ only if $w = 0$. On $w = 0$ the backward orbit is $(x / 2^k, \frac{2}{15} x^3 / 8^k) \to 0$. So the unstable set is the curve $y = \frac{2}{15} x^3$.
2. $f(x, 0) = (2x, 0)$, so the $x$-axis is invariant, and it is the unstable manifold. A curve $x = \tau(y)$ is invariant when $\tau(\frac12 y) = 2\tau(y) + y^2$. For $\tau = c y^2$ this reads $\frac c4 = 2c + 1$, so $c = -\frac47$, and the stable manifold is $x = -\frac47 y^2$.
:::

::: solution exr:stm-linear-graph-transform
1. $A(x, sx) = (2x, \, x + \frac s2 x)$, which lies on the line of slope $\frac{1 + s/2}{2} = \frac12 + \frac s4$.
2. The map $s \mapsto \frac12 + \frac s4$ is a contraction with the fixed point $\frac23$, so $s_k = \frac23 (1 - 4^{-k})$ from $s_0 = 0$, and $s_k - \frac23 = -\frac23 \cdot 4^{-k}$. The line $y = \frac23 x$ is spanned by $(3, 2)$, the eigenvector of $A$ for the eigenvalue $2$: $A(3, 2) = (6, 4)$. The rate $\frac14$ is the ratio $\frac{1/2}{2}$ of the stable to the unstable eigenvalue.
:::

::: solution exr:stm-perron-flow
Here $B = \operatorname{diag}(-1, 1)$, $G_s = 0$ and $G_u(x, y) = x^2$. The equation is
$$ x(t) = e^{-t} \xi , \qquad y(t) = -\int_t^\infty e^{t - \tau} x(\tau)^2 \, d\tau . $$
With $x(\tau) = \xi e^{-\tau}$ the integral is $\xi^2 e^t \int_t^\infty e^{-3\tau} \, d\tau = \frac13 \xi^2 e^{-2t}$, so $y(t) = -\frac13 \xi^2 e^{-2t} = -\frac13 x(t)^2$. At $t = 0$ the bounded solutions start on $y = -\frac13 x^2$, as in @exr:stm-flow-sets.
:::

::: solution exr:stm-twisted
1. The reflection $S(\theta)$ equals $R(\theta) S(0)$, and $S(0) R(\phi) = R(-\phi) S(0)$. So $R(-\phi) S(\theta) R(\phi) = R(\theta - \phi) R(-\phi) S(0) = S(\theta - 2\phi)$. Rotations commute with each other, and $J = R(\frac\pi2)$.
2. Write $w = (u, z)$, $\tilde w = R(-\theta/2) w$ and $M(\theta)$ for the matrix of @eq:stm-twisted. Since $\theta' = 1$, $\frac{d}{dt} R(\theta/2) = \frac12 J R(\theta/2)$, so $w' = \frac12 J w + R(\theta/2) \tilde w'$. Hence
$$ \tilde w' = R(-\tfrac\theta2) M(\theta) R(\tfrac\theta2) \tilde w - \tfrac12 J \tilde w = \big( -0.05 \, I - 0.15 \, S(0) \big) \tilde w , $$
by part 1, and $S(0) = \operatorname{diag}(1, -1)$ gives $\tilde u' = -0.2 \tilde u$ and $\tilde z' = 0.1 \tilde z$.
3. The same computation with $\tilde w = R(-\theta) w$ gives the same diagonal system. After one turn $R(2\pi) = I$, so the Poincaré map is $(u, z) \mapsto (e^{-0.4\pi} u, e^{0.2\pi} z)$, with the positive multipliers $0.2846$ and $1.8745$. The stable manifold is the set where $\tilde z = 0$, the line in the direction $(\cos\theta, \sin\theta)$ in the half-plane at angle $\theta$. It makes a full turn as $\theta$ goes around, so it closes up as an annulus, and so does the unstable manifold.
:::

::: solution exr:stm-nonhyperbolic
For $x_0 < 0$, $x(t) = x_0 / (1 - x_0 t)$ tends to $0$ as $t \to \infty$, and $y(t) = y_0 e^{-t} \to 0$. For $x_0 > 0$, $x(t)$ blows up at $t = 1/x_0$. For $x_0 = 0$, the solution tends to $0$. So $W^s(0)$ is the closed half-plane $x \le 0$. No neighbourhood of $0$ in it is homeomorphic to an open interval or an open disc, so it is not a manifold near $0$. The eigenvalues of the derivative at $0$ are $0$ and $-1$, so the equilibrium is not hyperbolic, which @thm:stm-stable-manifold-flows assumes.
:::

::: solution exr:stm-pendulum-heteroclinic
1. $\frac{d}{dt} 4 \arctan e^t = \frac{4 e^t}{1 + e^{2t}} = 2 \operatorname{sech} t$. With $\theta / 2 = 2 \arctan e^t - \frac\pi2$, $\cos\frac\theta2 = \sin(2 \arctan e^t) = \frac{2 e^t}{1 + e^{2t}} = \operatorname{sech} t$, so $\theta' = 2 \cos\frac\theta2$. Differentiating, $\theta'' = -\sin\frac\theta2 \, \theta' = -2 \sin\frac\theta2 \cos\frac\theta2 = -\sin\theta$. As $t \to -\infty$, $\arctan e^t \to 0$ and $\theta \to -\pi$; as $t \to \infty$, $\arctan e^t \to \frac\pi2$ and $\theta \to \pi$.
2. At $t = 0$ the solution passes through $(\theta, \theta') = (0, 2)$, so this point lies in $W^u((-\pi, 0)) \cap W^s((\pi, 0))$, a heteroclinic point. On the cylinder $-\pi$ and $\pi$ are the same point, and $(0, 2)$ is homoclinic to it.
:::

::: solution exr:stm-center-family
1. Put $h(x) = x^2 + c x^4 + \cdots$ into $h'(x) \big( a x^3 + x h(x) \big) = -h(x) + x^2$. The left side is $2(a + 1) x^4 + O(x^6)$ and the right side $-c x^4 + O(x^6)$, so $c = -2(a + 1)$. The reduced equation is $x' = a x^3 + x h(x) = (a + 1) x^3 - 2(a + 1) x^5 + O(x^7)$.
2. By @thm:stm-center-manifold the origin is asymptotically stable for $a < -1$ and unstable for $a > -1$.
3. For $a = -1$ and $y = x^2$, $x' = -x^3 + x^3 = 0$ and $y' = -x^2 + x^2 = 0$. The parabola is a curve of equilibria and a centre manifold, and the reduced equation is $x' = 0$, for which $0$ is stable but not asymptotically stable. By @thm:stm-center-manifold the origin is stable. It is not asymptotically stable, since the equilibria $(x_0, x_0^2)$ come arbitrarily close to it.
:::

::: solution exr:stm-pendulum-melnikov
1. The unperturbed field is $f = (y, -\sin\theta)$, the perturbation is $g = (0, \gamma\cos t - \delta y)$, and $f \wedge g = y \, (\gamma \cos t - \delta y)$. Along the upper separatrix $y = 2 \operatorname{sech} t$,
$$ M(t_0) = 2\gamma \int_{\mathbb{R}} \operatorname{sech} t \cos(t + t_0) \, dt - 4\delta \int_{\mathbb{R}} \operatorname{sech}^2 t \, dt = 2\pi\gamma \operatorname{sech}\tfrac\pi2 \cos t_0 - 8\delta , $$
since the part with $\sin t$ is odd and $\int \operatorname{sech}^2 t \, dt = 2$.
2. For $\delta = 0$, $M(t_0) = 2\pi\gamma \operatorname{sech}\frac\pi2 \cos t_0 = 2.5041 \, \gamma \cos t_0$ has the simple zeros $t_0 = \pm\frac\pi2$ for every $\gamma > 0$. By @thm:stm-melnikov the manifolds cross transversally for small $\varepsilon > 0$. The lower separatrix gives the same with the opposite sign.
3. $M$ has simple zeros when $2\pi\gamma \operatorname{sech}\frac\pi2 > 8\delta$, that is $\gamma / \delta > \frac{4 \cosh(\pi/2)}{\pi} = 3.1948$.
:::

::: solution exr:stm-duffing-frequency
1. Write the threshold as $R(\omega) = \frac{4}{3\sqrt2\,\pi} \cdot \frac{\cosh(\pi\omega/2)}{\omega}$. As $\omega \to 0$ the factor $1/\omega$ blows up, and as $\omega \to \infty$ the factor $\cosh(\pi\omega/2)$ grows exponentially. The forcing term of $M$ is $\int y_0(t) \cos\omega(t + t_0) \, dt$. A slow force is nearly constant during the passage along the loop. Since $y_0$ is odd, the constant part does no net work: the energy gained on the way out is returned on the way back. A fast force oscillates many times during the passage, and its work averages out; for the analytic loop the integral is exponentially small in $\omega$.
2. With $x = \pi\omega/2$, $R$ is a constant times $\cosh x / x$, whose derivative $(x \sinh x - \cosh x)/x^2$ vanishes where $x \tanh x = 1$. Bisection gives $x = 1.1997$, so $\omega = 2x/\pi = 0.7637$, and the smallest threshold is $R = 0.7113$, a little below the value $0.7530$ at $\omega = 1$.
:::

::: solution exr:stm-compute-henon
1. One branch has $11311$ points and the length $15.58$, the other $12082$ points and the length $16.34$. After $4$, $6$ and $8$ pieces one branch has the lengths $0.0186$, $0.238$ and $2.48$, so the length grows by a factor of about $3.5$ per piece. Each piece is the image of the previous one under $f \circ f$, which stretches the curve near $p_+$ by $\mu^2 = 3.70$. Far from $p_+$ the stretching varies along the curve, and the curve folds.
2. All $2000$ points lie within $0.011$ of the computed points of the curve, $99.6$ per cent within $0.01$, and the mean distance is $0.0005$. The attractor lies along the unstable manifold, as @fig:stm-opening shows.
3. Since $\mu < 0$, $f$ maps each branch to the other. The segment from $a$ to $f(a)$ runs across $p_+$, its images do not join into a curve, and the pieces jump between the two branches.
:::

::: solution exr:stm-lean
The map sends $(x, y)$ to $(\frac x2, 2y - \frac74 x^2)$, and $w \circ f = 2y - \frac74 x^2 - \frac14 x^2 = 2w$ is a polynomial identity, which `ring` proves after unfolding. If $w = 0$, then $w \circ f = 0$, which is the invariance of the parabola. For the iterates, `Function.iterate_succ_apply'` writes $f^{[k+1]}(p)$ as $f(f^{[k]}(p))$, and the induction hypothesis finishes the step. The Mathlib names were checked against the Mathlib source; a compiled check of the file is still to come.

```lean
import Mathlib

/-- The map f(x, y) = (x/2, 2y - 7x²/4) of the parabola example. -/
noncomputable def stmF (p : ℝ × ℝ) : ℝ × ℝ := (p.1 / 2, 2 * p.2 - 7 / 4 * p.1 ^ 2)

/-- The function w(x, y) = y - x² doubles along the map. -/
theorem stmF_doubles (p : ℝ × ℝ) :
    (stmF p).2 - (stmF p).1 ^ 2 = 2 * (p.2 - p.1 ^ 2) := by
  simp only [stmF]
  ring

/-- The parabola y = x² is invariant. -/
theorem stmF_parabola (p : ℝ × ℝ) (h : p.2 = p.1 ^ 2) :
    (stmF p).2 = (stmF p).1 ^ 2 := by
  have hw := stmF_doubles p
  rw [h, sub_self, mul_zero, sub_eq_zero] at hw
  exact hw

/-- Along an orbit, w(f^k(p)) = 2^k w(p). -/
theorem stmF_iterate (k : ℕ) (p : ℝ × ℝ) :
    (stmF^[k] p).2 - (stmF^[k] p).1 ^ 2 = 2 ^ k * (p.2 - p.1 ^ 2) := by
  induction k generalizing p with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply', stmF_doubles, ih, pow_succ]
    ring
```
:::

::: solution exr:stm-hadamard
1. Hadamard considers a point transformation of the plane near a fixed point whose multipliers are real, one greater than $1$ and one less than $1$ in modulus. This is a saddle of a differentiable map. @thm:stm-unstable-manifold asks only for a $C^1$ diffeomorphism and a hyperbolic fixed point, in any dimension.
2. He takes a curve through the fixed point, tangent to the expanding direction, and applies the transformation repeatedly; the successive images converge to an invariant curve. This is the iteration $\sigma_{k+1} = \Gamma\sigma_k$ of @prop:stm-global-graph, with the image of a graph read as a new graph.
3. The note indicates that the same method gives invariant surfaces in higher dimensions. @prop:stm-global-graph and @thm:stm-unstable-manifold prove this in $\mathbb{R}^n$, where the graphs are maps from $E^u$ to $E^s$. The reader should check the precise wording in the note.
:::

::: solution exr:stm-perron-paper
1. Perron studies $x' = Bx + g(t, x)$ where $g(t, x)$ is small compared with $\lVert x \rVert$ near $0$, uniformly in $t$. If $B$ has $k$ eigenvalues with negative real parts and none on the imaginary axis, the solutions that tend to $0$ form a family with $k$ parameters, the initial stable parts.
2. He writes the solutions as fixed points of an integral equation that integrates the stable part forwards from the initial time and the unstable part backwards from infinity. This is @eq:stm-perron-flow, and he solves it by successive approximation.
3. The contraction step of @thm:stm-stable-manifold-flows uses only a bound on the Lipschitz constant of $G$ in $z$, and works when this bound holds uniformly in $t$. The conclusion becomes a stable set that depends on the initial time. For each $t_0$, the solutions that start at time $t_0$ and tend to $0$ start on the graph of a map $\psi_{t_0}$ from $E^s$ to $E^u$. The smoothness step through the time-one map needs an autonomous system.
:::
