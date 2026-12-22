---
title: Solutions
---

## Check yourself

::: answer chk:svar-opening
1. For $L = 2$ it is $\frac12 (\frac{\pi^2}{4} - 1) = 0.7337$, and for $L = 2\pi$ it is $\frac{\pi}{2} (\frac14 - 1) = -1.1781$.
2. The same computation gives $\frac{\varepsilon^2 L}{4} \big( \frac{4\pi^2}{L^2} - 1 \big)$. The push shortens the arc for $L > 2\pi$.
3. The length is $\int_0^L \sqrt{1 + u'^2} \, dt = L + \frac{\varepsilon^2 \pi^2}{4L} + O(\varepsilon^4)$. There is no negative term.
:::

::: answer chk:svar-second
1. Here $R = 0$ and $I(V, V) = \int_0^L \frac{\pi^2}{L^2} \cos^2 \frac{\pi t}{L} \, dt = \frac{\pi^2}{2L}$, and $\ell = 1$.
2. We have $V^\perp = 0$, so the second variation of the length is $0$. For the energy it is $I(V, V) = \ell^2 \int_a^b \varphi'^2 \, dt$, where $\ell$ is the speed.
3. The circle $A$ is totally geodesic, and $V$ is $0$ at the end $b$. So the end terms are $0$, and the second variation is $\int_0^b \big( \frac{\pi^2}{4b^2} \sin^2 \frac{\pi t}{2b} - \cos^2 \frac{\pi t}{2b} \big) dt = \frac{b}{2} \big( \frac{\pi^2}{4b^2} - 1 \big)$. It is negative for $b > \frac{\pi}{2}$, that is behind the pole of $A$.
:::

::: answer chk:svar-jacobi
1. $w = tE$ and $J = tE$. So $I(V, V) = \int_0^1 4t^2 \, dt = \frac43$ and $I(J, J) = 1$.
2. No. The first conjugate point is at the length $\frac{\pi}{2} = 1.5708 < 1.6$ (@ex:jac-cpn), so @thm:svar-jacobi applies.
3. Yes, as on the cylinder. No: there are no conjugate points (@prop:jac-nonpositive), so by @prop:svar-near it is shortest among near curves.
:::

::: answer chk:svar-index
1. It is $0$ in $\mathbb{R}^n$. In $S^2 \times \mathbb{R}$ the conjugate points are at $\pi$, $2\pi$ and $3\pi < 10$. Each has the multiplicity $1$, because the direction of $\mathbb{R}$ gives the fields $tE$ without zeros. So the index is $3$.
2. The only conjugate point inside is at $\pi$, so the index is $3$. The end is conjugate with the multiplicity $3$, which is the dimension of the null space.
3. In the step on the left of $t_*$, with $t_* = b$: the index at $t_*$ is the same as shortly before it. The null space at $t_*$ only counts for $t > t_*$.
:::

::: answer chk:svar-cut
1. $c(\xi) = \infty$ for each $\xi$, and $\operatorname{Cut}(p) = \emptyset$, since all geodesics are shortest.
2. The segments from $0$ to $(\frac12, 0)$ and to $(-\frac12, 0)$. Together they are the circle $x_2 = 0$, a closed geodesic of length $1$.
3. Each cut point of $p$ is conjugate to $p$ along each shortest geodesic, so the hypothesis fails. There are also more than two shortest geodesics.
:::

::: answer chk:svar-bonnet-myers
1. From $3k = 12$ we get $k = 4$, and $\operatorname{diam} M \le \frac{\pi}{2}$.
2. For $n = 1$ we have $\operatorname{Ric} = 0$, so @eq:svar-ric-bound holds for each $k$. But $\mathbb{R}$ is complete and not compact.
3. There is no $k > 0$ with @eq:svar-ric-bound, since $\operatorname{Ric}(v, v) = 0$ for $v$ in the direction of $\mathbb{R}$.
:::

::: answer chk:svar-sharp
1. Here $\operatorname{Ric} = \frac14 g$ and $n = 4$, so $k = \frac{1}{12}$. The bound is $\pi \sqrt{12} = 10.883$, and the diameter is $2\pi \sqrt2 = 8.886$.
2. On unit vectors the least value of $\operatorname{Ric}$ is $1$, on the factor $S^2$. Since $n = 5$, the largest possible $k$ is $\frac14$.
3. The group is commutative, so its centre is the whole torus, which is infinite.
:::

::: answer chk:svar-synge
1. We have $K = 0$, so $I(E, E) = 0$. The parallel loops all have the same length.
2. On $S^n$ it is the identity: the constant vectors of $\mathbb{R}^{n+1}$ orthogonal to the plane of the circle are parallel fields. The shortest closed geodesic of $\mathbb{R}P^n$ lifts to a half circle from $x$ to $-x$. The vector $e$ at $-x$ and the vector $-e$ at $x$ have the same image. So $Q = -1$.
3. No, by @thm:svar-frankel, if the surfaces are compact and embedded and $M$ is connected: $2 + 2 \ge 4$.
:::

::: answer chk:svar-computing
1. The field rises linearly from $0$ to $1$ and falls back to $0$. So $\int |V'|^2 \, dt = \frac{4}{L}$ and $\int |V|^2 \, dt = \frac{L}{3}$. Hence $I(V, V) = \frac{4}{L} - \frac{L}{3} < 0$ for $L > 2\sqrt3 = 3.4641$. The true limit is $\pi$.
2. All geodesics from $p$ meet at $-p$ after the length $\pi$. So $F(\alpha, \pi) = F(\beta, \pi)$ for all $\beta$. The solution is not isolated, and the derivative in the direction of $\beta$ is $0$ there. The equations of Newton's method have no unique solution.
3. The start is far from the shorter geodesic. Newton's method can fail, or it can find another geodesic that is not shorter. Then the program sees no shorter geodesic, and $c$ comes out too large.
:::

## Exercises

::: solution exr:svar-length-four
By @eq:svar-sphere-length the change is $\big( \frac{\pi^2}{16} - 1 \big) \varepsilon^2 = -0.383150 \cdot 0.01 = -0.003832$. The exact change is $3.996175 - 4 = -0.003825$. The difference $7 \cdot 10^{-6}$ has the order of $\varepsilon^4 = 10^{-4}$, times a small constant.
:::

::: solution exr:svar-sphere-radius
All sectional curvatures are $\frac{1}{r^2}$, so $\operatorname{Ric}(v, v) = \frac{n-1}{r^2} |v|^2$ and $k = \frac{1}{r^2}$. The bound is $\pi r$. This is the distance of two opposite points, so it is equal to the diameter.
:::

::: solution exr:svar-index-seven
Here $n - 1 = 3$. The conjugate points inside are at $\pi$ and $2\pi$, since $2\pi < 7 < 3\pi$. So the index is $6$. An index of at least $10$ needs four conjugate points inside, so $L > 4\pi = 12.566$. Then the index is at least $12$. For $3\pi < L \le 4\pi$ it is $9$.
:::

::: solution exr:svar-which
The groups $\pi_1(S^1 \times S^3) \cong \mathbb{Z}$ and $\pi_1(T^3) \cong \mathbb{Z}^3$ are infinite. So by @cor:svar-betti these two compact manifolds have no such metric. The product of the round metrics on $S^2 \times S^2$ has $\operatorname{Ric} = g$ (@ex:rcur-einstein-product).
:::

::: solution exr:svar-surface
1. The field $V$ is orthogonal to $\gamma'$, $\ell = 1$, and the ends are fixed. We have $V' = f'E$, and $\langle R_\gamma V, V \rangle = f^2 K$, since $E, \gamma'$ is an orthonormal basis of the tangent plane. So @eq:svar-length gives the claim.
2. The Jacobi fields along the equator with $J(0) = 0$ are the multiples of $\sin\frac{t}{c} \, E$ (@ex:jac-spheroid). The first conjugate point is at the length $c\pi$. So an arc is shortest among near curves for a length less than $c\pi$ (@prop:svar-near) and is not for a length greater than $c\pi$ (@thm:svar-jacobi).

    For $c < 1$ the half equator has the length $\pi > c\pi$, so it is not shortest. For $c \ge 1$ it is shortest. Indeed the map $(x, y, z) \mapsto (x, y, \frac{z}{c})$ from the spheroid to the sphere makes no curve longer. So the distance of two opposite points of the equator is at least their distance $\pi$ on the sphere. So the answer is $c < 1$.
:::

::: solution exr:svar-cut-examples
*Cylinder.* Take circles of length $2\pi$ and $p = (0, 0)$, with an angle $\theta$ and a height $h$. The distance from $p$ to $(\theta, h)$ with $|\theta| \le \pi$ is $\sqrt{\theta^2 + h^2}$. The geodesic $t(\cos\beta, \sin\beta)$ is shortest exactly as long as $t|\cos\beta| \le \pi$. So $\operatorname{Cut}(p)$ is the line $\theta = \pi$ opposite to $p$, and $c = \infty$ in the two vertical directions. The rest is the strip $(-\pi, \pi) \times \mathbb{R}$, which is diffeomorphic to $\mathbb{R}^2$.

*Projective plane.* The geodesics are the images of the great circles. For a point at the angle $t \le \pi$ from $x$ on the sphere the distance of the images is $\min(t, \pi - t)$. So $c = \frac{\pi}{2}$ in each direction. The cut locus is the image of the great circle orthogonal to $x$, a projective line. The rest is the image of an open half sphere, an open disc.
:::

::: solution exr:svar-cut-symmetric
Let $\ell = c(\xi)$, $\gamma = \gamma_\xi$ and $q = \gamma(\ell)$, and let $\sigma(t) = \gamma(\ell - t)$ be the reversed geodesic from $q$. The geodesic $\gamma$ is shortest from $p$ to $q$, so $\sigma$ is shortest from $q$ to $p$. So its cut distance is at least $\ell$. By part 1 of @thm:svar-cut-characterization there are two cases.

- $q$ is conjugate to $p$ along $\gamma$. Then $p$ is conjugate to $q$ along $\sigma$ (@exr:jac-conjugate-symmetric).
- There is a second shortest geodesic from $p$ to $q$. Reversed, it is a geodesic of length $\ell$ from $q$ to $p$ that is different from $\sigma$.

In both cases part 2 of the theorem, applied at $q$, shows that the cut distance along $\sigma$ is at most $\ell$. So it is $\ell$, and $p = \sigma(\ell)$ is the cut point.
:::

::: solution exr:svar-quotients
Let $M = S^n/\Gamma$ with the metric that makes $\pi \colon S^n \to M$ a local isometry. It has $K = 1$, so $\operatorname{diam} M \le \pi$. Since $M$ is compact, there are $x, y \in S^n$ with $d(\pi(x), \pi(y)) = \operatorname{diam} M$. The projection of a shortest curve from $x$ to $\tau y$ has the same length, for each $\tau \in \Gamma$. So $d(x, \tau y) \ge \operatorname{diam} M$.

Suppose that $\operatorname{diam} M = \pi$. Then $d(x, \tau y) = \pi$, so $\tau y = -x$ for each $\tau \in \Gamma$. For $\tau = 1$ this is $y = -x$. So $\tau y = y$ for all $\tau$, and $\Gamma$ has only one element. This is a contradiction. Hence $\operatorname{diam} M < \pi$.
:::

::: solution exr:svar-two-closed
Let $\alpha$ and $\beta$ be the closed geodesics, and suppose that their images are disjoint. The images are compact, so there is a pair $p = \alpha(u)$, $q = \beta(v)$ with the least distance $\ell > 0$. Let $\gamma \colon [0, \ell] \to M$ be a shortest geodesic of unit speed from $p$ to $q$ (@thm:hori-hopf-rinow).

Let $A$ be the image of a short piece of $\alpha$ around $u$, and $B$ the image of a short piece of $\beta$ around $v$. These are embedded curves and totally geodesic. No curve from $A$ to $B$ is shorter than $\ell$. So $\gamma$ is orthogonal to both (@cor:rgeo-perpendicular). Let $E$ be a parallel unit field along $\gamma$ with $E \perp \gamma'$. The dimension is $2$, so $E(0)$ is tangent to $A$ and $E(\ell)$ is tangent to $B$. Hence for small $s$ the curves $c_s(t) = \exp(sE(t))$ go from $A$ to $B$. As in the proof of @thm:svar-frankel the first variation of the length is $0$ and the second is $-\int_0^\ell K \, dt < 0$. So $c_s$ is shorter than $\ell$ for small $s \ne 0$. This is a contradiction.
:::

::: solution exr:svar-ricci-decay
Suppose that $M$ is not compact. By @prop:hori-ray there is a ray $\gamma$ from $p$, that is a geodesic of unit speed with $d(\gamma(s), \gamma(t)) = |s - t|$. So the point $\gamma(t)$ has the distance $t$ from $p$.

Choose $\alpha > 0$ with $\alpha^2 + \frac14 < c$. Let $a = r_0$, $b = a e^{\pi/\alpha}$ and $f(t) = \sqrt{t} \sin(\alpha \log\frac{t}{a})$. Then $f(a) = f(b) = 0$. The function $f$ is the imaginary part of $\sqrt{a}$ times $\sqrt{t/a} \, e^{i\alpha \log(t/a)} = (t/a)^\mu$ with $\mu = \frac12 + i\alpha$, and $\mu(\mu - 1) = -(\alpha^2 + \frac14)$. So
$$ f'' = -\Big( \alpha^2 + \frac14 \Big) \frac{f}{t^2} . $$
Let $E_2, \dots, E_n$ be parallel fields along $\gamma$ that form an orthonormal basis of $\gamma'(t)^\perp$. On $[a, b]$ integration by parts gives
$$ \sum_{i=2}^{n} I(fE_i, fE_i) = \int_a^b \big( (n-1) f'^2 - \operatorname{Ric}(\gamma', \gamma') f^2 \big) dt \le (n-1) \int_a^b \Big( \alpha^2 + \frac14 - c \Big) \frac{f^2}{t^2} \, dt < 0 . $$
So some $I(fE_i, fE_i)$ is negative. By @cor:svar-minimum $\gamma$ is not shortest from $\gamma(a)$ to $\gamma(b)$. This contradicts that $\gamma$ is a ray.

*The number $\frac14$ is not enough.* The paraboloid of @ex:svar-paraboloid is not compact, and $n = 2$, so $\operatorname{Ric} = Kg$. Its lowest point $p$ has the distance $s$ from the points at the distance $r$ from the axis. We have $s^2 K \ge \frac14$ exactly if $2s \ge 1 + r^2$, that is
$$ \operatorname{arsinh} r \ge 1 + r^2 - r\sqrt{1 + r^2} . $$
The right side is $\sqrt{1 + r^2} \, (\sqrt{1 + r^2} - r) = \frac{\sqrt{1 + r^2}}{\sqrt{1 + r^2} + r} \le 1$. So the condition of the exercise holds with $c = \frac14$ at all points with $r \ge \sinh 1$.
:::

::: solution exr:svar-weinstein
Suppose that $\varphi$ has no fixed point. The function $x \mapsto d(x, \varphi(x))$ is continuous on the compact $M$. So it has a least value $\ell > 0$, at a point $p$. Let $\gamma \colon [0, \ell] \to M$ be a shortest geodesic of unit speed from $p$ to $\varphi(p)$.

*The velocity.* We show that $d\varphi_p \gamma'(0) = \gamma'(\ell)$. Let $x = \gamma(t)$ with $0 < t < \ell$. Go along $\gamma$ from $x$ to $\varphi(p)$, and then along $\varphi \circ \gamma$ to $\varphi(x)$. This path has the length $(\ell - t) + t = \ell$. Since $d(x, \varphi(x)) \ge \ell$, it is a shortest curve. So it has no corner at $\varphi(p)$ (@cor:rgeo-shortest-is-geodesic). This is the claim.

*A parallel field.* Let $P \colon T_pM \to T_{\varphi(p)}M$ be the parallel transport along $\gamma$. The map $A = P^{-1} \circ d\varphi_p$ is an orthogonal map of $T_pM$. Both $P$ and $d\varphi_p$ keep the orientation, so $\det A = 1$. By the first step $A\gamma'(0) = \gamma'(0)$. So $A$ maps $\gamma'(0)^\perp$ to itself with the determinant $1$. This space has the odd dimension $n - 1$. If $1$ was not an eigenvalue on it, the determinant would be $(-1)^{n-1} = -1$, as in the proof of @thm:svar-synge. So there is a unit vector $e \perp \gamma'(0)$ with $Ae = e$. The parallel field $E$ with $E(0) = e$ has $E(\ell) = Pe = d\varphi_p e$.

*Shorter curves.* Let $c_s(t) = \exp(sE(t))$ and $x_s = \exp_p(se)$. Then $c_s$ goes from $x_s$ to $\exp(s \, d\varphi_p e) = \varphi(x_s)$. The first variation of the length is $0$, since $E \perp \gamma'$, and $Z = 0$. By @eq:svar-length the second variation is $-\int_0^\ell K(E, \gamma') \, dt < 0$. So $d(x_s, \varphi(x_s)) < \ell$ for small $s \ne 0$. This is a contradiction.

*Synge's theorem.* Let $M$ be compact, connected and oriented, with $K > 0$ and $n$ even. Its universal cover $\tilde{M}$ with the metric of @prop:rmet-covering-metric is compact, as in the proof of @cor:svar-finite-group. It is oriented by the lift of the orientation, and it has $K > 0$. A deck transformation $\tau$ is an isometry of $\tilde{M}$. It keeps the orientation, because the projection does and is unchanged by $\tau$. So $\tau$ has a fixed point, and hence $\tau = 1$. By @thm:covr-deck-group $\pi_1(M)$ is trivial.
:::

::: solution exr:svar-minimal
Let $A$ and $B$ be the hypersurfaces, and suppose that $A \cap B = \emptyset$. As in the proof of @thm:svar-frankel there is a shortest geodesic $\gamma \colon [0, \ell] \to M$ of unit speed from $p \in A$ to $q \in B$ with $\ell = d(A, B) > 0$. It is orthogonal to $A$ and $B$. So $T_pA = \gamma'(0)^\perp$ and $T_qB = \gamma'(\ell)^\perp$. Let $E_2, \dots, E_n$ be parallel fields along $\gamma$ that form an orthonormal basis of $\gamma'(t)^\perp$. Then all $E_i(0)$ are tangent to $A$ and all $E_i(\ell)$ are tangent to $B$.

*Variations.* Fix $i$. Choose a curve in $A$ with the velocity $E_i(0)$ at $s = 0$, and a curve in $B$ with the velocity $E_i(\ell)$. Write them for small $s$ as $\exp_p(u(s))$ and $\exp_q(w(s))$. Let $P_t$ be the parallel transport along $\gamma$ to $\gamma(t)$, and let
$$ f(s, t) = \exp_{\gamma(t)} \Big( sE_i(t) + \Big(1 - \frac{t}{\ell}\Big) P_t\big( u(s) - sE_i(0) \big) + \frac{t}{\ell} P_t\big( w(s) - sE_i(\ell) \big) \Big) . $$
The curves $c_s = f(s, \cdot)$ go from $A$ to $B$. The vectors $u(s) - sE_i(0)$ and $w(s) - sE_i(\ell)$ have the derivative $0$ at $s = 0$, so the variation field is $E_i$.

*The sum.* We have $L(c_s) \ge \ell = L(c_0)$. So the second variation of the length is not negative. By @eq:svar-length and @eq:svar-ends it is
$$ -\int_0^\ell K(E_i, \gamma') \, dt + \langle \mathrm{II}_B(E_i, E_i), \gamma' \rangle(\ell) - \langle \mathrm{II}_A(E_i, E_i), \gamma' \rangle(0) \ge 0 . $$
The sum of $\mathrm{II}_B(E_i, E_i)$ over $i$ is the mean curvature vector of $B$ at $q$, which is $0$. The same holds for $A$ at $p$. So the sum over $i$ is $-\int_0^\ell \operatorname{Ric}(\gamma', \gamma') \, dt \ge 0$. This contradicts $\operatorname{Ric} > 0$.
:::

::: solution exr:svar-cpn-index
By @ex:jac-cpn there is an orthonormal basis of the normal Jacobi fields with $J(0) = 0$, in the sense that their values are orthogonal at each time. One has the length $\frac12 |\sin 2t|$ and two have the length $|\sin t|$. So a combination vanishes at a time $t > 0$ exactly if each field in it does.

- At $t = \frac{\pi}{2}, \frac{3\pi}{2}, \frac{5\pi}{2}, \dots$ only the first field vanishes. The multiplicity is $1$.
- At $t = \pi, 2\pi, \dots$ all three vanish. The multiplicity is $3$.

By @thm:svar-morse-index the index of a geodesic of length $L$ is
$$ \#\{j \ge 1 : j\tfrac{\pi}{2} < L\} + 2 \cdot \#\{j \ge 1 : j\pi < L\} . $$
For $L = 2$ only $\frac{\pi}{2} = 1.571$ is inside, and the index is $1$. For $L = 4$ the points at $\frac{\pi}{2}$ and $\pi = 3.142$ are inside, and $\frac{3\pi}{2} = 4.712$ is not. The index is $1 + 3 = 4$. The program finds the same numbers.
:::

::: solution exr:svar-cut-topology
By @thm:svar-cut-domain $c$ is finite, and by @lem:svar-cut-continuous it is continuous. Let $e$ be the restriction of $\exp_p$ to $\bar\Omega_p$.

1. The map $S_p \to M$, $\xi \mapsto \exp_p(c(\xi)\xi)$, is continuous, and its image is $\operatorname{Cut}(p)$. For $n \ge 2$ the sphere $S_p$ is connected. So $\operatorname{Cut}(p)$ is connected.
2. For $x = \exp_p(t\xi) \ne p$ with $0 < t \le c(\xi)$ and $0 \le s \le 1$ let
$$ H_s(x) = \exp_p\big( ((1 - s)t + s \, c(\xi)) \, \xi \big) . $$
This does not depend on the choice of $t\xi$: if $x \notin \operatorname{Cut}(p)$, there is only one $t\xi \in \bar\Omega_p$ with the image $x$. If $x \in \operatorname{Cut}(p)$, then $t = c(\xi)$ and $H_s(x) = x$. We have $H_0(x) = x$ and $H_1(x) \in \operatorname{Cut}(p)$. Also $H_s(x) \ne p$, since the length of the vector lies in $(0, c(\xi)]$.

    *Continuity.* The map $1 \times e \colon [0, 1] \times \bar\Omega_p \to [0, 1] \times M$ is continuous from a compact space onto a Hausdorff space. So it is closed. The preimage of $[0, 1] \times (M \setminus \{p\})$ is $[0, 1] \times (\bar\Omega_p \setminus \{0\})$, and the restriction to it is closed too. So a map from $[0, 1] \times (M \setminus \{p\})$ is continuous if its composition with $1 \times e$ is. For $H$ this composition is $(s, t\xi) \mapsto \exp_p(((1 - s)t + s \, c(\xi))\xi)$, which is continuous.
3. By @thm:svar-cut-domain $\bar\Omega_p$ is homeomorphic to the closed ball, with $\{c(\xi)\xi\}$ as the boundary sphere. The map $e$ sends the boundary to the one point of $\operatorname{Cut}(p)$, and it is a bijection from $\Omega_p$ to the rest. So it gives a continuous bijection from the ball with its boundary glued to one point onto $M$. The first space is compact and $M$ is Hausdorff, so this is a homeomorphism. The ball with its boundary glued to one point is homeomorphic to $S^n$.
:::

::: solution exr:svar-myers-ricci
1. Let $v$ be a unit vector and $v = e_1, \dots, e_n$ an orthonormal basis. Then $\operatorname{Ric}(v, v) = \sum_{i \ge 2} K(e_i, v) \ge (n - 1)k$. The converse is false: $S^2 \times S^2$ has $\operatorname{Ric} = g$, so @eq:svar-ric-bound holds with $k = \frac13$. But $K = 0$ for a plane with a vector from each factor.
2. For $q \ne p$ there is a shortest geodesic $\gamma$ from $p$ to $q$. The proof of @thm:svar-bonnet-myers uses the bound for $\operatorname{Ric}$ only along $\gamma$. So $d(p, q) \le \frac{\pi}{\sqrt{k}}$. By the triangle inequality the distance of two points is at most $\frac{2\pi}{\sqrt{k}}$. So $M$ is bounded, and by @thm:hori-hopf-rinow it is compact.
3. Suppose that $M$ is not compact. By @prop:hori-ray there is a ray $\gamma$ from $p$. It is shortest between any two of its points. So by @thm:svar-jacobi no $\gamma(t)$ with $t > 0$ is conjugate to $p$. Hence the symmetric matrix $U$ of @prop:jac-radial exists for all $t > 0$. Let $u = \operatorname{tr} U$. The trace of $R_\gamma$ is $\operatorname{Ric}(\gamma', \gamma')$, and $\operatorname{tr} U^2 \ge \frac{u^2}{n - 1}$ by the inequality of Cauchy and Schwarz for the eigenvalues. So the trace of @eq:jac-radial gives
$$ u' \le -\frac{u^2}{n - 1} - \operatorname{Ric}(\gamma', \gamma') . $$
By the hypothesis there is a $t_1 \ge 1$ with $\int_1^t \operatorname{Ric}(\gamma', \gamma') \, d\tau \ge 1 + u(1)$ for all $t \ge t_1$. We integrate from $1$ to $t$. For $t \ge t_1$
$$ -u(t) \ge -u(1) + \int_1^t \operatorname{Ric}(\gamma', \gamma') \, d\tau + \frac{1}{n - 1} \int_1^t u^2 \, d\tau \ge G(t) , \qquad G(t) = 1 + \frac{1}{n - 1} \int_{t_1}^t u^2 \, d\tau . $$
Since $G \ge 1$, we get $G' = \frac{u^2}{n - 1} \ge \frac{G^2}{n - 1}$. So $\big( \frac{1}{G} \big)' \le -\frac{1}{n - 1}$ and $\frac{1}{G(t)} \le 1 - \frac{t - t_1}{n - 1}$. For $t = t_1 + n - 1$ the right side is $0$, but $\frac{1}{G} > 0$. This is a contradiction.
:::

::: solution exr:svar-negative-closed
1. *Existence.* By @thm:hori-closed-geodesic the class contains a closed geodesic.

    *Lifts.* Let $\gamma_0$ and $\gamma_1$ be two closed geodesics in the class. We give both the period $1$, so their speeds are constants $\ell_0, \ell_1 > 0$. Let $\pi \colon \tilde{M} \to M$ be the universal cover, with the metric that makes $\pi$ a local isometry. We lift a homotopy of loops from $\gamma_0$ to $\gamma_1$ to a map $\tilde{H}(s, u)$ on $[0, 1] \times \mathbb{R}$. For each $s$ there is one deck transformation $\tau_s$ with $\tilde{H}(s, u + 1) = \tau_s \tilde{H}(s, u)$. It depends continuously on $s$, so it is constant, $\tau_s = \tau$. Hence the lifts $\tilde\gamma_i(u) = \tilde{H}(i, u)$ satisfy $\tilde\gamma_i(u + 1) = \tau \tilde\gamma_i(u)$.

    *Geodesics in $\tilde{M}$.* By @cor:hori-covering-complete $\tilde{M}$ is complete. Let $x \in \tilde{M}$. By @prop:jac-nonpositive and @thm:jac-conjugate-critical $\exp_x$ is a local diffeomorphism. Give $T_x\tilde{M}$ the metric that makes $\exp_x$ a local isometry. The lines through $0$ are geodesics for all times, so by @thm:hori-hopf-rinow this metric is complete. By @thm:hori-covering $\exp_x$ is a covering map, and since $\tilde{M}$ is simply connected, it is a diffeomorphism. So two points $x, y$ are joined by exactly one geodesic on $[0, 1]$. It depends smoothly on $x$ and $y$: the map $(x, v) \mapsto (x, \exp_x v)$ from $T\tilde{M}$ to $\tilde{M} \times \tilde{M}$ is bijective, and its derivative is invertible everywhere.

    *The energy.* Let $\sigma_u \colon [0, 1] \to \tilde{M}$ be the geodesic from $\tilde\gamma_0(u)$ to $\tilde\gamma_1(u)$, $V_u = \partial_u \sigma_u$ and $e(u) = E(\sigma_u)$. The isometry $\tau$ maps $\sigma_u$ to $\sigma_{u+1}$, so $e(u + 1) = e(u)$. We use @eq:svar-energy at each $u$. (Its proof does not need $\ell > 0$, so $\sigma_u$ can be constant.) The curves $u \mapsto \tilde\gamma_i(u)$ are geodesics, so $Z = 0$ at the ends. Hence
$$ e''(u) = I(V_u, V_u) = \int_0^1 \big( |V_u'|^2 - \langle R_{\sigma_u} V_u, V_u \rangle \big) dt \ge 0 . $$
    A convex periodic function is constant. So $e'' = 0$ and both terms vanish: $V_u' = 0$, and $\langle R_{\sigma_u} V_u, V_u \rangle = 0$. Since $K < 0$, the second means that $V_u$ and $\sigma_u'$ are linearly dependent at each $t$.

    *Conclusion.* If $e = 0$, then $\tilde\gamma_0 = \tilde\gamma_1$. Let $e > 0$ and take $u = 0$. The field $V_0$ is parallel, and $V_0(0) = \tilde\gamma_0'(0) \ne 0$. So $V_0 = \lambda \sigma_0'$ with a constant $\lambda \ne 0$. Then $\sigma_0$ and $\tilde\gamma_0$ have the same direction at their common point. So $\sigma_0(t) = \tilde\gamma_0(t/\lambda)$, and $\sigma_0(1) = \tilde\gamma_0(a)$ with $a = \frac{1}{\lambda}$. Also $\tilde\gamma_1'(0) = V_0(1) = \lambda \sigma_0'(1) = \tilde\gamma_0'(a)$. So $\tilde\gamma_1(0) = \tilde\gamma_0(a)$ and $\tilde\gamma_1'(0) = \tilde\gamma_0'(a)$. Two geodesics with a common velocity are equal. So $\tilde\gamma_1(u) = \tilde\gamma_0(u + a)$ for all $u$, and $\gamma_1(u) = \gamma_0(u + a)$.
2. For a normal field $V$ with $V(L) = V(0)$ we have $\langle R_\gamma V, V \rangle = K |\gamma'|^2 |V|^2 \le 0$. So $I(V, V) \ge 0$, and the index is $0$.
3. Let $\gamma$ have unit speed. Let $N$ be the unit normal field along $\gamma$ for which $\gamma', N$ is a positive basis. Since $\gamma'$ is parallel and transport keeps lengths, angles and the orientation, $N$ is parallel. It closes: $N(L) = N(0)$. So $I(N, N) = -\int_0^L K \, dt < 0$, and the index is at least $1$.
:::

::: solution exr:svar-ellipsoid-index
`TestIndexEllipsoid` in `examples/G8/variation` does this. The curvature along the geodesic is computed with steps of length at most $0.05$, and the bisection stops at an interval of length $10^{-6}$. The lengths are rounded.

| Direction | First conjugate point | First negative eigenvalue | Difference |
| --- | --- | --- | --- |
| $0$ | $4.66492$ | $4.66497$ | $5.6 \cdot 10^{-5}$ |
| $0.6283$ | $4.36958$ | $4.36965$ | $7.6 \cdot 10^{-5}$ |
| $1.2566$ | $3.26754$ | $3.26760$ | $6.0 \cdot 10^{-5}$ |
| $1.8850$ | $2.96663$ | $2.96667$ | $4.3 \cdot 10^{-5}$ |
| $2.5133$ | $3.67282$ | $3.67288$ | $5.2 \cdot 10^{-5}$ |
| $3.1416$ | $4.32354$ | $4.32359$ | $5.0 \cdot 10^{-5}$ |
| $3.7699$ | $4.13384$ | $4.13388$ | $4.0 \cdot 10^{-5}$ |
| $4.3982$ | $3.62371$ | $3.62374$ | $3.2 \cdot 10^{-5}$ |
| $5.0265$ | $3.48184$ | $3.48187$ | $3.1 \cdot 10^{-5}$ |
| $5.6549$ | $4.05263$ | $4.05268$ | $4.4 \cdot 10^{-5}$ |

The eigenvalue comes a little after the conjugate point in each direction. This must be so if the integrals are exact: before the conjugate point $I$ is positive definite on $\mathcal{V}$, also on the piecewise linear fields. The difference comes from the finite number of pieces.
:::

::: solution exr:svar-lean
From $\pi < L\sqrt{k}$ we get $\pi^2 < L^2 k$ by squaring, so $\pi^2/L^2 < k$. The rest is the sign of a product.

```lean
example (L k : ℝ) (hk : 0 < k) (hL : Real.pi / Real.sqrt k < L) :
    L * (Real.pi ^ 2 / L ^ 2 - k) / 2 < 0 := by
  have hs : 0 < Real.sqrt k := Real.sqrt_pos.2 hk
  have hL0 : 0 < L := lt_trans (div_pos Real.pi_pos hs) hL
  have h : Real.pi < L * Real.sqrt k := (div_lt_iff₀ hs).1 hL
  have h2 : Real.pi ^ 2 < k * L ^ 2 := by
    have h3 := pow_lt_pow_left₀ h Real.pi_pos.le two_ne_zero
    rw [mul_pow, Real.sq_sqrt hk.le] at h3
    linarith
  have h4 : Real.pi ^ 2 / L ^ 2 < k := (div_lt_iff₀ (by positivity)).2 h2
  have h5 : L * (Real.pi ^ 2 / L ^ 2 - k) < 0 := mul_neg_of_pos_of_neg hL0 (by linarith)
  linarith
```
:::
