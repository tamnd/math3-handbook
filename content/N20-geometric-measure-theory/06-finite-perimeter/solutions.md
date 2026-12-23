---
title: Answers and solutions
---

## Check yourself

::: answer chk:fper-opening
1. For the sides parallel to the pixels it is the length of the square. After the turn each side has equal parts in the two directions of the grid. A side of length $\ell$ gives steps with the total length $\sqrt2 \, \ell$. So the limit is $\sqrt2$ times the length.
2. The bound says that the lengths have at least the lower limit $2\pi r$. The number $8r$ is larger than $2\pi r$, so it is allowed.
3. The bound $|X| \le 1$ gives $X \cdot \nu \le 1$ on the boundary. A fixed $X$ has a bounded divergence that does not depend on $h$. So $\int_{E_h} \operatorname{div} X \to \int_D \operatorname{div} X$.
:::

::: answer chk:fper-definition
1. Up to a null set $E$ is $(0, 2)$. So $D1_E = \delta_0 - \delta_2$, where $\delta_a$ is the point mass at $a$, and $P(E) = 2$. The point $1$ does not count.
2. We have $\int u \operatorname{div} X = -\int X \cdot \nabla u$. So $X$ must be nearly $-\frac{\nabla u}{|\nabla u|}$ where $\nabla u \ne 0$. It points to smaller values of $u$.
3. Add to the unit disc $E$ in the plane $h^3$ disjoint discs of the radius $\frac{1}{h^2}$ far from $E$. Their area is $\frac{\pi}{h} \to 0$, and their total length is $2\pi h \to \infty$.
:::

::: answer chk:fper-compactness
1. The inequality $\sum_{j \ge 2} |Du|(V_j) \le 2 |Du|(U \setminus \overline{U_1})$.
2. It is $P(E; B(0, 1))$, the area of the part of the plane $\partial E$ in the unit ball. If the plane contains $0$, it is $\omega_{n-1}$.
3. The functions are $1_{E_h}$, and $\int_V 1_{E_h} \le |V| < \infty$ for every $V \Subset U$.
:::

::: answer chk:fper-coarea
1. For $u = 1_E$ the set $\{u > t\}$ is $E$ for $0 \le t < 1$, all of $U$ for $t < 0$, and empty for $t \ge 1$. So the integral is $P(E; U)$. For $3 \cdot 1_E$ the interval is $[0, 3)$, and the integral is $3 P(E; U)$.
2. At points of $E_h \Delta E$ we need a lower bound for $|w_h - 1_E|$. It is $\min(t_h, 1 - t_h)$. If this number tends to $0$ too fast, the bound for $|E_h \Delta E|$ is lost.
3. It says $1 \le \frac12 P(E)$, so $P(E) \ge 2$. This is true. By @prop:fper-line $E$ is a union of intervals if $P(E) < \infty$, and one of finite positive length has two end points.
:::

::: answer chk:fper-poincare
1. One of the two sets $E \cap B$ and $B \setminus E$ is a null set.
2. No. Take $E$ as one of the two balls. Then $P(E; B) = 0$, but both parts have positive measure.
3. For a disc of radius $\rho$ inside $B$ it is $\frac{\sqrt\pi \rho}{2\pi\rho} = \frac{1}{2\sqrt\pi} = 0.2821$, for every $\rho$ with $\pi\rho^2 \le \frac12 |B|$.
:::

::: answer chk:fper-reduced
1. The two sides have the same length in the disc. The angle between the outer normals is $180° - \beta$. So the mean has the length $\cos \frac{180° - \beta}{2} = \sin \frac\beta2$. For $\beta = 90°$ this is $\frac{\sqrt2}{2}$.
2. No. Then $D1_E = 0$ in $B(x, 1)$, so the measure of the small balls is $0$, and the definition asks for positive numbers.
3. In @eq:fper-half. At the cusp the mean normal tends to $0$, and there the density bounds are false.
:::

::: answer chk:fper-degiorgi
1. Step 2. The quotient in @eq:fper-normal-limit tends to a vector of the length $\frac{\sqrt2}{2}$, so $\lambda$ is not $-\nu \cdot D1_F$. The sets $E_{x,r}$ still have a limit. It is a quarter of the plane.
2. It is $\frac12$, since the limit is a half-space with $0$ on its boundary.
3. It is $\mathcal{H}^1(\partial^*E \cap B(0, 1))$. This is the length of the parabola in the disc plus the sum of the lengths of all circles $\partial D_j$, which is $\sum_{j \ge 1} \pi 4^{-j} = \frac\pi3$.
:::

::: answer chk:fper-gauss-green
1. Only the essential boundary. The density at the corner is $\frac{\beta}{2\pi}$ for the interior angle $\beta < \pi$, which is neither $0$, $\frac12$ nor $1$.
2. The union is $\mathbb{R}^n$ and the intersection is empty up to a null set, so the left side is $0$. The right side is $2P(E)$.
3. Almost every point outside $E$ has the density $0$ by @thm:ldiff-density, and every point outside $E$ is in the topological boundary. So these are nearly all points outside $E$, a set of infinite area.
:::

::: answer chk:fper-existence
1. A jump of $E$ on $\partial A$ would be free. The set $E_0 \setminus A$ would always win with the value $0$.
2. The set $E_0$ itself. Take the constant field $X = \nu$, the outer normal of the half-plane. As in @eq:fper-calibration, each $E \in \mathcal{A}$ has $P(E; \overline{A}) \ge \int X \cdot \nu_{E_0} \, d|D1_{E_0}| = P(E_0; \overline{A})$.
3. By $\sqrt2$. For the edge in the direction of an axis $\varphi_4 = 1$, and at $45°$ it is $\sqrt2$.
:::

## Exercises

::: solution exr:fper-polygon
Each side has the length $2 \sin \frac\pi k$. By @prop:fper-lipschitz $P(E_k) = 2k \sin \frac\pi k$, and the limit is $2\pi$. The normals of the polygon tend uniformly to the normals of the circle. If $X$ is a field that is equal to $\frac{x}{|x|}$ near the circle, then $X \cdot \nu_{E_k} \to 1$ uniformly on the boundary, and nothing is lost in @eq:fper-field-bound. On the pixel sets the normals have only four directions, and $X \cdot \nu$ is less than $1$ on most sides.
:::

::: solution exr:fper-null-set
The set of the points with rational coordinates is countable. So $E$ is the disc $D$ up to a null set, and $P(E) = P(D) = 2\pi$. The set $E$ has no interior point, and its closure is the closed disc. So its topological boundary is the closed disc, a set of the area $\pi$. The reduced boundary depends only on $D1_E = D1_D$. At each point of the circle the mean normal tends to the normal of the circle. So $\partial^*E$ is the unit circle.
:::

::: solution exr:fper-annulus
By @prop:fper-lipschitz the perimeter is the length of the two circles, $2\pi + 4\pi = 6\pi$. The outer normal is $\nu_E(x) = \frac{x}{|x|}$ for $|x| = 2$ and $\nu_E(x) = -\frac{x}{|x|}$ for $|x| = 1$. It points to the hole. In $\mathbb{R}^n$ we get $n \omega_n (1 + 2^{n-1})$, which is also right for $n = 1$: it is $4$, the number of the end points of two intervals.
:::

::: solution exr:fper-corner-density
In a small disc the polygon is a sector with the angle $\beta$. So the density is $\frac{\beta}{2\pi}$, with $\beta$ in radians. It lies between $0$ and $1$, so $x \in \partial^eE$. It is not $\frac12$, so $x \notin \partial^*E$ by the first inclusion in @thm:fper-federer.
:::

::: solution exr:fper-complement
For $X \in C_c^\infty(\mathbb{R}^n; \mathbb{R}^n)$ we have $\int_{\mathbb{R}^n} \operatorname{div} X = 0$. So $\int_{\mathbb{R}^n \setminus E} \operatorname{div} X = \int_E \operatorname{div}(-X)$. The fields $X$ and $-X$ are allowed at the same time, so the suprema agree. This holds also if they are $\infty$.

Let $n \ge 2$ and $P(E) < \infty$. By @cor:fper-one-finite at least one of the two numbers is finite. They cannot both be finite, because their sum is $|\mathbb{R}^n| = \infty$.
:::

::: solution exr:fper-scaling
For $X \in C_c^\infty(\mathbb{R}^n; \mathbb{R}^n)$ let $Y(x) = X(\lambda x)$. Then $\operatorname{div} Y(x) = \lambda (\operatorname{div} X)(\lambda x)$, and with $y = \lambda x$
$$ \int_{\lambda E} \operatorname{div} X \, dy = \lambda^n \int_E (\operatorname{div} X)(\lambda x) \, dx = \lambda^{n-1} \int_E \operatorname{div} Y \, dx . $$
The map $X \mapsto Y$ is a bijection of the fields with length at most $1$. Take suprema. Since $|\lambda E| = \lambda^n |E|$, the quotient does not change for $q = \frac{n-1}{n}$. In the plane $q = \frac12$. A square with the side $s$ has the quotient $\frac{4s}{s} = 4$. A disc has $\frac{2\pi r}{\sqrt\pi r} = 2\sqrt\pi = 3.545$.
:::

::: solution exr:fper-infinite
Let $D_j$ be the open disc with the center $(4j, 0)$ and the radius $\frac1j$, and $E = \bigcup_{j \ge 1} D_j$. The discs have disjoint closures, and $|E| = \pi \sum_j \frac{1}{j^2} = \frac{\pi^3}{6}$. A bounded open set meets finitely many of them, so the perimeter is locally finite. For the open set $U_m = \{ x_1 < 4m + 2 \}$ we have $P(E) \ge P(E; U_m) = 2\pi \sum_{j \le m} \frac1j \to \infty$.

For the second set take circles that tend to $0$. For $k \ge 1$ let the open ring $R_k = \{ 2^{-k-1} < |x| < 2^{-k} \}$ contain $m_k$ disjoint closed discs of equal radius $\rho_k$ with $m_k \rho_k \ge 1$. There is room for them. A square of the side $s$ in $R_k$ contains $M^2$ such discs with the radius $\frac{s}{4M}$, and $M^2 \cdot \frac{s}{4M} \ge 1$ for large $M$. Let $E$ be the union of the interiors of all these discs. Then $P(E; R_k) \ge 2\pi$ for every $k$. So $P(E; B(0, r)) = \infty$ for each $r > 0$.
:::

::: solution exr:fper-half-space
Let $P(E) < \infty$. By the proof of @cor:fper-smooth-sets there are $w_h \in C_c^\infty(\mathbb{R}^n)$ with $0 \le w_h \le 1$, $\int |w_h - 1_E| \to 0$ and $\limsup_h \int |\nabla w_h| \le P(E)$. Let $v = w_h 1_H$ and $X \in C_c^\infty(\mathbb{R}^n; \mathbb{R}^n)$ with $|X| \le 1$. The divergence theorem in $H$, whose outer normal is $\nu$, gives
$$ \int v \operatorname{div} X \, dx = \int_{\partial H} w_h X \cdot \nu \, d\mathcal{H}^{n-1} - \int_H \nabla w_h \cdot X \, dx \le \int_{\partial H} w_h \, d\mathcal{H}^{n-1} + \int_H |\nabla w_h| \, dx . $$
The function $w_h$ has compact support. So the fundamental theorem on the lines in the direction $\nu$ gives
$$ \int_{\partial H} w_h \, d\mathcal{H}^{n-1} = - \int_{\mathbb{R}^n \setminus H} \nabla w_h \cdot \nu \, dx \le \int_{\mathbb{R}^n \setminus H} |\nabla w_h| \, dx . $$
Together $|D(w_h 1_H)|(\mathbb{R}^n) \le \int |\nabla w_h|$. Moreover $w_h 1_H \to 1_{E \cap H}$ in $L^1(\mathbb{R}^n)$. By @prop:fper-semicontinuous $P(E \cap H) \le P(E)$.

For $E = \mathbb{R}^n$ and $n \ge 2$ we have $P(E) = 0$ and $P(E \cap H) = P(H) = \infty$. For $n = 1$ it is $0$ and $1$.
:::

::: solution exr:fper-rof
Let $F(u)$ be the sum, let $u \in BV(\mathbb{R})$ with $F(u) < \infty$, and let $m = \frac1L \int_0^L u$. The mean minimizes the square distance to a constant, so $\int_0^L (u - c)^2 \ge L(m - c)^2$. We claim $|Du|(\mathbb{R}) \ge 2|m|$. Let $m > 0$; the case $m < 0$ is the same with $-u$. In $(0, L)$ the values $u \ge m$ occur on a set of positive measure. Since $u \in L^1(\mathbb{R})$, for each $\varepsilon > 0$ there are sets of positive measure to the left of $0$ and to the right of $L$ on which $|u| < \varepsilon$. As in the proof of @prop:fper-line $u(y) - u(x) = Du((x, y])$ for almost all $x < y$. So for almost all points $x < y < z$ of these three sets $|Du|(\mathbb{R}) \ge |u(y) - u(x)| + |u(z) - u(y)| \ge 2(m - \varepsilon)$. This shows the claim. So
$$ F(u) \ge L(m - c)^2 + 2|m| . $$
As a function of $m$ the right side is convex. For $m > 0$ its derivative is $2L(m - c) + 2$. So the minimum is at $m = c - \frac1L$ if $cL > 1$, and at $m = 0$ if $cL \le 1$. The function $u = m \, 1_{(0, L)}$ with this $m \ge 0$ has $|Du|(\mathbb{R}) = 2m$ and equality everywhere. So
$$ u = \max \big( c - \tfrac1L , 0 \big) \, 1_{(0, L)} $$
has the least value. It is the only such function, because $F$ is strictly convex. The jumps stay at their places, and the height decreases by $\frac1L$. For $cL \le 1$, so for low or narrow steps, we get $u = 0$.
:::

::: solution exr:fper-unbounded
In polar coordinates $\int u \le \int_{|x| < 1} |x|^{-a} \, dx = 2\pi \int_0^1 r^{1-a} \, dr < \infty$. For $0 < |x| < 1$ we have $|\nabla u| = a |x|^{-a-1}$, with the integral
$$ \int_{|x| < 1} |\nabla u| \, dx = 2\pi a \int_0^1 r^{-a} \, dr = \frac{2\pi a}{1 - a} . $$
This is a weak gradient on $\mathbb{R}^2$. The function $u$ is Lipschitz outside each disc $B(0, \varepsilon)$. If we integrate $u \operatorname{div} X$ there by parts, the boundary term on the circle is at most $2\pi \varepsilon \cdot \varepsilon^{-a} \sup |X| \to 0$. So @eq:fper-gradient gives $|Du|(\mathbb{R}^2) = \frac{2\pi a}{1 - a}$.

For $t \ge 0$ the set $\{u > t\}$ is the disc of radius $(1 + t)^{-1/a}$, up to the point $0$. So @thm:fper-coarea gives
$$ |Du|(\mathbb{R}^2) = \int_0^\infty 2\pi (1 + t)^{-1/a} \, dt = \frac{2\pi}{\frac1a - 1} = \frac{2\pi a}{1 - a} . $$
On the line every $u \in BV(\mathbb{R})$ is bounded up to a null set. As in the solution of @exr:fper-rof we have $|u(y) - u(x)| \le |Du|(\mathbb{R})$ for almost all $x$ and $y$, and $|u(x)|$ is small for some of these $x$. So $|u| \le |Du|(\mathbb{R})$ almost everywhere.
:::

::: solution exr:fper-max
For every $t$ we have $\{ \max(u, v) > t \} = \{u > t\} \cup \{v > t\}$ and $\{ \min(u, v) > t \} = \{u > t\} \cap \{v > t\}$. By @prop:fper-union
$$ P(\{ \max(u, v) > t \}; U) + P(\{ \min(u, v) > t \}; U) \le P(\{u > t\}; U) + P(\{v > t\}; U) . $$
Integrate over $t$ and use @thm:fper-coarea four times. The functions are in $L^1_{\mathrm{loc}}(U)$, so the theorem applies, and values $\infty$ are allowed.

On the line let $u = 1_{(0, 1)}$ and $v = 1_{(1, 2)}$. The maximum is $1_{(0, 2)}$ up to a null set, with the variation $2$, and the minimum is $0$. The right side is $4$.
:::

::: solution exr:fper-graph
The set $E$ is open in $D \times \mathbb{R}$, because $\psi$ is continuous. Its boundary in $D \times \mathbb{R}$ is the graph $G$ of $\psi$. Turn the axis $y$ to its negative and change the sign of one coordinate of $x'$. This is a rotation, and after it $E$ lies above a Lipschitz graph. So @prop:fper-lipschitz applies with $U = D \times \mathbb{R}$. It gives $P(E; U) = \mathcal{H}^{n-1}(G)$, and by @eq:arco-graph this is $\int_D \sqrt{1 + |\nabla \psi|^2} \, dx'$. The outer normal is
$$ \nu_E(x', \psi(x')) = \frac{(-\nabla \psi(x'), 1)}{\sqrt{1 + |\nabla \psi(x')|^2}} \qquad \text{for almost every } x' \in D . $$
For $\psi(x) = |x|$ on $(-1, 1)$ we have $|\psi'| = 1$ almost everywhere, so the number is $2\sqrt2$.
:::

::: solution exr:fper-grid-directions
For the slope $m$ we have $\cos \theta = \frac{1}{\sqrt{1 + m^2}}$ and $\sin \theta = \frac{m}{\sqrt{1 + m^2}}$, and the program has the data $y < mx$. The costs are in the table. The last row has $2 \varphi_4$ and $2 \varphi_8$.

| $h$ | $\frac12$, four | $\frac12$, eight | $\frac13$, four | $\frac13$, eight |
| --- | --- | --- | --- | --- |
| $1/8$ | $2.7500$ | $2.2374$ | $2.7500$ | $2.3106$ |
| $1/16$ | $2.7500$ | $2.2008$ | $2.5000$ | $2.1705$ |
| $1/32$ | $2.7500$ | $2.2008$ | $2.5625$ | $2.1781$ |
| $2 \varphi$ | $2.6833$ | $2.1593$ | $2.5298$ | $2.1593$ |

The numbers $2 \varphi_4$ are $\frac{6}{\sqrt5}$ and $\frac{8}{\sqrt{10}}$. The two values of $2 \varphi_8$ are equal. The angles of the two slopes have the sum $45°$, and $\varphi_8 = \frac{\cos(\theta - 22.5°)}{\cos 22.5°}$ for $0 \le \theta \le 45°$. For $h = \frac1{32}$ the costs differ from $2 \varphi$ by at most $3$ percent, but from the length $2$ of the chord by at least $8$ percent.

The minimum cut is not unique. In all twelve cases the smallest and the largest minimum cut are different.
:::

::: solution exr:fper-support
1. For all $X$ the integrals of $\operatorname{div} X$ over $E$ and $E'$ agree. So $D1_E = D1_{E'}$, and @def:fper-reduced-boundary uses only this measure. The topological boundary can change. In @exr:fper-null-set it grows from a circle to a closed disc.

2. Let $S$ be the set of all $x \in U$ with $|D1_E|(B(x, r)) > 0$ for all $r > 0$ with $B(x, r) \subset U$. First we show that $S$ is the closure of $\partial^*E$ in $U$. The set $S$ is closed in $U$ and contains $\partial^*E$. If $x \in U$ is not in the closure, then a ball $B(x, r) \subset U$ has no point of $\partial^*E$. By @prop:fper-reduced-full $|D1_E|(B(x, r)) = 0$, so $x \notin S$.

Now let $B = B(x, r) \subset U$. If $|D1_E|(B) = 0$, then $1_E$ has the weak derivative $0$ in $B$. By @prop:esb-constant it is constant almost everywhere in $B$, so $|E \cap B|$ is $0$ or $|B|$. Conversely, if $|E \cap B|$ is $0$ or $|B|$, then $\int_B 1_E \operatorname{div} X = 0$ for all $X \in C_c^\infty(B; \mathbb{R}^n)$, so $|D1_E|(B) = 0$. Hence $x \in S$ if and only if $0 < |E \cap B(x, r)| < |B(x, r)|$ for all these $r$. If this holds for all small $r$, it holds for all larger $r$ too.
:::

::: solution exr:fper-convex
We may assume $P(E) < \infty$. For $K = \emptyset$ and $K = \mathbb{R}^n$ there is nothing to show. Otherwise let $x \notin K$, and let $p$ be the point of $K$ that is nearest to $x$. The open half-space $\{ y : (y - p) \cdot (x - p) > 0 \}$ contains $x$ and does not meet $K$. So the open set $\mathbb{R}^n \setminus K$ is a union of open half-spaces. Countably many of them have the same union, because the topology of $\mathbb{R}^n$ has a countable base.

So $K$ is the intersection of closed half-spaces $H_1, H_2, \dots$. A closed half-space is an open one up to a null set. Put $E_k = E \cap H_1 \cap \dots \cap H_k$. By @exr:fper-half-space, used $k$ times, $P(E_k) \le P(E)$. The sets $E_k$ decrease to $E \cap K$. Since $|E| < \infty$, we get $|E_k \setminus (E \cap K)| \to 0$. By @prop:fper-semicontinuous $P(E \cap K) \le P(E)$.

If $K \subset E$, then $E \cap K = K$. For $K = \emptyset$ the claim is clear. For an open convex $K \ne \emptyset$ we may assume $0 \in K$. Then $\overline{K} \subset (1 + \varepsilon) K$ for every $\varepsilon > 0$. So $|(\overline{K} \setminus K) \cap B(0, R)| \le \big( (1 + \varepsilon)^n - 1 \big) |B(0, R)|$ for each $R$, and $\overline{K} \setminus K$ is a null set. Hence $P(E \cap K) = P(E \cap \overline{K}) \le P(E)$.
:::

::: solution exr:fper-half-density
Let $E_m$ be the union of the first $m$ discs and $T_m$ the union of the other ones. As in @ex:fper-dense $P(T_m) \le \sum_{j > m} 2\pi 2^{-j} = 2\pi 2^{-m}$. For every open $V$ we have $P(E; V) \le P(E_m; V) + P(T_m; V)$ by @prop:fper-union. All these measures are finite Radon measures, and a Borel set $B$ is the limit in measure of open sets $V \supset B$. So the inequality holds for every Borel set $B$ in place of $V$.

Take $B = \mathbb{R}^2 \setminus Z$. It is a Borel set, because $Z$ is a countable union of circles. The topological boundary of $E_m$ lies in $Z$. Every point outside it has a neighborhood in which $1_{E_m}$ is constant. So $P(E_m; \mathbb{R}^2 \setminus Z) = 0$, and
$$ P(E; \mathbb{R}^2 \setminus Z) \le P(T_m) \le 2\pi 2^{-m} \to 0 . $$
By @thm:fper-degiorgi $\mathcal{H}^1(\partial^*E \setminus Z) = 0$. By @thm:fper-federer the sets $E^{(1/2)}$ and $\partial^*E$ differ by a null set. So $\mathcal{H}^1(E^{(1/2)} \setminus Z) = 0$ and $\mathcal{H}^1(E^{(1/2)}) = P(E) \le 2\pi$. Since $0 < |E| < \infty$, @eq:fper-isoperimetric gives $P(E) > 0$.
:::

::: solution exr:fper-lean
We have $\int_{a_i}^{b_i} \varphi' = \varphi(b_i) - \varphi(a_i)$, and this number has at most the absolute value $2$. The sum of $k$ such numbers is at most $2k$. This is the upper bound in $P(E) = 2k$.

For intervals $a_1 < b_1 < a_2 < b_2 < \dots < b_k$ let $\varphi(a_i) = -1$ and $\varphi(b_i) = 1$. Between two neighbors of these $2k$ points join the values by a monotone $C^1$ function whose derivative is $0$ at both ends. To the left of $a_1$ and to the right of $b_k$ let $\varphi$ be constant. Then $|\varphi| \le 1$ and $\int_E \varphi' = 2k$.

The Lean statement is the upper bound. The intervals are half-open, so they may have common end points, and an interval may be empty.

```lean
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

open MeasureTheory Set

theorem flux_le_two_card {ι : Type*} (s : Finset ι) (a b : ι → ℝ)
    (hab : ∀ i ∈ s, a i ≤ b i)
    (hd : (s : Set ι).PairwiseDisjoint fun i => Ioc (a i) (b i))
    {φ : ℝ → ℝ} (hφ : ContDiff ℝ 1 φ) (h1 : ∀ x, |φ x| ≤ 1) :
    |∫ x in ⋃ i ∈ s, Ioc (a i) (b i), deriv φ x| ≤ 2 * s.card := by
  have hc : Continuous (deriv φ) := hφ.continuous_deriv le_rfl
  have hi : ∀ i ∈ s, IntegrableOn (deriv φ) (Ioc (a i) (b i)) :=
    fun i _ => hc.integrableOn_Icc.mono_set Ioc_subset_Icc_self
  rw [integral_biUnion_finset s (fun i _ => measurableSet_Ioc) hd hi]
  calc |∑ i ∈ s, ∫ x in Ioc (a i) (b i), deriv φ x|
      ≤ ∑ i ∈ s, |∫ x in Ioc (a i) (b i), deriv φ x| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _i ∈ s, (2 : ℝ) := by
        refine Finset.sum_le_sum fun i hs => ?_
        rw [← intervalIntegral.integral_of_le (hab i hs),
          intervalIntegral.integral_deriv_eq_sub
            (fun x _ => hφ.differentiable one_ne_zero x)
            (hc.intervalIntegrable _ _)]
        have h2 := abs_le.1 (h1 (a i))
        have h3 := abs_le.1 (h1 (b i))
        exact abs_le.2 ⟨by linarith [h2.2, h3.1], by linarith [h2.1, h3.2]⟩
    _ = 2 * s.card := by rw [Finset.sum_const, nsmul_eq_mul, mul_comm]
```
:::

::: solution exr:fper-discs
1. Let $E_m = D_1 \cup \dots \cup D_m$. The closures are disjoint, so by @prop:fper-lipschitz $D1_{E_m} = -\sum_{j \le m} \nu_j \, \mathcal{H}^1 \llcorner \partial D_j$, where $\nu_j$ is the outer normal of $D_j$. Let $\mu = \mathcal{H}^1 \llcorner Z$. The circles are disjoint, so $\mu(\mathbb{R}^2) = 2\pi \sum_j r_j < \infty$. Let $\nu = \nu_j$ on $\partial D_j$. For $X \in C_c^1(\mathbb{R}^2; \mathbb{R}^2)$ we have
$$ \int_E \operatorname{div} X \, dx = \lim_{m \to \infty} \int_{E_m} \operatorname{div} X \, dx = \lim_{m \to \infty} \sum_{j \le m} \int_{\partial D_j} X \cdot \nu_j \, d\mathcal{H}^1 = \int X \cdot \nu \, d\mu . $$
The first equality holds because $|E \setminus E_m| \le \pi \sum_{j > m} r_j^2 \to 0$, and the last one because $\mu$ is finite. So $D1_E = -\nu \mu$ and $|D1_E| = \mu$. In particular $P(E) = 2\pi \sum_j r_j$.

By @thm:fper-degiorgi also $|D1_E| = \mathcal{H}^1 \llcorner \partial^*E$. So $\mathcal{H}^1(Z \setminus \partial^*E) = |D1_E|(Z \setminus \partial^*E) = 0$, and $\mathcal{H}^1(\partial^*E \setminus Z) = |D1_E|(\partial^*E \setminus Z) = \mu(\partial^*E \setminus Z) = 0$.

2. Let $q_1, q_2, \dots$ be the points of the open unit square $Q$ with rational coordinates. Suppose that $D_1, \dots, D_{j-1}$ are chosen with disjoint closures in $Q$. Their closures do not cover all $q_i$. Take the first $q_i$ that is in none of them. Let $D_j$ be a disc with the center $q_i$ and a radius $r_j \le 2^{-j-1}$. Choose $r_j$ so small that the closure lies in $Q$ and does not meet the other closures. Each $q_i$ is in one of the sets $\overline{D_j}$ after at most $i$ steps. So the closure of $E = \bigcup_j D_j$ contains $\overline{Q}$, and it is equal to $\overline{Q}$. Since $E$ is open, its topological boundary is $\overline{Q} \setminus E$. We have $|E| \le \sum_j \pi 4^{-j-1} = \frac{\pi}{12} < 1$. So the boundary has at least the area $1 - \frac{\pi}{12} = 0.738$, and $P(E) \le 2\pi \sum_j 2^{-j-1} = \pi$.

The set $\partial^*E$ is here a countable union of closed curves up to a null set. The source studies the connected components of sets of finite perimeter in general.
:::
