---
title: Solutions
---

## Check yourself

::: answer chk:rgeo-opening
1. The path has constant speed and is a straight line, so $\gamma'' = 0$.
2. $c'' = 4\gamma''$ is normal, so $c$ satisfies it. The curve $\gamma(t^2)$ does not. Its second derivative has the tangential part $2\gamma'(t^2)$.
3. The acceleration of a circle with constant speed points to its centre. For the equator this is the centre of the sphere, so the acceleration is normal to the sphere. For the other circles it has a tangential part.
:::

::: answer chk:rgeo-geodesics
1. The map $x \mapsto e^x$ is an isometry onto $(0, \infty)$ with the metric of $\mathbb{R}$. So $x(t) = \log(at + b)$, defined for $at + b > 0$.
2. No. The two velocities can be different. On the cone of @exr:rgeo-cone with $\beta < \pi$ a geodesic meets itself at an angle.
3. On $(-\frac13, 2)$, by $\gamma_{3v}(t) = \gamma_v(3t)$.
:::

::: answer chk:rgeo-exp
1. For $|v| = \pi$. The whole circle goes to $-p$. For $|v| < \pi$ the derivative has the factors $1$ and $\sin|v|/|v| > 0$.
2. Both $\varphi \circ \varphi$ and the identity fix $p$ and have the derivative $1$ there. So they are equal by @thm:rgeo-isometry-rigidity.
3. No. A component of dimension $1$ is totally geodesic, so it is a geodesic. The circle is not one.
:::

::: answer chk:rgeo-gauss
1. Here $\exp_p v = p + v$, so $A$ is the identity.
2. By @eq:rgeo-exp-sphere, $|Aw|^2 = \sin^2(1) \, |w|^2 = 0.708 \, |w|^2$. So $A$ is not an isometry, although it keeps the products with $v$.
3. $\frac12$. For $|v|, |w| < \frac12$ the difference $v - w$ is shorter than $1$, so it is not a nonzero element of the lattice. The vectors $(\pm\frac12, 0)$ give one point.
:::

::: answer chk:rgeo-first-variation
1. The function $|\partial_t f|$ has no derivative in $s$ in general where it is $0$. The formula also divides by $\ell$.
2. The ends give $\langle V(b), c'(b) \rangle - \langle V(a), c'(a) \rangle$ with $V(a) = V(b)$. So the critical curves are the geodesics with $c'(b) = c'(a)$: the closed geodesics and the constant curves.
3. $L = 1$ and $E = \frac12 \int_0^1 4t^2 \, dt = \frac23$. So $L^2 = 1 \le 2E = \frac43$. The two sides differ, because the speed is not constant.
:::

::: answer chk:rgeo-convex
1. Those of length at most $\pi$. A longer one contains two opposite points, which have two shortest geodesics.
2. Yes. The ball is the image of a ball of radius $\frac14$ in $\mathbb{R}^2$. Two of its points have lifts there at a distance less than $\frac12 = \operatorname{inj}$, and the segment between the lifts lies in the ball. Its image is the only shortest geodesic.
3. $h(x) = \int_0^x \frac{d\tau}{1 - \tau^2} = \operatorname{artanh} x$.
:::

::: answer chk:rgeo-symmetry
1. The translations give the components of $\gamma'$. The rotation $x \mapsto e^{tA} x$ with skew $A$ gives $\langle A\gamma, \gamma' \rangle$, the angular momentum.
2. $c = 3 \sin 30^\circ = 1.5$, and $2 + \cos r = 1.5$ holds for $r = \pm\frac{2\pi}{3}$.
3. The images of the lines $x + tv$. The one-parameter subgroups are the images of the lines through $0$.
:::

::: answer chk:rgeo-submersions
1. Those with a constant component in $F$.
2. The lift from $t = 0$ to $t = 2\pi$ covers the closed geodesic twice. The points at $t$ and $t + \pi$ are $\zeta$ and $-\zeta$, which lie on one fibre.
3. $\frac{\pi}{2}$. By @eq:rgeo-cpn a geodesic from $[z]$ of length $s \in (\frac{\pi}{2}, \pi]$ ends at a point that the other direction reaches after the length $\pi - s$. So no distance is greater than $\frac{\pi}{2}$. By @ex:rgeo-cpn the points $[\cos t \, z + \sin t \, w]$ with $t < \frac{\pi}{2}$ have the distance $t$ from $[z]$, so $[w]$ has the distance $\frac{\pi}{2}$.
:::

::: answer chk:rgeo-computing
1. $|\gamma'|$ is constant along a geodesic. The Euclidean length of $(\dot{x}^1, \dot{x}^2)$ depends on the coordinates and is not constant.
2. $2n + 1$ times: $2n$ times for the derivative and once for the new end point. The first step needs one more for the first vector.
3. $\exp_p v = p + v$, and the first step gives $v = q - p$ exactly.
:::

## Exercises

::: solution exr:rgeo-cone
1. A geodesic of the sector is a straight line, and it goes on across the glued edges. When you roll the cone on the plane, the geodesic becomes one straight line. If it does not run into the tip, it has a distance $\delta > 0$ from the tip. Seen from the tip, the line covers the directions between two opposite ones, an open interval of length $\pi$.
2. Measure the angle from the foot of the perpendicular. The points of the line at the angles $\alpha_1 < \alpha_2$ are one point of the cone exactly if they have the same distance from the tip and $\alpha_2 - \alpha_1 = k\beta$ with $k \ge 1$. So $\alpha_2 = -\alpha_1 = k\beta/2$, and this must be less than $\frac{\pi}{2}$. The number of double points is the number of $k \ge 1$ with $k\beta < 180^\circ$. This is $0$ for $\beta = 200^\circ$, $1$ for $90^\circ$ and $3$ for $50^\circ$.
:::

::: solution exr:rgeo-half-circle
It is an arc of a half circle with centre $(m, 0)$. From $m^2 + 1 = (1 - m)^2 + 1$ we get $m = \frac12$ and the radius $R = \frac{\sqrt5}{2}$. With unit speed the half circle is
$$ x = \tfrac12 + R \tanh t , \qquad y = \frac{R}{\cosh t} , $$
since then $x'^2 + y'^2 = R^2/\cosh^2 t = y^2$. The ends have $\tanh t = \pm\frac{1}{\sqrt5}$. So the length is
$$ 2 \operatorname{artanh} \tfrac{1}{\sqrt5} = \log \frac{\sqrt5 + 1}{\sqrt5 - 1} = \log \frac{3 + \sqrt5}{2} = 0.9624 . $$
:::

::: solution exr:rgeo-parallels
For $r$ constant and $\theta' = 1/f$ the first equation of @eq:rgeo-geodesic is $0 = f f' \theta'^2$, and the second one holds. So the circle is a geodesic exactly if $f'(r) = 0$. On the torus these are the outer equator $r = 0$ and the inner equator $r = \pi$. On the catenoid $f' = r/\sqrt{1 + r^2}$, so only the neck $r = 0$.
:::

::: solution exr:rgeo-product
In product coordinates the metric is a block matrix, and each block depends only on the coordinates of its factor. By @eq:lcc-christoffel the mixed Christoffel symbols are $0$. So @eq:rgeo-geodesic is one system for each factor.

The geodesics of $S^2 \times \mathbb{R}$ are $(\sigma(t), \alpha t + \beta)$, where $\sigma$ is a great circle with constant speed or a point. A closed one has $\alpha = 0$. So the closed geodesics are the great circles in the spheres $S^2 \times \{\beta\}$.
:::

::: solution exr:rgeo-cylinder
1. The map $(s, z) \mapsto (\rho \cos\frac{s}{\rho}, \rho \sin\frac{s}{\rho}, z)$ from $\mathbb{R}^2$ to the cylinder is a local isometry. Two points have one image exactly if they differ by a multiple of $(2\pi\rho, 0)$. So $\exp_p$ is a local diffeomorphism on $T_pM$. It is injective on $B_{\pi\rho}(0)$, since two vectors there differ by less than $2\pi\rho$. The vectors $(\pm\pi\rho, 0)$ give one point.
2. Let $\gamma$ have the speed $\ell$. Then $|r'| \le \ell$, so in a bounded time $r$ stays in a compact interval $J$. The vectors of length $\ell$ over $J \times S^1$ are a compact set. By @prop:vff-escape the geodesic runs for all times.

By a rotation let $\theta = 0$, and let $p = (r, 0)$ and $q = (r, \pi)$. The half circle gives $d(p, q) \le \pi e^{-r}$. Suppose that $d(p, q) < \operatorname{inj}(p)$. Then there is exactly one shortest geodesic from $p$ to $q$. The isometry $\theta \mapsto -\theta$ fixes $p$ and $q$, so it maps this geodesic to itself with the same times. So the geodesic consists of fixed points. But the set of fixed points is the union of the two lines $\theta = 0$ and $\theta = \pi$, which do not meet. This is a contradiction, so $\operatorname{inj}(p) \le d(p, q) \le \pi e^{-r}$.
:::

::: solution exr:rgeo-reparametrize
1. If $c = \gamma \circ \tau$ with $\tau' > 0$, then $c' = \tau' \gamma'(\tau)$ and $D_t c' = \tau'' \gamma'(\tau) = (\tau''/\tau') \, c'$. Conversely, let $D_t c' = \lambda c'$. Here $\lambda = \langle D_t c', c' \rangle/|c'|^2$ is smooth. Let $\tau$ be a solution of $\tau'' = \lambda \tau'$ with $\tau' = e^{\int \lambda} > 0$. For $\gamma = c \circ \tau^{-1}$ we have $c' = \tau' \gamma'(\tau)$, so
$$ \lambda c' = D_t c' = \tau'' \gamma'(\tau) + \tau'^2 (D_t \gamma')(\tau) = \lambda c' + \tau'^2 (D_t \gamma')(\tau) . $$
So $D_t \gamma' = 0$.
2. By @eq:lcc-half-plane-gamma the two components of $D_t c'$ are
$$ \ddot{x} - \frac{2 \dot{x} \dot{y}}{y} = -\cos t + 2 \cos t = \cos t , \qquad \ddot{y} + \frac{\dot{x}^2 - \dot{y}^2}{y} = -\sin t + \frac{\sin^2 t - \cos^2 t}{\sin t} = -\frac{\cos^2 t}{\sin t} . $$
With $c' = (-\sin t, \cos t)$ this is $\lambda c'$ for $\lambda = -\cot t$.
:::

::: solution exr:rgeo-parallel-gradient
1. $(f \circ \gamma)' = \langle \operatorname{grad} f, \gamma' \rangle$ is constant along $\gamma$, since both fields are parallel.
2. The length $|\operatorname{grad} f|$ is constant, because the connection is metric and $M$ is connected. It is not $0$, so $df \ne 0$ everywhere, and each level set is an embedded submanifold with the tangent spaces $\ker df$. If $\gamma$ starts in a level set and $df(\gamma'(0)) = 0$, then $f \circ \gamma$ is constant by part 1.
3. On a compact $M$ the function has a maximum, and $\operatorname{grad} f = 0$ there. The length of the gradient is constant, so it is $0$ everywhere.
:::

::: solution exr:rgeo-nearest
1. By @thm:rgeo-locally-shortest there is a geodesic from $p$ to $q$ of length $d(p, q)$. Each curve from $p$ to a point $q'$ of $S$ has a length of at least $d(p, q') \ge d(p, q)$. So the geodesic is a shortest curve from the submanifold $\{p\}$ to $S$. By @cor:rgeo-perpendicular it is orthogonal to $S$.
2. The square of the distance from $(0, 1)$ to $(x, x^2)$ is $x^2 + (x^2 - 1)^2 = x^4 - x^2 + 1$. Its derivative $4x^3 - 2x$ is $0$ for $x = 0$ and $x = \pm\frac{1}{\sqrt2}$. The values are $1$ and $\frac34$. So the nearest points are $(\pm\frac{1}{\sqrt2}, \frac12)$, at the distance $\frac{\sqrt3}{2}$. All three zeros give lines that meet the parabola at a right angle. The line to $(0, 0)$ does so too, but it is not shortest.
:::

::: solution exr:rgeo-one-parameter
1. By @prop:lcc-killing, $v \mapsto \nabla_v X$ is skew. For each field $Y$,
$$ \langle \nabla_X X, Y \rangle = -\langle \nabla_Y X, X \rangle = -\tfrac12 \, Y |X|^2 = 0 . $$
So $\nabla_X X = 0$, and $D_t \gamma' = \nabla_X X = 0$ along an integral curve $\gamma$.
2. The integral curve of $X^L$ from $x$ is $x \exp(tX)$. So the flow consists of the right translations $x \mapsto x \exp(tX)$, which are isometries. So $X^L$ is a Killing field. Its length is constant because left translations are isometries. By part 1 the curve $g \exp(tX)$ is a geodesic. It has the velocity $dL_g X$ at $t = 0$.
:::

::: solution exr:rgeo-affine
Since $\varphi$ keeps the connection, it keeps $D_t$ and parallel transport: $d\varphi_{c(b)} \circ P_c = P_{\varphi \circ c} \circ d\varphi_{c(a)}$. Let $q \in M$ and let $c$ be a curve from $p$ to $q$. Then $d\varphi_q = P_{\varphi \circ c} \circ d\varphi_p \circ P_c^{-1}$. All three factors keep the inner product, so $d\varphi_q$ does too. Hence $\varphi$ is an isometry.

The map $x \mapsto 2x$ of $\mathbb{R}^n$ keeps the connection, since all $\Gamma^k_{ij}$ are $0$. It is not an isometry.
:::

::: solution exr:rgeo-isometry-groups
Let $\varphi$ be an isometry. In each case we look for a map $\psi$ of the given form with $\psi(p) = \varphi(p)$ and $d\psi_p = d\varphi_p$ at one point $p$. Then $\varphi = \psi$ by @thm:rgeo-isometry-rigidity.

1. Take $p = 0$, $A = d\varphi_0 \in \mathrm{O}(n)$ and $b = \varphi(0)$.
2. Let $e_1, \dots, e_n$ be an orthonormal basis of $T_pS^n$. Then $p, e_1, \dots, e_n$ and $\varphi(p), d\varphi(e_1), \dots, d\varphi(e_n)$ are orthonormal bases of $\mathbb{R}^{n+1}$. Let $\psi$ be the linear map that takes the first one to the second one.
3. The same bases have $\langle p, p \rangle_* = -1$, $\langle e_i, e_j \rangle_* = \delta_{ij}$ and $\langle p, e_i \rangle_* = 0$ for the Lorentz form, and so do their images. So the linear map $\psi$ keeps the form. It maps the set $\langle x, x \rangle_* = -1$ to itself and one point of the sheet $\mathbb{H}^n$ to the sheet. The sheet is connected, so $\psi$ maps it to itself.
:::

::: solution exr:rgeo-point-symmetry
1. On $S^n$ take $s_p(x) = 2 \langle p, x \rangle p - x$. On $\mathbb{CP}^n$ with $p = [z]$, $|z| = 1$, take $s_p([\zeta]) = [2 \langle z, \zeta \rangle_{\mathbb{C}} \, z - \zeta]$, with the Hermitian product linear in $\zeta$. This map is $1$ on the line of $z$ and $-1$ on its complement, so it is unitary and an isometry. In both cases $p$ is fixed. Tangent vectors at $p$ are orthogonal to $p$, or to $z$, and go to their negatives. By @thm:rgeo-isometry-rigidity there is only one such map.
2. On $S^n$ the points $\pm p$, both of dimension $0$. On $\mathbb{CP}^n$ the fixed points are the lines in one of the two eigenspaces: the point $p$, and the set $\{[\zeta] : \zeta \perp z\} \cong \mathbb{CP}^{n-1}$ of dimension $2n - 2$. For $n = 1$ this is one point, the one opposite to $p$ on the sphere.
3. Suppose that $I_v = (a, b)$ with $b < \infty$. Take $t_0 \in (0, b)$ with $2t_0 > b$, and $s = s_{\gamma(t_0)}$. The curve $t \mapsto s(\gamma_v(2t_0 - t))$ is a geodesic. At $t_0$ it has the same point and the same velocity as $\gamma_v$. So together they give a geodesic. The new curve is defined for $2t_0 - t \in (a, b)$, so for all $t$ from $t_0$ up to $2t_0 - a$. Since $a < 0$, this is greater than $b$, a contradiction. The end $a$ is the same.
:::

::: solution exr:rgeo-euler
1. In @eq:lcc-koszul all inner products of left-invariant fields are constant, so
$$ 2 \langle \nabla_X X, Y \rangle = \langle [X, X], Y \rangle - \langle [X, Y], X \rangle - \langle [X, Y], X \rangle = 2 \langle [Y, X], X \rangle . $$
2. $D_t \gamma' = \sum_i \omega_i' E_i + \sum_{i,j} \omega_i \omega_j \nabla_{E_i} E_j$. At a fixed time the second sum is $\nabla_X X$ for the left-invariant field $X = \sum \omega_i E_i$ with these coefficients. We have $[E_1, X] = \omega_2 E_3 - \omega_3 E_2$. So the product of $D_t \gamma'$ with $E_1$ is
$$ I_1 \omega_1' + \langle [E_1, X], X \rangle = I_1 \omega_1' + (I_3 - I_2) \, \omega_2 \omega_3 . $$
This is $0$ exactly if the first equation holds. The other two are the same with the indices moved on.
3. $\sum I_i \omega_i \omega_i' = \omega_1 \omega_2 \omega_3 \big( (I_2 - I_3) + (I_3 - I_1) + (I_1 - I_2) \big) = 0$. This is the constant speed. Also $\sum I_i^2 \omega_i \omega_i' = \omega_1 \omega_2 \omega_3 \big( I_1 (I_2 - I_3) + I_2 (I_3 - I_1) + I_3 (I_1 - I_2) \big) = 0$. The curve $\exp(tX)$ has constant $\omega_i$. It is a geodesic exactly if $\omega_2 \omega_3 = \omega_3 \omega_1 = \omega_1 \omega_2 = 0$, that is, if $X$ is a multiple of one $E_i$. For equal $I_i$ the metric is bi-invariant, and all $\exp(tX)$ are geodesics, as in @prop:rgeo-lie-group.
:::

::: solution exr:rgeo-distance
1. Let $x(t)$ be the normal coordinates of $c(t)$. By @thm:rgeo-locally-shortest, $d(p, c(t)) = |x(t)|$ for small $|t|$. Since $x(0) = 0$, we have $|x(t)|/|t| \to |x'(0)|$. The coordinates have $\partial_i = e_i$ at $p$, so this is $|v|$. So $d$ gives all lengths, and with $\langle u, v \rangle = \frac14 (|u + v|^2 - |u - v|^2)$ all inner products.
2. In normal coordinates $f = \frac12 |x|^2$, which is smooth, and $df = 0$ at $p$. All $\Gamma^k_{ij}$ are $0$ at $p$, so $\operatorname{Hess} f(\partial_i, \partial_j) = \partial_i \partial_j f = \delta_{ij} = g_{ij}(0)$.
:::

::: solution exr:rgeo-ellipsoid-jacobi
1. First the points lie on the ellipsoid: as a function of $\mu$,
$$ \frac{(\mu - u)(\mu - v)}{(\mu - a)(\mu - b)(\mu - c)} = \frac{x^2/a}{\mu - a} + \frac{y^2/b}{\mu - b} + \frac{z^2/c}{\mu - c} , $$
by partial fractions. Multiply by $\mu$ and let $\mu \to \infty$: the sum of the three numerators is $1$. From $\partial_u \log x^2 = -1/(a - u)$ we get $\partial_u x = -\frac{x}{2(a - u)}$, $\partial_u y = \frac{y}{2(u - b)}$, $\partial_u z = \frac{z}{2(u - c)}$, and the same with $v$ in place of $u$. So
$$ g_{uv} = \frac14 \Big( \frac{x^2}{(u - a)(v - a)} + \frac{y^2}{(u - b)(v - b)} + \frac{z^2}{(u - c)(v - c)} \Big) = \frac14 \sum_{a, b, c} \frac{a}{(a - b)(a - c)} = 0 . $$
The sum has the terms of $a$, $b$ and $c$ in turn. It is $0$, because its common numerator is $a(b - c) - b(a - c) + c(a - b) = 0$. For $g_{uu}$ multiply the partial fractions by $\mu$. With $\frac{\mu}{\mu - a} = 1 + \frac{a}{\mu - a}$ the right side becomes $1 + \sum \frac{x^2}{\mu - a}$. The derivative at $\mu = u$ is $-\sum \frac{x^2}{(u - a)^2} = -4g_{uu}$. On the left side only the factor $\mu - u$ needs a derivative there, and it is
$$ \frac{u (u - v)}{(u - a)(u - b)(u - c)} . $$
So $g_{uu} = (u - v) A(u)$. In the same way $g_{vv} = \frac{v(u - v)}{4(v - a)(v - b)(v - c)} = (u - v) B(v)$.
2. Let $P = (u - v) A u'$. The curve is critical for the energy, so the equation of Euler and Lagrange for $u$ is
$$ P' = \tfrac12 \, \partial_u g(\gamma', \gamma') = \tfrac12 \big( A u'^2 + B v'^2 \big) + \tfrac12 (u - v) A'(u) \, u'^2 . $$
Now $(u - v)^2 A u'^2 = P^2/A$, and
$$ \Big( \frac{P^2}{A} \Big)' = 2(u - v) u' P' - (u - v)^2 A' u'^3 = u' \, (u - v)(A u'^2 + B v'^2) = u' . $$
In the last step the speed is $1$. So $u - P^2/A = \kappa$ is constant. The speed also gives $(u - v)^2 A u'^2 + (u - v)^2 B v'^2 = u - v$. Subtract $u - \kappa$ to get $(u - v)^2 B v'^2 = \kappa - v$.
3. By part 2, $\sqrt{A} \, |u'| = \sqrt{u - \kappa}/(u - v)$ and $\sqrt{B} \, |v'| = \sqrt{\kappa - v}/(u - v)$. Along $\gamma$, where $u' \ne 0$ and $v' \ne 0$, divide the first by $\sqrt{u - \kappa}$ and the second by $\sqrt{\kappa - v}$. Then both right sides are $1/(u - v)$. So $\int \sqrt{A/(u - \kappa)} \, du \mp \int \sqrt{B/(\kappa - v)} \, dv$ is constant on each part of $\gamma$ where $u'$ and $v'$ keep their signs. This is an equation of the curve by two integrals of one variable.
:::

::: solution exr:rgeo-all-closed
1. Away from the poles $g$ is smooth and positive, since $1 + h > 0$. Near $r = 0$ use polar coordinates of the plane. We have $g = dr^2 + \sin^2 r \, d\theta^2 + (2h + h^2) \, dr^2$. The first two terms are the round metric. The number $h(\cos r)$ is a smooth function of $r^2$ that vanishes at $r = 0$. So $2h + h^2 = r^2 k(r^2)$ with a smooth $k$, and $r^2 k \, dr^2 = k(r^2)(x \, dx + y \, dy)^2$ is smooth. At $r = \pi$ the same holds, because $h(-1) = -h(1) = 0$.
2. The field $\partial_\theta$ is a Killing field, so $c$ is constant by @prop:rgeo-killing-clairaut. The speed gives $(1 + h)^2 r'^2 = 1 - c^2/\sin^2 r$. With the new coordinate $s$, $ds = (1 + h) \, dr$, this is @ex:rgeo-revolution with $f = \sin r$. So $r$ goes up and down between $r_0$ and $\pi - r_0$ with $\sin r_0 = |c|$.
3. On a part where $r$ grows, $dt = \frac{(1 + h) \sin r}{\sqrt{\sin^2 r - c^2}} \, dr$. So the length and the change of $\theta$ are
$$ \int_{r_0}^{\pi - r_0} \frac{(1 + h(\cos r)) \sin r}{\sqrt{\sin^2 r - c^2}} \, dr , \qquad \int_{r_0}^{\pi - r_0} \frac{c \, (1 + h(\cos r))}{\sin r \sqrt{\sin^2 r - c^2}} \, dr . $$
The terms with $h$ are $0$, because $h(\cos r)$ changes its sign under $r \mapsto \pi - r$. So both integrals are the same as for $h = 0$. On the round sphere they are $\pi$ and $\pm\pi$, half of a great circle. After the next minimum the length is $2\pi$ and $\theta$ has changed by $\pm 2\pi$, so the geodesic is closed. For $c = 0$ the geodesic is a pair of meridians with the length $2 \int_0^\pi (1 + h) \, dr = 2\pi$. For $|c| = 1$ it is the equator.
4. In the coordinate $s$ the curvature is $K = -f_{ss}/f$ with $f_s = \cos r/(1 + h)$. This gives
$$ K = \frac{1 + h(x) - x h'(x)}{(1 + h(x))^3} , \qquad x = \cos r . $$
At the equator $x = 0$ and $K = 1$. At the pole $x = 1$ we have $h = 0$ and $h' = -1$, so $K = 2$. At $x = -1$ we get $K = 0$. The curvature is not constant, so the sphere is not round.
:::

::: solution exr:rgeo-twenty-pairs
1. The program finds these lengths. The normal run of `TestTwentyPairs` checks the pairs $1$ and $6$, and with `GEODESICS_ALL=1` it checks all twenty.

| Pairs | 1st | 2nd | 3rd | 4th | 5th |
| --- | --- | --- | --- | --- | --- |
| $1$ to $5$ | $0.5638$ | $3.2154$ | $1.9075$ | $0.6881$ | $2.7925$ |
| $6$ to $10$ | $1.5209$ | $0.5097$ | $2.9307$ | $1.4095$ | $3.6594$ |
| $11$ to $15$ | $1.9337$ | $0.9761$ | $3.3523$ | $2.3852$ | $1.5979$ |
| $16$ to $20$ | $3.1721$ | $2.0668$ | $0.5803$ | $3.1843$ | $1.8386$ |

The coordinates $\theta$ and $\theta - 2\pi$ belong to one point. Newton's method in the coordinates looks for one of them, so the program needs both to go around either side of the ellipsoid. In all twenty cases the shortest one that it finds goes to $\theta$.
2. The curve that it finds is a geodesic up to the error of the steps, so its length is an upper bound for $d(p, q)$. In all twenty cases it is shorter than the image of the straight segment in the coordinates. The program does not prove that no other geodesic is shorter. Starts in $24$ directions, for the pairs $1$, $6$, $11$ and $16$, give the same lengths. This is evidence and not a proof.
:::

::: solution exr:rgeo-lean
The derivative of $|v|^2$ is $2 \langle v, a \rangle = 0$, so $|v|^2$ is constant. Then compare the roots.

```lean
example {n : ℕ} (v a : ℝ → EuclideanSpace ℝ (Fin n)) (hv : ∀ t, HasDerivAt v (a t) t)
    (h : ∀ t, inner ℝ (v t) (a t) = 0) (t : ℝ) : ‖v t‖ = ‖v 0‖ := by
  have hd : ∀ s, HasDerivAt (fun s => ‖v s‖ ^ 2) 0 s := fun s => by
    simpa [h s] using (hv s).norm_sq
  have e : ‖v t‖ ^ 2 = ‖v 0‖ ^ 2 :=
    is_const_of_deriv_eq_zero (fun s => (hd s).differentiableAt) (fun s => (hd s).deriv) t 0
  exact (sq_eq_sq₀ (norm_nonneg _) (norm_nonneg _)).mp e
```
:::
