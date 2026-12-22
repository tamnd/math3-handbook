---
title: Solutions
---

## Check yourself

::: answer chk:rtop-opening
1. By @eq:rtop-cosines for $k = 1$ we have $\cos c = \cos a \cos b + \sin a \sin b \cos\alpha$. For $a = b = \frac{\pi}{2}$ this is $\cos\alpha$, so $c = \alpha$. For $a = \pi$ it is $-\cos t$, so $c = \pi - t$ for each $\alpha$: the first side ends at the opposite point.
2. $\angle_0(3, 4, 5) = 90°$, since $3^2 + 4^2 = 5^2$. The triangle with the sides $0.3$, $0.4$, $0.5$ has the same angle for $k = 0$. For $k = 1$ the hinge with the sides $0.3$, $0.4$ and the angle $90°$ has $\cos c = \cos 0.3 \cos 0.4$, and $c$ is less than $0.5$ by @thm:rtop-toponogov on $S^2$, with $k = 0$. (By the program it is $0.49510$.) Since $\operatorname{side}_1$ increases with the angle, $\angle_1(0.3, 0.4, 0.5)$ is larger than $90°$.
3. $\hat{y}(t) = \frac12(a^2 + t^2 - 2at\cos\alpha)$. So $\hat{y}'' = 1$, $\hat{y}(0) = \frac{a^2}{2} = \mathrm{md}_0(a)$ and $\hat{y}'(0) = -a\cos\alpha$.
:::

::: answer chk:rtop-hessian
1. Both. Part 1 holds with $k = 1$ outside of $\operatorname{Cut}(p)$, so for $r < \frac{\pi}{2}$, and it gives $\operatorname{Hess} r \le \cot r \, (g - dr^2)$. Part 2 holds with $k = 4$, for $r < D_4 = \frac{\pi}{2}$, which is again the whole domain. It gives $\operatorname{Hess} r \ge 2\cot 2r \, (g - dr^2)$.
2. In part 1 the inequality $r < D_k$ is a result: a larger curvature brings conjugate points at the latest at $D_k$. In part 2 the manifold can go on after $D_k$. For example $K = 0 \le k$ holds in $\mathbb{R}^n$ for each $k > 0$, but $\mathrm{sn}_k(D_k) = 0$, so the right side has no meaning there.
3. This is @eq:rtop-md-hessian for $k = 0$. There is equality on $\partial_r$ always. In all directions there is equality along $\gamma$ up to $t_0$ if $K(\sigma) = 0$ for all planes $\sigma \ni \gamma'(t)$, $t \le t_0$. This is also necessary: if $\operatorname{Hess} r = \frac{1}{r}$ on the normal vectors at $t_0$, then by the last sentence of @lem:rtop-sturm $K(E, \gamma') = 0$ on $(0, t_0)$ for each parallel normal unit field $E$.
:::

::: answer chk:rtop-rauch
1. Compare with $\tilde{M} = \mathbb{R}^n$, where $|\tilde{J}| = t|\tilde{J}'(0)|$ and there are no conjugate points. So $|J(t)| \ge t|J'(0)|$ for all $t$, and $\frac{|J(t)|}{t}$ is increasing.
2. The one with the larger curvature, $\tilde{M}$. Let $\tilde{M} = S^2$ and $M = \mathbb{R}^2$. Then $M$ has no conjugate points, but for $t > \pi$ the quotient $\frac{|J|}{|\tilde{J}|} = \frac{t}{|\sin t|}$ is not increasing on all intervals. So the conclusion is false after the first conjugate point of $\tilde\gamma$.
3. Here $1 \le K \le 4$, so the bounds are $\frac{\pi}{2}$ and $\pi$. All geodesics have the first conjugate point at $\frac{\pi}{2}$ (@ex:jac-cpn), because each $\gamma'$ lies in a plane with the curvature $4$. So only the lower bound occurs.
:::

::: answer chk:rtop-statement
1. By @thm:rtop-toponogov with $k = 0$ it is at most $\sqrt{3^2 + 4^2} = 5$. In the plane it is $5$.
2. The perimeter is $3 < 2\pi$. So each angle is at least $\angle_1(1, 1, 1) = 69.465°$.
3. Not on the whole manifold. On a small ball the opposite inequality holds (@cor:rtop-ball). On a flat torus $K \le 0$, but the end distance of a long hinge is at most the diameter, and so smaller than in the plane.
:::

::: answer chk:rtop-proof
1. In the estimate of $\operatorname{Hess} r_1$ by @thm:rtop-hessian, and in $a, \ell \le D_k$ by @thm:svar-bonnet-myers. On a circle of length $10$ with $k = 1$ the first estimate says nothing, since there are no normal directions, and the second is false.
2. Let $t_0 < t_1$, and let $h$ be the linear function with $h(t_0) = u(t_0)$ and $h(t_1) = u(t_1)$. Then $u - h$ satisfies $(u - h)'' \le 0$ in the sense of support functions. It is $0$ at the ends of $[t_0, t_1]$. By @lem:rtop-minimum for $k = 0$, on an interval that is moved to $[0, t_1 - t_0]$, we have $u \ge h$ between. So $u$ is concave.
3. It is not differentiable where $c$ meets the cut locus of $p$, and a support function must be $C^2$.
:::

::: answer chk:rtop-klingenberg
1. Multiply the metric by $4$. Then $0 < K \le 1$, and the injectivity radius is at least $\pi$. In the old metric $\operatorname{inj}(M) \ge \frac{\pi}{2}$. A cut point of $p$ has at least this distance from $p$, so $\operatorname{diam} M \ge \frac{\pi}{2}$ too.
2. $K > 0$ is used in @lem:svar-synge, which gives shorter loops. $K \le 1$ is used for the claim that there are no conjugate points up to the distance $i_0 < \pi$.
3. Its velocity at $q$ is orthogonal to $c'(i_0)$, and the halves of $c$ have the velocities $\pm c'(i_0)$ at $q$.
:::

::: answer chk:rtop-sphere
1. On $S^n$: $p$, which is critical by definition, and $-p$, where each unit vector is in $\Gamma_{-p}$. Another point has only one shortest geodesic to $p$, so it is regular. On $\mathbb{R}P^2$: $p$ and all points at the distance $\frac{\pi}{2}$ from $p$. Such a point has two shortest geodesics to $p$, with opposite directions.
2. In step 1, for $\cos D < 0$. For $D = \frac{\pi}{2}$ @eq:rtop-angle allows $\alpha = \frac{\pi}{2}$, if $a$ or $b$ is $\frac{\pi}{2}$.
3. Multiply the metric by $3.9$. Then $\frac{1}{3.9} \le K \le 1$, and $\frac{1}{3.9} > \frac14$. By @thm:rtop-sphere, whose proof for even $n$ is complete here, $M$ is homeomorphic to $S^4$.
:::

::: answer chk:rtop-nonnegative
1. The universal cover is the plane, and $\Gamma$ consists of translations. For the plane $\Gamma = \{1\}$ and there is none. For the cylinder $\Gamma \cong \mathbb{Z}$: the shortest element is a generator, so there is one. For the torus $\Gamma$ is a lattice, and a shortest vector $g_1$ and a shortest vector $g_2$ outside of $\mathbb{Z}g_1$ generate it. (If not, reduce another vector by integer multiples of $g_1$ and $g_2$ to $xg_1 + yg_2$ with $|x|, |y| \le \frac12$. It is shorter than $g_2$. So it is in $\mathbb{Z} g_1$, and the first vector is generated by $g_1$ and $g_2$.) So there are two.
2. For $|g_i^{-1}g_j| \ge |g_j|$, which gives the angle. The numbers $|g_j|$ are least, because $g_i^{-1}g_j$ was a candidate in the same step.
3. In $\tilde{M}$ the elements $g_i$ and $g_j$ give a triangle with three shortest sides. In $M$ all three vertices are $p$, and the loops are not shortest geodesics between their ends. So @thm:rtop-toponogov does not apply to them.
:::

::: answer chk:rtop-computing
1. The function $j$ is the length of a Jacobi field along the geodesic. By @cor:rtop-conjugate-distance it has no zero in $(0, 2.5133)$, since $K \le 1.5625$. The geodesic that we look for has a length of at most $a + b$.
2. Two sides have the length $1$. In a plane $M_k^2$ a reflection exchanges them. On the ellipsoid there is no such isometry.
3. The ends can be conjugate or almost conjugate along the geodesic. Then $j$ is near $0$, and the correction of $v$ is very large or not defined. Also the method can find a geodesic that is not shortest.
:::

## Exercises

::: solution exr:rtop-right-angle
Here $\cos\alpha = 0$. For $k = 1$: $\cos c = \cos^2 1$, so $c = 1.274556$. For $k = 0$: $c = \sqrt2 = 1.414214$. For $k = -1$: $\cosh c = \cosh^2 1$, so $c = 1.513374$.
:::

::: solution exr:rtop-conjugate-bounds
By @cor:rtop-conjugate-distance with $b = 4$ and $a = 1$ the first conjugate point is at a distance in $[\frac{\pi}{2}, \pi]$. On the sphere of radius $\frac12$ we have $K = 4$ and the distance $\frac{\pi}{2}$. On the unit sphere $K = 1$ and the distance is $\pi$.
:::

::: solution exr:rtop-pinching
For $c = 1.2$ the pinching is $1.2^{-4} = 0.48225$ (@ex:rtop-spheroid-pinching). For $c < 1$ we have $K = \frac{c^2}{w^4}$ with $c \le w \le 1$. So $K$ goes from $c^2$ to $c^{-2}$, and the pinching is $c^4 = 0.4096$ for $c = 0.8$. Both numbers are larger than $\frac14$, and the surfaces are compact and simply connected. So the theorem applies after a multiplication of the metric.
:::

::: solution exr:rtop-hexagonal
The shortest vectors of the lattice are the six unit vectors at the angles $0°, 60°, \dots, 300°$. Let $g_1$ be one of them. The subgroup of $g_1$ contains only $\pm g_1$ of the six, so $g_2$ is one of the other four. The angle is $60°$ or $120°$. In each case $g_1$ and $g_2$ generate the lattice: up to signs they are two neighbours or a vector and the next but one, and the vector between two such is their sum.
:::

::: solution exr:rtop-circle
Let $\xi(\theta) = \cos\theta \, e_1 + \sin\theta \, e_2$ with an orthonormal basis of $T_pM$. The set $A$ of all $\theta$ with $c(\xi(\theta)) > r$ is open, since $c$ is continuous (@lem:svar-cut-continuous). So it is a union of intervals, or the whole circle. The velocity of $\theta \mapsto \exp_p(r\xi(\theta))$ is $J(r)$ for the Jacobi field along $\gamma_\xi$ with $J(0) = 0$ and $J'(0) = \xi'(\theta)$ (@prop:jac-dexp). It is normal with $|J'(0)| = 1$. For $\theta \in A$ there is no conjugate point on $(0, r]$. Compare a geodesic of $M_k^2$, as the manifold with the smaller curvature, with $\gamma_\xi$. By @thm:rtop-rauch $|J(r)| \le \mathrm{sn}_k(r)$. The integral over $A$ is at most $2\pi \, \mathrm{sn}_k(r)$. If $r < \operatorname{inj}(p)$, then $c(\xi) > r$ for all $\xi$.
:::

::: solution exr:rtop-revolution
1. The Jacobi fields along a meridian from the centre that are normal are multiples of $f(r)E$ with $E$ parallel. So $\operatorname{Hess} r(w, w) = \frac{f'}{f}$ for a unit vector $w \perp \partial_r$, and $\operatorname{Hess} r(\partial_r, \cdot) = 0$. Let $W = f' \, \mathrm{sn}_k - f \, \mathrm{cs}_k$. Then $W(0) = 0$ and $W' = f'' \, \mathrm{sn}_k + kf \, \mathrm{sn}_k = (k - K) f \, \mathrm{sn}_k \le 0$, as long as $r < D_k$. So $W \le 0$, which means $\frac{f'}{f} \le \frac{\mathrm{cs}_k}{\mathrm{sn}_k}$. Let $k > 0$ and suppose $b > D_k$. By $W \le 0$ the quotient $\frac{f}{\mathrm{sn}_k}$ is decreasing on $(0, D_k)$, so it stays at most $1$, and $f(D_k) \le 0$. This is false. So $r < D_k$ everywhere.
2. Equality at $r_0$ means $W(r_0) = 0$. Since $W$ is decreasing with $W(0) = 0$, it is $0$ on $[0, r_0]$. So $W' = 0$ there, and $K = k$.
:::

::: solution exr:rtop-equivalent
We need $|a - b| \le d \le \min(a + b, 2D_k - a - b)$. This follows from the hypotheses. So by @prop:rtop-cosines the angle $\alpha_0 = \angle_k(a, b, d)$ is defined, and $d = \operatorname{side}_k(a, b, \alpha_0)$. The function $\operatorname{side}_k(a, b, \cdot)$ increases strictly on $[0, \pi]$. So $\operatorname{side}_k(a, b, \alpha_0) \le \operatorname{side}_k(a, b, \alpha)$ holds exactly for $\alpha_0 \le \alpha$.

This gives also part 1 from part 2 for a hinge with two shortest sides $a, b < D_k$ and an end distance $d$ with $0 < d$ and $a + b + d < 2D_k$: join the ends by a shortest geodesic, and part 2 gives $\alpha \ge \angle_k(a, b, d)$.
:::

::: solution exr:rtop-long-sides
Measured from the centre of the sphere, a side of length $\pi$ has the angle $\frac{3}{2}\pi$. Let $q = \frac23 e_3$, and let the sides start in the directions $e_1$ and $e_2$. The point $\frac23(\cos\varphi \, e_3 + \sin\varphi \, e_i)$ for $\varphi = \frac32\pi$ is $-\frac23 e_i$. So the ends are $-\frac23 e_1$ and $-\frac23 e_2$, with the angle $\frac{\pi}{2}$ at the centre and the distance $\frac23 \cdot \frac{\pi}{2} = \frac{\pi}{3}$. In the unit sphere both sides of length $\pi$ end at $-q$, so $\operatorname{side}_1(\pi, \pi, \frac{\pi}{2}) = 0$. We have $K = \frac94 \ge 1$, and $b = \pi \le D_1$. But no side is shortest, because the diameter is $\frac23\pi < \pi$.
:::

::: solution exr:rtop-angle-sum
For $k = 0$ there is no condition on the perimeter. By part 2 of @thm:rtop-toponogov each angle is at least the angle of the plane triangle with the same sides, and those have the sum $\pi$. For $K \ge 1$ and three sides of length $1$ the perimeter $3$ is less than $2\pi$. So each angle is at least $69.465°$, and the sum is at least $208.39°$.
:::

::: solution exr:rtop-diameter-pi
Let $\gamma$ be a shortest geodesic from $p$ to $q$, of length $\pi$, and let $\alpha$ be the angle between $\gamma'(0)$ and $c'(0)$. By @thm:rtop-toponogov with $k = 1$, $a = \pi$ and $b = t \le \pi$ we get $d(q, c(t)) \le \operatorname{side}_1(\pi, t, \alpha)$. By @eq:rtop-cosines $\cos \operatorname{side}_1(\pi, t, \alpha) = -\cos t$, so this is $\pi - t$ for each $\alpha$. On the other hand $d(q, c(t)) \ge d(q, p) - d(p, c(t)) \ge \pi - t$. So there is equality. For $t = \pi$ we get $c(\pi) = q$. Also $d(p, c(t)) \ge \pi - (\pi - t) = t$, so $c$ is shortest up to the time $\pi$.
:::

::: solution exr:rtop-horoball
*The limit.* For $x \in M$ let $b_T(x) = d(\gamma(T), x) - T$. For $T' > T$ we have $d(\gamma(T'), x) \le d(\gamma(T), x) + T' - T$, so $b_T(x)$ decreases with $T$. It is at least $-d(\gamma(0), x)$, since $d(\gamma(T), \gamma(0)) = T$. So the limit $b(x)$ exists. A point is in $B$ exactly if $b_T(x) < 0$ for some $T > 0$, and this holds exactly if $b(x) < 0$. So $M \setminus B = \{b \ge 0\}$. We show that $b \circ c$ is concave. If it is $\ge 0$ at the ends of $[0, L]$, then it is $\ge 0$ between them, and this is the claim. For $n = 1$ each complete $M$ with a ray is $\mathbb{R}$, where the claim is clear. Let $n \ge 2$, and let $c$ have unit speed.

*The second derivative.* Let $\ell_T(t) = d(\gamma(T), c(t))$ and let $C$ be the largest distance of a point of $c$ from $\gamma(0)$. So $\ell_T \ge T - C$ on $[0, L]$. Let $T > C$. By @prop:rtop-support with $k = 0$ the function $y = \frac12 \ell_T^2$ has $y'' \le 1$ in the sense of support functions. Let $z$ be a support function of $y$ at $t_0$ with $z''(t_0) \le 2$. Then $\sqrt{2z} \ge \ell_T$ near $t_0$, with equality at $t_0$, and
$$ (\sqrt{2z})''(t_0) = \frac{z''(t_0)}{\ell_T(t_0)} - \frac{z'(t_0)^2}{\ell_T(t_0)^3} \le \frac{2}{T - C} . $$
So with $\eta = \frac{2}{T - C}$ the function $h_T(t) - \frac{\eta}{2} t^2$, where $h_T = \ell_T - T$, has second derivative $\le 0$ in the sense of support functions. By question 2 of @chk:rtop-proof it is concave.

*The end.* For $T \to \infty$ we have $\eta \to 0$ and $h_T \to b \circ c$ at each point. A limit of concave functions is concave. So $b \circ c$ is concave.
:::

::: solution exr:rtop-closed-length
By @thm:rtop-klingenberg $\operatorname{inj}(M) \ge \pi$. Let $c \colon [0, \ell] \to M$ be a geodesic of unit speed with $c(0) = c(\ell) = p$. Let $v = c'(0)$ and $w = -c'(\ell)$. Then $c(t) = \exp_p(tv)$ and $c(\ell - t) = \exp_p(tw)$, so
$$ \exp_p(\tfrac{\ell}{2} v) = c(\tfrac{\ell}{2}) = \exp_p(\tfrac{\ell}{2} w) . $$
We have $v \ne w$. Otherwise $c(\ell - t) = c(t)$ for all $t$, and the derivative at $t = \frac{\ell}{2}$ gives $c'(\frac{\ell}{2}) = 0$. Suppose that $\ell < 2\pi$. Then $\frac{\ell}{2} v$ and $\frac{\ell}{2} w$ are different vectors in the open ball of radius $\operatorname{inj}(M)$, on which $\exp_p$ is injective. This is a contradiction. So $\ell \ge 2\pi$. For a closed geodesic $w = -v$. The proof does not use that $c$ has no crossing.
:::

::: solution exr:rtop-two-balls
Let $D_1$ and $D_2$ be the balls and $X$ the result. Let $Y$ be the result of gluing with the identity in place of $h$. The space $Y$ is homeomorphic to $S^n$: map $x \in D_1$ to $(x, \sqrt{1 - |x|^2})$ and $x \in D_2$ to $(x, -\sqrt{1 - |x|^2})$. This is a continuous bijection from a compact space onto a Hausdorff space.

Define $H \colon D_1 \to D_1$ by $H(rx) = r \, h(x)$ for $0 \le r \le 1$ and $|x| = 1$. It is continuous, also at $0$ because $|H(y)| = |y|$. Its inverse is $rx \mapsto r \, h^{-1}(x)$, so $H$ is a homeomorphism that is $h$ on the boundary. Let $F \colon X \to Y$ be $H$ on $D_1$ and the identity on $D_2$. For $x$ in the boundary of $D_1$ the point $F(x) = h(x)$ in $D_1$ is glued in $Y$ to $h(x)$ in $D_2$, which is the image of the point glued to $x$ in $X$. So $F$ is well defined and continuous. It is bijective, $X$ is compact and $Y$ is Hausdorff. So $F$ is a homeomorphism.

The proof does not give a diffeomorphism. If $h$ is a diffeomorphism, then $H$ is in general not differentiable at $0$: its derivative there would be a linear map that is $h$ on the unit vectors. In fact there are manifolds glued in this way from two balls that are not diffeomorphic to a sphere.
:::

::: solution exr:rtop-count
1. For two of the vectors $|v_i - v_j|^2 = 2 - 2\cos\alpha \ge 1$. So the open balls of radius $\frac12$ around $v_1, \dots, v_m$ are disjoint. They are also disjoint from the ball of radius $\frac12$ around $0$, since $|v_i| = 1$. All $m + 1$ balls lie in the ball of radius $\frac32$ around $0$. So $(m + 1)(\frac12)^n \le (\frac32)^n$.
2. Order the vectors by their angles in $[0, 2\pi)$. If $m \ge 2$, the $m$ differences of neighbours, with the one from the last to the first, have the sum $360°$, and each is at least $60°$. So $m \le 6$. The six unit vectors at the angles $0°, 60°, \dots, 300°$ show that $6$ is possible.
:::

::: solution exr:rtop-perimeter
Let $q = c(0)$ and $r = c(b)$ be the ends of $c$, with $d(p, q) = a$, $d(p, r) = d$ and $d(q, r) = b$. Let $\ell(t) = d(p, c(t))$. By @thm:svar-bonnet-myers all distances are at most $\pi$.

*First case: $\ell(s) = \pi$ for some $s \in [0, b]$.* Both parts of $c$ are geodesics from $c(s)$. By @exr:rtop-diameter-pi, for the points $c(s)$ and $p$, we have $\ell(t) = \pi - |t - s|$ on $[0, b]$. So $a = \pi - s$ and $d = \pi - (b - s)$, and $a + b + d = 2\pi$. The diameter is $\pi$.

*Second case: $b = \pi$.* By the same exercise, for $q$ and $r$, a shortest geodesic from $q$ to $p$ satisfies $d(r, p) = \pi - a$. So $a + b + d = 2\pi$, and the diameter is $\pi$.

*Third case: $\ell < \pi$ on $[0, b]$ and $b < \pi$.* Suppose that $a + b + d \ge 2\pi$. Let $s_1 = \pi - a > 0$. Since $a + b \ge 2\pi - d > \pi$, we have $s_1 < b$. By @prop:rtop-support the function $y = 1 - \cos\ell$ satisfies $y'' + y \le 1$ in the sense of support functions. The function $\varphi(t) = -\cos(t - s_1)$ satisfies $\varphi'' + \varphi = 0$. So $u = \varphi - \cos\ell = y - 1 + \varphi$ satisfies $u'' + u \le 0$ in the sense of support functions. At the ends
$$ u(0) = -\cos(\pi - a) - \cos a = 0 , \qquad u(b) = \cos(a + b) - \cos d . $$
We have $\pi < a + b < 2\pi$ and $\cos(a + b) = \cos(2\pi - a - b)$ with $0 < 2\pi - a - b \le d < \pi$. So $u(b) \ge 0$. By @lem:rtop-minimum with $k = 1$ and $b < \pi$ we get $u \ge 0$ on $[0, b]$. At $s_1$ this says $\cos\ell(s_1) \le \varphi(s_1) = -1$. So $\ell(s_1) = \pi$, against the assumption of this case.

So in the third case $a + b + d < 2\pi$, and in the other two the sum is $2\pi$ and the diameter is $\pi$. This proves both parts.
:::

::: solution exr:rtop-diameter-limit
1. In $\mathbb{R}P^n$ with $K = 1$ the distance of the lines $[x]$ and $[y]$ for unit vectors is $\arccos|\langle x, y \rangle|$, with the maximum $\frac{\pi}{2}$. The group $\pi_1(\mathbb{R}P^n)$ has two elements, and $S^n$ is simply connected for $n \ge 2$. In $\mathbb{C}P^n$ with $1 \le K \le 4$ the distance is $\arccos|\langle z, w \rangle_{\mathbb{C}}|$ (@ex:rgeo-cpn), again with the maximum $\frac{\pi}{2}$. For $n \ge 2$ the homology $H_2(\mathbb{C}P^n) \cong \mathbb{Z}$ is not that of $S^{2n}$.
2. The quotient $M = S^n/\Gamma$ is complete and connected with $K = 1$. If its diameter were larger than $\frac{\pi}{2}$, it would be homeomorphic to $S^n$ by @thm:rtop-grove-shiohama, and so simply connected. But $S^n \to M$ is the universal cover, and $\pi_1(M) \cong \Gamma \ne \{1\}$.
3. Let $a = d(p, x)$, $b = d(q, x)$, and let $u'$ be the initial vector of a shortest geodesic from $x$ to $q$. Since $x$ is critical, there is $u \in \Gamma_x$ with $\langle u, u' \rangle \ge 0$. By @thm:rtop-toponogov
$$ 0 = \cos d(p, q) \ge \cos a \cos b + \sin a \sin b \cos\alpha \ge \cos a \cos b \ge 0 , $$
    because $0 < a, b \le \frac{\pi}{2}$. So $\cos a \cos b = 0$, and one of $a$ and $b$ is $\frac{\pi}{2}$.
4. In both spaces: $p$ and all points at the distance $\frac{\pi}{2}$ from $p$. If $0 < d(p, x) < \frac{\pi}{2}$, then $x \notin \operatorname{Cut}(p)$ and $\Gamma_x$ has one element, so $x$ is regular. Let $d(p, x) = \frac{\pi}{2}$. In $\mathbb{R}P^n$ there are two shortest geodesics from $x$ to $p$, with opposite directions, so $x$ is critical. In $\mathbb{C}P^n$ let $x = [w]$ and $p = [z]$ with unit vectors $z \perp w$ for the complex product. The geodesics $[\cos t \, w + \sin t \, e^{is} z]$ lead from $x$ to $p$, and they belong to the horizontal vectors $e^{is}z$. If $v$ is horizontal at $w$, one of $\pm z$ has a real inner product $\ge 0$ with it. So $x$ is critical. Many points at the largest distance are critical, and the flow from $p$ to one point $q$ does not exist.
:::

::: solution exr:rtop-thousand
`TestThousandHinges` in `examples/G8/comparison` does this. The points are random points of a normal distribution, projected to the ellipsoid. The sides are between $0.25$ and $1.25$, so $a + b < 2.5133$, and the angle is between $0.05\pi$ and $\pi$. The step is $h = 0.1$, with an error below $10^{-5}$ in the distance. All $1000$ end distances lie between $\operatorname{side}_k$ for $k = 1.5625$ and for $k = 0.30864$. Let the position be $0$ at the first of these and $1$ at the second. The positions go from $0.0531$ to $0.9974$. So the bounds cannot be improved much if only the bounds of $K$ are known.
:::

::: solution exr:rtop-lean
On the open interval the quotient has the derivative $\frac{f'g - fg'}{g^2} \ge 0$. The interval is convex, and a function on a convex set of $\mathbb{R}$ with a derivative $\ge 0$ inside is increasing.

```lean
example (f g : ℝ → ℝ) (b : ℝ) (hf : Differentiable ℝ f) (hg : Differentiable ℝ g)
    (hpos : ∀ t ∈ Set.Ioo 0 b, 0 < g t)
    (hW : ∀ t ∈ Set.Ioo 0 b, 0 ≤ deriv f t * g t - f t * deriv g t) :
    MonotoneOn (fun t => f t / g t) (Set.Ioo 0 b) := by
  apply monotoneOn_of_deriv_nonneg (convex_Ioo 0 b)
  · exact hf.continuous.continuousOn.div hg.continuous.continuousOn
      fun t ht => (hpos t ht).ne'
  · rw [interior_Ioo]
    exact fun t ht => ((hf t).div (hg t) (hpos t ht).ne').differentiableWithinAt
  · rw [interior_Ioo]
    intro t ht
    have h : deriv (fun t => f t / g t) t =
        (deriv f t * g t - f t * deriv g t) / g t ^ 2 :=
      deriv_div (hf t) (hg t) (hpos t ht).ne'
    rw [h]
    exact div_nonneg (hW t ht) (sq_nonneg _)
```
:::
