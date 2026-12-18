---
title: Solutions
---

## Check yourself

::: answer chk:sst-idea
1. $g(x) - f(x) = 0.1x$ has the supremum $0.1$ on $[0, 1]$, and its derivative is $0.1$. So $d_1(f, g) = 0.1 + 0.1 = 0.2$.
2. Yes. Let $\alpha = \log 3 / \log 2$ and $h(x) = \operatorname{sign}(x) |x|^\alpha$, a homeomorphism of $\mathbb{R}$. Then $h(2x) = 2^\alpha h(x) = 3h(x)$, so $h \circ f = g \circ h$ for $f(x) = 2x$ and $g(x) = 3x$. There is no contradiction: $h'(0) = 0$, so the inverse of $h$ is not differentiable at the fixed point $0$, and $h$ is not a smooth conjugacy.
3. Let $\varepsilon > 0$. If $\alpha$ is rational, choose an irrational $\beta$ with $|\alpha - \beta| < \varepsilon$, and if $\alpha$ is irrational, a rational one. Then $d_1(R_\alpha, R_\beta) = |\alpha - \beta| < \varepsilon$. One of the two rotations has periodic points and the other has none, and a conjugacy maps periodic points to periodic points, so they are not conjugate.
:::

::: answer chk:sst-persistence
1. Here $p = 0$, $A = 2$ and $L = (2 - 1)^{-1} = 1$. On a ball of radius $r$, $d_1(f, g) = \delta \sup |\cos x| + \delta \sup |\sin x| = \delta(1 + \sin r)$, so @eq:sst-move gives $|p_g| \le 2\delta(1 + \sin r)$. One step of $\Phi$ from $0$ gives $\Phi(0) = -L(g(0) - 0) = -\delta$. The fixed point solves $x = -\delta \cos x$, so it is $-\delta + O(\delta^3)$; the bound is about twice the true distance.
2. Since $0.2 < 0.385$, there are three fixed points, the roots of $x^3 - x - 0.2 = 0$: $-0.879$, $-0.209$ and $1.088$. The outer two have $3p^2 > 1$ and attract; the middle one repels.
3. At an endpoint $p_i \pm r$ of $J_i$ inside $(0, 1)$, the mean value theorem and $|f' - 1| \ge c_1$ on $J_i$ give $|f(x) - x| \ge c_1 r$. With $\varepsilon \le c_1 r$ the change $|g(x) - f(x)| < \varepsilon$ cannot reverse this sign, so $g(x) - x$ still changes sign across $J_i$ and has a zero there. The bound $\varepsilon \le c_1$ by itself keeps $g' - 1$ away from $0$ on $J_i$, which gives at most one zero, but not that there is one.
:::

::: answer chk:sst-cat-map
1. $A(0.3, 0.9) = (1.5, 1.2)$, so $f_A(0.3, 0.9) = (0.5, 0.2)$. $A^{-1}(0.3, 0.9) = (-0.6, 1.5)$, so $f_A^{-1}(0.3, 0.9) = (0.4, 0.5)$.
2. $A^2 = \left(\begin{smallmatrix} 5 & 3 \\ 3 & 2 \end{smallmatrix}\right)$ and $A^3 = \left(\begin{smallmatrix} 13 & 8 \\ 8 & 5 \end{smallmatrix}\right)$, so $\det(A^3 - I) = 12 \cdot 4 - 8 \cdot 8 = -16$. The trace of $A^3$ is $18 = \lambda^3 + \lambda^{-3}$, and $18 - 2 = 16$, as @eq:sst-cat-count says.
3. No. Its only eigenvalue is $1$, which has modulus $1$. The map is $(x, y) \mapsto (x + y, y)$, so $f^k(x, y) = (x + ky, y)$. A point is periodic exactly when $ky \in \mathbb{Z}$ for some $k \ge 1$, that is, when $y$ is rational; $x$ is arbitrary.
:::

::: answer chk:sst-expanding
1. Yes. The lift $F(x) = 3x + 0.1 \sin 2\pi x$ has $F'(x) = 3 + 0.2\pi \cos 2\pi x \ge 3 - 0.2\pi = 2.37 > 1$, and $F(x + 1) - F(x) = 3$, so the degree is $3$.
2. Here $c = \frac12$. The orbit is $x_0 = 0.3$, $x_1 = 0.6 + 0.12 \sin 0.6\pi = 0.7141$, and $F(x_1) = 1.3113$, so $x_2 = 0.3113$. So $b_0 = 0$, $b_1 = 1$ and $b_2 = 0$, and $h(0.3)$ lies in $[\frac14, \frac38)$. The full value is $h(0.3) = 0.3353$.
3. Putting $x = 0$ in @eq:sst-expanding-equation gives $H(0) = H(F(0)) = 2H(0)$, so $H(0) = 0$. More generally, if $f(p) = p$, then $h(p) = h(f(p)) = E_2(h(p))$, so $h(p)$ is a fixed point of $E_2$, and the only one is $0$.
:::

::: answer chk:sst-peixoto
1. $\gamma(0) = 2\arctan 1 = \frac{\pi}{2}$. The line $x = 0$ is $t = 0$, where $\cosh t = 1$. So the unstable branch crosses at $y = 0.15 \cdot \frac{\pi}{2} = 0.236$ and the stable branch at $y = -0.15(\pi - \frac{\pi}{2}) = -0.236$.
2. Every orbit other than $0$ is a circle in both systems, run in the same direction, with the period $2\pi$ for the first and $\pi$ for the second. A conjugacy keeps periods, so they are not conjugate. The identity maps each orbit of the first onto an orbit of the second with the same direction, so they are topologically equivalent.
3. The equilibria are $(0, 0)$ and $(\pm 1, 0)$, with the linearizations $\operatorname{diag}(1, -1)$ and $\operatorname{diag}(-2, -1)$. So $(0, 0)$ is a hyperbolic saddle and $(\pm 1, 0)$ are hyperbolic sinks. Since $y = y_0 e^{-t}$, an orbit with $y_0 \ne 0$ is not closed, and on $y = 0$ there are no closed orbits but the equilibria. The only saddle is $(0, 0)$. The orbits leaving it are the segments $0 < x < 1$ and $-1 < x < 0$ of the $x$-axis, which tend to the sinks. So there is no saddle connection, and conditions 1 and 2 hold. On the boundary of the square the field points inwards, since $x' = \mp 6$ at $x = \pm 2$ and $y' = \mp 2$ at $y = \pm 2$.
:::

::: answer chk:sst-morse-smale
1. $\partial_x V = -2\pi \sin 2\pi x$ and $\partial_y V = 0$, so the critical points form the two circles $x = 0$ and $x = \frac12$. The Hessian is $\operatorname{diag}(-4\pi^2 \cos 2\pi x, 0)$, which is singular, so they are degenerate. They are not isolated either.
2. The orbits are the curves $\tan \pi y = k \tan \pi x$, and $(\frac14, \frac14)$ gives $k = 1$, the diagonal $y = x$. On $0 < x < \frac12$, $x' = 2\pi \sin 2\pi x > 0$, so the orbit starts at the maximum $(0, 0)$ as $t \to -\infty$ and ends at the minimum $(\frac12, \frac12)$.
3. A saddle connection has a saddle at each end by @def:sst-saddle-connection. An orbit from a source to a sink lies in the open unstable set of the source and the open basin of the sink. Their intersection is open, so nearby systems still have such orbits, and there is nothing to break.
:::

::: solution exr:sst-c1-distance
1. $g - f = 0.01 \sin 10x$ has the supremum $0.01$ on $[0, 1]$, and its derivative $0.1 \cos 10x$ has the supremum $0.1$ at $x = 0$. So $d_1(f, g) = 0.11$.
2. $g - f = \delta x^2 (1 - x)$ has its maximum $\frac{4}{27}\delta$ at $x = \frac23$. Its derivative $\delta(2x - 3x^2)$ lies between $-\delta$, at $x = 1$, and $\frac13 \delta$, at $x = \frac13$. So $d_1(f, g) = \frac{4}{27}\delta + \delta = \frac{31}{27}\delta$.
3. The lifts with periodic difference are $F$ and $G - k$ for integers $k$, and $G - 1 - F = 0.05 \sin 2\pi x$ gives the least value. Its supremum is $0.05$ and that of its derivative $0.1\pi \cos 2\pi x$ is $0.1\pi$. So $d_1(f, g) = 0.05 + 0.1\pi = 0.364$.
:::

::: solution exr:sst-cat-fixed
$A - I = \left(\begin{smallmatrix} 1 & 1 \\ 1 & 0 \end{smallmatrix}\right)$, so $(A - I)(x, y) = (x + y, x)$. If both coordinates are integers, then $x \in \mathbb{Z}$, so $x = 0$ in $[0, 1)$, and then $y \in \mathbb{Z}$, so $y = 0$. The only fixed point is $0$, and $|\det(A - I)| = |0 - 1| = 1$, as @lem:sst-lattice-count says.
:::

::: solution exr:sst-cat-fifth
In the coordinates $(5x, 5y)$ the map is $(i, j) \mapsto (2i + j, i + j) \bmod 5$. From $(1, 0)$ the orbit is
$$ (1, 0), (2, 1), (0, 3), (3, 3), (4, 1), (4, 0), (3, 4), (0, 2), (2, 2), (1, 4) , $$
and then $(1, 0)$ again. So the prime period is $10$, and $10$ of the $25$ points of $G_5$ lie on this orbit. After five steps the orbit is at $(\frac45, 0) = -(\frac15, 0)$. Indeed $A^5 = M^{10} \equiv F_4^2 I = 9I \equiv -I$ modulo $5$, so $f_A^5(x) = -x$ on all of $G_5$.
:::

::: solution exr:sst-linear-line
1. $f'(x) = 1 + a(1 - 2x)$ lies between $1 - |a|$ and $1 + |a|$, so $f' > 0$. With $f(0) = 0$ and $f(1) = 1$, $f$ is an increasing diffeomorphism of $[0, 1]$. Its fixed points solve $a x(1 - x) = 0$, so they are $0$ and $1$, with the multipliers $f'(0) = 1 + a$ and $f'(1) = 1 - a$.
2. Both multipliers differ from $1$, so both fixed points are hyperbolic, and @thm:sst-interval applies. For $a > 0$, $f(x) > x$ on $(0, 1)$, so every orbit inside increases to the attracting fixed point $1$, with $f'(1) = 1 - a < 1$.
3. For $a = 0$, $f$ is the identity. Every point is fixed with multiplier $1$, so the theorem does not apply, and the identity is not structurally stable: the maps of part 1 are arbitrarily near it and have only two fixed points.
:::

::: solution exr:sst-cat-period-two
1. $A^2 - I = \left(\begin{smallmatrix} 4 & 3 \\ 3 & 1 \end{smallmatrix}\right)$, with determinant $4 - 9 = -5$.
2. We need $4x + 3y \in \mathbb{Z}$ and $3x + y \in \mathbb{Z}$. Subtracting three times the second from the first gives $-5x \in \mathbb{Z}$, so $x = i/5$, and then $y \equiv -3x$. The five solutions are $0$, $(\frac15, \frac25)$, $(\frac25, \frac45)$, $(\frac35, \frac15)$ and $(\frac45, \frac35)$.
3. $f_A(\frac15, \frac25) = (\frac45, \frac35)$ and $f_A(\frac45, \frac35) = (\frac{11}{5}, \frac75) \equiv (\frac15, \frac25)$. Also $f_A(\frac25, \frac45) = (\frac85, \frac65) \equiv (\frac35, \frac15)$ and $f_A(\frac35, \frac15) = (\frac75, \frac45) \equiv (\frac25, \frac45)$. None of the four is fixed, since $0$ is the only fixed point (@exr:sst-cat-fixed), so they form two orbits of prime period $2$.
:::

::: solution exr:sst-cubic
1. $g_\varepsilon - f = -\varepsilon x$ has the supremum $|\varepsilon|$ on $[-1, 1]$, and its derivative is $-\varepsilon$. So $d_1(f, g_\varepsilon) = 2|\varepsilon|$.
2. The fixed points solve $x^3 = \varepsilon x$, so they are $0$ and $\pm\sqrt\varepsilon$. Since $g_\varepsilon'(x) = 1 + 3x^2 - \varepsilon$, the multipliers are $g_\varepsilon'(0) = 1 - \varepsilon \in (0, 1)$ and $g_\varepsilon'(\pm\sqrt\varepsilon) = 1 + 2\varepsilon > 1$. All three are hyperbolic; $0$ attracts and $\pm\sqrt\varepsilon$ repel.
3. For $\varepsilon < 0$ the equation $x(x^2 - \varepsilon) = 0$ has only the root $0$, since $x^2 - \varepsilon > 0$. So the maps $g_\varepsilon$ are arbitrarily near $f$, with one fixed point near $0$ for $\varepsilon < 0$ and three in every ball of radius greater than $\sqrt\varepsilon$ about $0$ for $\varepsilon > 0$. No choice of $r$ and $\varepsilon$ in @thm:sst-persistence can give exactly one fixed point in the ball for all of them. The number of fixed points near a non-hyperbolic fixed point is not stable.
:::

::: solution exr:sst-pendulum-connection
1. Along a solution, $\frac{d}{dt} E = y y' + \sin x \cdot x' = y(-\sin x) + y \sin x = 0$ for $\varepsilon = 0$. The saddles $(\pm\pi, 0)$ have $E = 1$, and $E = 1$ means $y^2 = 2(1 + \cos x) = 4\cos^2(x/2)$. On $-\pi < x < \pi$ the level set consists of the two curves $y = \pm 2\cos(x/2)$, which contain no equilibrium, so each is an orbit. On the upper curve $x' = y > 0$, so $x$ increases from $-\pi$ to $\pi$: the orbit runs from $(-\pi, 0)$ to $(\pi, 0)$. On the lower curve it runs back. Both are saddle connections.
2. $\frac{d}{dt} E = y(-\sin x - \varepsilon y) + y \sin x = -\varepsilon y^2$. Along an orbit that is not an equilibrium, $y$ vanishes only at isolated times, since $y \equiv 0$ on an interval forces $\sin x = 0$. So $E$ decreases strictly. An orbit from $(-\pi, 0)$ to $(\pi, 0)$ would have $E \to 1$ at both ends, which is impossible, and the same holds for the orbit back.
3. No. The damped fields are within $d_1 \le 3\varepsilon$ of the undamped one on the region $[-\pi, \pi] \times [-2, 2]$, they have no saddle connection, and an equivalence maps saddle connections to saddle connections. The centre at $0$ breaks too, as in @prop:sst-center.
:::

::: solution exr:sst-doubling-first-order
1. The conjugacy equation is $F_\varepsilon(x) + u_\varepsilon(F_\varepsilon(x)) = 2x + 2u_\varepsilon(x)$. Putting $u_\varepsilon = \varepsilon u_1 + O(\varepsilon^2)$ and $F_\varepsilon(x) = 2x + O(\varepsilon)$ and comparing the terms of order $\varepsilon$ gives $\sin 2\pi x + u_1(2x) = 2u_1(x)$. This is a formal computation: it assumes $u_1(F_\varepsilon(x)) = u_1(2x) + o(1)$, which holds since $u_1$ is continuous.
2. The terms have the bounds $2^{-k-1}$, so the series converges uniformly by the Weierstrass test, and $u_1$ is continuous and periodic. Then
$$ 2u_1(x) - u_1(2x) = \sum_{k \ge 0} 2^{-k} \sin(2^{k+1}\pi x) - \sum_{k \ge 0} 2^{-k-1} \sin(2^{k+2}\pi x) = \sin 2\pi x , $$
since the second sum is the first without its term $k = 0$. The solution in $P$ is unique, since the equation is the fixed point equation of the contraction $u \mapsto \frac12(\sin 2\pi x + u(2x))$.
3. $0.12 \cdot 0.665 = 0.080$, against the true $0.0635$. The value $\varepsilon = 0.12$ is not small, and the terms of higher order lower the first-order value by about $20$ per cent. The derivative of the term $k$ of $u_1$ has the size $\pi$ for every $k$, so the series of derivatives diverges. This is the roughness of $h - x$ in @fig:sst-expanding.
:::

::: solution exr:sst-gradient-torus
1. $\nabla V = (-2\pi \sin 2\pi x, \, -4\pi \sin 4\pi y)$ vanishes for $x \in \{0, \frac12\}$ and $y \in \{0, \frac14, \frac12, \frac34\}$. The Hessian is $\operatorname{diag}(-4\pi^2 \cos 2\pi x, \, -16\pi^2 \cos 4\pi y)$. The maxima are $(0, 0)$ and $(0, \frac12)$, with $V = 2$; the minima are $(\frac12, \frac14)$ and $(\frac12, \frac34)$, with $V = -2$; the saddles are $(\frac12, 0)$, $(\frac12, \frac12)$, $(0, \frac14)$ and $(0, \frac34)$, with $V = 0$. All eight are nondegenerate.
2. The flow is $x' = 2\pi \sin 2\pi x$, $y' = 4\pi \sin 4\pi y$, and the circles $x = \text{const}$ and $y = \text{const}$ through critical points are invariant. At $(\frac12, 0)$ and $(\frac12, \frac12)$ the $x$-direction contracts and the $y$-direction expands. Their unstable manifolds are the segments of $x = \frac12$ that end at the minima on either side, and their stable manifolds are the circles $y = 0$ and $y = \frac12$ without the maxima. At $(0, \frac14)$ and $(0, \frac34)$ the roles are exchanged: the unstable manifolds are the circles $y = \frac14$ and $y = \frac34$ without the minima, and the stable manifolds are the segments of $x = 0$ between the maxima.
3. The critical points are nondegenerate and there are no periodic orbits, so condition 1 holds. The unstable manifold of a saddle lies on $x = \frac12$ or on $y = \frac14, \frac34$, and the stable manifolds of the saddles lie on $y = 0, \frac12$ or on $x = 0$. These lines meet only at saddles, so the unstable manifold of a saddle meets the stable manifold of another saddle nowhere. All other meetings are with the open basin of a minimum or the open unstable set of a maximum, and are transverse. So the flow is Morse-Smale.
:::

::: solution exr:sst-persistence-family
1. $D_x f_\mu(p) - 1 = 0.2(1 - 3p^2)$ and $\partial_\mu f_\mu = 0.2$, so @eq:sst-branch gives $p'(\mu) = -0.2/(0.2(1 - 3p^2)) = 1/(3p^2 - 1)$. Differentiating $\mu = p^3 - p$ gives $1 = (3p^2 - 1)p'$, the same.
2. $f_0'(1) = 0.6$, so $L = -2.5$. The change from $f_0$ to $f_{0.01}$ is the constant $0.002$, so $d_1 = 0.002$, and @eq:sst-move gives $|p_g - 1| \le 2 \cdot 2.5 \cdot 0.002 = 0.01$. The constants of the proof are $\eta = 0.1$, $r = 0.08$ and $\varepsilon = 0.016$, so the theorem applies. The linear estimate is $p'(0) \cdot 0.01 = 0.005$, and the true fixed point is $1.00496$.
3. $f_\mu'(p) = 1.2 - 0.6p^2$. It is less than $1$ exactly when $p^2 > \frac13$, and greater than $-1$ exactly when $p^2 < \frac{11}{3}$.
:::

::: solution exr:sst-periodic-persistence
1. By the chain rule, $D(g^k)(x) = Dg(g^{k-1}(x)) \cdots Dg(x)$, and the same for $f$. Let $K_j = f^j(K)$ and let $W$ be a compact neighbourhood of $K_0 \cup \cdots \cup K_{k-1}$ in $U$. By induction on $j$, $g^j \to f^j$ uniformly on $K$ as $d_1(f, g) \to 0$ on $W$: if $g^j(x)$ is close to $f^j(x)$, then $g^{j+1}(x) - f^{j+1}(x) = (g - f)(g^j(x)) + f(g^j(x)) - f(f^j(x))$, and both terms are small by the uniform continuity of $f$ on $W$. The same argument with the uniform continuity of $Df$ on $W$ shows that each factor $Dg(g^j(x))$ is close to $Df(f^j(x))$, and a product of $k$ bounded factors depends continuously on them.
2. Apply @thm:sst-persistence to $f^k$ and its hyperbolic fixed point $p$. For $g$ close enough to $f$ near the orbit, part 1 makes $d_1(f^k, g^k)$ small on a ball about $p$, so $g^k$ has a unique fixed point $q$ in this ball, hyperbolic. The points $g^j(q)$ lie near the distinct points $f^j(p)$ for $j < k$, so they are distinct, and the prime period of $q$ is $k$.
:::

::: solution exr:sst-homoclinic-dense
1. $a(m) e_u = m - b(m) e_s$, which modulo $\mathbb{Z}^2$ is the point $-b(m) e_s$ of the stable line. A point on both lines has its forward orbit and its backward orbit tending to $0$, so it is homoclinic unless it is $0$. The unstable line meets $\mathbb{Z}^2$ only at $0$, since its slope is irrational, so $a(m) e_u \ne 0$ in $T^2$ for $m \ne 0$.
2. From $m_1 = a + b$ and $m_2 = as - b/s$ we get $a(m) = (m_1 + s m_2)/(1 + s^2)$, so $\alpha = 1/(1 + s^2)$ and $\beta = s/(1 + s^2)$, with $\alpha/\beta = 1/s$ irrational. The numbers $m_1 + s m_2$ are dense in $\mathbb{R}$: for any $t$, choose $m_2$ with $s m_2 \bmod 1$ within $\varepsilon$ of $t \bmod 1$ by @thm:orb-irrational-rotation, and then $m_1$ to fix the integer part. So the $a(m)$ are dense.
3. The map $t \mapsto t e_u$ from $\mathbb{R}$ to $T^2$ is continuous, so it maps the dense set $\{a(m)\}$ to a dense subset of the image of the line. That image is dense in $T^2$ by @prop:sst-cat-dense-lines. So the homoclinic points are dense in $T^2$.
:::

::: solution exr:sst-expanding-reversing
1. Now $F(x + 1) = F(x) + d$ with $d \le -2$, and $S(u)(x) = (F(x) - dx + u(F(x)))/d$ maps $P$ into $P$ as before. Since $\lVert S(u) - S(v) \rVert_\infty \le \lVert u - v \rVert_\infty / |d|$, it is a contraction.
2. $F^n$ is increasing for even $n$ and decreasing for odd $n$, and so is $d^n$. So $H_n = F^n/d^n$ is increasing for every $n$, and $H_n(x + 1) = (F^n(x) + d^n)/d^n = H_n(x) + 1$. The rest of the proof of @thm:sst-expanding is unchanged. $H$ is non-decreasing. If it were constant on $[x, y]$, it would be constant on the image interval of $F^n$, of length at least $\mu^n(y - x)$. So $H$ is a homeomorphism with $H \circ F = d H$.
3. Since $F$ decreases from $F(0) = 0$, there is exactly one $c \in (0, 1)$ with $F(c) = -1$. Then $H(c) = H(-1)/(-2) = (H(0) - 1)/(-2) = \frac12$. So the arcs are $[0, c)$ and $[c, 1)$, which $h$ maps onto $[0, \frac12)$ and $[\frac12, 1)$, the two arcs that $E_{-2}$ maps onto the circle.
:::

::: solution exr:sst-upright-torus
1. $\partial_\theta V = (R + r\cos\varphi)\cos\theta$ and $\partial_\varphi V = -r \sin\varphi \sin\theta$. Since $R + r\cos\varphi > 0$, a critical point has $\theta = \pm\frac\pi2$, and then $\sin\varphi = 0$. The four critical points are $(\frac\pi2, 0)$, the maximum with $V = R + r$; $(\frac\pi2, \pi)$, a saddle with $V = R - r$; $(-\frac\pi2, \pi)$, a saddle with $V = -(R - r)$; and $(-\frac\pi2, 0)$, the minimum with $V = -(R + r)$. At each the mixed derivative vanishes, and the Hessian is $\operatorname{diag}(-(R + r\cos\varphi)\sin\theta, \, -r\cos\varphi\sin\theta)$, which has the signs $(-, -)$, $(-, +)$, $(+, -)$ and $(+, +)$.
2. $\varphi' = r\sin\varphi\sin\theta$ vanishes on $\varphi = \pi$, so the circle is invariant, and on it $\theta' = -(R - r)\cos\theta$. On $-\frac\pi2 < \theta < \frac\pi2$, $\theta$ decreases from $\frac\pi2$ to $-\frac\pi2$; on $\frac\pi2 < \theta < \frac{3\pi}2$ it increases from $\frac\pi2$ to $\frac{3\pi}2$, which is $-\frac\pi2$. So the circle consists of the two saddles and two orbits from the upper saddle to the lower one, both saddle connections.
3. $\partial_\theta V_\delta = \partial_\theta V$, so again $\theta = \pm\frac\pi2$, and then $\partial_\varphi V_\delta = \mp r\sin\varphi + \delta\cos\varphi = 0$, so $\tan\varphi = \pm\delta/r$. This has two solutions in $\varphi$ for each sign: four critical points near the old ones, nondegenerate for small $\delta$ since the Hessian changes by $O(\delta)$. But $\varphi' = -\partial_\varphi V_\delta = \delta$ at $\varphi = \pi$, so the circle is no longer invariant. The saddles move to $\varphi = \pi + \arctan(\delta/r)$ on the upper side and $\varphi = \pi - \arctan(\delta/r)$ on the lower side. Numerically, for $R = 2$, $r = 1$ and $\delta = 0.1$, both branches of the unstable manifold of the upper saddle go to the minimum, and come no closer than $0.78$ to the lower saddle.
:::

::: solution exr:sst-anosov
1. A diffeomorphism $f$ of a closed manifold is a U-system if the tangent space at every point splits continuously as $E^s_x \oplus E^u_x$, invariant under $Df$, with $\lVert Df^n v \rVert \le C\lambda^n \lVert v \rVert$ on $E^s$ and $\lVert Df^{-n} v \rVert \le C\lambda^n \lVert v \rVert$ on $E^u$ for some $\lambda < 1$. For a flow the splitting has a third summand, the direction of the field. For the cat map, $E^s_x$ and $E^u_x$ are the lines through $e_s$ and $e_u$ at every point, with $C = 1$ and $\lambda = (3 - \sqrt5)/2$.
2. He proves that the geodesic flow of a closed Riemannian manifold whose sectional curvatures are negative is a U-system. Negative curvature makes the Jacobi fields orthogonal to a geodesic grow or decay exponentially, and these give the stable and unstable directions.
3. In the proof of @thm:sst-cat-map the perturbations are $\mathbb{Z}^2$-periodic maps of the plane, and periodicity makes them bounded and puts them in one Banach space with the sup norm. On a general closed manifold there is no covering by a linear space. Anosov works with continuous sections along orbits, written in local charts through the exponential map, and the compactness of the manifold gives the uniform bounds that periodicity gave. The continuity of the splitting and the uniform constants $C$ and $\lambda$ replace the fixed eigenlines of $A$. He also proves that these geodesic flows are ergodic, extending Hopf's work on surfaces. The reader should check the precise statements against the monograph.
:::

::: solution exr:sst-peixoto-paper
1. A $C^1$ vector field on a compact orientable surface is structurally stable if and only if three conditions hold. It has finitely many singular points and finitely many closed orbits, all of them generic (hyperbolic). No orbit joins two saddle points, and the $\alpha$- and $\omega$-limit sets of every orbit are singular points or closed orbits. This is @thm:sst-peixoto with condition 3 written through the limit sets.
2. He uses the $C^1$ topology on the space of vector fields: two fields are close when the fields and their first derivatives are uniformly close. This is the topology of the $C^1$ distance of @def:sst-c1-distance, read in charts.
3. A saddle connection is removed by a small rotation of the field in a small box around a point of the connection. The rotation moves the unstable separatrix to one side of the stable one, as $\varepsilon$ does in @prop:sst-saddle-connection, without creating new connections. The reader should check the details in the paper.
:::

::: solution exr:sst-compute-periods
1. The functions `GridPeriod`, `Order` and `Pisano` of the package agree, and the period equals $\pi(N)/2$ for $3 \le N \le 200$ ($\pi(N)$ is even for $N \ge 3$). The largest period is $300$, at $N = 150$, and the period equals $3N$ only at $N = 10$ and $N = 50$.
2. Since $F_{m+1} = F_m + F_{m-1} \equiv F_{m-1}$, Cassini's identity gives $F_{m-1}^2 \equiv (-1)^m$ modulo $F_m$. Then $M^m = \left(\begin{smallmatrix} F_{m+1} & F_m \\ F_m & F_{m-1} \end{smallmatrix}\right) \equiv F_{m-1} I$, and $A^m = M^{2m} \equiv F_{m-1}^2 I \equiv (-1)^m I$. For even $m$ this is $I$, so the period divides $m$; for odd $m$, $A^{2m} \equiv I$, so the period divides $2m$.
3. $F_{10} = 55$ gives $10$, $F_{11} = 89$ gives $22$, $F_{12} = 144$ gives $12$, $F_{13} = 233$ gives $26$, and $F_{14} = 377$ gives $14$. In each case the period is $m$ or $2m$ itself.
:::

::: solution exr:sst-lean
For a matrix written as `!![a, b; c, d]`, the lemma `Matrix.det_fin_two_of` computes the determinant. The lemma `Matrix.mul_fin_two` multiplies two such matrices, and `Matrix.one_fin_two` writes the identity in the same form. `norm_num` finishes the arithmetic, and the difference of two explicit matrices is computed entry by entry. The file below compiles against Mathlib with the narrow imports shown.

```lean
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

/-- The matrix of the cat map. -/
def catA : Matrix (Fin 2) (Fin 2) ℤ := !![2, 1; 1, 1]

/-- The cat map preserves area: det A = 1. -/
theorem catA_det : catA.det = 1 := by
  rw [catA, Matrix.det_fin_two_of]
  norm_num

/-- A² = [[5, 3], [3, 2]]. -/
theorem catA_sq : catA * catA = !![5, 3; 3, 2] := by
  rw [catA, Matrix.mul_fin_two]
  norm_num

/-- det(A² - I) = -5, so f_A has five points of period dividing 2. -/
theorem catA_sq_sub_one_det : (catA * catA - 1).det = -5 := by
  rw [catA_sq, Matrix.one_fin_two]
  have : (!![5, 3; 3, 2] - !![1, 0; 0, 1] : Matrix (Fin 2) (Fin 2) ℤ) = !![4, 3; 3, 1] := by
    ext i j
    fin_cases i <;> fin_cases j <;> rfl
  rw [this, Matrix.det_fin_two_of]
  norm_num
```
:::
