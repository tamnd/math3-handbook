---
title: Solutions
---

## Check yourself

::: answer chk:jac-opening
1. At most $\varepsilon = \frac{\pi}{180} = 0.01745$, after the length $\frac{\pi}{2}$.
2. $\sinh r = 100$, so $r = 5.298$.
3. $f(r) = a \sin\frac{r}{a}$.
:::

::: answer chk:jac-equation
1. $J = \cos t \, E(t)$. Let $\sigma$ be the great circle with $\sigma'(0) = E(0)$. In the great $S^2$ of $\gamma$ and $\sigma$ the great circles that start orthogonally to $\sigma$ all meet at the two poles of $\sigma$, for $t = \pm\frac{\pi}{2}$.
2. Only $(t - a)\gamma'(t)$.
3. $J'' - R(J, \gamma')\gamma' = 0$. The solutions stay the same.
:::

::: answer chk:jac-dexp
1. By $\frac{\sinh 2}{2} = 1.813$. A vector parallel to $v$ keeps its length.
2. $J(t) = t\gamma'(t)$, with $J(1) = \gamma'(1)$ of length $|v|$.
3. $\frac{\pi}{\sqrt{k}}$ (for $n \ge 2$). At this distance $\mathrm{sn}_k = 0$, so $d\exp_p$ is not invertible.
:::

::: answer chk:jac-conjugate
1. $\gamma(\pi), \gamma(2\pi), \dots, \gamma(5\pi)$, each with multiplicity $n - 1$.
2. No. The derivative of $\exp_p$ is invertible at each point of $B_\rho(0)$.
3. One point, because $c' = 0$ by @eq:jac-envelope.
:::

::: answer chk:jac-growth
1. $0.01 \, (\frac{1}{2} - \frac{4}{6} \cdot \frac{1}{8}) = 0.00417$.
2. $|J(2)| \ge 6$, since $|J|$ is convex with $|J(0)| = 0$.
3. It gives $(|J|^2)' > 0$ for small $t > 0$. The field $(1 - t)w$ in $\mathbb{R}^n$ has a zero, but $J(0) \ne 0$.
:::

::: answer chk:jac-volume
1. $U = \frac{1}{a} \cot\frac{t}{a}$ times the identity, and $\theta = \big( a \sin\frac{t}{a} \big)^{n-1}$.
2. The function $\varphi = \theta^{1/(n-1)}$ is concave with $\varphi = t + O(t^2)$ near $0$. So it lies below its tangent $t$ at $0$.
3. The eigenvalues are real, so $\operatorname{tr} U^2$ is a sum of squares $\mu_a^2$. For a rotation by $90^\circ$ we have $\operatorname{tr} U^2 = -2$.
:::

::: answer chk:jac-cartan
1. $\bar{K}(\varphi(q)) = K(q)$ for all $q \in B_\rho(p)$, with the map $\varphi$ of @eq:jac-cartan-map.
2. There are $n$ for $\bar{p}$ and $\frac{n(n-1)}{2}$ for $L$. The sum is $\frac{n(n+1)}{2}$.
3. The map $\varphi$ needs $(\exp_p)^{-1}$, and the last step needs that each vector at $q$ is some $J(1)$.
:::

::: answer chk:jac-killing
1. The first gives $\gamma'$, up to a constant. The second, about $\gamma(0)$, gives $\sin t \, E(t)$ with the parallel unit field $E \perp \gamma'$.
2. $\gamma(\frac{\pi}{2})$ and $\gamma(\frac{3\pi}{2})$ with multiplicity $1$, and $\gamma(\pi)$ and $\gamma(2\pi)$ with multiplicity $5$.
3. Here $S_\nu$ is the number $\frac{\cos\beta}{r}$. If $\cos\beta > 0$, the focal point is at $t = \frac{r}{\cos\beta}$, on the axis of the circle. Otherwise there is none.
:::

::: answer chk:jac-computing
1. For even $n$, since the multiplicity is $n - 1$.
2. Yes. The multiplicity $2n - 1$ is odd.
3. Take $v = \nu$ and a basis $E_a$ of $T_pS$, and start with $A = 1$ and $B = -S_\nu$.
:::

## Exercises

::: solution exr:jac-euclidean
$R = 0$ and constant fields are parallel, so $J'' = 0$ and $J(t) = u + tw$ with $u, w \in \mathbb{R}^n$. For $\gamma(t) = p + tv$ take the lines $f(s, t) = p + su + t(v + sw)$.
:::

::: solution exr:jac-equator
$K = \frac{1}{4}$ along the equator, so $f'' + \frac{1}{4} f = 0$ and $f = 2\sin\frac{t}{2}$. The first zero is at $2\pi$, where the equator is back at its first point. In general the zero is at $c\pi$. This is after half a turn exactly if $c > 1$.
:::

::: solution exr:jac-tangential
$(f\gamma')'' = f''\gamma'$ and $R_\gamma(f\gamma') = 0$. So the equation is $f'' = 0$, and $f = \alpha + \beta t$. If $f$ has two zeros, then $f = 0$.
:::

::: solution exr:jac-product-conjugate
Let $s$ be the length of the part of $\gamma'$ that is tangent to $S^2$. For $s = 0$ all Jacobi fields are linear, and there is no conjugate point. For $s > 0$ the fields of @ex:jac-product-density are $\frac{\sin st}{s} E_1$ and $tE_2$. A combination vanishes at $t > 0$ only if the part along $E_2$ is $0$ and $\sin st = 0$. So the conjugate points are at $t = \frac{k\pi}{s}$ for $k = 1, 2, \dots$, with multiplicity $1$.
:::

::: solution exr:jac-wronskian
The connection is metric, so
$$ \big( \langle J', V \rangle - \langle J, V' \rangle \big)' = \langle J'', V \rangle + \langle J', V' \rangle - \langle J', V' \rangle - \langle J, V'' \rangle = -\langle R_\gamma J, V \rangle + \langle J, R_\gamma V \rangle = 0 $$
by @eq:jac-symmetric. If $J$ and $V$ vanish at one point, then the constant is $0$, and $\langle J', V \rangle = \langle J, V' \rangle$ along all of $\gamma$.
:::

::: solution exr:jac-two-zeros
By @eq:jac-tangential $\langle J, \gamma' \rangle$ is a linear function $\alpha + \beta t$. It has two zeros, so it is $0$.
:::

::: solution exr:jac-sphere-determinant
Let $r = |v| > 0$ and $\gamma(t) = \exp_p(tv/r)$. The derivative carries $v/r$ to $\gamma'(r)$. By @prop:jac-dexp and @prop:jac-constant it carries a unit vector $w \perp v$ to $\frac{\sin r}{r} E(r)$. The images of an orthonormal basis are orthogonal, so the determinant is $\pm\big( \frac{\sin r}{r} \big)^{n-1}$, with the sign $+$ if the basis at $\gamma(r)$ is chosen by parallel transport. For $n \ge 2$ it is $0$ exactly if $|v| = k\pi$ with $k = 1, 2, \dots$
:::

::: solution exr:jac-conjugate-symmetric
Let $\gamma \colon [0, b] \to M$ go from $p$ to $q$, and let $\bar{\gamma}(t) = \gamma(b - t)$. For a field $J$ along $\gamma$ let $\bar{J}(t) = J(b - t)$. Then $\bar{J}'' (t) = J''(b - t)$. The term $R(J, \gamma')\gamma'$ has the factor $\gamma'$ twice, so the change of its sign has no effect. Hence $J \mapsto \bar{J}$ is an isomorphism from the Jacobi fields along $\gamma$ with zeros at both ends to those along $\bar{\gamma}$. The two spaces have the same dimension.
:::

::: solution exr:jac-revolution
1. Let $e = \frac{1}{f} \partial_\theta$. Then $\gamma' = \cos\psi \, \partial_r + \sin\psi \, e$, and $N = -\sin\psi \, \partial_r + \cos\psi \, e$ is a parallel unit field orthogonal to $\gamma'$. So $\partial_\theta = f \sin\psi \, \gamma' + f \cos\psi \, N$. The first coefficient is the constant $c$ of @eq:rgeo-clairaut, as @eq:jac-tangential demands. The second is $f r'$.
2. By part 1 the field $f(r(t)) \, r'(t) \, N$ is a Jacobi field. It vanishes at $t_1$ and $t_2$. It is not the zero field, because $f > 0$ and $r$ is not constant.
:::

::: solution exr:jac-boundary-values
The map $J \mapsto (J(0), J(b))$ from the space of Jacobi fields to $T_{\gamma(0)}M \times T_{\gamma(b)}M$ is linear, and both spaces have dimension $2n$. A field in its kernel vanishes at both ends, so it is $0$, because the ends are not conjugate. So the map is bijective.

On a great circle with $b = \pi$ each Jacobi field with $J(0) = 0$ has $J(\pi) = \beta\pi\gamma'(\pi)$. For $w \perp \gamma'(\pi)$, $w \ne 0$, there is no field with $u = 0$. For $w = 0$ there are the fields $\sin t \, E$ for all parallel $E \perp \gamma'$.
:::

::: solution exr:jac-cpn-ball
By @ex:rgeo-cpn $\exp_p$ is a diffeomorphism on the ball of radius $\frac{\pi}{2}$. The density in @eq:jac-cpn is the same for all directions. So by @eq:jac-polar-volume the volume is
$$ \mathrm{vol}(S^{2n-1}) \int_0^r \sin^{2n-1} t \cos t \, dt = \frac{2\pi^n}{(n-1)!} \cdot \frac{\sin^{2n} r}{2n} = \frac{\pi^n}{n!} \sin^{2n} r . $$
For $r = \frac{\pi}{2}$ this is $\frac{\pi^n}{n!}$, the volume of all of $\mathbb{C}P^n$. What the ball leaves out is a $\mathbb{C}P^{n-1}$, a set of volume $0$.
:::

::: solution exr:jac-linear-growth
Take $dx^2 + f(x)^2 dy^2$ on $\mathbb{R}^2$ with $f(x) = 1 + x^4$. Then $K = -\frac{f''}{f} = -\frac{12x^2}{1 + x^4} \le 0$, and $K = 0$ only for $x = 0$. Let $\gamma(t) = (0, t)$. It is a geodesic of unit speed, because $f(0) = 1$ and $f'(0) = 0$. Along it $K = 0$, so $J'' = 0$ and $J = tE$ with a parallel field $E$. Hence $|J(t)| = t \, |J'(0)|$. Each open set around a point of $\gamma$ contains points with $K < 0$.
:::

::: solution exr:jac-biinvariant
1. For left-invariant fields $R(X, Y)Z = -\frac{1}{4} [[X, Y], Z]$ (@exr:lcc-lie-group with $c = \frac{1}{2}$). So $R_\gamma Y = -\frac{1}{4} [[Y, X], X] = -\frac{1}{4} [X, [X, Y]]$. The matrix in a left-invariant frame is constant. A field with the components $y(t)$ in this frame has the derivative $y' + \frac{1}{2} (\operatorname{ad} X) y$. So the parallel fields are $e^{-\frac{t}{2} \operatorname{ad} X} y_0$. This matrix commutes with $(\operatorname{ad} X)^2$, so $R_\gamma$ is the same constant matrix in a parallel frame.
2. The map $\operatorname{ad} X$ is skew. So its eigenvalues are $0$ and pairs $\pm i\lambda_j$ with $\lambda_j > 0$, and each pair gives a plane in the Lie algebra on which $R_\gamma = \frac{1}{4} \lambda_j^2$. The Jacobi fields with $J(0) = 0$ are sums of fields $\sin(\frac{1}{2} \lambda_j t) E$ with $E$ parallel in one of these planes, and $tE$ with $E$ in the kernel. So the conjugate points are at $t = \frac{2\pi k}{\lambda_j}$ for $k = 1, 2, \dots$ The multiplicity is twice the number of the $j$ with $\lambda_j t \in 2\pi\mathbb{Z}$, so it is even.
3. For the unit sphere $S^3$ we have $K = 1 = \frac{1}{4} |[X, Y]|^2$ for orthonormal $X, Y$ (@prop:rcur-biinvariant). So $\lambda = 2$, and the conjugate points are at $k\pi$ with multiplicity $2$.
:::

::: solution exr:jac-hypersurface-focal
1. By @eq:jac-centres the focal points are at $t = \frac{1}{\kappa_i}$ for the positive $\kappa_i$. The least of these numbers belongs to the largest $\kappa_i$, which is $\kappa$.
2. Let $x(s)$ be a curve in $S$ with $x(0) = p$ and $x'(0) = X$, and let $h(s) = |x(s) - q|^2$. Then $h'(0) = -2t \langle X, \nu \rangle = 0$ and
$$ h''(0) = 2|X|^2 + 2 \langle x''(0), p - q \rangle = 2|X|^2 - 2t \langle x''(0), \nu \rangle = 2 \big( |X|^2 - t \langle S_\nu X, X \rangle \big) , $$
because the normal part of $x''(0)$ is $\mathrm{II}(X, X)$. So $p$ is a critical point of $|x - q|^2$ on $S$ with the second derivative $2(1 - t\kappa_i)$ in the direction $e_i$. For $\kappa > 0$ and $t < \frac{1}{\kappa}$, and for $\kappa \le 0$ and all $t > 0$, it is positive in all directions, and $p$ is a strict local minimum. For $t > \frac{1}{\kappa} > 0$ it is negative in the direction of the eigenvector of $\kappa$.
:::

::: solution exr:jac-four-cusps
1. Let $p$ be the end of the first axis, and measure $\alpha$ from the second axis. The reflections in the two coordinate planes through the first axis are isometries of $E$ that fix $p$. They carry geodesics to geodesics and conjugate points to conjugate points. So $\rho(-\alpha) = \rho(\alpha)$ and $\rho(\pi - \alpha) = \rho(\alpha)$. The derivative of the first equation at $0$ and $\pi$, and of the second at $\pm\frac{\pi}{2}$, gives $\rho' = 0$ there.

    Near each of these directions $\rho'$ is an odd function. The function $\rho$ is analytic and not constant, so $\rho'$ changes its sign there. By the theorem these are all the cusps.
2. `TestCusps` finds four cusps in each case, with $180$ directions. For the half axes $1, 1.2, 1.5$ the values of $\rho$ go from $3.12016$ to $4.56143$ at $(1, 0, 0)$, from $2.88773$ to $4.75553$ at $(0, 1.2, 0)$ and from $3.57073$ to $4.41406$ at $(0, 0, 1.5)$. The other points are $(0.7821, 0.5127, 0.6804)$, $(-0.1621, 0.4249, 1.3816)$ and $(0.6442, 0, 1.1473)$ on this ellipsoid, and one point on each of the ellipsoids $2, 1.5, 1$ and $1, 1.1, 3$.
3. The interval of the values of $\rho$ shrinks to one point. The umbilic point is $(0.59330, 0, 1.20748)$. At $(0.6442, 0, 1.1473)$ the values go from $3.76254$ to $4.03088$, and at the nearer point $(0.5972, 0.0072, 1.2031)$ from $3.94474$ to $3.97905$. There are still four cusps, on a smaller and smaller curve. At the umbilic point all lengths are $3.96636$, and the curve is the opposite point.
:::

::: solution exr:jac-analytic
1. Let $c \colon [0, 1] \to M$ be a curve from $p \in U$. By @lem:rgeo-uniformly-normal and compactness there is a $\rho > 0$ such that $\exp$ is a diffeomorphism from the ball of radius $\rho$ onto $B_\rho(c(s))$ for each $s$.

    *One step.* Let $\psi$ be an isometry from a neighbourhood of $c(s)$ to an open set of $M'$. Let $\varphi_s = \exp_{\psi(c(s))} \circ \, d\psi \circ (\exp_{c(s)})^{-1}$ on $B_\rho(c(s))$. By @eq:rgeo-exp-isometry $\varphi_s = \psi$ near $c(s)$. The form $\varphi_s^* g' - g$ is analytic on the ball and vanishes near its centre. The ball is connected, so the form is $0$, and $\varphi_s$ is a local isometry on the whole ball.

    *Along a curve.* Choose $0 = s_0 < \dots < s_k = 1$ with $c([s_i, s_{i+1}]) \subset B_\rho(c(s_i))$. Start with $\psi = \varphi$ at $s_0$. In the step at $s_{i+1}$ take for $\psi$ the map $\varphi_{s_i}$ near $c(s_{i+1})$. The result is a local isometry near each point $c(s)$. By @thm:rgeo-isometry-rigidity it does not depend on the subdivision: the set of $s$ where two results agree near $c(s)$ is open and closed.

    *Independence of the curve.* If a curve $\tilde{c}$ with the same ends is close to $c$, then $\tilde{c}([s_i, s_{i+1}]) \subset B_\rho(c(s_i))$ too. The maps $\varphi_{s_i}$ and $\varphi_{s_{i+1}}$ agree near $\tilde{c}(s_{i+1})$, by rigidity on the part of the intersection of their balls that is connected with $c(s_{i+1})$. So $\tilde{c}$ gives the same result at the end. Hence a homotopy with fixed ends does not change the result. Since $M$ is simply connected, $\Phi(c(1)) = \varphi_{s_k}(c(1))$ depends only on $c(1)$. It is a local isometry, and $\Phi = \varphi$ on $U$, by curves in $U$.
2. Part 1 for $\varphi^{-1}$ gives a local isometry $\Psi \colon M' \to M$. The map $\Psi \circ \Phi$ is the identity on $U$, so by rigidity it is the identity of $M$. In the same way $\Phi \circ \Psi$ is the identity. Without the condition on $M'$ this is false: for the plane $M$ and a flat torus $M'$ the map $\Phi$ is the projection, which is not injective.
3. Let $M = S^2$, and let $M'$ be $S^2$ with a metric that is changed in a small disc, so that $K$ is not constant. The identity of an open set outside of the disc is an isometry. A local isometry $\Phi \colon M \to M'$ would have an image that is open and compact. So $\Phi$ would be surjective, and $M'$ would have $K = 1$ everywhere. Ambrose assumes instead that $\varphi$ has a property like @eq:jac-cartan along all broken geodesics from $p$: the parallel transports along corresponding broken geodesics carry $R$ to $R'$.
:::

::: solution exr:jac-hundred
The test `TestHundred` uses the points `Point(p, q)` with $\cos p = 1 - \frac{2i - 1}{100}$ and $q = 2\pi i\sqrt{2}$, and the angle $2\pi i\sqrt{3}$ of the direction, for $i = 1, \dots, 100$. The least length is $2.85839$, the largest is $4.84296$, and the mean is $3.89149$. Half the step changes no length by more than $10^{-8}$.

On this ellipsoid $K$ goes from $\frac{a^2}{b^2 c^2} = 0.30864$ to $\frac{c^2}{a^2 b^2} = 1.56250$. The numbers $\pi/\sqrt{K}$ are $5.65487$ and $2.51327$, and all lengths lie between them. This is always so. For example let $K \le k$, let $f$ be the solution of @eq:jac-surface with the first zero $t_0$, and let $g = \mathrm{sn}_k$. Then $(f'g - fg')' = (k - K)fg \ge 0$ as long as $f, g \ge 0$. If $t_0 < \frac{\pi}{\sqrt{k}}$, then $f'(t_0) g(t_0) \ge 0$. But $f'(t_0) < 0$ and $g(t_0) > 0$. The other bound follows with the roles of $f$ and $g$ exchanged.
:::

::: solution exr:jac-lean
The rule for products gives $(-kf)g + f'g' - \big( f'g' + f(-kg) \big)$, and `ring` shows that this is $0$.

```lean
example (k f g f' g' : ℝ → ℝ) (hf : ∀ t, HasDerivAt f (f' t) t)
    (hf' : ∀ t, HasDerivAt f' (-k t * f t) t) (hg : ∀ t, HasDerivAt g (g' t) t)
    (hg' : ∀ t, HasDerivAt g' (-k t * g t) t) (t : ℝ) :
    HasDerivAt (fun s => f' s * g s - f s * g' s) 0 t :=
  (((hf' t).mul (hg t)).sub ((hf t).mul (hg' t))).congr_deriv (by ring)
```
:::
