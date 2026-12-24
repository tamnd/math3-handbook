---
title: Answers and solutions
---

## Check yourself

::: answer chk:vrfd-opening
1. The sum does not change when we turn the plane by $72°$, so it is $0$, and the star is in balance. It is not the shortest network. Neighboring segments have the angle $72°$, which is less than $120°$, and a new triple point makes the network shorter. Even four sides of the pentagon are shorter: $4 \cdot 2 \sin 36° = 4.7023 < 5$.
2. The two unit vectors with the angle $90°$ have a sum of the length $\sqrt2$. The third one points in the opposite direction. So $u_1 + u_2 + u_3$ has the length $\sqrt2 - 1$ and points into the right angle, along its bisector. By @eq:vrfd-three-rate a motion of $p$ in this direction makes the length smaller.
3. The small circle crosses the diagonals four times. This is an even number, so after one turn we are on the same side as at the start. Two opposite sectors form the set.
:::

::: answer chk:vrfd-varifolds
1. It is $\sqrt2$, since the square is $2 \sin^2 90° = 2$. This is the largest value for two lines, because $2 \sin^2 \beta \le 2$.
2. Each zigzag has the length $\sqrt{1 + a^2}$, so the limit has this mass.
3. It is a Radon measure on $\mathbb{R}^2 \times \mathbf{G}(2, 1)$, so it is a varifold. It is not rectifiable. The set that carries the weight is $I$, and its tangent is horizontal.
:::

::: answer chk:vrfd-first-variation
1. For $X = e$ it is $0$. For $X = \zeta e$ the derivative is $DX = e \otimes \nabla \zeta$, so $\operatorname{div}_S X = \nabla \zeta \cdot P_S e$.
2. Let $\tau$ point from left to right and let $p$ be the point in the middle. By @eq:vrfd-segment the left half gives $2 X(p) \cdot \tau$ and the right half gives $-X(p) \cdot \tau$. The sum is $X(p) \cdot \tau$. A motion to the left makes the heavy half shorter.
3. We have $\delta V(X) = 2 \int x \cdot X \, d\mathcal{H}^2$. This is negative for a field that points into the ball. The area falls.
:::

::: answer chk:vrfd-monotonicity
1. The function $\gamma$ is nonincreasing, so $\gamma(\frac{|y|}{r})$ does not decrease when $r$ grows. The factor $q$ is not negative.
2. If $0$ is not in the support, the density is $0$. Otherwise it is at least $1$ by part 3 of @cor:vrfd-density, and at most $1.9$ by part 1. It need not be a whole number. A plane has $1$, and three half-planes have $\frac32$.
3. The mass of $B(x, r)$ is $\pi r^2$ for small $r$, and $\frac{\pi r^2}{2r} \to 0$. So the density is $0$. For $X$ with compact support in the interior and a unit vector $\tau \in S$ we have $\delta V(X) = \int_D \partial_\tau (X \cdot \tau) = 0$. So $V$ is stationary there.
:::

::: answer chk:vrfd-compactness
1. The mass is the integral of a positive function that does not depend on $S$, and the measures are positive. So nothing can cancel in the limit. The perimeter is the total variation of the vector measure $D1_E$, and there opposite normals cancel.
2. The plane $T$ with the multiplicity $2$.
3. The bound for the first variation. By @ex:vrfd-zigzag-variation it is $(2k-1)\sqrt2 + 2$, which is not bounded.
:::

::: answer chk:vrfd-excess
1. In the bound $|\delta V(X)| \le \Lambda \int |X| \, d\lVert V \rVert$ for the field $X = \varphi^2 w$. For the vertical segments of a staircase there is no such bound.
2. The bound for the mass fails. The mass is about $2 \omega_m r^m$. Claim 3 fails, since the balls $B(y, \frac r8)$ contain parts of both planes too.
3. The number $\eta$ says which points are good, and the weight of the other points is at most $\frac C\eta E$. In Step 3 this must be less than the weight of a ball of radius $\varepsilon_1$. So $\delta$ depends on both $\eta$ and $\varepsilon_1$. The constant $C$ in the claims may not depend on $h$, so $\eta$ may not depend on $\varepsilon_1$.
:::

::: answer chk:vrfd-allard
1. In a small ball the graph of $f$ is close to the graph of $a l$. Its slope $a \, DH(0)$ does not get smaller with $\theta$. With respect to $T$ the excess stays near a multiple of $a^2 |DH(0)|^2$. With respect to $T'$ only the change of the slope is left.
2. The choice of $\theta$ with $(2 C_2 + 1) \theta^2 \le \theta^{2 \alpha}$ in the proof of @thm:vrfd-decay. For $\alpha = 1$ there is no such $\theta$.
3. Yes. The quotient $\frac{\lVert V \rVert(B(0, r))}{\omega_m r^m}$ tends to $1$ for $r \to 0$. So @thm:vrfd-allard-mass applies to a small ball $B(0, r)$, with $\Lambda = 0$.
:::

::: answer chk:vrfd-singular
1. If we divide $V$ by a function $g(x)$, the first variation becomes $\int \frac1g \operatorname{div}_S X \, dV$, and nothing bounds it. With a constant $k$ the vector $\vec H$ stays the same.
2. The singular set is $\{0\}$. The dilations with the center $0$ map $V$ to itself, so $V$ is the only tangent varifold at $0$.
3. Yes, by the argument in the third answer for @thm:vrfd-allard.
:::

::: answer chk:vrfd-computing
1. The sum is $\frac12 N \times \big( (c - b) + (a - c) + (b - a) \big) = 0$. The three corners can move together by the same vector, and then the area does not change.
2. The gradient is $0$ at the start. So step 3 returns the diagonals at once, with the length $2 \sqrt2$.
3. The list of cells never changes, so the surface is a tube in every step. The program stops when a triangle at the neck is smaller than $\sigma$. To get two discs it would have to cut the neck and close the two holes.
:::

## Exercises

::: solution exr:vrfd-position
For $X(y) = y$ the derivative is the unit matrix, so $\operatorname{div}_S X = \operatorname{tr} P_S = m$. For $X(y) = Ay$ it is $\operatorname{tr}(P_S A)$, the same number at every point.
:::

::: solution exr:vrfd-segment
Let $\ell = |b - a|$. The tangent line is $S = \mathbb{R}\tau$ at every point, and $\operatorname{div}_S X = \tau \cdot DX \tau$. This is the derivative of $s \mapsto \tau \cdot X(a + s \tau)$ at the point $a + s \tau$. So
$$ \delta \mathbf{v}(M)(X) = \int_0^\ell \frac{d}{ds} \big( \tau \cdot X(a + s\tau) \big) \, ds = \tau \cdot X(b) - \tau \cdot X(a) . $$
:::

::: solution exr:vrfd-five-rays
Let $\theta$ be the weight of the first ray. The vectors $e_2$ and $-e_2$ cancel. The other two have the sum $-\sqrt2 e_1$. By @eq:vrfd-balance the varifold is stationary if and only if $\theta = \sqrt2$.

In $B(0, r)$ each ray has the length $r$, and $\omega_1 r = 2r$. So the density at $0$ is half the sum of the weights, $\frac{4 + \sqrt2}{2} = 2.7071$.
:::

::: solution exr:vrfd-cone-density
A cone with the side $r$ and the base radius $r \sin \beta$ has the area $\pi r \cdot r \sin \beta$. This is the area of $M \cap B(0, r)$. So the density at $0$ is $\sin \beta < 1$.

The varifold is integral, and $0$ is in its support. If it were stationary, then its density at $0$ would be at least $1$ by part 3 of @cor:vrfd-density. So it is not stationary. The quotient of the masses is constant all the same, because every tangent plane contains the direction to $0$.
:::

::: solution exr:vrfd-line
The set $\mathbf{G}(1, 1)$ has one point, so $V$ is given by its weight $\mu$. The condition $\delta V = 0$ says $\int \zeta' \, d\mu = 0$ for all $\zeta \in C_c^1(U)$.

Fix $\chi \in C_c(U)$ with $\int \chi \, dx = 1$, and let $c = \int \chi \, d\mu$. For $g \in C_c(U)$ the function $g - (\int g \, dx) \chi$ has the integral $0$. So it is the derivative of a function $\zeta \in C_c^1(U)$. Hence $\int g \, d\mu = c \int g \, dx$. So $\mu$ is $c$ times the measure of Lebesgue, and $c \ge 0$ because $\mu \ge 0$.
:::

::: solution exr:vrfd-far-line
The part of the line in $B(x, \sigma)$ has the length $2l$ with $l = \sqrt{\sigma^2 - d^2}$, and the ball $B(x, \rho)$ does not meet the line. So the quotient grows by $\frac{2l}{\sigma}$.

For the other side let $t$ be the arc length from the point next to $x$. The part of $y - x$ orthogonal to the line has the length $d$, and $|y - x|^2 = d^2 + t^2$. With $m = 1$ the integral @eq:vrfd-increase is
$$ \int_{-l}^{l} \frac{d^2}{(d^2 + t^2)^{3/2}} \, dt = \Big[ \frac{t}{\sqrt{d^2 + t^2}} \Big]_{-l}^{l} = \frac{2l}{\sigma} . $$
:::

::: solution exr:vrfd-no-compact
Suppose that the support $M$ is compact. Choose $\chi \in C_c^1(\mathbb{R}^n)$ with $\chi = 1$ in a neighborhood of $M$, and let $X(y) = \chi(y) y$. Then $\operatorname{div}_S X = m$ on $M$ by @exr:vrfd-position. So $0 = \delta V(X) = m \lVert V \rVert(\mathbb{R}^n)$, and $V = 0$.
:::

::: solution exr:vrfd-hull
Let $\overline{B}(z, R)$ be a closed ball that contains $K$, and let $R' > R$. Take a $C^1$ function $h$ on $\mathbb{R}$ that is nondecreasing, $0$ for $t \le R'^2$ and positive for $t > R'^2$. Let $w = y - z$ and $X(y) = h(|w|^2) w$. Multiply $X$ by a function in $C_c^1(\mathbb{R}^n)$ that is $1$ near $M$. This does not change $X$ near $M$, and the support of the product is a compact subset of $\mathbb{R}^n \setminus K$.

The derivative of $X$ is $h \cdot 1 + 2 h' \, w \otimes w$. So on $M$
$$ \operatorname{div}_S X = m h(|w|^2) + 2 h'(|w|^2) \, |P_S w|^2 \ge m h(|w|^2) . $$
Its integral is $\delta V(X) = 0$. Hence $h(|y - z|^2) = 0$ for almost every $y$, and $\lVert V \rVert$ has no mass outside $\overline{B}(z, R')$. Let $R' \to R$. Then $M \subset \overline{B}(z, R)$. This holds for all closed balls that contain $K$, and their intersection is the convex hull.
:::

::: solution exr:vrfd-sphere
Let $m = n - 1$, and let $\tau_1, \dots, \tau_m$ be tangent fields that are orthonormal at each point. From $\tau_i \cdot y = 0$ on the sphere we get $D_{\tau_i} \tau_i \cdot y = - \tau_i \cdot \tau_i = -1$. The normal line at $y$ has the unit vector $\frac yR$. So the normal part of $D_{\tau_i} \tau_i$ is $- \frac{y}{R^2}$, and the sum is
$$ \vec H = - \frac{(n - 1) \, y}{R^2} , \qquad |\vec H| = \frac{n - 1}{R} . $$

Let $A$ be the area of the sphere. For $X(y) = y$ near the sphere the left side of @eq:vrfd-mean-curvature is $\int \operatorname{div}_S X = (n - 1) A$. The right side is $\int \frac{n - 1}{R^2} |y|^2 = (n - 1) A$.
:::

::: solution exr:vrfd-many-planes
Let $T = \mathbb{R}^2 \times \{0\}$. For $\psi \in C_c(\mathbb{R}^3 \times \mathbf{G}(3, 2))$ we have a Riemann sum:
$$ \int \psi \, dV_k = \frac1k \sum_{i=1}^k \int_{\mathbb{R}^2} \psi \big( (z, \tfrac ik), T \big) \, dz \to \int_0^1 \int_{\mathbb{R}^2} \psi \big( (z, t), T \big) \, dz \, dt . $$
So $V = \mu \otimes \delta_T$, where $\mu$ is the volume in the layer $0 < x_3 < 1$.

The varifold $V$ is stationary as a limit of stationary varifolds (@thm:vrfd-compactness). It is not rectifiable. A ball of radius $r$ has at most the weight $\frac43 \pi r^3$, so the density $\Theta^2$ is $0$ everywhere, but a rectifiable varifold has a positive density at almost every point. In @thm:vrfd-rectifiability the hypothesis on the density fails. In @thm:vrfd-integral-compactness the varifolds must be integral, and $V_k$ has the multiplicity $\frac1k$.
:::

::: solution exr:vrfd-union
The first variation is linear in the varifold: $\delta(V + W)(X) = \delta V(X) + \delta W(X)$. So the sum of two stationary varifolds is stationary.

For the union this is false. Let $u_1, u_2, u_3$ be unit vectors in the plane with the sum $0$. Let $M_1$ be the three rays in these directions, and let $M_2 = \mathbb{R} u_1$. Both varifolds are stationary. The union consists of four rays in the directions $u_1, u_2, u_3, -u_1$. The sum of these vectors is $-u_1 \ne 0$, so by @eq:vrfd-balance the union is not stationary. The sum $\mathbf{v}(M_1) + \mathbf{v}(M_2)$ has the multiplicity $2$ on the common ray, and the union has only $1$ there.
:::

::: solution exr:vrfd-minimal-equation
The field $\frac{\nabla u}{W}$ is of class $C^1$ and has the divergence $0$. Multiply by the function $\varphi^2 (u - c) \in C_c^1(B(0, r))$ and integrate by parts:
$$ 0 = \int \frac{\nabla u}{W} \cdot \nabla \big( \varphi^2 (u - c) \big) \, dx = \int \varphi^2 \frac{|\nabla u|^2}{W} \, dx + 2 \int \varphi (u - c) \frac{\nabla u \cdot \nabla \varphi}{W} \, dx . $$
Let $A$ be the left side of the claim. By the inequality of Cauchy and Schwarz
$$ A \le 2 \int \frac{\varphi |\nabla u|}{\sqrt W} \cdot \frac{|\nabla \varphi| \, |u - c|}{\sqrt W} \, dx \le 2 A^{1/2} \Big( \int |\nabla \varphi|^2 \, \frac{(u - c)^2}{W} \, dx \Big)^{1/2} . $$
If $A = 0$, there is nothing to show. Otherwise divide by $A^{1/2}$ and take the square.
:::

::: solution exr:vrfd-best-plane
Let $\mu = \lVert V \rVert$. By @eq:vrfd-plane-distance
$$ r^m E(x, r, T) = 2m \, \mu(B(x, r)) - 2 \operatorname{tr}(Q P_T) . $$
So the excess is least when $\operatorname{tr}(Q P_T)$ is largest. The matrix $Q$ is symmetric. Let $v_1, \dots, v_n$ be an orthonormal basis of eigenvectors with the eigenvalues $q_1 \ge \dots \ge q_n$. Then $\operatorname{tr}(Q P_T) = \sum_k q_k c_k$ with $c_k = |P_T v_k|^2$. The numbers $c_k$ lie in $[0, 1]$ and have the sum $\operatorname{tr} P_T = m$. So the largest possible value is $q_1 + \dots + q_m$, and the plane spanned by $v_1, \dots, v_m$ has it.

*Three segments.* Let $u_1, u_2, u_3$ be the unit vectors. Then $Q = r \sum_i u_i \otimes u_i$. This matrix does not change under a turn by $120°$, so it is a multiple of the unit matrix. Its trace is $3r$. So both eigenvalues are $\frac32 r$, every line is a best line, and
$$ E(x, r, T) = \frac1r \Big( 2 \cdot 3r - 2 \cdot \frac32 r \Big) = 3 . $$
:::

::: solution exr:vrfd-rectangle
The program ends with the lengths $3.2321$ for the list in (a), with one node for the left and one for the right side, and $3.5981$ for the list in (c).

*The formulas.* In the first network the slanted segments have the height $\frac12$, so each has the length $\frac{1}{\sqrt3}$ and the width $\frac{1}{2 \sqrt3}$. The middle segment has the length $w - \frac{1}{\sqrt3}$. So the network exists for $w > \frac{1}{\sqrt3}$ and has the length $w + \sqrt3$. The second network is the first one for a rectangle with the width $1$ and the height $w$. It exists for $1 > \frac{w}{\sqrt3}$ and has the length $1 + \sqrt3 w$.

Both exist for $\frac{1}{\sqrt3} < w < \sqrt3$. The difference of the lengths is $(1 + \sqrt3 w) - (w + \sqrt3) = (\sqrt3 - 1)(w - 1)$. So for $w > 1$ the first network is shorter, for $w < 1$ the second one, and for the square they are equal. The middle segment of the shorter network is parallel to the long sides.
:::

::: solution exr:vrfd-isoperimetric
*Part 1.* Take a field $X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$ with $X(y) = y$ near $M$. Then $\operatorname{div}_S X = m$ on $M$. With $\vec H = 0$ @eq:vrfd-smooth gives
$$ m A = \int_{\partial M} y \cdot \nu \, d\mathcal{H}^{m-1} \le R L , $$ {#eq:vrfd-area-length}
since $|y| = R$ and $|\nu| = 1$ on $\partial M$. Equality holds if and only if $y \cdot \nu = R$ on $\partial M$, that is $\nu = \frac yR$. So $M$ meets the sphere at a right angle. The flat disc through $0$ has this property. So has the part of the catenoid $x_1^2 + x_2^2 = \cosh^2 x_3$ with $|x_3| \le z_0$, where $z_0 \tanh z_0 = 1$.

*Part 2.* The boundary of $M$ lies on the sphere. So $\mathbf{v}(M)$ is a stationary integral varifold in the open ball $B(0, R)$, and $0$ is in its support. By @eq:vrfd-lower-mass with $\Lambda = 0$ we have $A \ge \omega_m R^m$. So $R \le (\frac{A}{\omega_m})^{1/m}$, and part 1 gives
$$ L \ge \frac{m A}{R} \ge m \, \omega_m^{1/m} A^{1 - \frac1m} . $$
:::

::: solution exr:vrfd-lean
From $w = -(u + v)$ we get $|u + v| = |w| = 1$. So $1 = |u + v|^2 = |u|^2 + 2 \, u \cdot v + |v|^2 = 2 + 2 \, u \cdot v$, and $u \cdot v = -\frac12$. The Lean proof has the same steps. By symmetry the same holds for the other two pairs.

```lean
import Mathlib.Analysis.InnerProductSpace.Basic

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Two of three unit vectors with the sum `0` have the inner product `-1/2`. -/
theorem inner_eq_neg_half {u v w : E} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) (hw : ‖w‖ = 1)
    (h : u + v + w = 0) : inner ℝ u v = -1 / 2 := by
  have h1 : ‖u + v‖ = 1 := by
    rw [eq_neg_of_add_eq_zero_left h, norm_neg, hw]
  have h2 := norm_add_sq_real u v
  rw [h1, hu, hv] at h2
  linarith
```
:::

::: solution exr:vrfd-density-limit
Let $\mu_j = \lVert V_j \rVert$ and $\mu = \lVert V \rVert$. By @thm:vrfd-compactness $V$ also has mean curvature bounded by $\Lambda$. Let $\overline{B}(x, 2r) \subset U$ and $0 < s < r$. For large $j$ we have $|x_j - x| < s$, and part 1 of @cor:vrfd-density gives
$$ \Theta^m(\mu_j, x_j) \, \omega_m r^m \le e^{\Lambda r} \mu_j(B(x_j, r)) \le e^{\Lambda r} \mu_j \big( \overline{B}(x, r + s) \big) . $$
Take the upper limit for $j \to \infty$. By @eq:vrfd-weights-limit the right side has at most the upper limit $e^{\Lambda r} \mu(\overline{B}(x, r + s))$. Now let $s \to 0$. The closed balls shrink to $\overline{B}(x, r)$, so
$$ \limsup_j \Theta^m(\mu_j, x_j) \le e^{\Lambda r} \, \frac{\mu(\overline{B}(x, r))}{\omega_m r^m} . $$
For $r \to 0$ the right side tends to $\Theta^m(\mu, x)$.

*A strict inequality.* Take the two planes of @ex:vrfd-two-planes and $x_j = (0, 0, \frac1j)$. The densities at $x_j$ are $1$, and the limit has the density $2$ at $0$.
:::

::: solution exr:vrfd-harmonic-decay
Let $w$ be one of the functions $\partial_i h - \partial_i h(0)$. It is harmonic near the closed unit ball $B$, and $w(0) = 0$. The components of $\nabla h - \nabla l$ are these functions. So it is enough to show the inequality for $w^2$ and to add over $i$. We can assume that $w$ is not $0$ everywhere.

*The integrals over spheres.* For $r, s \in (0, 1]$ let $S(r, s) = \int_{\partial B} w(r\xi) w(s\xi) \, d\mathcal{H}^{m-1}(\xi)$. The functions $z \mapsto w(rz)$ and $z \mapsto w(sz)$ are harmonic near $B$. The derivative of $w(sz)$ along the outer normal at $\xi \in \partial B$ is $s \frac{\partial}{\partial s} w(s\xi)$. So Green's formula for the two functions says
$$ s \, \frac{\partial S}{\partial s} = r \, \frac{\partial S}{\partial r} . $$
As a function of $\log r$ and $\log s$ the integral $S$ has equal partial derivatives. So it depends only on the sum: $S(r, s) = F(rs)$ with a continuous function $F$ on $(0, 1]$.

*Convexity.* The number $\varphi(r) = F(r^2)$ is the integral of $w(r\xi)^2$ over $\partial B$. It is positive. If it were $0$ for some $r$, then $w = 0$ in the ball of radius $r$ by the maximum principle, and everywhere in $B$ because $w$ is analytic. By the inequality of Cauchy and Schwarz $F(rs)^2 \le F(r^2) F(s^2)$. So the continuous function $g(t) = \log F(e^t)$ is convex on $(-\infty, 0]$. From $w(0) = 0$ we get $|w(z)| \le C |z|$ and $F(r^2) \le C' r^2$. So the convex function $g(t) - t$ is bounded above for $t \to -\infty$. Such a function does not decrease. Hence $\frac{F(t)}{t}$ does not decrease, and
$$ \varphi(\theta r) \le \theta^2 \varphi(r) \qquad \text{for } 0 < r \le 1 . $$ {#eq:vrfd-sphere-decay}

*The balls.* In polar coordinates
$$ \int_{B(0, \theta)} w^2 \, dz = \theta^m \int_0^1 r^{m-1} \varphi(\theta r) \, dr \le \theta^{m+2} \int_0^1 r^{m-1} \varphi(r) \, dr = \theta^{m+2} \int_{B(0, 1)} w^2 \, dz . $$

*Equality.* If $h$ is a polynomial of degree at most $2$, then $w$ is linear and $\varphi(\theta r) = \theta^2 \varphi(r)$. So equality holds. Conversely, equality in the claim gives equality for each $w$, and then in @eq:vrfd-sphere-decay for all $r \in (0, 1]$, by continuity. So the nondecreasing function $\frac{F(t)}{t}$ has the same value at $\theta^2 t$ and $t$ for all $t \le 1$. It is a constant $c$, and $S(r, s) = c \, rs$. Let $a = \nabla w(0)$. Divide $S(r, s)$ by $s$ and let $s \to 0$. Then $\int_{\partial B} w(r\xi) \, (a \cdot \xi) = c r$. Divide this by $r$ and let $r \to 0$ to get $\int_{\partial B} (a \cdot \xi)^2 = c$. So
$$ \int_{\partial B} \big( w(r\xi) - r \, a \cdot \xi \big)^2 \, d\mathcal{H}^{m-1}(\xi) = c r^2 - 2 c r^2 + c r^2 = 0 , $$
and $w(z) = a \cdot z$. Hence all $\partial_i h$ are polynomials of degree at most $1$, and $h$ has degree at most $2$.

*The exponent.* For a graph with small slope the excess with the best plane is close to a multiple of the integral on the left. So the factor $\theta^{2\alpha}$ in @thm:vrfd-decay cannot be better than $\theta^2$ in general. The harmonic function $z_1^2 - z_2^2$ has exactly this factor. The saddle of @ex:vrfd-saddle shows the same rate, and so does the minimal graph of $\log \frac{\cos x_2}{\cos x_1}$ in @fig:vrfd-decay.
:::
