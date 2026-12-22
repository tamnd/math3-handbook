---
title: Solutions
---

## Check yourself

::: answer chk:chad-opening
1. No. By @eq:chad-expand the derivative of $\exp_p$ is injective at each $v$, and conjugate points are its critical values.
2. $t \mapsto (t, t)$ and $t \mapsto (t, -t)$, both at $t = \frac{1}{2}$, since $(\frac{1}{2}, -\frac{1}{2})$ and $(\frac{1}{2}, \frac{1}{2})$ are the same point.
3. The first part. Where $K > 0$ the Jacobi fields can come together again, so there can be conjugate points. For example the outer equator is a geodesic with $K > 0$ and constant $K$, and it has conjugate points.
:::

::: answer chk:chad-theorem
1. $M$ is complete: $\exp_p$ is defined on all of $T_pM$, and the lines through $0$ run for all times, so $\hat{g}$ is complete. $K \le 0$: only for @eq:chad-expand, so that $\exp_p$ is a local diffeomorphism.
2. No. It is simply connected, so it would be diffeomorphic to $\mathbb{R}^3$. But $H_2(S^2 \times \mathbb{R}) \cong \mathbb{Z}$.
3. A complete connected manifold of dimension $1$ is covered by $\mathbb{R}$. So it is isometric to $\mathbb{R}$ or to a circle.
:::

::: answer chk:chad-convexity
1. The distance $D = \sqrt{2E}$ is smooth only where it is positive. Two geodesics can meet, and there $D$ can have a corner. The argument with the chord $\ell$ joins the intervals.
2. The circle $\mathbb{R}/\mathbb{Z}$, or the flat torus. At the point $\frac{1}{2}$ of the circle the distance from $0$ has a corner, and so has its square.
3. No. By @thm:chad-cosine the sum $180°$ needs a flat triangle or three points on one geodesic. On $\mathbb{H}^2$ there is no flat triangle, and for points on one geodesic the angles are $0°$, $0°$ and $180°$.
:::

::: answer chk:chad-thin
1. First for the point $z$ and the side $xy$, to bound $d(a, z)$. Then for the point $a$ and the side $xz$.
2. All of them. A triangle in $\mathbb{R}^n$ lies in a plane, and it is its own comparison triangle.
3. A right angle. The distance from $x$ to the points of $C$ has a minimum at $\pi_C(x)$, so the first variation vanishes there.
:::

::: answer chk:chad-fixed
1. The middle $m$ of the geodesic from $x$ to $y$, with $r = \frac{1}{2}d(x, y)$. For each $z$ one of the distances to $x$ and $y$ is at least $r$, and $m$ takes this value. The centre is unique.
2. No orbit is bounded. The orbit of $x$ under the translations by integers is $x + \mathbb{Z}$.
3. No. For a ball that is removed instead of the point the homotopy type is the same, and it is the one of $\mathbb{R}P^2$. So the group is $\mathbb{Z}/2$, against @cor:chad-torsion-free.
:::

::: answer chk:chad-axes
1. The translations $(x, y) \mapsto (x + a, y)$ with $a \ne 0$. Each of them has all lines $y = \text{const}$ as axes.
2. No. By @prop:chad-axis such a deck transformation takes its least displacement, but the displacement of $z \mapsto z + 1$ has the infimum $0$ and never takes it.
3. A bounded convex function on $\mathbb{R}$ is constant. On $[0, \infty)$ it can decrease, as the distance of two asymptotic rays of $\mathbb{H}^2$ does.
:::

::: answer chk:chad-preissmann
1. In an abelian group all elements commute with all others, so $\pi_1(M)$ would be trivial by @exr:chad-centre-trivial. But it is infinite by @cor:chad-group.
2. A translation has many axes, so an element that commutes with $\alpha$ can move one axis to another one. The number $b(\beta)$ is not defined then.
3. No. Its universal cover is not $\mathbb{R}^3$ (@ex:chad-no-metric), so not even $K \le 0$ is possible. It is also a product as in @cor:chad-products.
:::

::: answer chk:chad-infinity
1. As the identity. A translation does not change the direction of a ray.
2. Two, $+\infty$ and $-\infty$. The sphere $S^0$ has two points.
3. The classes of $t \mapsto c(t)$ and $t \mapsto c(-t)$ for $t \ge 0$, where $c$ is an axis. The isometry shifts the parameter by $\ell$, and this does not change the class.
:::

::: answer chk:chad-computing
1. The factor $\sinh(s - c)$ tends to $0$, so $\tan \frac{\gamma}{2} \to \infty$ and $\gamma \to \pi$. In the limit the three points lie on one geodesic.
2. It stops at $i = 10\,000$.
3. Yes, $c_2$ is the middle of the two points. No, for $c_3$ the rule goes a third of the way to one of the points, so $c_3$ is not the centre. The rule does not notice that it was there.
:::

## Exercises

::: solution exr:chad-which
$S^3$ and $\mathbb{R}P^3$ are compact with a finite group, so they have no metric with $K \le 0$ (@cor:chad-group). $T^3$ has the flat metric. It has no metric with $K < 0$, by @cor:chad-products. So none of the three has a metric with $K < 0$.
:::

::: solution exr:chad-hinge
By @eq:chad-half $\sinh^2 \frac{c}{2} = \frac{1}{2} \sinh^2 2 = 6.5770$, since $\sin^2 45° = \frac{1}{2}$. So $\frac{c}{2} = \operatorname{arsinh} 2.5646 = 1.6710$ and $c = 3.342$. In the plane the third side is $2\sqrt{2} = 2.828$.
:::

::: solution exr:chad-mobius
The fixed points on the real line satisfy $x(x + 1) = 2x + 1$, so $x^2 - x - 1 = 0$ and $x = \frac{1 \pm \sqrt{5}}{2}$. An isometry of $\mathbb{H}^2$ takes these two points to $0$ and $\infty$. The matrix then becomes diagonal with the same eigenvalues $\lambda = \frac{3 + \sqrt{5}}{2}$ and $\lambda^{-1}$, and the map becomes $z \mapsto \lambda^2 z$ or its inverse. As in @ex:chad-plane-isometries it has exactly one axis, with $\ell = \log \lambda^2 = 2 \log \frac{3 + \sqrt{5}}{2} = 1.9248$. The axis of $\varphi$ is the half circle from $\frac{1 - \sqrt{5}}{2}$ to $\frac{1 + \sqrt{5}}{2}$, with the centre $\frac{1}{2}$ and the radius $\frac{\sqrt{5}}{2}$.

The point $i$ has $|i - \frac{1}{2}|^2 = \frac{5}{4}$, so it is on the axis. We have $\varphi(i) = \frac{2i + 1}{i + 1} = \frac{3 + i}{2}$. So $\sinh^2 \frac{\delta(i)}{2} = \frac{|i - \frac{3 + i}{2}|^2}{4 \cdot \frac{1}{2}} = \frac{5/2}{2} = \frac{5}{4}$, and $\delta(i) = 2 \log\big(\frac{\sqrt{5}}{2} + \frac{3}{2}\big) = \ell$.
:::

::: solution exr:chad-plane-rays
1. The distance is $|x - x' + t(u - u')|$. It lies between $t|u - u'| - |x - x'|$ and $t|u - u'| + |x - x'|$. So it is bounded exactly if $u = u'$.
2. By @eq:rmet-half-space-distance $\sinh \frac{d}{2} = \frac{1}{2e^t}$, so $d = 2\operatorname{arsinh}(\frac{1}{2}e^{-t})$. For $t \ge 0$ it is bounded, and it tends to $0$. For $t \to -\infty$ it tends to $\infty$.
:::

::: solution exr:chad-sphere-square
As in @ex:chad-hessian the Jacobi field $J$ on $[0, 1]$ with $J(0) = 0$ and $J(1) = w$, $w$ orthogonal to the geodesic, has $|J(t)| = \frac{\sin(rt)}{\sin r}|w|$. So $\langle J(1), J'(1) \rangle = r \cot r \, |w|^2$. In the direction of the geodesic $J(t) = tw$, and the eigenvalue is $1$. So the eigenvalues are $1$ and $r \cot r$.

The number $r \cot r$ is positive for $r < \frac{\pi}{2}$, zero at $\frac{\pi}{2}$ and negative for $\frac{\pi}{2} < r < \pi$. So $\operatorname{Hess} f \ge 0$ holds on the ball of radius $R$ exactly if $R \le \frac{\pi}{2}$. Since $\tan r > r$ for $0 < r < \frac{\pi}{2}$, we have $r \cot r < 1$ for all $r \in (0, \pi)$. So the Hessian is at least the metric only at $p$ itself.
:::

::: solution exr:chad-product
Let $H = H_1 \times H_2$. It is connected, and it is simply connected by @prop:fgrp-product. It is complete by @exr:hori-product. For $X = X_1 + X_2$ and $Y = Y_1 + Y_2$ the curvature of the product is a sum (@eq:rcur-product):
$$ \langle R(X, Y)Y, X \rangle = \langle R_1(X_1, Y_1)Y_1, X_1 \rangle + \langle R_2(X_2, Y_2)Y_2, X_2 \rangle . $$
Each term is at most $0$, so $K \le 0$. For a product of any two manifolds of positive dimension take unit vectors $X$ tangent to the first factor and $Y$ tangent to the second. Both terms are $0$, so this plane has $K = 0$.
:::

::: solution exr:chad-ideal
In @eq:chad-tangent let $a = b = c$. Then $s = \frac{3a}{2}$ and $s - a = \frac{a}{2}$, so
$$ \tan^2 \tfrac{\alpha}{2} = \frac{\sinh \frac{a}{2}}{\sinh \frac{3a}{2}} = \frac{1}{1 + 2 \cosh a} , $$
since $\sinh 3u = \sinh u \, (1 + 2 \cosh 2u)$. For $a \to 0$ the value is $\frac{1}{3}$, so $\alpha \to \frac{\pi}{3}$, and the sum tends to $\pi$ as in the plane. For $a \to \infty$ we get $\alpha \to 0$, and the sum tends to $0$. By the theorem of Gauss and Bonnet for a geodesic triangle (@thm:lgb-gauss-bonnet) with $K = -1$ the area is $\pi - 3\alpha$, so it tends to $\pi$.
:::

::: solution exr:chad-no-closed
1. Each geodesic $c \colon \mathbb{R} \to H$ of positive speed satisfies $d(c(0), c(t)) = |t| \, |c'|$. So it never comes back to $c(0)$.
2. A geodesic of $dr^2 + f^2 d\theta^2$ satisfies $r'' = f(r) f'(r) \theta'^2$. Let it be closed with positive speed. Then $r$ takes a greatest value at some time. There $r' = 0$, so $\theta' \ne 0$, and $r'' \le 0$ gives $f'(r) \le 0$. This is impossible for $f' > 0$. For $f = \cosh$ it says that the greatest value of $r$ is at most $0$. At the least value of $r$ we get $f'(r) \ge 0$, so this value is at least $0$. Hence $r = 0$. The circle $r = 0$ is a geodesic, since $f'(0) = 0$.
:::

::: solution exr:chad-finite-motions
1. $\mathbb{R}^n$ is a Hadamard manifold, and a finite orbit $A$ is bounded. By the proof of @thm:chad-cartan-fixed-point its centre is fixed. For the mean, let $m = \frac{1}{k} \sum_{i=1}^k a_i$ for $A = \{a_1, \dots, a_k\}$. An isometry $g$ of $\mathbb{R}^n$ has the form $g(x) = Bx + b$, so $g(m) = \frac{1}{k} \sum g(a_i)$. Since $g$ permutes the points $a_i$, this is $m$.
2. The smallest interval that contains the set is $[0, 1]$, so the centre is $\frac{1}{2}$. The mean is $\frac{1}{3} \cdot \frac{5}{4} = \frac{5}{12}$.
:::

::: solution exr:chad-projection
Let $p = \pi_C(x)$ and $q = \pi_C(y)$, with $p \ne q$. Let $c \colon [0, 1] \to C$ be the geodesic from $p$ to $q$. Let $x_s$ and $y_s$, $s \in [0, 1]$, be the geodesics from $p$ to $x$ and from $q$ to $y$, which can be constant. The function $d(x, c(t))$ is least at $t = 0$, since $C$ contains $c$. For $x \ne p$ the first variation gives $\langle x_0', c'(0) \rangle \le 0$, where $x_0'$ is the velocity at $s = 0$. In the same way $\langle y_0', c'(1) \rangle \ge 0$. For constant geodesics both numbers are $0$.

Let $D(s) = d(x_s, y_s)$. By @prop:chad-convex $D$ is convex. By the first variation, with $T = c'$ at $s = 0$,
$$ D(0) D'(0) = \langle y_0', c'(1) \rangle - \langle x_0', c'(0) \rangle \ge 0 . $$
A convex function with $D'(0) \ge 0$ does not decrease on $[0, 1]$. So $d(p, q) = D(0) \le D(1) = d(x, y)$.
:::

::: solution exr:chad-quadrilateral
*The sum.* Draw the diagonal from $x_1$ to $x_3$. The angle between two vectors is at most the sum of their angles with a third one. So the angle at $x_1$ is at most the sum of the angles at $x_1$ in the triangles $x_1 x_2 x_3$ and $x_1 x_3 x_4$, and the same holds at $x_3$. The sum of the four angles is therefore at most the sum of all angles of the two triangles, which is at most $2\pi$ by @thm:chad-cosine.

*Equality.* Then both triangles have the angle sum $\pi$, and at $x_1$ and $x_3$ the angles add. Let $v_i = \exp_{x_1}^{-1}(x_i)$ for $i = 2, 3, 4$. The angle of $v_2$ and $v_4$ is the sum of the angles of $v_2, v_3$ and of $v_3, v_4$, and it is less than $\pi$, since $x_2, x_1, x_4$ are not on one geodesic. So $v_3$ lies in the plane of $v_2$ and $v_4$, between them. The proof of @thm:chad-cosine shows that $\exp_{x_1}$ keeps distances on the triangles $\Delta_1 = 0 v_2 v_3$ and $\Delta_2 = 0 v_3 v_4$. They lie on different sides of the line through $0$ and $v_3$. Let $Q$ be their union, a quadrilateral in the plane. Its angles are those of $x_1, \dots, x_4$, because at $0$ and $v_3$ the angles add. All are less than $\pi$, so $Q$ is convex.

Let $\Phi = \exp_{x_1}|_Q$ and $u, v \in Q$. The segment from $u$ to $v$ lies in $Q$. It consists of at most two parts in $\Delta_1$ and $\Delta_2$, and $\Phi$ keeps their lengths. So $d(\Phi(u), \Phi(v)) \le |u - v|$. The opposite inequality is @eq:chad-log.
:::

::: solution exr:chad-centre-trivial
Let $\alpha \ne \mathrm{id}$ be a deck transformation that commutes with all others, and let $c$ be its axis. As in the proof of @thm:chad-preissmann, each deck transformation $\beta$ keeps the set $c(\mathbb{R})$. So the function $f(x) = d(x, c(\mathbb{R}))$ on $H$ satisfies $f \circ \beta = f$ for all $\beta$. It therefore comes from a continuous function on $M$. Since $M$ is compact, $f$ is bounded.

But since $n \ge 2$, there is a geodesic $\sigma$ of unit speed with $\sigma(0) = c(0)$ and $\sigma'(0) \perp c'(0)$. By @thm:chad-cosine $d(\sigma(t), c(s))^2 \ge t^2 + s^2 \ge t^2$. So $f(\sigma(t)) = t$ for $t \ge 0$, and $f$ is not bounded. This is a contradiction.
:::

::: solution exr:chad-normal
Let $N \ne 1$ be a normal abelian subgroup of the group of deck transformations, and let $\alpha \in N$, $\alpha \ne \mathrm{id}$, with the axis $c$. By the proof of @thm:chad-preissmann each element of $N$ except $\mathrm{id}$ moves the points of $c$ along $c$, so $c(\mathbb{R})$ is its axis too, up to the direction. Let $\beta$ be a deck transformation. Then $\beta\alpha\beta^{-1} \in N$ is not $\mathrm{id}$, and it has the axis $\beta(c(\mathbb{R}))$. There is only one axis, so $\beta(c(\mathbb{R})) = c(\mathbb{R})$. So all deck transformations keep $c(\mathbb{R})$, and the solution of @exr:chad-centre-trivial gives a contradiction.
:::

::: solution exr:chad-join
1. *Jacobi fields.* Let $J$ be a Jacobi field along a geodesic of unit speed from $z$ with $J(0) = 0$ and $J \perp T$, not zero, and let $u = |J| > 0$ for $t > 0$. As $|J|\,u' = \langle J, J' \rangle$ and $K \le -1$,
$$ u'' = \frac{|J'|^2 |J|^2 - \langle J, J' \rangle^2}{|J|^3} - \frac{\langle R(J, T)T, J \rangle}{|J|} \ge u . $$
So $(u' \sinh t - u \cosh t)' = (u'' - u) \sinh t \ge 0$, and this function is $0$ at $t = 0$. Hence $u/\sinh t$ does not decrease. Its limit at $0$ is $|J'(0)|$, so $|J(t)| \ge \sinh(t) |J'(0)|$.

*Comparison.* Let $\iota \colon T_zH \to T_o\mathbb{H}^n$ be a linear isometry, and $\Psi = \exp_o \circ \iota \circ \exp_z^{-1} \colon H \to \mathbb{H}^n$. By the lemma of Gauss $\Psi$ keeps the length of radial vectors and maps vectors orthogonal to them to orthogonal ones. By the estimate it does not increase the length of the second kind, since in $\mathbb{H}^n$ there is equality. So $\Psi$ does not increase the length of curves, and $d(x, y) \ge d(\Psi(x), \Psi(y))$. The points $o, \Psi(x), \Psi(y)$ form a triangle with the sides $a, b$ and the angle $\gamma$. Its third side is given by @eq:chad-law, and $\cosh$ is increasing.

2. For $h = 0$ the claim holds. Let $q$ be the nearest point to $p$ on the segment, with $h = d(p, q) > 0$. Let $x$ be one of the two ends, chosen so that the angle $\varphi$ at $p$ between $q$ and $x$ is at least $\frac{\theta}{2}$. This is possible, since the two angles have a sum of at least $\theta$. If $q$ is itself an end, take the other end. So $x \ne q$, and by the first variation the angle at $q$ between $p$ and $x$ is at least $\frac{\pi}{2}$. Let $e = d(q, x)$. By part 1 at $q$ and at $p$
$$ \cosh s \ge \cosh h \cosh e, \qquad \cosh e \ge \cosh h \cosh s - \sinh h \sinh s \cos \varphi . $$
Put the second into the first. With $\cosh^2 h - 1 = \sinh^2 h$ this gives $\cosh h \sinh h \sinh s \cos \varphi \ge \sinh^2 h \cosh s$. So $\cos \frac{\theta}{2} \ge \cos \varphi \ge \tanh h \coth s \ge \tanh h$.

3. *Existence.* Let $p \in H$, and let $\sigma$ and $\rho$ be the rays from $p$ in $\xi$ and $\eta$. Their angle $\theta$ is positive. If $\theta = \pi$, both rays form one geodesic. Otherwise let $h_0 = \operatorname{artanh} \cos \frac{\theta}{2}$, and let $c_s$ be the unit speed geodesic through $\rho(s)$ and $\sigma(s)$ in this direction, with $c_s(0)$ the nearest point to $p$ between them. By part 2 $d(p, c_s(0)) \le h_0$. The unit vectors $c_s'(0)$ lie in a compact set, so $c_s'(0) \to c'(0)$ for a sequence of values $s \to \infty$, with a geodesic $c$. Let $\sigma(s) = c_s(b_s)$. Then $|b_s - s| \le h_0$. The geodesics from $p$ to $\sigma(s)$ and from $c_s(0)$ to $\sigma(s)$, both with the parameter in $[0, 1]$, have a distance of at most $h_0$ by convexity. So for a fixed $t \ge 0$ and large $s$
$$ d(c_s(t), \sigma(t)) \le h_0 + t \Big| 1 - \frac{s}{b_s} \Big| \le h_0 + \frac{t h_0}{b_s} . $$
For $s \to \infty$ we get $d(c(t), \sigma(t)) \le h_0$. So $c$ tends to $\xi$ for $t \to \infty$. In the same way it tends to $\eta$ for $t \to -\infty$.

*Uniqueness.* Let $c$ and $c'$ be two such geodesics. Then $d(c(t), c'(t))$ is bounded on $\mathbb{R}$. By @lem:chad-flat-strip they are equal up to a shift, or they bound a flat strip. The second is impossible for $K \le -1$.
:::

::: solution exr:chad-byers
Let $G \ne 1$ be a solvable group of deck transformations of the universal cover. Let $N$ be the last of the groups $G, G' = [G, G], G'' = [G', G'], \dots$ that is not trivial. Then $N$ is abelian, and it is normal in $G$. As in the solution of @exr:chad-normal, all elements of $N$ except $\mathrm{id}$ have the same axis $c(\mathbb{R})$, and each $\beta \in G$ keeps this set. So $\beta(c(t)) = c(\pm t + b)$. The sign $-$ gives a fixed point $c(\frac{b}{2})$, which is impossible. So $\beta(c(t)) = c(t + b(\beta))$. As in the proof of @thm:chad-preissmann, $b \colon G \to \mathbb{R}$ is an injective homomorphism, and $|b(\beta)| \ge \varepsilon$ for $\beta \ne \mathrm{id}$ with a number $\varepsilon > 0$. So $G \cong \mathbb{Z}$.
:::

::: solution exr:chad-milnor
1. The sectional curvature is continuous on the compact space of all tangent planes of $M$. So there is $a > 0$ with $K \le -a^2$ on $M$ and on $H$. As in the solution of @exr:chad-join, with $\sinh(at)/a$ in place of $\sinh t$, a Jacobi field $J \perp T$ with $J(0) = 0$ has $|J(t)| \ge \frac{\sinh(at)}{a} |J'(0)|$. So the linear map $J'(0) \mapsto J(t)$ of spaces of dimension $n - 1$ stretches each vector by at least this factor, and so its determinant is at least $(\sinh(at)/a)^{n-1}$. By @eq:jac-polar-volume, with $\omega$ the volume of the unit sphere $S^{n-1}$,
$$ \operatorname{vol} B_r(p) \ge \omega \int_0^r \Big( \frac{\sinh(at)}{a} \Big)^{n-1} dt \ge C_1 e^{(n-1)ar} \qquad \text{for } r \ge 1, $$
with some $C_1 > 0$. Let $D$ be the diameter of $M$. For each $x \in H$ there is a deck transformation $\gamma$ with $d(x, \gamma p) \le D$, since a shortest curve in $M$ lifts to $H$. For $d(p, x) \le r - D$ this $\gamma$ has $d(p, \gamma p) \le r$. So the closed ball of radius $r - D$ lies in the union of the $N(r)$ balls $\gamma \bar{B}_D(p)$, which all have the same volume. Hence $N(r) \ge \operatorname{vol} \bar{B}_{r-D}(p) / \operatorname{vol} \bar{B}_D(p)$, which is at least $Ce^{\lambda r}$ with $\lambda = (n - 1)a$ for $r \ge D + 1$. For smaller $r$ we have $N(r) \ge 1$, so a smaller $C$ is enough.

2. Let $\gamma$ have $d(p, \gamma p) \le r$. Choose points $p = x_0, x_1, \dots, x_k = \gamma p$ on the geodesic with neighbours at the distance at most $1$ and $k \le r + 1$. Choose $\gamma_i$ with $d(x_i, \gamma_i p) \le D$, with $\gamma_0 = \mathrm{id}$ and $\gamma_k = \gamma$. Then $d(p, \gamma_{i-1}^{-1}\gamma_i p) \le 2D + 1$. The set $S_0$ of all deck transformations that move $p$ by at most $2D + 1$ is finite, since a compact ball contains only finitely many points of the orbit. So $\gamma$ is a product of at most $r + 1$ elements of $S_0$. Each element of $S_0$ is a product of at most $m$ factors from $S \cup S^{-1}$, with one number $m$. So the number of products of at most $m(r + 1)$ factors is at least $N(r)$. By part 1 it grows at least exponentially.
:::

::: solution exr:chad-hundred-centres
The program is `TestTenPoints` of the package `examples/G8/hadamard`, with the seed $(8, 11)$ and points $A$ from `cloud(r, 10, 2)`. The start is the first point of each set.

1. Two points fix $42$ of the $100$ balls, and three points fix the other $58$. `Ball` needs $2.47$ rounds in the mean and at most $4$.
2. The mean is $151$ steps, and the largest number is $211$, in walks of $500$ steps. By @prop:chad-rate a start in $A$ gives $d(c_i, c) \le r/\sqrt{i}$, so $(r/0.01)^2$ steps are always enough. For $r = 1.5$ these are $22\,500$. So in these sets the rule is much faster than the bound.
:::

::: solution exr:chad-lean
Write $z - m = \frac{1}{2}((z - x) + (z - y))$ and $x - y = (z - y) - (z - x)$. The parallelogram law for the vectors $z - x$ and $z - y$ is the claim.

```lean
example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] (x y z : V) :
    ‖z - (1 / 2 : ℝ) • (x + y)‖ ^ 2 =
      1 / 2 * ‖z - x‖ ^ 2 + 1 / 2 * ‖z - y‖ ^ 2 - 1 / 4 * ‖x - y‖ ^ 2 := by
  have h := parallelogram_law_with_norm ℝ (z - x) (z - y)
  have h₁ : z - (1 / 2 : ℝ) • (x + y) = (1 / 2 : ℝ) • ((z - x) + (z - y)) := by module
  have h₂ : (z - x) - (z - y) = -(x - y) := by abel
  rw [h₂, norm_neg] at h
  rw [h₁, norm_smul, mul_pow]
  norm_num
  linarith
```
:::
