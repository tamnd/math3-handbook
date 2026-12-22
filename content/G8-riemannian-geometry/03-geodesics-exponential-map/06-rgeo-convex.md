---
title: Convex balls
---

A set in $\mathbb{R}^n$ is convex if it contains the segment between each two of its points. On a manifold there can be several geodesics between two points, so the definition has to say which one is meant.

::: definition def:rgeo-convex (Strongly convex set)
A subset $U \subseteq M$ is a **strongly convex set in a Riemannian manifold** $M$ if for each two points $p, q \in U$ there is exactly one shortest geodesic $\gamma \colon [0, 1] \to M$ of $M$ from $p$ to $q$, and $\gamma$ lies in $U$. Shortest means that $L(\gamma) = d(p, q)$.
:::

The geodesic must be the only one in all of $M$, not only in $U$. So the intersection of strongly convex sets is strongly convex or empty: the one geodesic lies in each of the sets.

::: theorem thm:rgeo-convex (Whitehead)
Each $p \in M$ has a radius $\rho_0 > 0$ such that all balls $B_\rho(p)$ with $0 < \rho \le \rho_0$ are strongly convex. Moreover there is an $\varepsilon > 0$ such that for each $q \in B_{\rho_0}(p)$ the ball $B_\varepsilon(q)$ is a normal ball around $q$ and contains $B_{\rho_0}(p)$.
:::

::: proof
*Plan: along a geodesic near $p$ the square of the distance from $p$ is a convex function. So it is largest at the ends.*

Take normal coordinates $x$ at $p$. Then $f(x) = \frac12 |x|^2 = \frac12 d(p, x)^2$. Along a geodesic $x(t)$ in the chart, @eq:rgeo-geodesic gives
$$ (f \circ x)'' = |\dot{x}|^2 + \sum_k x^k \ddot{x}^k = \Big( \delta_{ij} - \sum_k x^k \Gamma^k_{ij}(x) \Big) \dot{x}^i \dot{x}^j . $$ {#eq:rgeo-convex}
At $x = 0$ the matrix in brackets is the unit matrix. So there is an $r_1 > 0$ such that $B_{r_1}(p)$ is in the chart and the matrix is positive definite there. Along each geodesic in $B_{r_1}(p)$ that is not constant, $f$ is then strictly convex.

Take $W$ and $\varepsilon$ from @lem:rgeo-uniformly-normal. Choose $\rho_0 > 0$ with $B_{\rho_0}(p) \subseteq W$, $2\rho_0 \le \varepsilon$ and $3\rho_0 \le r_1$. The last claim of the theorem holds by the choice of $W$.

Let $0 < \rho \le \rho_0$ and $q, q' \in B_\rho(p)$. Then $q'$ is in the normal ball $B_\varepsilon(q)$. By @thm:rgeo-locally-shortest there is exactly one shortest geodesic $\gamma \colon [0, 1] \to M$ from $q$ to $q'$. Its length is $d(q, q') < 2\rho$, so each of its points has a distance less than $\rho + 2\rho \le r_1$ from $p$. Hence $f \circ \gamma$ is convex on $[0, 1]$, and it is at most the larger of its two end values. These are less than $\frac12 \rho^2$. So $\gamma$ lies in $B_\rho(p)$.
:::

::: example ex:rgeo-sphere-convex (Balls of the sphere)
The open ball $B_\rho(p) = \{x \in S^2 : \langle p, x \rangle > \cos \rho\}$ with $0 < \rho \le \pi$ is strongly convex exactly for $\rho \le \frac{\pi}{2}$.

Let $\rho \le \frac{\pi}{2}$ and $x, y \in B_\rho(p)$. Both lie in an open hemisphere, so $y \ne -x$, and there is exactly one shortest geodesic. Its points are $z = \alpha x + \beta y$ with $\alpha, \beta \ge 0$ and $|z| = 1$. So $\alpha + \beta \ge |z| = 1$, and
$$ \langle p, z \rangle > (\alpha + \beta) \cos \rho \ge \cos \rho . $$
Let $\rho > \frac{\pi}{2}$. Then the ball contains the great circle $\langle p, x \rangle = 0$. It has antipodal points, and infinitely many shortest geodesics join them. So the ball is not strongly convex. @fig:rgeo-convex shows two other points for which the shortest geodesic leaves the ball.
:::

::: figure fig:rgeo-convex {fig=g8-rgeo-convex width=1.0}
Two balls on the unit sphere with centre $p$. (a) The radius is $60^\circ$. The shortest geodesic between two points of the ball stays in the ball. (b) The radius is $120^\circ$, and the sphere is seen from the side opposite to $p$. The two points are at $105^\circ$ from $p$. Their shortest geodesic leaves the ball. The dashed curve in the ball is longer.
:::

## Star-shaped sets and good covers

An open set $\Omega \subseteq \mathbb{R}^n$ is star-shaped around $0$ if $x \in \Omega$ implies $tx \in \Omega$ for $0 \le t \le 1$. The distance from $0$ to its boundary, as a function of the direction, does not have to be continuous. So you cannot stretch each ray by a formula in this distance. The next proof uses a function that is zero outside $\Omega$ instead.

::: lemma lem:rgeo-star-shaped (Star-shaped sets)
Each open set $\Omega \subseteq \mathbb{R}^n$ that is star-shaped around $0$ and contains $0$ is diffeomorphic to $\mathbb{R}^n$.
:::

::: proof
By @prop:pou-zero-set there is a smooth function $\varphi \colon \mathbb{R}^n \to [0, \infty)$ with $\varphi > 0$ exactly on $\Omega$. Replace it by $\varphi/(1 + \varphi)$, so that $\varphi < 1$. Define
$$ h \colon \Omega \to \mathbb{R}^n , \qquad h(x) = \lambda(x) \, x , \qquad \lambda(x) = \int_0^1 \frac{dt}{\varphi(tx)} . $$ {#eq:rgeo-star}
The segment from $0$ to $x$ is a compact subset of $\Omega$, so the integral is finite and $\lambda$ is smooth and positive. We show that $h$ is a diffeomorphism.

*Along a ray.* Let $|u| = 1$. The set of the $s \ge 0$ with $su \in \Omega$ is an interval $[0, R)$ with $0 < R \le \infty$. For $s < R$ the substitution $\tau = st$ gives
$$ h(su) = H(s) \, u , \qquad H(s) = \int_0^s \frac{d\tau}{\varphi(\tau u)} . $$
So $H(0) = 0$ and $H'(s) = 1/\varphi(su) > 0$. We claim that $H(s) \to \infty$ for $s \to R$. If $R = \infty$, this holds because $1/\varphi > 1$. If $R < \infty$, then $Ru \notin \Omega$, so $\varphi(Ru) = 0$. The function $\varphi$ is smooth, so $\varphi(\tau u) \le C(R - \tau)$ on $[0, R]$ for some constant $C$. The integral of $1/(C(R - \tau))$ up to $R$ is infinite. Therefore $H$ is a bijection from $[0, R)$ onto $[0, \infty)$. Since $h$ maps each ray to itself, $h$ is a bijection from $\Omega$ onto $\mathbb{R}^n$.

*The derivative.* At $0$ we have $dh_0 = \lambda(0) \cdot 1$, which is invertible. Let $x = su$ with $s > 0$, and let $dh_x(w) = \lambda(x) w + d\lambda_x(w) \, x = 0$. Then $w$ is a multiple of $u$. But $dh_x(u) = H'(s) u \ne 0$, so $w = 0$. Thus $dh_x$ is invertible everywhere, and by the inverse function theorem the inverse of $h$ is smooth.
:::

::: corollary cor:rgeo-good-cover (Good covers exist)
Let $M$ be a manifold with a Riemannian metric. Each open cover of $M$ has a refinement by balls $B_\rho(p)$ with $\rho \le \rho_0$ as in @thm:rgeo-convex. Each such refinement is a good cover: a finite intersection of its sets is empty or diffeomorphic to $\mathbb{R}^n$.
:::

::: proof
For each $p \in M$ take a ball $B_\rho(p)$ with $\rho \le \rho_0$ inside a set of the given cover. These balls are a refinement. Let $V$ be a nonempty intersection of finitely many of these balls, let $B$ be one of them, and let $q \in V$. The set $V$ is open and strongly convex.

By the last part of @thm:rgeo-convex there is a normal ball $\exp_q(B_\varepsilon(0))$ that contains $B$, so it contains $V$. Let $\Omega \subseteq B_\varepsilon(0) \subset T_qM$ be the open set with $\exp_q(\Omega) = V$. If $v \in \Omega$, then $t \mapsto \exp_q(tv)$, $0 \le t \le 1$, is the only shortest geodesic from $q$ to $\exp_q v$. It lies in $V$, so $tv \in \Omega$. Hence $\Omega$ is star-shaped around $0$. By @lem:rgeo-star-shaped, $V$ is diffeomorphic to $\Omega$ and to $\mathbb{R}^n$.
:::

Each manifold has a Riemannian metric, so each manifold has a good cover. G4 used this for the theorem of de Rham (@def:drc-good-cover). A compact manifold has a finite good cover.

::: check chk:rgeo-convex
1. Which open intervals of the circle of length $2\pi$ are strongly convex?
2. Is an open ball of radius $\frac14$ in the square torus $\mathbb{R}^2/\mathbb{Z}^2$ strongly convex?
3. Compute $h$ in @eq:rgeo-star for $\Omega = (-1, 1)$ and $\varphi(x) = 1 - x^2$ on $\Omega$.
:::
