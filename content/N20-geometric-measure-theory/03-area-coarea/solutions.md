---
title: Solutions
---

## Check yourself

::: answer chk:arco-opening
1. $2\pi$, the area of the cylinder. We have $2n \sin \frac\pi n \to 2\pi$, and $n \big( 1 - \cos \frac\pi n \big) \le \frac{\pi^2}{2n} \to 0$.
2. The part of the curve between two corners is at least as long as the segment between them.
3. $3\pi$. Every $y \ne 0$ in $D$ has three cube roots in $D$.
:::

::: answer chk:arco-jacobian
1. $J_L = 0$, because the rank is smaller than $2$. The image is a line, and $\mathcal{H}^2(L(\mathbb{R}^2)) = 0$.
2. The product $L L^{\mathsf T}$ is the number $|a|^2$, so $J_L = |a|$. The minors are $a_1$, $a_2$ and $a_3$, with the same result.
3. It is multiplied by $c^p$ with $p = \min(m, N)$.
:::

::: answer chk:arco-area
1. Two points above $y$ can lie in the same cube. The cube then counts once.
2. $f' = 0$ on $(0, 1)$, so the left side is $0$. The number of points is $\infty$ at the single value $y = f(0)$ and $0$ at all other points. The integral is $0$ too, because one point has measure $0$.
3. At the start, where it leaves out the set of the points without a derivative. This set has measure $0$ by Rademacher's theorem, and so its image has measure $0$.
:::

::: answer chk:arco-surfaces
1. The length is $4\pi$. The image is the circle, with $\mathcal{H}^1 = 2\pi$. The curve runs through it twice.
2. $\sqrt{1 + |c|^2} = 5$, so $|c| = \sqrt{24} = 2\sqrt6$.
3. None. All these slices have the area $2\pi \cdot \frac12 = \pi$, by @ex:arco-archimedes.
:::

::: answer chk:arco-eilenberg
1. In the bound for $|V_i|$. The isodiametric inequality compares the Lebesgue measure of a subset of $\mathbb{R}^k$ with its diameter.
2. With $s = \frac32$ and $k = 1$: for almost every $c$ the intersection has finite $\mathcal{H}^{1/2}$-measure.
3. The slice over $y$ has at least one point for each $y \in f(A)$. So $|f(A)| \le \operatorname{Lip}(f)^k \, \mathcal{H}^k(A)$. This is @prop:haus-lipschitz, and the integral on the left contains the multiplicity too.
:::

::: answer chk:arco-coarea
1. Fubini's theorem for the indicator function of $A$, since $Jf = 1$.
2. For the constant functions. If the right side is $0$ for $A = \mathbb{R}^n$, then $Df = 0$ almost everywhere. A Lipschitz function is absolutely continuous on each line, and on almost all lines parallel to an axis its derivative is $0$ almost everywhere. So it is constant on these lines, and by continuity on all lines parallel to an axis.
3. Yes. The constant is multiplied by $\varepsilon$, and $\varepsilon \to 0$.
:::

::: answer chk:arco-level-sets
1. Left: $|Du| = 2|x|$, and $\int_0^1 2r \cdot 4\pi r^2 \, dr = 2\pi$. Right: $\{u = t\}$ is the sphere of radius $\sqrt{t}$, and $\int_0^1 4\pi t \, dt = 2\pi$.
2. $V(r) = q \, \omega_n r^n$, as long as $2r$ is at most the smallest distance between two of the points.
3. The set $\{d \le 0\}$ is $F$, and it can have positive measure. The integral over $t \in (0, r)$ sees only the points outside $F$.
:::

::: answer chk:arco-cauchy
1. A disc has shadows of length $2r$, and $\pi \cdot 2r$ is its perimeter. For a convex polygon the perimeter is $\pi$ times the mean length of the shadows.
2. All of them. The mean shadow is a quarter of the area.
3. Only to find the constant $c$, the integral of $|\nu \cdot e|$ over the sphere. A direct computation would do as well.
:::

::: answer chk:arco-computing
1. It takes differences over the full width of a cell. These differences divided by $h$ and $k$ tend to the derivatives, so the sum tends to the integral for a map of class $C^1$.
2. $2\pi t$. The lengths are $2\pi\tau$, and the weight is symmetric around $t$.
3. The value $0$. This is correct if the level set is empty, and wrong if the strip is too thin for the grid.
:::

## Exercises

::: solution exr:arco-three-jacobians
*First matrix.* $L L^{\mathsf T} = 9 + 16 = 25$, so $J_L = 5$. The minors are $3$ and $4$.

*Second matrix.* The columns have the length $3$ and are orthogonal: $2 + 2 - 4 = 0$. So $L^{\mathsf T} L = 9 I$ and $J_L = 9$. The minors are $1 - 4 = -3$, $-2 - 4 = -6$ and $-4 - 2 = -6$, and $9 + 36 + 36 = 81$.

*Third matrix.* $L L^{\mathsf T} = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ has the determinant $3$, so $J_L = \sqrt3$. The minors are $1$, $1$ and $1$.
:::

::: solution exr:arco-helix
The speed is $|\gamma'(t)| = \sqrt{a^2 + b^2}$, so the length is $4\pi \sqrt{a^2 + b^2}$. For $b \ne 0$ the third coordinate shows that $\gamma$ is injective, and the length is $\mathcal{H}^1$ of the image (@prop:arco-surfaces). For $b = 0$ the image is a circle with $\mathcal{H}^1 = 2\pi a$, and the length is $4\pi a$. So the two agree exactly for $b \ne 0$.
:::

::: solution exr:arco-cone
The function $u(x) = \frac{h}{r} |x|$ is Lipschitz with $|Du| = \frac hr$ for $x \ne 0$. By @eq:arco-graph the area is
$$ \pi r^2 \sqrt{1 + \tfrac{h^2}{r^2}} = \pi r \sqrt{r^2 + h^2} . $$
At the tip $u$ is not differentiable. This is one point, a set of measure $0$, and the area formula for Lipschitz maps ignores it.
:::

::: solution exr:arco-cylinder
The solid cylinder is a convex body with the area $2\pi r^2 + 2\pi r h$. A quarter of it is the mean shadow $\frac{\pi r (r + h)}{2}$.

*One direction.* Let $e$ make the angle $\varphi \in [0, \pi]$ with the axis. On the two discs $|\nu \cdot e| = |\cos \varphi|$. On the side $\nu$ is horizontal, and at the angle $\theta$ from the horizontal part of $e$ we have $|\nu \cdot e| = \sin \varphi \, |\cos \theta|$. So by @eq:arco-shadow the shadow is
$$ \tfrac12 \Big( 2 \pi r^2 |\cos \varphi| + rh \sin \varphi \int_0^{2\pi} |\cos \theta| \, d\theta \Big) = \pi r^2 |\cos \varphi| + 2rh \sin \varphi . $$
*The mean.* By @ex:arco-archimedes the height $z = \cos \varphi$ is spread evenly over $[-1, 1]$. The mean of $|z|$ is $\frac12$, and the mean of $\sqrt{1 - z^2}$ is $\frac\pi4$. This gives $\frac{\pi r^2}{2} + \frac{\pi rh}{2}$.
:::

::: solution exr:arco-revolution
Let $f(\theta, z) = (\rho(z) \cos \theta, \rho(z) \sin \theta, z)$ for $\theta \in [0, 2\pi)$, $z \in [a, b]$. It is Lipschitz there, since $\rho$ is bounded. The vectors
$$ \partial_\theta f = \rho \, (-\sin \theta, \cos \theta, 0) , \qquad \partial_z f = (\rho' \cos \theta, \rho' \sin \theta, 1) $$
are orthogonal, so $Jf = \rho \sqrt{1 + \rho'^2}$ almost everywhere. On the part with $\rho(z) > 0$ the map is injective, and the area formula gives the integral. The part with $\rho(z) = 0$ has the image in the axis, a set with $\mathcal{H}^2$-measure $0$, and it adds $0$ to the integral.

For $\rho(z) = |z|$ we have $\rho'^2 = 1$ for $z \ne 0$. The area is $2\pi \sqrt2 \int_{-1}^1 |z| \, dz = 2\sqrt2 \, \pi$. The surface is a double cone, and @exr:arco-cone with $r = h = 1$ gives $\sqrt2 \, \pi$ for each half.
:::

::: solution exr:arco-constant
*Part 1.* Let $f = c$ on $E$. The number of points of $E$ above $y$ is $0$ for $y \ne c$. The one point $c$ has $\mathcal{H}^m$-measure $0$, because $m \ge 1$. So $\int_E Jf = 0$ by @eq:arco-area, although the number of points above $c$ can be infinite. Since $Jf \ge 0$, it is $0$ almost everywhere on $E$.

*Part 2.* Left: $|u'| = 1$ on $(-1, 0)$ and on $(1, 2)$, and $u' = 0$ on $(0, 1)$. The integral is $2$. Right: for $0 < y \le 1$ there are the two points $-y$ and $1 + y$. For $y = 0$ there are infinitely many, but $\{0\}$ has measure $0$. So the integral is $\int_0^1 2 \, dy = 2$.
:::

::: solution exr:arco-ball
*The distance from $0$.* Here $|Df| = 1$ for $x \ne 0$. For the unit ball $A$ the slice over $r \in (0, 1)$ is the sphere of radius $r$, with the measure $s_n r^{n-1}$ by @prop:haus-scaling. So $\omega_n = \int_0^1 s_n r^{n-1} \, dr = \frac{s_n}{n}$.

*The first coordinate.* Again $|Df| = 1$. The slice of the unit ball over $t \in (-1, 1)$ is a ball of dimension $n - 1$ and radius $\sqrt{1 - t^2}$. Its measure is $\omega_{n-1} (1 - t^2)^{(n-1)/2}$, and the coarea formula gives the second equation.

*Dimension three.* $\omega_3 = \pi \int_{-1}^1 (1 - t^2) \, dt = \frac{4\pi}{3}$, and $s_3 = 3 \omega_3 = 4\pi$.
:::

::: solution exr:arco-riesz
Let $L$ be the constant of $u$. By @eq:arco-graph and @eq:arco-change-injective
$$ \int_M |z|^{-s} \, d\mathcal{H}^m = \int_B \big( |x|^2 + u(x)^2 \big)^{-s/2} \sqrt{1 + |Du|^2} \, dx . $$
Since $|u(x)| \le L|x|$, the first factor lies between $(1 + L^2)^{-s/2} |x|^{-s}$ and $|x|^{-s}$. The second lies between $1$ and $\sqrt{1 + L^2}$. So the integral is finite if and only if $\int_B |x|^{-s} \, dx = m \omega_m \int_0^1 r^{m-1-s} \, dr$ is finite. This holds exactly for $s < m$.

For $m = 2$ and $u(x) = |x|$ the first factor is $2^{-s/2} |x|^{-s}$ and the second is $\sqrt2$. So for $0 \le s < 2$
$$ \int_M |z|^{-s} \, d\mathcal{H}^2 = 2^{(1-s)/2} \cdot 2\pi \int_0^1 r^{1-s} \, dr = \frac{2^{(3-s)/2} \, \pi}{2 - s} . $$
For $s = 0$ this is $\sqrt2 \, \pi$, the area of the cone.
:::

::: solution exr:arco-critical
*Part 1.* The set $Z$ is a Borel set (@lem:lipf-borel), and $\int_Z |Du| = 0$. By @eq:arco-level-sets with $A = Z$ the integral of $\mathcal{H}^1(Z \cap \{u = t\})$ over $t$ is $0$. So the length is $0$ for almost every $t$.

*Part 2.* The set $K = C \times C$ is compact, because $(a_k, b_k) \mapsto \sum_k (a_k, b_k) 3^{-k}$ is continuous on a compact product of finite sets. Let $p \ne p'$ be points of $K$, and let $k$ be the first index at which their digits $(a_k, b_k)$ differ. One of the coordinates then differs by at least
$$ 3^{-k} - \sum_{j > k} 3^{-j} = \tfrac12 \, 3^{-k} . $$
So $|p - p'| \ge \frac12 3^{-k}$, and the digits are unique. The digits $2a_j + b_j$ lie in $\{0, 1, 2, 3\}$, hence $|v(p) - v(p')| \le \sum_{j \ge k} 3 \cdot 4^{-j} = 4 \cdot 4^{-k}$. Together
$$ \frac{|v(p) - v(p')|}{|p - p'|} \le 8 \big( \tfrac34 \big)^k . $$
If $|p - p'| \to 0$, then $k \to \infty$, and the quotient tends to $0$ uniformly. So @thm:lipf-whitney with $F = K$ and $L = 0$ gives $g \in C^1(\mathbb{R}^2)$ with $g = v$ and $Dg = 0$ on $K$. Multiply $g$ by a smooth function with compact support that is $1$ near $K$. The product $u$ is Lipschitz, $Du = 0$ on $K$, and $u(K) = v(K)$ is the set of all numbers with an expansion in base $4$, the interval $[0, 1]$.

So critical values can fill an interval. Part 1 says only that most level lines meet the critical set in length $0$.
:::

::: solution exr:arco-crofton
*One segment.* Let $S$ be a segment of length $\ell$ with the unit vector $\tau$ along it. The projection $\pi_e$ sends it to a segment of length $\ell |\tau \cdot \tau_e|$, where $\tau_e$ is a unit vector of $e^\perp$. If $\tau$ is not parallel to $e$, then $\pi_e$ is injective on $S$. So the inner integral is the length of the shadow. If $\tau$ is parallel to $e$, both are $0$, because the shadow is a point. When $e$ turns once around the circle, $\tau_e$ does too, and
$$ \int_{S^1} \mathcal{H}^1(\pi_e(S)) \, d\sigma(e) = \ell \int_0^{2\pi} |\cos \theta| \, d\theta = 4 \ell . $$

*The union.* Let $S_1, \dots, S_j$ be the segments. Outside the finite set of the common points the number of points of $\Gamma$ above $q$ is the sum of the numbers for the $S_i$. The finite set has a shadow of measure $0$ for each $e$. Add the equations for the $S_i$.

*Convex polygons.* If $\Gamma$ is the boundary of a convex polygon $K$ with inner points, the inner number is $2$ for almost every $q$ in the shadow. So $2 \int_{S^1} \mathcal{H}^1(\pi_e(K)) \, d\sigma(e) = 4\ell$. This is @eq:arco-cauchy for $n = 2$, where $\omega_1 = 2$. For other sets $\Gamma$ the integral of the shadows can be smaller, and the number of points is needed.
:::

::: solution exr:arco-pappus
*The solid.* The map $F(\rho, z, \theta) = (\rho \cos \theta, \rho \sin \theta, z)$ on $H \times \mathbb{R}$ has $JF = \rho$, as in @ex:arco-plane-maps. It is injective on $A \times [0, 2\pi)$, and the image is the solid. So its volume is
$$ \int_0^{2\pi} \int_A \rho \, d\rho \, dz \, d\theta = 2\pi \int_A \rho = 2\pi \bar\rho_A |A| , \qquad \bar\rho_A = \frac{1}{|A|} \int_A \rho . $$
*The surface.* Let $\gamma = (\rho, z)$, and $f(s, \theta) = (\rho(s) \cos \theta, \rho(s) \sin \theta, z(s))$ on $[a, b] \times [0, 2\pi)$. The vector $\partial_s f$ has the length $|\gamma'|$, and $\partial_\theta f$ is orthogonal to it with the length $\rho$. The map is injective because $\gamma$ is injective and $\rho > 0$. So the area is $2\pi \int_a^b \rho |\gamma'| \, ds = 2\pi \bar\rho_\gamma \ell$, where $\bar\rho_\gamma = \frac1\ell \int_a^b \rho |\gamma'| \, ds$ is the mean over the length. A closed curve that is injective on $[a, b)$ has the same formula, since one circle has $\mathcal{H}^2$-measure $0$.

*The torus.* For a disc or a circle of radius $a$ with its center at the distance $R > a$ both means are $R$, by symmetry. The volume is $2\pi R \cdot \pi a^2 = 2\pi^2 a^2 R$, and the area is $2\pi R \cdot 2\pi a = 4\pi^2 a R$, as in @eq:arco-torus.
:::

::: solution exr:arco-graph-two
The derivative of $x \mapsto (x, u(x))$ has the rows $(1, 0)$, $(0, 1)$, $Dv$ and $Dw$. Its six minors are $1$, then up to signs the four partial derivatives of $v$ and $w$, and $\det Du$. By @eq:arco-minors
$$ \mathcal{H}^2(\text{graph}) = \int_U \sqrt{1 + |Dv|^2 + |Dw|^2 + (\det Du)^2} \, dx . $$
The map is injective, and a map of class $C^1$ on an open set is allowed in @thm:arco-area.

For $u(z) = z^2$ the derivative is a rotation with a stretching by $2|z|$. So $|Dv| = |Dw| = 2|z|$ and $\det Du = 4|z|^2$. The root is $\sqrt{1 + 8|z|^2 + 16|z|^4} = 1 + 4|z|^2$. The area is $\pi + 2\pi = 3\pi$. In this case it is the area of the domain and the area of the image with multiplicity added.
:::

::: solution exr:arco-quartic
*The bound.* Let $q = \sqrt{t}$ and $x^2 - 1 = q \cos s$, $y = q \sin s$. Then
$$ |Du|^2 = 16 x^2 (x^2 - 1)^2 + 4y^2 = 16 (1 + q \cos s) \, q^2 \cos^2 s + 4 q^2 \sin^2 s \le 16 (1 + q) \, q^2 . $$
Equality holds for $s = 0$. So $\delta = 8h \sqrt{t(1 + q)}$ is $2h \max |Du|$.

*The parametrization.* On the part with $x > 0$ we have $x' = -\frac{q \sin s}{2x}$ and $y' = q \cos s$. The four quarters of the line have equal lengths, and the total is
$$ 4 \int_0^{s_1} \sqrt{ \frac{t \sin^2 s}{4(1 + q \cos s)} + t \cos^2 s } \; ds , $$
with $s_1 = \pi$ for $t \le 1$ and $\cos s_1 = -\frac1q$ for $t \ge 1$. For $t > 1$ the integral is improper at $s_1$, where $x = 0$. The substitution $s = s_1 \sin v$ removes the singularity.

*Numbers.* On the square $[-\frac72, \frac72]^2$ with $h = \frac1{100}$ and this $\delta$ the program of the chapter gives (rounded)

| $t$ | $\delta$ | grid | integral |
| --- | --- | --- | --- |
| $\frac14$ | $0.049$ | $4.875$ | $4.878$ |
| $1$ | $0.113$ | $10.101$ | $10.479$ |
| $2$ | $0.176$ | $10.952$ | $10.950$ |
| $4$ | $0.277$ | $13.353$ | $13.355$ |

The level $t = 1$ is much worse. The line passes through the critical point $0$, where its two loops meet. Below this level the line has two parts, and above it one part. The length is smaller on both sides of $t = 1$, by about a multiple of $\sqrt{|t - 1|}$: at $t = 0.99$ it is smaller by $0.177$, and at $t = 1.01$ by $0.244$. So the mean over the levels between $t - \delta$ and $t + \delta$ in @eq:arco-strip is too small, by about a multiple of $\sqrt{\delta}$. A finer grid with the same $\delta$ does not help.
:::

::: solution exr:arco-eilenberg-ball
By Fubini's theorem the left side is $\omega_n$. On the right $\operatorname{Lip}(f) = 1$ and $\mathcal{H}^n(A) = \omega_n$, so the right side is $\omega_{n-k} \omega_k$. The quotient is
$$ \frac{\omega_n}{\omega_{n-k} \, \omega_k} = \frac{\pi}{4} \ \text{ for } (2, 1) , \qquad \frac{4\pi/3}{\pi \cdot 2} = \frac23 \ \text{ for } (3, 1) . $$
The unit ball of $\mathbb{R}^n$ lies in the product of the unit balls of $\mathbb{R}^k$ and $\mathbb{R}^{n-k}$. This product has the measure $\omega_k \omega_{n-k}$. The point $(\frac{4}{5} e_1, \frac{4}{5} e_1)$ is an inner point of the product and lies outside the closed ball. So the difference has positive measure, and the quotient is less than $1$.

For any measurable $A$ with $0 < |A| < \infty$ the left side is $|A|$ by Fubini's theorem, and the right side is $\frac{\omega_{n-k} \omega_k}{\omega_n} |A|$. So the quotient is the same.
:::

::: solution exr:arco-tube-boundary
*Part 1.* By @prop:arco-tubes $V'(r) = \mathcal{H}^{n-1}(\{d = r\})$ for almost every $r$. The boundary of $\{d \le r\}$ lies in $\{d = r\}$, because $\{d < r\}$ is open. Let $d(x) = r > 0$ and let $d$ be differentiable at $x$. The gradient is a unit vector $e$, so $d(x + \tau e) = r + \tau + o(\tau) > r$ for small $\tau > 0$. Hence $x$ is a boundary point of $\{d \le r\}$. The points outside $F$ where $d$ is not differentiable form a set $Z$ of measure $0$. By @lem:arco-slices $\mathcal{H}^{n-1}(Z \cap \{d = r\}) = 0$ for almost every $r$. For these $r$ the two sets have the same measure.

*Part 2.* Let $F = \{p_1, \dots, p_q\}$ and $\lambda > 1$. Let $x \in \{d = \lambda r\}$, let $p_i$ be a nearest point to $x$, and put $x' = p_i + \frac1\lambda (x - p_i)$. Then $|x' - p_i| = r$. For any $j$
$$ |x' - p_j| \ge |x - p_j| - |x - x'| \ge \lambda r - (\lambda - 1) r = r . $$
So $d(x') = r$, and $p_i$ is the only nearest point to $x'$. Equality for $j \ne i$ needs $|x - p_j| = \lambda r$ and $x'$ on the segment from $x$ to $p_j$. Then $p_j$ and $p_i$ lie on the same ray from $x$ at the same distance, and $p_j = p_i$.

Let $D_i$ be the set of the points of $\{d = r\}$ with the only nearest point $p_i$. These sets are disjoint Borel sets, and the scalings $h_i(y) = p_i + \lambda(y - p_i)$ map their union onto a set that contains $\{d = \lambda r\}$. So
$$ P(\lambda r) \le \sum_i \mathcal{H}^{n-1}(h_i(D_i)) = \lambda^{n-1} \sum_i \mathcal{H}^{n-1}(D_i) \le \lambda^{n-1} P(r) . $$
Divide by $(\lambda r)^{n-1}$. The value $P(r)$ is finite, because $\{d = r\}$ lies in finitely many spheres.
:::

::: solution exr:arco-superlevel
Let $g = \frac{1}{|Du|}$ at the points of $\{a < u \le b\}$ where $Du$ exists and is not $0$, and $g = 0$ elsewhere. This is a measurable function $\ge 0$. By hypothesis $g \, |Du| = 1$ at almost every point of $\{a < u \le b\}$. So @cor:arco-coarea-change gives
$$ V(a) - V(b) = |\{a < u \le b\}| = \int_{\mathbb{R}^n} g \, |Du| \, dx = \int_a^b \Big( \int_{\{u = t\}} g \, d\mathcal{H}^{n-1} \Big) dt . $$
The left side is finite. So the inner integral is an integrable function of $t \in [a, b]$, and $V$ is absolutely continuous on $[a, b]$. The formula for $V'$ follows from @thm:ldiff-ftc. By part 3 of @prop:arco-level-sets the points where $Du$ is $0$ or does not exist have measure $0$ on almost every level set, so there $g = \frac{1}{|Du|}$ almost everywhere.

*The example.* For $0 < t < 1$ the set $\{u > t\}$ is the ball of radius $\sqrt{1 - t}$, and $V(t) = \frac{4\pi}{3} (1 - t)^{3/2}$. So $-V'(t) = 2\pi \sqrt{1 - t}$. The level set is a sphere of area $4\pi (1 - t)$, and $|Du| = 2|x| = 2\sqrt{1 - t}$ on it. The quotient is the same. For $t \ge 1$ both sides are $0$.

*A flat part.* If $|\{u = t\}| = m > 0$ for some $t > 0$, then the limit of $V$ from the left at $t$ is $|\{u \ge t\}| = V(t) + m$. So $V$ jumps down by $m$, and it is not absolutely continuous. By @exr:lipf-level $Du = 0$ almost everywhere on such a level set.
:::

::: solution exr:arco-lean
The first statement is a theorem of Mathlib. For the second statement take $g = 1$. Then the integral of $|\det f'(x)|$ over $S$ is $0$, so the determinant is $0$ at almost every point of $S$. An injective linear map of $\mathbb{R}^n$ into itself has a determinant different from $0$. So almost no point is in $S$. The proof works in each real normed space of finite dimension with a measure that is invariant under translations.

```lean
import Mathlib.MeasureTheory.Function.Jacobian

open MeasureTheory Set

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]
  (μ : Measure E) [μ.IsAddHaarMeasure] {S : Set E} {f : E → E}
  {f' : E → E →L[ℝ] E}

theorem area_injective (hS : MeasurableSet S)
    (hf' : ∀ x ∈ S, HasFDerivWithinAt f (f' x) S x)
    (hf : InjOn f S) (g : E → ENNReal) :
    ∫⁻ y in f '' S, g y ∂μ =
      ∫⁻ x in S, ENNReal.ofReal |(f' x).det| * g (f x) ∂μ :=
  lintegral_image_eq_lintegral_abs_det_fderiv_mul μ hS hf' hf g

theorem null_of_null_image (hS : MeasurableSet S)
    (hf' : ∀ x ∈ S, HasFDerivWithinAt f (f' x) S x)
    (hf : InjOn f S) (hinj : ∀ x ∈ S, Function.Injective (f' x))
    (h0 : μ (f '' S) = 0) : μ S = 0 := by
  have h1 := lintegral_abs_det_fderiv_eq_addHaar_image μ hS hf' hf
  rw [h0, lintegral_eq_zero_iff'
    (aemeasurable_ofReal_abs_det_fderivWithin μ hS hf')] at h1
  have h2 := (ae_restrict_iff' hS).1 h1
  have h3 : ∀ᵐ x ∂μ, x ∉ S := by
    filter_upwards [h2] with x hx hxS
    have h4 : (f' x).det = 0 := by
      simpa [ENNReal.ofReal_eq_zero] using hx hxS
    have h5 := (LinearMap.bot_lt_ker_of_det_eq_zero h4).ne'
    exact h5 (LinearMap.ker_eq_bot.2 (hinj x hxS))
  simpa [ae_iff] using h3
```
:::

::: solution exr:arco-weyl
Let $T_\rho = \{ x : d(x, M) \le \rho \}$. Let $\Phi(p, \tau) = p + \tau N(p)$ on $M \times (-\varepsilon, \varepsilon)$. The normal space at $p$ is $\mathbb{R} N(p)$, so by @thm:vbd-tubular $\Phi$ is a diffeomorphism onto the set $\{ d(\cdot, M) < \varepsilon \}$.

*The image.* For $0 < r < \varepsilon$ we have $\Phi(M \times [-r, r]) = T_r$. The point $\Phi(p, \tau)$ has a distance of at most $|\tau|$ from $M$. Conversely, let $d(x, M) \le r$, and let $p \in M$ be a nearest point. The function $|x - \cdot|^2$ on $M$ has a minimum at $p$, so $x - p$ is orthogonal to $T_pM$. So $x = \Phi(p, \tau)$ with $|\tau| = |x - p| \le r$.

*The Jacobian.* Since $|N|^2 = 1$, the derivative $S_p = dN_p$ maps $T_pM$ into itself. Let $\psi$ be the inverse of a chart, defined on an open set $W \subset \mathbb{R}^2$, and let $F(w, \tau) = \Phi(\psi(w), \tau)$. With $p = \psi(w)$ the columns of $DF$ are
$$ (I + \tau S_p) \, \partial_1 \psi , \qquad (I + \tau S_p) \, \partial_2 \psi , \qquad N(p) . $$
The first two are tangent to $M$ at $p$, and the third is a unit vector orthogonal to them. So $JF = |\det(I + \tau S_p)| \, J\psi$. For the linear map $S_p$ of a plane
$$ \det(I + \tau S_p) = 1 + \tau \operatorname{tr} S_p + \tau^2 K(p) . $$
For $|\tau| < \varepsilon$ this is not $0$, because $\Phi$ is a diffeomorphism. It is $1$ for $\tau = 0$ and continuous in $\tau$, so it is positive.

*The volume.* Cut $M$ into finitely many disjoint Borel sets $M_i$, each in the domain of one chart. The sets $\Phi(M_i \times [-r, r])$ are disjoint with the union $T_r$. By @thm:arco-area for $F$ and @eq:arco-change-injective for $\psi$
$$ |T_r| = \int_M \int_{-r}^{r} \big( 1 + \tau \operatorname{tr} S_p + \tau^2 K(p) \big) \, d\tau \, d\mathcal{H}^2(p) = \int_M \Big( 2r + \frac{2r^3}{3} K \Big) d\mathcal{H}^2 . $$
All functions are continuous, and $\mathcal{H}^2(M) < \infty$, because $M$ is compact. This is @eq:arco-weyl.

*The sphere.* For the radius $a$ let $N(p) = \frac pa$. Then $S_p = \frac1a I$ and $K = \frac{1}{a^2}$, so $\int K = 4\pi$. The formula gives $8\pi a^2 r + \frac{8\pi r^3}{3}$. For $r < a$ the tube is a shell of the volume $\frac{4\pi}{3} \big( (a + r)^3 - (a - r)^3 \big) = \frac{4\pi}{3} (6a^2 r + 2r^3)$, the same number.

*The torus.* For $r < a$ and $a + r < R$ the tube comes from a ring in the half plane with the radii $a - r$ and $a + r$. By @exr:arco-pappus its volume is $2\pi R \cdot 4\pi a r = 8\pi^2 a R r$. This is $2r$ times the area $4\pi^2 aR$, with no term $r^3$. So $\int K = 0$ for the torus.
:::
