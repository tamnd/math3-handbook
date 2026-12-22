---
title: Solutions
---

## Answers to the checks

::: answer chk:emx-opening
1. With $m = u(x_0)$ we have $-\Delta u(x_0) \le 0$, so the left side of @eq:emx-at-maximum is at most $cm$.
2. No. At an interior maximum $u' = 0$ and $u'' \le 0$, so $-u'' + 5u' \ge 0$. But the right side is $-1$.
3. $u = \sin x \sin y$: each second derivative gives the factor $-1$, so $-\Delta u = 2u$.
:::

::: answer chk:emx-weak
1. The continuous function $w$ has a maximum on $\bar U$ because $\bar U$ is compact. Also $\max_{\bar U} e^{k x_1}$ must be finite.
2. For $c \ge 0$: $u \le \max u_+ = 2$ and $u \ge -\max u_- = -3$. So for these numbers $-3 \le u \le 2$, and $c = 0$ gives nothing better. For boundary values between $1$ and $2$ the case $c \ge 0$ gives only $0 \le u \le 2$, and $c = 0$ gives $1 \le u \le 2$.
3. $u' = -4x^3$ and $u'' = -12 x^2$. So $-a u'' = 4 |x|^3$ and $b u' = -4 |x|^3$ for $x \ne 0$. At $0$ both terms are $0$. The operator is not uniformly elliptic: $a(x) \to 0$ for $x \to 0$, so there is no $a_0 > 0$.
4. $-\Delta u + cu = 0$ with $c = u^2 \ge 0$. So $\max_{\bar U} |u| = \max_{\partial U} |u|$.
:::

::: answer chk:emx-strong
1. The inequality $L_+ h < 0$ needs a lower bound for $|x|$, because the good term is $-4k^2 a_0 |x|^2$. At the center $h$ has a maximum, and $L_+ h \ge 0$ there.
2. Here $-\Delta u = -2 < 0$, so $u$ is not a supersolution for $c = 0$. For $-\Delta u + cu \ge 0$ we need $c \ge 2 / x_1^2$, and this is not bounded near the line.
3. $u = 1$ in one ball and $u = 0$ in the other.
4. $w = 1 - u \ge 0$ satisfies $-\Delta w = -u (1 - u)(1 + u)$, so $-\Delta w + u(1 + u) w = 0$ with a bounded coefficient. By @cor:emx-positive $w > 0$ or $w = 0$ in $U$. The same argument holds for $1 + u$, because $-u$ is a solution too.
:::

::: answer chk:emx-negative
1. For $\mu = \pi^2$ the function $w = \sin \pi x$ is positive in $U$ and $Lw = 0$. But $u = \sin \pi x$ satisfies $Lu \le 0$ and $u \le 0$ at the ends, and $u > 0$ inside.
2. For $n = 2$ we have $C_2^2 = \frac18$, and $\gamma = 1$. So we need $|U| < 8$, that is, $r < \sqrt{8 / \pi} = 1.596$. The true limit is $r = \sqrt{5.783} = 2.405$.
3. Here $k = 1$, and $100 ( e^d - 1 ) < 1$ gives $d < \ln 1.01 = 0.00995$. The cosine allows $d < \frac{\pi}{10} = 0.314$.
:::

::: answer chk:emx-weak-solutions
1. Yes. The function $u_+$ is in $H^1(U)$, continuous on $\bar U$ and $0$ on $\partial U$. So it is in $H_0^1(U)$ by @prop:esb-zero-boundary.
2. In $c u v_k \ge 0$: where $v_k > 0$ we have $u > k \ge 0$.
3. Yes. By @cor:emx-solvability $L$ maps $H_0^1(U)$ one to one onto $H^{-1}(U)$, with a bounded inverse. The transpose of this map is $L^*$, because its form is $a^*(v, u) = a(u, v)$. So $L^*$ has the same property.
4. With $\beta = -B$ the formula gives $u(0) = \frac{e^{-B} - 1 + B}{B^2} \approx \frac1B$. The drift to the center brings the cold of the boundary in.
:::

::: answer chk:emx-bernstein
1. With $F = G = 0$ the right side is $\frac{2n + 16}{R^2} M^2 \to 0$. So $\nabla u = 0$, and $u$ is constant. This is Liouville's theorem.
2. By @eq:emx-bochner $\Delta |\nabla u|^2 \ge -2 f'(u) |\nabla u|^2 \ge 0$. Use @thm:emx-weak in $U$ with $L = -\Delta$.
3. The equation for $\nabla u$ comes from differentiating the equation for $u$, and the derivatives of $A$ enter.
:::

::: answer chk:emx-moving-planes
1. For $0.4 \le x_1 \le 1$. At $x_1 = 1$ the value is $4 \cdot 0.4 \cdot 0.6 = 0.96$.
2. On the curved part of $\partial \Sigma_\lambda$. There $u(x) = 0$ and $u(x^\lambda) > 0$, so $w_\lambda$ is not negative and not zero everywhere.
3. Let $m$ be a point where $u$ is largest. The function $u(2m - x)$ satisfies the same equation with the same value and the same derivative $0$ at $m$. By uniqueness for the initial value problem $u(x) = u(2m - x)$. If $m > 0$, then $u(2m - 1) = u(1) = 0$ at an interior point, which contradicts $u > 0$. In the same way $m < 0$ is impossible, so $m = 0$. The argument used only $u'(m) = 0$. So $0$ is the only point in $(-1, 1)$ with $u' = 0$, and $u' < 0$ for $x > 0$.
4. Yes, if $f(0) < 0$. On $(-\pi, \pi)$ the function $u = 1 + \cos x$ is a solution for $f(s) = s - 1$, and $u'(\pi) = 0$. If $f(0) \ge 0$, then $-\Delta u + cu = f(0) \ge 0$ with the bounded function $c = -\frac{f(u) - f(0)}{u}$, and @cor:emx-positive gives $\varphi'(R) < 0$.
:::

::: answer chk:emx-iteration
1. $f$ decreases on $[\frac12, 1]$. So from $u_{k-1} \le u_k$ we cannot conclude $f(u_{k-1}) \le f(u_k)$.
2. $\underline u = 0$ and $\bar u = 1$, since $f(0) = 1 \ge 0$, $f(1) = 0$, and $0 \le 1$ on $\partial U$. So there is a solution with $0 \le u \le 1$. It is not $0$, because $f(0) \ne 0$.
3. The identity becomes $(\lambda_1 - \mu) \int u \varphi_1 \, dx = |\mu| \int u^2 \varphi_1 \, dx$. Both sides are positive, and this is no contradiction. For $\mu < 0$ we have $f(u) = |\mu| u (u - 1) > 0$ for $u > 1$, and solutions with large values can exist.
4. For $\mu' > \mu$ we have $-u'' = \mu u (1 - u) \le \mu' u (1 - u)$. With the supersolution $1$ there is a solution for $\mu'$ that is at least $u$. So in a better lake the density is at least as large everywhere, once we know that the positive solution is unique.
:::

::: answer chk:emx-computing
1. The rows are $16 \cdot (-1, 2, -1, 0, 0)$, $16 \cdot (0, -1, 2, -1, 0)$ and $16 \cdot (0, 0, -1, 2, -1)$. Beside the diagonal the signs are right, the sums are $0$, and from each row one can go to the left neighbor until the point $x = 0$ is reached.
2. $h \le \frac{1}{50}$, so at least $50$ intervals. The layer has the width $\frac{1}{100}$, which is smaller than $h$. So the grid has no point in it. For $h = \frac1{50}$ the scheme gives $0$ at the last interior point, and the solution there is about $e^{-2} = 0.135$. The right signs do not give accuracy.
3. The four corners. No interior point has a corner as its neighbor.
:::

## Solutions to the exercises

::: solution exr:emx-ellipse
Let $u = s \big( 1 - \frac{x^2}{a^2} - \frac{y^2}{b^2} \big)$. Then $-\Delta u = 2s \big( \frac{1}{a^2} + \frac1{b^2} \big)$, so $s = \frac{a^2 b^2}{2 (a^2 + b^2)}$. This is the only solution by @cor:emx-comparison. Its largest value is $s$, at the center. For $a \to \infty$ it tends to $\frac{b^2}2$, the largest value for the strip $|y| < b$.
:::

::: solution exr:emx-signs
The coefficients $c$ are $3$, $-1$, $x_1$, $|x|^2$ and $u^2$. In 1, 4 and 5 we have $c \ge 0$, and @thm:emx-weak for $u$ and $-u$ gives $u = 0$. In 2 and 3 we have only $c \ge -1$. The ball lies between two planes at the distance $2$, and $2 < \pi$. By @exr:emx-narrow with $\gamma = 1$ and $a_0 = 1$ again $u = 0$.
:::

::: solution exr:emx-not-unique
In the square $(0, \pi \sqrt2)^2$ the function $\sin \frac{x}{\sqrt2} \, \sin \frac{y}{\sqrt2}$ is $0$ on the boundary, and $-\Delta u = (\frac12 + \frac12) u$. In $\mathbb{R}^3$ let $u = \frac{\sin r}{r}$ with $r = |x|$. For a radial function $\Delta u = \frac1r (ru)''$, so $-\Delta u = \frac{\sin r}{r} = u$. The function is smooth at $0$, because its power series has only even powers of $r$. It is $0$ for $r = \pi$. So in the ball $B_\pi$ the functions $u$ and $0$ are two solutions.
:::

::: solution exr:emx-two-domains
By @cor:emx-comparison $u \ge 0$ in $U$. So on $\partial V$ we have $v = 0 \le u$, and in $V$ the two right sides are equal. Hence $v \le u$ in $V$. In a disc of radius $r$ the solution is $\frac14 (r^2 - |x|^2)$. The disc of radius $1$ lies in the square, and the disc of radius $\sqrt2$ contains it. So $\frac14 \le u(0) \le \frac12$. The true value is about $0.295$.
:::

::: solution exr:emx-narrow
*Part 1.* Let $\kappa = \sqrt{\gamma / a_0}$ and $w = \cos \big( \kappa (x_1 - \frac d2) \big)$. In the closed strip $\kappa |x_1 - \frac d2| \le \frac{\kappa d}2 < \frac\pi2$, so $w > 0$ on $\bar U$. We have $Lw = (a_{11} \kappa^2 + c) w \ge (a_0 \kappa^2 - \gamma) w = 0$. Use @prop:emx-supersolution.

*Part 2.* For $n = 1$ let $U = (0, \pi / \sqrt\gamma)$ and $u = \sin \sqrt\gamma x$. For $n \ge 2$ let $U = (0, d') \times (0, \ell)^{n-1}$ with $\pi / \sqrt\gamma < d' < d$, and $u = \sin \frac{\pi x_1}{d'} \prod_{j \ge 2} \sin \frac{\pi x_j}{\ell}$. Then $u > 0$ in $U$, $u = 0$ on $\partial U$ and $Lu = \big( \frac{\pi^2}{d'^2} + \frac{(n-1) \pi^2}{\ell^2} - \gamma \big) u$. Since $\frac{\pi^2}{d'^2} < \gamma$, this is at most $0$ for large $\ell$.
:::

::: solution exr:emx-strip
Let $0 < \kappa < \frac\pi d$, $m = \kappa / \sqrt{n - 1}$ and
$$ w(x) = \cos \big( \kappa (x_1 - \tfrac d2) \big) \prod_{j = 2}^n \cosh (m x_j) . $$
Then $\Delta w = ( -\kappa^2 + (n - 1) m^2 ) w = 0$. The cosine is at least $\delta = \cos \frac{\kappa d}2 > 0$ in $\bar S$, so $w \ge \delta \cosh (m \max_{j \ge 2} |x_j|)$. Let $u \le M$ and $\varepsilon > 0$. Choose $\rho$ with $\varepsilon \delta \cosh (m \rho) \ge M$. In the box $S \cap \{ |x_j| < \rho, \ j \ge 2 \}$ the function $u - \varepsilon w$ satisfies $-\Delta (u - \varepsilon w) \le 0$, and it is at most $0$ on the boundary. So $u \le \varepsilon w$ in the box. This holds for all large $\rho$, so $u \le \varepsilon w$ in $S$. Let $\varepsilon \to 0$ at each point.

The function $\sin \frac{\pi x_1}d \, \cosh \frac{\pi x_2}d$ is harmonic, positive in $S$ and $0$ on $\partial S$. It is not bounded.
:::

::: solution exr:emx-corner
*Part 1.* For $\nu = -(\cos \theta, \sin \theta)$ with $0 < \theta < \frac\pi2$ the quotient is $\frac{0 - u(-t\nu)}{t} = t \cos \theta \sin \theta \to 0$.

*Part 2.* Let $\alpha = \frac\pi\omega$. The function $u = -r^\alpha \sin \alpha \theta$ is harmonic and negative in the sector, and $0$ on its sides. The quotient is $t^{\alpha - 1} \sin \alpha \theta$. It tends to $0$ for $\alpha > 1$, to $\sin \theta > 0$ for $\alpha = 1$, and to $\infty$ for $\alpha < 1$. So the limit is positive exactly for $\omega \ge \pi$. These are the sectors with an interior ball at $0$.
:::

::: solution exr:emx-cubic
For two solutions $u, v$ the difference $w = u - v$ satisfies
$$ -\Delta w + (u^2 + uv + v^2) w = 0 , \qquad u^2 + uv + v^2 \ge 0 , $$
and $w = 0$ on $\partial U$. By @thm:emx-weak $w = 0$. The theorem does not ask that $c$ is bounded.

Let $C$ be the constant on the right side of the bound. Then $-\Delta C + C^3 = C^3 \ge f$ and $C \ge g$. For $w = u - C$ we get $-\Delta w + (u^2 + uC + C^2) w = f - C^3 \le 0$ and $w \le 0$ on $\partial U$. So $u \le C$. The same argument for $-u$ gives $u \ge -C$.

The term $u^3$ takes heat away at each point, and it is as large as $f$ when $u = f^{1/3}$. So the balance does not need the walls.
:::

::: solution exr:emx-large-drift
*Part 1.* By @eq:emx-exponential with $a_0 = 1$ and $k = 2\beta$ we have $L e^{k x_1} \le -k (k - \beta) e^{k x_1} = -2 \beta^2 e^{2 \beta x_1} \le -2 \beta^2 e^{-2 \beta R}$. So $z = \frac{e^{2 \beta R}}{2 \beta^2} ( e^{2 \beta R} - e^{2 \beta x_1} )$ satisfies $Lz \ge 1$, and $z \ge 0$ on $\bar U$. Comparison gives $|u| \le z \le \frac{e^{2\beta R}}{2 \beta^2} ( e^{2 \beta R} - e^{-2 \beta R} )$, and this is the bound.

*Part 2.* Let $z = \frac{x_1 + R}{\beta_1}$. Then $Lz = \frac{b_1}{\beta_1} \ge 1$ and $z \ge 0$, so $|u| \le z \le \frac{2R}{\beta_1}$. A wind that blows in one direction carries the heat out, and a stronger wind makes $u$ smaller. In @ex:emx-outward the drift points away from the center on both sides. There it only keeps the cold of the walls away.
:::

::: solution exr:emx-touching
*Part 1.* Let $L_+ = L + c_-$. Its last coefficient is $c + c_- = c_+ \ge 0$, and $L_+ u = Lu + c_- u \ge 0$. So $L_+ (-u) \le 0$, and $-u$ has the maximum $M = 0$ at $x_1$. The theorem for $c \ge 0$ and $M \ge 0$ gives $u = 0$.

*Part 2.* Let $w = v - u \ge 0$. The fundamental theorem of calculus, along the segment from $(u, \nabla u)$ to $(v, \nabla v)$, gives
$$ f(x, v, \nabla v) - f(x, u, \nabla u) = -c \, w - b \cdot \nabla w , $$
where $c$ and $b$ are integrals of $-\partial_s f$ and $-\nabla_p f$ over the segment. They are continuous in $U$. So $-\Delta w + b \cdot \nabla w + cw = 0$. Suppose that $w(x_1) = 0$, and let $x_2 \in U$. Join $x_1$ and $x_2$ by a curve in $U$. A small neighborhood $V \Subset U$ of the curve is open and connected, and $b$ and $c$ are bounded in $V$. By part 1 $w = 0$ in $V$, so $w(x_2) = 0$.

*Part 3.* At a point where $u = v$ and $u \le v$ we also have $u' = v'$. So $u$ and $v$ solve the same initial value problem, and the theorem of Picard and Lindelöf gives $u = v$. It needs only $u = v$ and $u' = v'$ at one point, and not the order $u \le v$. For $n \ge 2$ this is false: the harmonic functions $x_1 x_2$ and $0$ have the same value and the same gradient at $0$.
:::

::: solution exr:emx-convex-direction
Let $\bar \lambda = \sup_U x_1$ and $\Sigma_\lambda = U \cap \{ x_1 > \lambda \}$ for $0 < \lambda < \bar \lambda$. A line in the direction $e_1$ that meets $U$ meets it in an interval $(-\ell, \ell)$, by the convexity and the symmetry. If $\lambda < x_1 < \ell$, then $-\ell < 2\lambda - x_1 < \ell$. So $x^\lambda \in U$ for $x \in \Sigma_\lambda$, and $x^\lambda \in \bar U$ for $x \in \bar \Sigma_\lambda$. The equation for $w_\lambda$ is the same as before.

*Boundary values.* On the plane $w_\lambda = 0$. A point $x \in \partial \Sigma_\lambda$ with $x_1 > \lambda$ is in $\partial U$, so $u(x) = 0$ and $w_\lambda(x) = u(x^\lambda) \ge 0$. This is enough for step 2.

*Each component.* Let $V$ be a component of $\Sigma_\lambda$, and suppose $w_\lambda \ge 0$. Take $x \in V$ and move it in the direction $e_1$ to the end $y$ of its interval, $y_1 = \ell$. The path stays in $V$ until $y$. Since $-\ell < 2\lambda - \ell < \ell$, the image $y^\lambda$ is in $U$, and $w_\lambda(y) = u(y^\lambda) > 0$. So $w_\lambda$ is not $0$ in $V$, and @cor:emx-positive gives $w_\lambda > 0$ in $V$. A point $x_0 \in U$ of the plane is the boundary point of a small half ball that lies in one component. This half ball contains an interior ball at $x_0$, and as before $\partial_1 u(x_0) < 0$.

*The moving plane.* Steps 2 and 3 use only the volume of $\Sigma_\lambda$, a compact set $K$, and the uniform continuity of $u$ on $\bar U$. They do not change. At the end $w_\lambda \ge 0$ for all $\lambda \in (0, \bar \lambda)$. So $\partial_1 u < 0$ for $x_1 > 0$, and $\lambda \to 0$ gives $u(-x_1, x') \ge u(x)$ for $x_1 > 0$. The function $u(-x_1, x')$ satisfies the same hypotheses, and so equality holds. Step 4 with all directions is not possible here.
:::

::: solution exr:emx-serrin
Write $\lambda = \lambda^*$, $\Sigma = \Sigma_\lambda$ and $T = \{ x_1 = \lambda \}$.

*Part 1.* By continuity $\bar \Sigma' \subset \bar U$, so $w$ is defined on $\bar \Sigma$. It is harmonic, because $\Delta u = -1$ at $x$ and at $x^\lambda$. By @cor:emx-comparison $u \ge 0$, and $u > 0$ in $U$ by @cor:emx-positive. On $T$ we have $w = 0$, and on the rest of $\partial \Sigma$ we have $w = u(x^\lambda) \ge 0$. So $w \ge 0$, and @cor:emx-positive gives the alternative in each component.

*Part 2.* Let $p \in \partial \Sigma \cap \partial U$ with $p_1 > \lambda$ and $p^\lambda \in \partial U$. Near $p$ the cap is on one side of a surface of class $C^2$, so $p$ is a boundary point of one component $V$ and has an interior ball in $V$. We have $w(p) = 0$. Near $p^\lambda$ the set $\Sigma'$ lies in $U$ and touches $\partial U$, so the two boundaries have the same normal there. Hence the outward normal derivative of $u(x^\lambda)$ at $p$ is $\partial_\nu u (p^\lambda) = -\kappa$, and that of $u$ at $p$ is $-\kappa$ too. So $\partial_\nu w(p) = 0$. If $w > 0$ in $V$, this contradicts @cor:emx-positive. So $w = 0$ in $V$.

*Part 3, derivatives.* On $\partial U$ near $0$ the gradient of $u$ is $\kappa$ times the inward normal, so
$$ \partial_n u = \frac{\kappa}{\sqrt{1 + |\nabla \psi|^2}} , \qquad \partial_i u = -\frac{\kappa \, \partial_i \psi}{\sqrt{1 + |\nabla \psi|^2}} \quad (i < n) \qquad \text{at } (x', \psi(x')) . $$
We differentiate along $x_j$, $j < n$, at $x' = 0$, where $\nabla \psi = 0$. This gives $\partial_{nj} u(0) = 0$ and $\partial_{ij} u(0) = -\kappa \, \partial_{ij} \psi(0)$. The function $w(x) = u(-x_1, x_2, \dots) - u(x)$ is odd in $x_1$. So at $0$ only the derivatives $\partial_1 w = -2 \partial_1 u = 0$ and $\partial_{1j} w = -2 \partial_{1j} u$ with $j \ge 2$ can be different from $0$. For $j = n$ the last one is $0$. For $2 \le j < n$ it is $2 \kappa \, \partial_{1j} \psi(0)$. The image of the cap lies in $U$, so $\psi(x_1, x_2, \dots) - \psi(-x_1, x_2, \dots) \ge 0$ for small $x_1 > 0$. By Taylor's formula the left side is $2 x_1 \sum_{j = 2}^{n - 1} \partial_{1j} \psi(0) \, x_j + o(|x'|^2)$. The $x_j$ can have both signs, so $\partial_{1j} \psi(0) = 0$. Hence $w(x) = o(|x|^2)$.

*Part 3, comparison.* Let $w > 0$ in the component $V$ at $0$. For small $r$ the ball $B_r(y)$, $y = r e_n$, lies in $U$ and touches $\partial U$ only at $0$, and its half with $x_1 > 0$ is in $V$. Let $D$ be the half ring $x_1 > 0$, $\frac r2 < |x - y| < r$, and $h = x_1 \big( e^{-k|x-y|^2} - e^{-kr^2} \big)$. Since $y_1 = 0$, we get
$$ \Delta h = x_1 e^{-k|x - y|^2} \big( 4k^2 |x - y|^2 - 2kn - 4k \big) > 0 \quad \text{in } D $$
for large $k$. On the half sphere $|x - y| = \frac r2$, $x_1 \ge 0$, we have $w \ge \delta x_1$ for some $\delta > 0$: at the points with $x_1 = 0$, which are in $U$, the derivative $\partial_1 w$ is positive by @cor:emx-positive, and elsewhere $w > 0$. So $w \ge \varepsilon h$ there for small $\varepsilon > 0$. On the rest of $\partial D$ we have $h = 0 \le w$. By comparison $w \ge \varepsilon h$ in $D$. At $x = (t, 0, \dots, 0, t)$ we have $|x - y|^2 = r^2 - 2rt + 2t^2$, so $h(x) = t e^{-kr^2} ( e^{2krt - 2kt^2} - 1 ) \ge k r e^{-kr^2} t^2$ for small $t > 0$. This contradicts $w = o(|x|^2)$. So $w = 0$ in $V$.

*Part 4.* Now $w = 0$ in a component $V$ of the cap. On the part of $\partial V$ outside $T$ we have $u(x^\lambda) = u(x) = 0$, so $x^\lambda \in \partial U$. Let $V'$ be the image of $V$ and $W = V \cup V' \cup (U \cap T \cap \partial V)$. This set is open: around a point of $U \cap T \cap \partial V$ a small ball has one half in $V$ and the other in $V'$. The boundary points of $W$ are in $\partial U$, so $W$ is also closed in $U$. Since $U$ is connected, $W = U$, and $U$ is symmetric in $T$.

The direction $e_1$ was arbitrary. So for each direction $e$ the set $U$ is symmetric in a plane orthogonal to $e$. This plane contains the center of mass of $U$, which we call $0$. So $U$ is invariant under all reflections in planes through $0$, and these take each point of a sphere around $0$ to each other point. As $U$ is open and connected, it is a ball $B_R$ or a ring $\{ \rho < |x| < R \}$. In a ring the image of the cap would leave $U$ before the plane comes to $0$, namely for $2\lambda - R < \rho$. Then $\lambda^* > 0$, and the plane of symmetry would not contain $0$. So $U$ is a ball.
:::

::: solution exr:emx-logistic-unique
*Part 1.* By @prop:emx-logistic each such solution satisfies $0 < u < 1$. So it lies between the subsolution $0$ and the supersolution $1$, and $u \le v$ for $v = u_{\max}$. We test the equation of $u$ with $v$ and the equation of $v$ with $u$. The left sides are equal, so
$$ 0 = \mu \int_U \big( u (1 - u) v - v (1 - v) u \big) \, dx = \mu \int_U u v (v - u) \, dx . $$
The integrand is not negative, and $uv > 0$. So $u = v$.

*Part 2.* From @eq:emx-logistic-test $\int u^2 \varphi_1 = \big( 1 - \frac{\lambda_1}\mu \big) \int u \varphi_1$. By the Cauchy-Schwarz inequality $\big( \int u \varphi_1 \big)^2 \le \int u^2 \varphi_1 \int \varphi_1$. We divide by $\int u \varphi_1 > 0$. For $\mu \to \lambda_1$ the weighted mean of $u_\mu$ tends to $0$: the population dies out continuously, and not by a jump.
:::

::: solution exr:emx-cube
Let $Q' = Q \cap \{ x_n > 0 \}$, and let $z$ be the comparison function. We have $|\varphi| \le M$, $|\Delta \varphi| \le F$ and $\varphi = 0$ for $x_n = 0$. Further
$$ -\Delta z = -\frac{M}{d^2} \big( 2 (n - 1) - 2 (n - 1) \big) + F = F . $$
On the boundary of $Q'$: for $0 \le x_n \le d$ we have $x_n ( nd - (n - 1) x_n ) \ge 0$ and $x_n (d - x_n) \ge 0$, so $z \ge 0$. For $|x_i| = d$ with $i < n$ we have $z \ge M$. For $x_n = d$ the bracket is at least $d^2$, so $z \ge M$. Hence $|\varphi| \le z$ on $\partial Q'$, and by @cor:emx-comparison in $Q'$. (If $u$ is not continuous on $\bar Q$, use a smaller cube and let it grow.) For $x' = 0$ and $x_n \to 0$
$$ |\partial_n u(0)| = \lim \frac{|\varphi(0, x_n)|}{x_n} \le \lim \Big( \frac{M}{d^2} \big( nd - (n - 1) x_n \big) + \frac F2 (d - x_n) \Big) = \frac nd M + \frac d2 F . $$
:::

::: solution exr:emx-gidas
*Part 1.* Let $\lambda_0 = \frac{\rho + R}2$ and $\lambda_0 \le \lambda < R$. A point $x$ of the cap $\Sigma_\lambda = \{ |x| < R, x_1 > \lambda \}$ has $x^\lambda_1 = 2\lambda - x_1 > 2 \lambda_0 - R = \rho$, so $|x^\lambda| > \rho$. As in a ball $|x^\lambda| < |x| < R$. So the cap and its image are in $A$. On the curved part $u(x) = 0$ and $x^\lambda \in A$, except for the point $x = R e_1$ if $\lambda = \lambda_0$. So $w_\lambda \ge 0$ on $\partial \Sigma_\lambda$, and it is not $0$ everywhere. The steps 1 to 3 of the proof work for all $\lambda > \lambda_0$, and by continuity $w_{\lambda_0} \ge 0$. The claim in step 1 gives $\partial_1 u < 0$ at the points of $A$ with $x_1 = \lambda$, for $\lambda_0 \le \lambda < R$. At $x = r e_1$ this is the radial derivative, and each direction can be $e_1$.

So the maximum has $|x| < \frac{\rho + R}2$. In @fig:emx-annulus (b) it has $1 < |x| < \frac32$.

*Part 2.* For $x \in \Sigma_\lambda$ with $\lambda > 0$ we have $|x^\lambda| < |x|$, so $f(|x^\lambda|, s) \ge f(|x|, s)$. Hence
$$ -\Delta w_\lambda = f(|x^\lambda|, u(x^\lambda)) - f(|x|, u(x)) \ge f(|x|, u(x^\lambda)) - f(|x|, u(x)) = -c_\lambda w_\lambda $$
with $|c_\lambda| \le \gamma$. So $-\Delta w_\lambda + c_\lambda w_\lambda \ge 0$. The small volume principle and @cor:emx-positive need only this inequality. Boundary values and the steps 2 to 4 stay as they are.
:::

::: solution exr:emx-sliding
*Part 1.* Let $D_\tau = (-a, a - \tau) \times \omega$. In $D_\tau$ we have $-\Delta w_\tau + c_\tau w_\tau = 0$ with $|c_\tau| \le \gamma$, the Lipschitz constant of $f$. Now the boundary. For $x_1 = -a$ and $y \in \omega$ we have $w_\tau = u(-a + \tau, y) + 1 > 0$. For $x_1 = a - \tau$ we have $w_\tau = 1 - v(a - \tau, y) \ge 0$. For $y \in \partial \omega$ the two functions have the same increasing boundary values, so $w_\tau \ge 0$. The function $w_\tau$ is of class $C^2$ on $\bar D_\tau$.

For $\tau$ near $2a$ the volume of $D_\tau$ is small, and @prop:emx-small-volume gives $w_\tau \ge 0$. Let $\tau^*$ be the infimum of all $\tau$ such that $w_\sigma \ge 0$ for all $\sigma \in [\tau, 2a)$, and suppose $\tau^* > 0$. By continuity $w_{\tau^*} \ge 0$. It is not $0$ near $x_1 = -a$, and $D_{\tau^*}$ is connected. So $w_{\tau^*} > 0$ by @cor:emx-positive. Choose a compact $K \subset D_{\tau^*}$ such that the rest has less than half of the allowed volume. For $\tau < \tau^*$ close to $\tau^*$ we have $w_\tau > 0$ on $K$, and $|D_\tau \setminus K|$ is smaller than the allowed volume. On the boundary of $D_\tau \setminus K$ we have $w_\tau \ge 0$. So $w_\tau \ge 0$ in $D_\tau$. This contradicts the choice of $\tau^*$, and $\tau^* = 0$.

*Part 2.* For $\tau \to 0$ part 1 gives $u \ge v$. With $u$ and $v$ exchanged $v \ge u$. So $u = v$. Then $w_\tau = u(x + \tau e_1) - u(x) \ge 0$, and by the argument above it is positive in $D_\tau$ for each $\tau > 0$. So $u$ increases strictly in $x_1$.
:::

::: solution exr:emx-first-mu
With $100$ intervals the program gives $9.88$ on $(0, 1)$. The grid has $\lambda_1 = 40000 \sin^2 \frac{\pi}{200} = 9.869$, and the interval has $\pi^2 = 9.870$. With $20 \times 20$ squares it gives $19.72$. The grid has $\lambda_1 = 3200 \sin^2 \frac{\pi}{40} = 19.698$, and the square has $2 \pi^2 = 19.739$.

The bisection has the accuracy $0.01$. For $\mu$ a little larger than $\lambda_1$ the solution is close to $s \varphi_1$, and @eq:emx-logistic-test gives $s = \big( 1 - \frac{\lambda_1}\mu \big) \int \varphi_1^2 / \int \varphi_1^3$. For $\varphi_1 = \sin \pi x$ the quotient of the integrals is $\frac{3\pi}8 = 1.178$. So $s < 0.001$ if $\mu - \lambda_1 < 0.0084$. On the square the quotient is $1.178^2 = 1.388$, and the number is $0.014$. The answer is too large by these amounts. Near $\lambda_1$ the iteration is also slow, because each step changes the iterates by a factor close to $1$.
:::

::: solution exr:emx-lean-maximum
At a local maximum $u' = 0$. Since $u'' > 0$, the point is also a local minimum. So $u$ is constant near the point, and $u'' = 0$ there.

```lean
import Mathlib

theorem no_local_max (u : ℝ → ℝ) (hu : ContDiffOn ℝ 2 u (Set.Ioo 0 1))
    (h : ∀ x ∈ Set.Ioo (0 : ℝ) 1, -deriv (deriv u) x < 0) :
    ∀ x ∈ Set.Ioo (0 : ℝ) 1, ¬ IsLocalMax u x := by
  intro x hx hmax
  have hc : ContinuousAt u x := hu.continuousOn.continuousAt (isOpen_Ioo.mem_nhds hx)
  have hpos : 0 < deriv (deriv u) x := by linarith [h x hx]
  have hmin := isLocalMin_of_deriv_deriv_pos hpos hmax.deriv_eq_zero hc
  have heq : u =ᶠ[nhds x] fun _ => u x := by
    filter_upwards [hmax, hmin] with y h1 h2 using le_antisymm h1 h2
  have h0 : deriv (deriv u) x = 0 := by
    rw [heq.deriv.deriv_eq]
    simp
  linarith
```
:::
