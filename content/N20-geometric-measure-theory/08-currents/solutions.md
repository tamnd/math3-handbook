---
title: Answers and solutions
---

## Check yourself

::: answer chk:curr-opening
1. The estimate is $k \cdot \pi \cdot \frac1k = \pi$. It does not go to $0$. The sum need not converge to $0$: if the discs fill a fixed part of the square evenly, the limit on $\omega$ is an integral of $d\omega$.
2. The lid has the area of the hole that was cut out of $D$.
3. One circle of radius $k^{-2}$, run $k^3$ times. The length is $2\pi k$, and the estimate by discs is $k^3 \cdot \pi k^{-4} = \frac{\pi}{k}$.
:::

::: answer chk:curr-comass
1. Both are $5$, because $2 = n - 1$.
2. No simple unit $2$-vector contains both planes. The product $\frac{1}{\sqrt2}(e_1 \wedge e_2 + e_3 \wedge e_4)$ has the length $1$ and the value $\sqrt2$, but it is not simple. The sum $e_1 \wedge e_2 + e_3 \wedge e_4$ has the mass norm $2$.
3. In both claims. The length of $\Lambda_m L \, \xi$ is estimated by a product of lengths, and this needs $\xi = u_1 \wedge \dots \wedge u_m$. Then part 1 extends the bound to all $\xi$.
:::

::: answer chk:curr-currents
1. $(\partial [\![0, 1]\!]) \llcorner h = h(1) [\![1]\!] - h(0) [\![0]\!]$. For a function $f$ the left side of @eq:curr-product-rule is $\int_0^1 h f' \, dx$. The right side is $h(1) f(1) - h(0) f(0) - \int_0^1 h' f \, dx$. This is integration by parts.
2. $\mathbf{M}(T) = 1$, $\lVert T \rVert$ is the point mass at $0$, and $\partial T(f) = \frac{\partial f}{\partial x}(0)$. The boundary has infinite mass, because $|f| \le 1$ gives no bound for the derivative.
3. The field $\vec{T}$ is only a Borel map, and the best covector may jump from point to point. The form in the supremum is smooth. So the proof takes nearly best constant covectors on compact sets.
:::

::: answer chk:curr-pushforward
1. The upper half circle runs from $(1, 0)$ to $(-1, 0)$ and the lower one runs back. The images are $[\![(1, 0), (-1, 0)]\!]$ and $[\![(-1, 0), (1, 0)]\!]$, with the sum $0$. Also $f_\#[\![D]\!] = 0$, because $f^*$ of a $2$-form is $0$ for a map into a line. So $f_\#[\![S]\!] = \partial f_\#[\![D]\!] = 0$.
2. $T$, $Q$ and $\partial T$ change their signs. So all terms of @eq:curr-homotopy change the sign, and $Q$ has the counterclockwise orientation.
3. For the circle of radius $R$ and its center: $\frac{R}{2} \cdot 2 \pi R = \pi R^2$ is the area, so there is equality. For the square of side $2$: $R = \sqrt2$ and $\frac{\sqrt2}{2} \cdot 8 = 4 \sqrt2 > 4$. There is no equality.
:::

::: answer chk:curr-normal
1. $u$ jumps by $1$ at $0$, by $1$ at $1$ and by $-2$ at $3$. So the boundary is $-[\![0]\!] - [\![1]\!] + 2 [\![3]\!]$, and its mass is $4$.
2. $T = 0$. By @cor:curr-constancy $T = c [\![\mathbb{R}^2]\!]$, and the support is compact only for $c = 0$.
3. Yes. For the circle $S$ the current $[\![S]\!]$ is normal, $\mathcal{H}^1(S) = 2\pi$ is finite, and $\lVert [\![S]\!] \rVert(S) = 2\pi > 0$. So $\mathcal{H}^m(A) < \infty$ is not enough.
:::

::: answer chk:curr-integral
1. $E$ is the union of the seven edges. $\theta = 3$ on the segment from $p$ to $q$ and $\theta = 1$ on the other six. $\tau$ is the unit vector of $q - p$, of $r_i - q$ and of $p - r_i$.
2. It is normal, with the mass $\pi$ for the unit circle and the boundary $0$. It is not integral, because $\theta = \frac12$ is not a whole number, and $\theta$ is unique almost everywhere.
3. The sum over the two points above $y$. The orientations of their images are opposite, so it is $1 - 1 = 0$.
:::

::: answer chk:curr-slicing
1. $\langle T, f, r \rangle = [\![(r, 0), (0, r)]\!]$ for $0 < r < 1$: the outer normal is $\frac{1}{\sqrt2}(1, 1)$, and the boundary runs counterclockwise. The mass is $r \sqrt2$. By symmetry it is $(2 - r) \sqrt2$ for $1 < r < 2$. The integral is $\sqrt2$, and $L \, \mathbf{M}(T) = \sqrt2 \cdot 1$. There is equality.
2. $0$. Then $T \llcorner \{f \le r\} = T$, and both terms are $\partial T$.
3. The whole slice changes the sign, because the two currents for $\{f \le r\}$ and $\{f > r\}$ have the sum $\partial T - \partial T = 0$.
:::

::: answer chk:curr-flat-norm
1. $\partial [\![D]\!] = 0 + \partial [\![D]\!]$ with $B = [\![D]\!]$ costs $\pi r^2$, and $B = 0$ costs $2\pi r$. The disc is better for $r < 2$.
2. The affine homotopy of the translation gives $T_j = \partial B_j$ up to sign, with $\mathbf{M}(B_j) \le \frac1j \cdot 2\pi$ by @eq:curr-affine-homotopy for the unit circle. The two circles meet in only two points, so $\mathbf{M}(T_j) = 4\pi$ for each $j$, and this is the limit.
3. $u(p) = 1$ and $u(q) = -1$. So $p$ lies in $E_0$ and $E_1$, and $q$ lies in neither.
:::

::: answer chk:curr-computing
1. The square costs $1$, and the four edges cost $4$. The form $w_e = \frac14$ along the boundary has the sum $1$ around the square. Around a neighbor the sum is at most $\frac14$ in absolute value. So $\sum_e T_e w_e = 1$, and the smallest price is $1$.
2. A grid chain $B$ is a current $B$, and $T - \partial B$ is a current $A$. The price is $\mathbf{M}(A) + \mathbf{M}(B)$, and $\mathbf{F}(T)$ is the infimum over more pairs.
3. The arc from the outside to $s$ has room in both directions and the gain $0$. So $p(s) \ge p(\text{outside})$ and $p(\text{outside}) \ge p(s)$, and $B_s = p(\text{outside}) - p(s) = 0$.
:::

## Exercises

::: solution exr:curr-triple-segment
$\partial T = 3 [\![q]\!] - 3 [\![p]\!]$, $\mathbf{M}(T) = 3 \cdot 2 = 6$ and $\mathbf{M}(\partial T) = 6$. Let $r$ be a point off the segment. The current $2 [\![p, q]\!] + [\![p, r]\!] + [\![r, q]\!]$ has the same boundary, and its mass is $4 + |p - r| + |r - q| > 6$. No current $R$ with this boundary has a smaller mass than $6$. Let $e = \frac{q - p}{2}$ and $f(x) = x \cdot e$, cut off far away if $R$ has compact support. Then $R(df) = \partial R(f) = 3 (f(q) - f(p)) = 6$ and $|df| = 1$.
:::

::: solution exr:curr-boundary-twice
For $m \ge 2$ and $\omega \in \mathcal{D}^{m-2}(U)$ we have $\partial \partial T(\omega) = \partial T(d\omega) = T(dd\omega) = 0$. For $m \le 1$ the current $\partial \partial T$ is $0$ by definition. Let $V = U \setminus \operatorname{supp} T$, and let $\omega \in \mathcal{D}^{m-1}(U)$ have its support in $V$. Then $d\omega$ has its support in $V$ too, so $\partial T(\omega) = T(d\omega) = 0$. So $V$ lies in the largest open set on which $\partial T$ vanishes, and $\operatorname{supp} \partial T \subset \operatorname{supp} T$.
:::

::: solution exr:curr-half-discs
The boundary of $D^+$ is the upper half circle, counterclockwise, and the diameter from $(-1, 0)$ to $(1, 0)$. The boundary of $D^-$ is the lower half circle and the diameter from $(1, 0)$ to $(-1, 0)$. So $\mathbf{M}(T^+) = \mathbf{M}(T^-) = \pi + 2$. In the sum the diameters cancel: $T^+ + T^- = [\![S]\!]$ with the mass $2\pi$. In the difference the diameter has the multiplicity $2$, and the half circles do not overlap. So $\mathbf{M}(T^+ - T^-) = \pi + \pi + 2 \cdot 2 = 2\pi + 4$.
:::

::: solution exr:curr-comass-one-form
For $m = 1$ the comass is the Euclidean norm, so $\lVert \omega(x, y) \rVert = \sqrt{x^2 + y^2}$. It is at most $1$ on $D$. Let $\gamma \colon [0, \ell] \to D$ be a closed curve with $|\gamma'| = 1$. Then $\big| \int \omega \big| \le \int_0^\ell \lVert \omega(\gamma) \rVert \, |\gamma'| \, ds \le \ell$.

Equality needs $\lVert \omega(\gamma(s)) \rVert = 1$ for almost every $s$, so the curve lies on $S$, and $\gamma'$ is the unit vector $(-y, x)$ for almost every $s$, or its negative for almost every $s$. So $\gamma$ runs around $S$ with the speed $1$ in one direction. A curve that is run once and has equality is $S$ with one of its two orientations, and $\int \omega = \pm 2\pi$.
:::

::: solution exr:curr-comass-four
Write $v = (v', v'')$ and $w = (w', w'')$ with parts in $\mathbb{R}^2$. Then $\varphi(v, w) = \lambda \det(v', w') + \mu \det(v'', w'')$, and $|\det(a, b)| \le |a| |b|$ in the plane. For orthonormal $v, w$
$$ \varphi(v, w) \le \lambda |v'| |w'| + \mu |v''| |w''| \le \lambda \big( |v'| |w'| + |v''| |w''| \big) \le \lambda |v| |w| = \lambda . $$
The plane of $e_1, e_2$ gives the value $\lambda$, so this is the comass.

Let there be equality. In the last step, the inequality of Cauchy and Schwarz, equality needs $|v'| = |w'|$ and $|v''| = |w''|$, because both pairs are unit vectors of $\mathbb{R}^2$. For $\lambda > \mu$ the second step needs $|v''| |w''| = 0$, so $v'' = w'' = 0$. The plane is that of $e_1, e_2$, with this orientation. For $\lambda = \mu$ the first step needs $\det(v', w') = |v'| |w'|$ and $\det(v'', w'') = |v''| |w''|$. So $w'$ is $v'$ turned by a right angle counterclockwise, and $w''$ is $v''$ turned in the same way. This means $w = Jv$ with the $J$ of @ex:curr-two-planes. On the other side $w = Jv$ gives the value $\lambda$ for every unit vector $v$. The planes are the complex lines.
:::

::: solution exr:curr-infinite-mass
1. $T$ is linear, and $g_j \to g$ with all derivatives gives $g_j'(0) \to g'(0)$. Let $\psi \in C_c^\infty(\mathbb{R})$ with $|\psi| \le 1$ and $\psi'(0) = c > 0$. The functions $g_j(x) = \psi(jx)$ satisfy $|g_j| \le 1$ and $T(g_j \, dx) = jc \to \infty$. So $\mathbf{M}(T) = \infty$. For a function $f$, $\partial T(f) = T(f' \, dx) = f''(0)$.
2. Let $T_j(g \, dx) = j \big( g(\tfrac1j) - g(0) \big)$. Then $T_j(g \, dx) \to g'(0)$ and $\mathbf{M}(T_j) = 2j$. By @eq:curr-lsc, $\liminf_j \mathbf{M}(T_j) = \infty$ for every such sequence. So $\mathbf{M}(T_j) \to \infty$.
:::

::: solution exr:curr-semicontinuity
1. By @prop:curr-finite-mass, $\lVert T \rVert(V) = \mathbf{M}_V(T)$ for open $V$, and the claim is @eq:curr-lsc. For the circles $T_j$ of @fig:curr-opening the limit is $0$, and $\mathbf{M}(T_j) = 2\pi$ for each $j$.
2. If $\mathbf{M}(T) = 0$, the claim is clear. Let $K \subset U$ be compact. By part 1 for $U \setminus K$
$$ \limsup_j \lVert T_j \rVert(K) = \limsup_j \big( \mathbf{M}(T_j) - \lVert T_j \rVert(U \setminus K) \big) \le \mathbf{M}(T) - \lVert T \rVert(U \setminus K) = \lVert T \rVert(K) . $$
Let $f \in C_c(U)$ with $f \ge 0$ and the maximum $M > 0$. By @prop:fub-layer-cake $\int f \, d\lVert T_j \rVert = \int_0^M \lVert T_j \rVert(\{f > t\}) \, dt$. The set $\{f > t\}$ is open. So part 1 and @thm:mct-fatou give $\int f \, d\lVert T \rVert \le \liminf_j \int f \, d\lVert T_j \rVert$.

The sets $\{f > t\}$ and $\{f \ge t\}$ differ by $\{f = t\}$, which has positive measure for at most countably many $t$. So $\int f \, d\lVert T_j \rVert = \int_0^M \lVert T_j \rVert(\{f \ge t\}) \, dt$, and the set $\{f \ge t\}$ is compact for $t > 0$. For large $j$ the integrands $a_j(t)$ are at most $C = \mathbf{M}(T) + 1$. So @thm:mct-fatou for $C - a_j$ gives $\limsup_j \int f \, d\lVert T_j \rVert \le \int f \, d\lVert T \rVert$. Every function in $C_c(U)$ is a difference of two functions $f \ge 0$ in $C_c(U)$.
:::

::: solution exr:curr-constant-map
1. For $m \ge 1$ every pullback $f^*\omega$ is $0$, so $f_\# T = 0$. For $m = 0$ and a function $\omega$, $f^*\omega$ is the constant $\omega(c)$. So $f_\# T(\omega) = T(\omega(c)) = \omega(c) \, T(1)$, and $f_\# T = T(1) \, [\![c]\!]$.
2. $f^*\omega(x)(v_1, \dots, v_m) = \omega(f(x))(Df(x) v_1, \dots, Df(x) v_m)$. The $m$ vectors $Df(x) v_i$ are linearly dependent, so the value is $0$. So $f^*\omega = 0$ and $f_\# T = 0$.
3. By @prop:curr-lipschitz-image, $f_\# T$ is a normal current with support in the compact set $K = f(\operatorname{supp} T)$. Since $\mathcal{H}^m(K) = 0$, @thm:curr-absolute gives $\lVert f_\# T \rVert(K) = 0$. The measure has no mass outside the support. So $f_\# T = 0$.
:::

::: solution exr:curr-cone-circle
*Vertex $0$.* The map $(t, \theta) \mapsto t(\cos\theta, \sin\theta, 0)$ is a parametrization of the disc in polar coordinates, with the orientation of the disc. So $C_0(T) = [\![D]\!]$, as a current in the plane $x_3 = 0$, and the mass is $\pi$. The bound is $\frac{1}{2} \cdot 2\pi = \pi$, an equality.

*Vertex $(0, 0, h)$.* The current is the surface of the cone with the circle as edge. The segments from $a$ to the points of the circle have the length $\sqrt{1 + h^2}$ and are orthogonal to the tangent of the circle. So the parametrization by $t$ and $\theta$ has the area factor $t \sqrt{1 + h^2}$, and the area is $\pi \sqrt{1 + h^2}$. The bound is $\frac{\sqrt{1 + h^2}}{2} \cdot 2\pi$, an equality.

*Vertex $(\frac12, 0, 0)$.* All segments lie in the plane, so $C_a(T)$ is a current of the plane with compact support and the boundary $T$. The current $C_a(T) - [\![D]\!]$ has the boundary $0$. By @cor:curr-constancy it is a multiple of $[\![\mathbb{R}^2]\!]$, and by the compact support it is $0$. So $C_a(T) = [\![D]\!]$ with the mass $\pi$. The bound with $R = \frac32$ is $\frac{3\pi}{2}$, which is larger.
:::

::: solution exr:curr-circle-constancy
1. By @prop:curr-finite-mass, $T(g\eta) = \int g \, \langle \eta, \vec{T} \rangle \, d\lVert T \rVert$. The measure lives on $S$, where $g = 0$. So $T(g \eta) = 0$. For a function $\varphi$, $0 = \partial T(g \varphi) = T(\varphi \, dg) + T(g \, d\varphi) = T(\varphi \, dg)$. Here we use that $T(\omega)$ is defined for all smooth forms, because $S$ is compact.
2. By part 1, $\int \varphi \, \langle dg, \vec{T} \rangle \, d\lVert T \rVert = 0$ for all $\varphi$, so $\langle dg, \vec{T} \rangle = 0$ almost everywhere. Since $dg = 2x \, dx + 2y \, dy \ne 0$ on $S$, the unit vector $\vec{T}$ is $\pm t$ with $t = (-y, x)$. So $T(\omega) = \int_S \langle \omega, t \rangle \, d\sigma$ with the signed measure $\sigma = \langle \vec{T}, t \rangle \, \lVert T \rVert$, where the factor is $1$ or $-1$ almost everywhere.

Let $b(\theta)$ be a smooth function on the circle, and $f$ a smooth function on $\mathbb{R}^2$ with $f = b(\theta)$ near $S$. Then $\langle df, t \rangle = b'(\theta)$ on $S$, and $0 = \partial T(f) = \int_S b' \, d\sigma$. Let $a$ be a smooth function on the circle with the mean $\bar{a}$. Then $a - \bar{a} = b'$ for a smooth periodic $b$. So
$$ \int_S a \, d\sigma = \bar{a} \, \sigma(S) = c \int_0^{2\pi} a \, d\theta \qquad \text{with } c = \frac{\sigma(S)}{2\pi} . $$
So $\sigma = c \, \mathcal{H}^1 \llcorner S$ and $T = c \, [\![S]\!]$.

3. The current $\partial R$ has its support in $S$, and $\partial \partial R = 0$. Let $\eta = -y \, dx + x \, dy$. By part 1, a multiple of $[\![S]\!]$ is $0$ on $g \eta$. But $d(g\eta) = dg \wedge \eta + g \, d\eta$, and on $S$ this is $(2x \, dx + 2y \, dy) \wedge (-y \, dx + x \, dy) = 2(x^2 + y^2) \, dx \wedge dy = 2 \, dx \wedge dy$. So $\partial R(g \eta) = 2 \cdot 2\pi \ne 0$, and $\partial R$ is not a multiple of $[\![S]\!]$. Its mass is infinite.
:::

::: solution exr:curr-two-points
Let $T = [\![q]\!] - [\![p]\!]$. With $B = [\![p, q]\!]$ and $A = 0$ we get $\mathbf{F}(T) \le d$. With $B = 0$ we get $\mathbf{F}(T) \le \mathbf{M}(T) = 2$.

For the lower bound let $a = \min(1, \frac d2)$ and $f(x) = \max(a - |x - q|, 0) - \max(a - |x - p|, 0)$. The two parts live on balls around $q$ and $p$ whose interiors do not meet. We have $|f| \le a \le 1$. Each part has the Lipschitz constant $1$. So $|f(x) - f(y)| \le |x - y|$ if $f(x)$ and $f(y)$ do not have opposite signs. If $f(x) > 0 > f(y)$, then $f(x) - f(y) = 2a - |x - q| - |y - p| \le d - |x - q| - |y - p| \le |x - y|$. Let $f_\varepsilon$ be its mollifications. They are smooth with compact support, $|f_\varepsilon| \le 1$ and $|df_\varepsilon| \le 1$. By @eq:curr-flat-bound, $\mathbf{F}(T) \ge T(f_\varepsilon) \to f(q) - f(p) = 2a = \min(2, d)$.
:::

::: solution exr:curr-segment-slices
On the segment $f(x_1, 1) = \sqrt{x_1^2 + 1}$, with values between $1$ and $\sqrt5$. For $r < 1$ and for $r > \sqrt5$ the slice is $0$. For $1 < r < \sqrt5$ let $s = \sqrt{r^2 - 1}$. Then $T \llcorner \{f \le r\} = [\![(-s, 1), (s, 1)]\!]$, and the ends of $T$ do not belong to $\{f \le r\}$. So
$$ \langle T, f, r \rangle = [\![(s, 1)]\!] - [\![(-s, 1)]\!] , \qquad \int \mathbf{M}(\langle T, f, r \rangle) \, dr = 2 (\sqrt5 - 1) \approx 2.47 . $$
Here $L = 1$ and $\mathbf{M}(T) = 4$, so @thm:curr-slicing gives the bound $4$. The gradient along the segment is $|\nabla^E f| = \frac{|x_1|}{\sqrt{x_1^2 + 1}}$, and @prop:curr-integral-slices gives
$$ \int_{-2}^2 \frac{|x_1|}{\sqrt{x_1^2 + 1}} \, dx_1 = 2 \Big[ \sqrt{x_1^2 + 1} \Big]_0^2 = 2 (\sqrt5 - 1) . $$
The orientation agrees too: at $(s, 1)$ the function grows in the direction of $T$, which gives the sign $+$, and at $(-s, 1)$ it falls.
:::

::: solution exr:curr-not-rectifiable
By @prop:curr-finite-mass, $\lVert T \rVert$ is $|X|$ times Lebesgue measure, so $\mathbf{M}(T) = \int |X| \, dx$. For a function $f$, $\partial T(f) = \int \langle df, X \rangle \, dx = - \int f \operatorname{div} X \, dx$. So $\partial T$ is integration against $-\operatorname{div} X$, and $\mathbf{M}(\partial T) = \int |\operatorname{div} X| \, dx < \infty$. So $T$ is normal.

If $T$ is rectifiable, then $\lVert T \rVert$ lives on a set $E$ with $\mathcal{H}^1(E) < \infty$. Such a set has the Lebesgue measure $0$. So $\mathbf{M}(T) = \int_E |X| \, dx = 0$, and $X = 0$.

Let $\varphi \in C_c^\infty(\mathbb{R}^2)$ be a function of $|x|$ with $\varphi \ne 0$, and $X(x, y) = \varphi \cdot (-y, x)$. The derivative of $\varphi$ in the direction $(-y, x)$ is $0$, and so is $\operatorname{div} (-y, x)$. So $\operatorname{div} X = 0$ and $\partial T = 0$. This current is an integral of multiples of circles around $0$.
:::

::: solution exr:curr-grid-loops
1. Filling the square costs $s^2$, and $B = 0$ costs $4s$. For the lower bound put the center of the square at the origin. Let $c = \min(\frac12, \frac2s)$ and let $\kappa(t)$ be the number in $[-1, 1]$ that is nearest to $ct$. An edge in the direction $e_1$ at the height $y$ gets $w_e = -\kappa(y)$, and an edge in the direction $e_2$ at the place $x$ gets $w_e = \kappa(x)$. So $|w_e| \le 1$. Around the square with the corners $(x, y)$ and $(x + 1, y + 1)$ the sum is
$$ -\kappa(y) + \kappa(x + 1) + \kappa(y + 1) - \kappa(x) , $$
which lies between $0$ and $2c \le 1$. So $w$ is allowed. On each edge of $T$ the value along $T$ is $\kappa(\frac s2) = \min(\frac{cs}{2}, 1) = \min(\frac s4, 1)$. So $\sum_e T_e w_e = 4s \cdot \min(\frac s4, 1) = \min(s^2, 4s)$.

2. The program gives $28$. The minimal chain is $B = -1$ on the four squares of the hole and $0$ elsewhere. So the outer loop is kept, with the length $24$, and the hole is filled for the price $4$. To fill the ring would cost $36 - 4 = 32$, and to keep everything costs $24 + 8 = 32$.
:::

::: solution exr:curr-zigzag
Each tooth is a triangle with the base $\frac1k$ and the height $\frac{1}{2k}$. The graph has the length $\sqrt2$. Let $T = [\![(0, 0), (1, 0)]\!]$, and let $B_k$ be the region between the graph and the segment, with the orientation for which $\partial [\![B_k]\!] = T - T_k$. The area is $k \cdot \frac12 \cdot \frac1k \cdot \frac{1}{2k} = \frac{1}{4k}$. So $\mathbf{F}(T_k - T) \le \frac{1}{4k}$, and $T_k \to T$.

Let $f \in C_c(\mathbb{R}^2)$ and let $\zeta_k$ be the function with the graph $\gamma_k$. Then $\int f \, d\lVert T_k \rVert = \int_0^1 f(x, \zeta_k(x)) \sqrt2 \, dx \to \sqrt2 \int_0^1 f(x, 0) \, dx$. So $\lVert T_k \rVert$ converges weak-star to $\sqrt2 \, \lVert T \rVert$. The current $T$ has the mass $1$. So the weak-star limit of the measures is larger than $\lVert T \rVert$. The vertical parts of the directions $\frac{1}{\sqrt2}(1, \pm 1)$ cancel in the limit.
:::

::: solution exr:curr-product-mass
*The norms.* Let $\omega \in \Lambda^{m+1}(\mathbb{R} \times \mathbb{R}^n)$ with $\lVert \omega \rVert \le 1$, and let $\beta \in \Lambda^m \mathbb{R}^n$ be the covector $\langle \beta, \zeta \rangle = \langle \omega, \partial_t \wedge \zeta \rangle$. For a simple unit $m$-vector $\zeta$ of $\mathbb{R}^n$, $\partial_t \wedge \zeta$ is a simple unit $(m+1)$-vector. So $\lVert \beta \rVert \le 1$ and $\langle \omega, \partial_t \wedge \xi \rangle = \langle \beta, \xi \rangle \le \lVert \xi \rVert$. This gives $\lVert \partial_t \wedge \xi \rVert \le \lVert \xi \rVert$. For the other inequality let $\varphi \in \Lambda^m \mathbb{R}^n$ with $\lVert \varphi \rVert \le 1$ and $\langle \varphi, \xi \rangle = \lVert \xi \rVert$. The pullback of $\varphi$ to $\mathbb{R} \times \mathbb{R}^n$ has comass at most $1$ by part 5 of @prop:curr-comass-rules. By part 4, $\lVert dt \wedge \varphi \rVert \le 1$. Also $\langle dt \wedge \varphi, \partial_t \wedge \xi \rangle = \langle \varphi, \xi \rangle$, because the vectors in $\xi$ have no part in the direction $\partial_t$. So $\lVert \partial_t \wedge \xi \rVert \ge \lVert \xi \rVert$.

*The currents.* Let $\omega = \alpha_t + dt \wedge \beta_t$ as in @eq:curr-product. Then $\langle \omega, \partial_t \wedge \xi \rangle = \langle \beta_t, \xi \rangle$ for $\xi \in \Lambda_m \mathbb{R}^n$, and
$$ ([\![0, 1]\!] \times T)(\omega) = \int_0^1 \int \langle \beta_t, \vec{T} \rangle \, d\lVert T \rVert \, dt = \int \langle \omega, \partial_t \wedge \vec{T} \rangle \, d \big( \mathcal{L}^1 \llcorner [0, 1] \times \lVert T \rVert \big) . $$
Here $\mathcal{L}^1$ is Lebesgue measure on $\mathbb{R}$. The field $\partial_t \wedge \vec{T}$ has the mass norm $1$ almost everywhere. By the uniqueness in @prop:curr-finite-mass the product measure is the mass measure. Its total mass is $\mathbf{M}(T)$.
:::

::: solution exr:curr-lean
The exterior derivative of Mathlib is `extDeriv`. The lemma `extDeriv_extDeriv` says that it is $0$ when applied twice to a form of class $C^2$, and `extDeriv_add` is its sum rule at a point. The rest is that a linear map sends $0$ to $0$ and sums to sums.

```lean
import Mathlib.Analysis.Calculus.DifferentialForm.Basic

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {k : ℕ}

/-- The boundary of a function `T` of `(k+1)`-forms, a function of `k`-forms. -/
noncomputable def boundary (T : (E → E [⋀^Fin (k + 1)]→L[ℝ] ℝ) → ℝ)
    (ω : E → E [⋀^Fin k]→L[ℝ] ℝ) : ℝ :=
  T (extDeriv ω)

/-- The boundary of the boundary of a linear functional is `0` on forms of class `C^2`. -/
theorem boundary_boundary (T : (E → E [⋀^Fin (k + 1 + 1)]→L[ℝ] ℝ) →ₗ[ℝ] ℝ)
    {ω : E → E [⋀^Fin k]→L[ℝ] ℝ} (hω : ContDiff ℝ 2 ω) :
    boundary (boundary T) ω = 0 := by
  have h : extDeriv (extDeriv ω) = 0 :=
    extDeriv_extDeriv hω (by simp)
  simp only [boundary]
  rw [h, map_zero]

/-- The boundary of a linear functional is additive on differentiable forms. -/
theorem boundary_add (T : (E → E [⋀^Fin (k + 1)]→L[ℝ] ℝ) →ₗ[ℝ] ℝ)
    {ω η : E → E [⋀^Fin k]→L[ℝ] ℝ}
    (hω : Differentiable ℝ ω) (hη : Differentiable ℝ η) :
    boundary T (ω + η) = boundary T ω + boundary T η := by
  have h : extDeriv (ω + η) = extDeriv ω + extDeriv η := by
    funext x
    exact extDeriv_add (hω x) (hη x)
  simp only [boundary]
  rw [h, map_add]
```
:::

::: solution exr:curr-flat-duality
Let $\sigma$ be the supremum. By @eq:curr-flat-bound, $\sigma \le \mathbf{F}(T)$. We show $\mathbf{F}(T) \le \sigma$.

*Extension.* Let $X$ be the space of the pairs $(\alpha, \beta)$ of a continuous $m$-form and a continuous $(m+1)$-form on $\mathbb{R}^n$ that vanish at infinity, with the norm $\max(\sup \lVert \alpha \rVert, \sup \lVert \beta \rVert)$. On the subspace of the pairs $(\omega, d\omega)$ with $\omega \in \mathcal{D}^m(\mathbb{R}^n)$ the functional $\ell(\omega, d\omega) = T(\omega)$ is linear, and $|\ell| \le \sigma$ times the norm. By @thm:hahn-norming it extends to $X$ with the same bound. Put $A(\alpha) = \ell(\alpha, 0)$ and $B(\beta) = \ell(0, \beta)$. On smooth forms with compact support these are currents of finite mass, and
$$ T(\omega) = A(\omega) + B(d\omega) = (A + \partial B)(\omega) . $$
Given $\varepsilon > 0$ take $\alpha$ and $\beta$ with $\sup \lVert \alpha \rVert \le 1$, $\sup \lVert \beta \rVert \le 1$, $A(\alpha) \ge \mathbf{M}(A) - \varepsilon$ and $B(\beta) \ge \mathbf{M}(B) - \varepsilon$. The pair $(\alpha, \beta)$ has a norm at most $1$, so $\mathbf{M}(A) + \mathbf{M}(B) - 2\varepsilon \le \ell(\alpha, \beta) \le \sigma$. So $\mathbf{M}(A) + \mathbf{M}(B) \le \sigma$.

*Compact supports.* Let $R > 0$ and let $\chi \in C_c^\infty(\mathbb{R}^n)$ with $0 \le \chi \le 1$, $|d\chi| \le \frac1R$, and $\chi = 1$ near $\operatorname{supp} T$. Such $\chi$ exists: let it fall from $1$ to $0$ over a distance of $2R$ outside a large ball. Then
$$ T(\omega) = T(\chi \omega) = A(\chi \omega) + B(d\chi \wedge \omega) + B(\chi \, d\omega) . $$
So $T = A' + \partial B'$ with $A' = A \llcorner \chi + B \llcorner d\chi$ and $B' = B \llcorner \chi$. Both have compact support. By part 4 of @prop:curr-comass-rules, $\mathbf{M}(A') + \mathbf{M}(B') \le \mathbf{M}(A) + \frac1R \mathbf{M}(B) + \mathbf{M}(B) \le (1 + \frac1R) \sigma$. So $\mathbf{F}(T) \le (1 + \frac1R) \sigma$ for each $R$, and $\mathbf{F}(T) \le \sigma$.
:::
