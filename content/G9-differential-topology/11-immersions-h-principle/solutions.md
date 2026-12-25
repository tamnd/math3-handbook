---
title: Solutions
---

## Check yourself

::: answer chk:hpri-opening
1. At $x = (0, 0, 1)$ the basis $u = (1, 0, 0)$, $v = (0, 1, 0)$ is positive. The map $f$ is linear and fixes $u$ and $v$. So $\nu_f(x) = u \times v = (0, 0, 1)$. This vector stands at $f(x) = (0, 0, -1)$, and there it points to the centre.
2. We have $c_t'(s) = 2\pi i e^{2\pi i s} (1 + 2t e^{2\pi i s})$. This is $0$ exactly if $2t = 1$ and $e^{2\pi i s} = -1$. So only $t = 1/2$ is bad, with $s = 1/2$.
3. An embedded sphere has an inner side and an outer side in space. During a motion through embeddings the red side stays the outer side, since $\nu_{f_t}$ cannot jump from the one to the other. The map $x \mapsto -x$ has the red side inside. So an eversion must have maps that are not injective.
:::

::: answer chk:hpri-regular
1. We have $c'(s) = 2\pi i \, e^{2\pi i s} \bigl( 1 + \frac{3}{4} e^{4\pi i s} \bigr)$. The bracket stays in the disc with the centre $1$ and the radius $\frac{3}{4}$, which does not contain $0$. So $c$ is regular, and the bracket has the degree $0$. The turning number is $1$.
2. In normal form a curve starts at $0$ with the angle $0$ and has the speed $1$. A circle with another base point has the same normal form as $c_0$. So $u_0 = u_1$, and $c_r = c_0$ for all $r$.
3. The tangent loops lie in $S^1$. A loop with a degree that is not $0$ passes through each point of $S^1$, so there is no point $q$ outside its image. Sard's theorem gives no such point either, since a map $S^1 \to S^1$ can have points that are not critical.
:::

::: answer chk:hpri-relations
1. The relation is the set of all $(x, y, L)$ with $L(e_1) > 0$. It is open. The h-principle holds. Let $(f, A)$ be a formal solution, with $a = A(e_1) > 0$ and $b = A(e_2)$, and put $g(x_1, x_2) = \int_0^{x_1} a(s, x_2) \, ds$. The pairs with the base map $(1 - t)f + tg$ and the derivatives $a$ and $(1 - t)b + t \partial_2 g$ join $(f, A)$ to $(g, dg)$.
2. There is none. A formal solution has a linear map $L_x \neq 0$ on each $T_xS^2$. With the metric of the sphere it is $L_x(v) = \langle X(x), v \rangle$ for a vector field $X$ without a zero. Then $X(x)$ and $x \times X(x)$ are a basis of $T_xS^2$ for each $x$, and $TS^2$ is trivial. This contradicts @thm:vbd-ts2-nontrivial.
3. The relation is not open. So there is no $\eta > 0$ such that all pairs within the distance $\eta$ of $\Psi$ satisfy it. The approximation leaves the relation.
:::

::: answer chk:hpri-loops
1. The loop $\gamma(s) = 10 - 9 \cos 2\pi s$ starts at $1$, has values between $1$ and $19$, and has the mean $10$.
2. All points of the plane. The set $\Omega$ is open and connected, and its convex hull is $\mathbb{R}^2$.
3. The loops $\Gamma_{i,x}^1$ exist only for $x \in U_i$. With them $\gamma_x$ would jump where $x$ leaves $U_i$. The number $\chi_i(x)$ goes to $0$ before $x$ leaves $U_i$, so the loop $\Gamma_{i,x}^{\chi_i(x)}$ shrinks to a constant one.
:::

::: answer chk:hpri-corrugation
1. The mean of $\gamma$ is $0 = f'$. So $\Gamma(u) = \int_0^u \cos 2\pi s \, ds = \frac{1}{2\pi} \sin 2\pi u$, $f_N(x) = \frac{1}{2\pi N} \sin 2\pi N x$ and $c_0 = \frac{1}{2\pi}$.
2. It says $\partial_jf(q) > 0$ for each $q$. So the formula can be used only if $f$ is already increasing in the direction $x_j$.
3. The loop is $\gamma_q(s) = 1$ for $0 \leq s < \frac{1}{2}(1 + f'(q))$ and $-1$ for the rest of the period. Its mean is $f'(q)$. So $\Gamma(q, u) = (1 - f'(q)) u$ up to $u = \frac{1}{2}(1 + f'(q))$, and then $\Gamma(q, u) = (1 + f'(q))(1 - u)$. The graph is a tent. The example takes the mean slope $\sigma$ of the interval in place of $f'(q)$, so that the pieces are straight.
:::

::: answer chk:hpri-ample
1. Yes. If $e_1 \in H$, then $L'(e_1) = L(e_1)$ does not depend on $w$, and the slice is $\mathbb{R}^2$ or empty. If $e_1 \notin H$, we take $v = e_1$. The slice is $\mathbb{R}^2 \setminus \{\mathbf{0}\}$, which is connected with the hull $\mathbb{R}^2$.
2. No. The slice is the disc $|w| < 1$, and it is its own convex hull.
3. The homotopy must not change anything outside $K_{j-1}$. There $\chi_1 = 0$, so $\gamma_q(t\chi_1 N x_j) = \gamma_q(0) = A_j$. With $\gamma_q(tNx_j)$ the column would run along the loop everywhere, and at $t = 1$ it would stop at $\gamma_q(Nx_j)$ and not at $A_j$.
:::

::: answer chk:hpri-immersions
1. One class. A formal immersion is a pair of a map $S^1 \to \mathbb{R}^3$ and a map $S^1 \to \mathbb{R}^3 \setminus \{\mathbf{0}\}$. Both spaces are simply connected and connected, so all pairs are homotopic.
2. The theorem needs a family that is holonomic in a *neighbourhood* of $C$. The family is holonomic for $t < 1/3$ and for $t > 2/3$. A neighbourhood of the points with $t = 1/3$ contains later times, where it is not.
3. With $x = (0, 0, 1)$ and $t = \frac{1}{2}$ we get $A(v) = x \times v$. This sends $(1, 0, 0)$ to $(0, 1, 0)$ and $(0, 1, 0)$ to $(-1, 0, 0)$. The matrix is $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$.
:::

::: answer chk:hpri-flexible
1. A submersion is an open map, so $f(M)$ is open. It is compact, so it is closed. Since $N$ is connected and $M$ is not empty, $f(M) = N$, and $N$ is compact. So a closed manifold has no submersion to $\mathbb{R}^k$ with $k \geq 1$. But if $M$ is parallelizable of dimension at least $k$, the first $k$ coordinates of a trivialization give a formal submersion $M \to \mathbb{R}^k$.
2. For $f(x) = \varepsilon x$ we have $|df_x(v)| = \varepsilon|v| < |v|$. For $f(x) = -x$ the two lengths are equal, so $f$ is isometric.
3. In the formula $(1 - y\kappa_1(x)) c_1'(x)$. For $|y| < \frac{1}{4}$ and $|\kappa_1| < 4$ the factor is positive. If $\kappa_1(x) = 4$ were allowed on a wider band, the derivative of the parallel curve at $y = \frac{1}{4}$ would be $\mathbf{0}$ at such a point.
:::

::: answer chk:hpri-computing
1. For $u$ near $1$ the wave $I_1 - u \, \partial_jf(q)$ is near $I_2 - \partial_jf(q)$, with the absolute value $10^{-3}$. For $u = 0$ it is $0$. So the curve jumps by $10^{-3}/N$ at each multiple of $1/N$.
2. At $\zeta = 1$ we have $A = i$, $Z = 0$, $S = 2$ and $D = 1 + \sqrt{2}/16 \approx 1.0884$. So $F_{0,1} = (2^{1/4} i / D, \ \sqrt{2}/4D) \approx (1.0926 \, i, \ 0.3248)$. At $\zeta = i$ we have $A = -i$ and $A\zeta = 1$, with the same $Z$, $S$, $D$. So $F_{0,1} \approx (1.0926, \ 0.3248)$. The quarter turn $R$ sends the second point to the first one, as the symmetry says.
3. The lemma is true for each $d$. But for a vector $d$ orthogonal to $n(c)$ the left side of @eq:hpri-clear is $0$, and the test never succeeds. Among all $d$ of a fixed length, $d \cdot n(c)$ is largest if $d$ has the direction of $n(c)$.
:::

## Exercises

::: solution exr:hpri-limacon
As a complex number $c(t) = e^{it} + 2e^{2it}$ and $c'(t) = ie^{it}(1 + 4e^{it})$. Since $|1 + 4e^{it}| \geq 3$, the curve is regular. The loop $1 + 4e^{it}$ can be moved to $4e^{it}$ through $\mu + 4e^{it}$ with $0 \leq \mu \leq 1$, so it has degree $1$ around $0$. The degree of a product is the sum of the degrees. So $\operatorname{tn}(c) = 1 + 1 = 2$.

If $c(t) = c(t')$, then $|c(t)|^2 = 5 + 4\cos t$ gives $\cos t = \cos t'$. So $t' = -t$ for a double point, and $c(-t) = \overline{c(t)}$ says that $c(t)$ is real: $\sin t + 2 \sin 2t = \sin t \, (1 + 4\cos t) = 0$. For $\sin t = 0$ the parameters $t$ and $-t$ are the same. So $\cos t = -\frac{1}{4}$, and then $c(t) = \cos t + 2(2\cos^2 t - 1) = -\frac{1}{4} - \frac{7}{4} = -2$. The double point is $(-2, 0)$.
:::

::: solution exr:hpri-one-double-point
Let $a$ and $b$ be the two velocity vectors at the double point. The curve leaves the point with the velocity $a$, comes back with the velocity $b$, goes on with $b$ and comes back with $a$. So it consists of two simple closed curves, and each has one corner at the double point. At the corner of the first one the direction changes from $b$ to $a$, by an outer angle $\alpha \in (-\pi, \pi)$. This angle is not $\pi$ or $0$, since the tangent lines are different. At the corner of the second one it changes from $a$ to $b$, by $-\alpha$.

By the theorem on simple closed curves the tangent of the first curve turns by $\pm 2\pi - \alpha$ along its smooth part, and the tangent of the second one by $\pm 2\pi + \alpha$. The sum is $4\pi$, $0$ or $-4\pi$. So the turning number is $2$, $0$ or $-2$.

The figure eight of @ex:hpri-turning has the turning number $0$. The curve of @exr:hpri-limacon has $2$, and with the opposite direction it has $-2$. Both have one double point.
:::

::: solution exr:hpri-det-ample
1. Let $H$ be spanned by $h$ and let $L(h) = z$. If $z = \mathbf{0}$, the slice is empty. Otherwise it is the set of the $w$ with $\det(z, w) \neq 0$. These are the two open half planes beside the line $\mathbb{R}z$. Each is a component and is its own convex hull. So the relation is not ample.
2. Yes. If $L(h) \neq \mathbf{0}$, the slice is $\mathbb{R}^2$. If $L(h) = \mathbf{0}$, it is $\mathbb{R}^2 \setminus \{\mathbf{0}\}$, which is connected and has the hull $\mathbb{R}^2$.
3. If there is a formal solution over a map $f$, there is a map near $f$ whose differential is nowhere $0$. For the sphere the projection $(x, y, z) \mapsto (x, y)$ is a solution: the kernel of the projection is the vertical direction, so the differential has rank at least $1$ on each tangent plane.
:::

::: solution exr:hpri-half-circle
1. The loop spends equal times on equal angles. So its mean is $\frac{1}{\pi} \int_{-\pi/2}^{\pi/2} e^{i\theta} \, d\theta = \frac{2}{\pi}$.
2. They are the points of the open half disc $\{|g| < 1, \operatorname{Re} g > 0\}$ and the points of $B$.

*No other point.* The mean lies in the convex hull of $B$, which is closed. This is the closed half disc. Let the mean be $g$ with $|g| = 1$. Then $\int_0^1 (1 - \operatorname{Re}(\overline{g}\gamma)) \, ds = 0$ with an integrand that is at least $0$. So $\gamma = g$ everywhere, and $g \in B$. If $\operatorname{Re} g = 0$, then $\operatorname{Re} \gamma = 0$ everywhere. So $\gamma$ has only the values $i$ and $-i$, and it is constant by continuity.

*All these points.* A point of $B$ is the mean of the constant loop. A point $g$ of the open half disc is in the interior of the convex hull of $B$. So the loop of part 1 surrounds $g$. Step 3 of the proof of @lem:hpri-loop changes the speed so that the mean is $g$. It uses only that the loop surrounds $g$, and not that the set is open.
:::

::: solution exr:hpri-eight-disc
1. Since $c'(s) = df_{e^{2\pi i s}}(2\pi i e^{2\pi i s})$ and $df$ is injective, $c$ is regular. For $0 \leq r \leq 1$ consider the loops $s \mapsto df_{re^{2\pi i s}}(i e^{2\pi i s})$. They have no zero and depend continuously on $r$. So the degree of $c'/|c'|$ is the degree of $s \mapsto df_{\mathbf{0}}(i e^{2\pi i s})$. The group of the matrices with positive determinant is connected. So this loop can be moved to $ie^{2\pi i s}$ if $\det df_{\mathbf{0}} > 0$, and to its mirror image if $\det df_{\mathbf{0}} < 0$. The degree is $1$ or $-1$. The figure eight has $0$.

2. The set $f^{-1}(p)$ is a closed subset of the compact disc, and its points are isolated, since $f$ is a local diffeomorphism. So it is finite, and it does not meet the boundary. Let $\overline{D_1}, \dots, \overline{D_r}$ be small disjoint closed discs around its points. Let $\eta$ be the angle form around $p$, so that the winding number of a loop is $\frac{1}{2\pi}$ times the integral of $\eta$. It is closed. By Stokes's theorem (@thm:stk-stokes) for $f^*\eta$ on $\overline{D} \setminus \bigcup D_i$, the winding number of $c$ is the sum of the winding numbers of the loops $f(x_i + \varrho e^{2\pi i s})$, where $x_i$ is the centre and $\varrho$ the radius of $D_i$. For small $\varrho$ the vector $\bigl( f(x_i + \varrho e^{2\pi i s}) - p \bigr)/\varrho$ is near $df_{x_i}(e^{2\pi i s})$. So this winding number is the sign of $\det df_{x_i}$. The disc is connected, so the sign is the same for all points of $\overline{D}$.

3. We have $c'(\theta) = (-\sin\theta, 3\cos 3\theta)$. If $\sin\theta = 0$, then $\cos 3\theta = \pm 1$, so $c$ is regular. The tangent points in the direction $(0, 1)$ only at $\theta = 0$, and there $-\sin\theta$ changes from positive to negative. So the direction moves through $(0, 1)$ from right to left, in the positive sense, once in a period. So the degree is $1$.

For the winding number around $p = (p_1, 0)$ we count how $c$ crosses the ray to the right of $p$, upward with $+1$ and downward with $-1$. The curve meets the first axis at $\theta = 0$, upward, at $x = 1$, and at $\theta = \pm\pi/3$, downward, at $x = \frac{1}{2}$. The other crossings have $x < 0$. So the winding number is $1$ for $p_1 = \frac{3}{4}$ and $1 - 2 = -1$ for $p_1 = 0$. The signs are different. By part 2 no immersed disc has this boundary.
:::

::: solution exr:hpri-rank-ample
1. Let $S = W_1 \cup \dots \cup W_l$ and let $w_0, w_1 \notin S$. If the segment from $w_0$ to $z$ meets $W_i$, then $z$ lies in the affine subspace that is spanned by $w_0$ and $W_i$. Its codimension is at least $1$. The same is true for $w_1$. Finitely many proper affine subspaces do not fill $\mathbb{R}^n$. So there is a $z$ for which both segments avoid $S$, and $\mathbb{R}^n \setminus S$ is connected.

Let $w \in S$. Choose a unit vector $e$ that is parallel to none of the $W_i$ that contain $w$. For small $\mu > 0$ the points $w \pm \mu e$ are not in these $W_i$. They are not in the other $W_i$ either, since these are closed and do not contain $w$. So $w$ is the middle of two points outside $S$.

2. We have $\operatorname{rank} L \geq r$ exactly if some $r \times r$ minor is not $0$. So the relation is open. Let $\varrho$ be the rank of $L|_H$. The rank of $L'$ is $\varrho$ if $w \in L(H)$, and $\varrho + 1$ otherwise. So the slice is all of $T_yN$ for $\varrho \geq r$, it is empty for $\varrho < r - 1$, and for $\varrho = r - 1$ it is $T_yN \setminus L(H)$. The last case occurs, since $r - 1 \leq m - 1$. Here $L(H)$ has the codimension $n - r + 1$. For $r < n$ this is at least $2$, and part 1 shows that the relation is ample. For $r = n$ it is $1$, the slice consists of two open half spaces, and the relation is not ample.

For $r = m < n$ this is @prop:hpri-immersions-ample again. For $r = n$ it is the relation of submersions.
:::

::: solution exr:hpri-genus-two
1. The surface $\Sigma$ is the connected sum of two tori $T_1$ and $T_2$ (@def:cw-connected-sum). So it consists of $T_1 \setminus D_1$, $T_2 \setminus D_2$ and a tube $S^1 \times [-1, 1]$ that joins the two boundary circles. For $D_i$ we take the open disc of radius $0.45$ around the point $(\frac{1}{2}, \frac{1}{2})$.

*Make the hole larger.* As in @ex:hpri-torus-point, $\Sigma \setminus \{q\}$ is diffeomorphic to $\Sigma \setminus \overline{E}$ for a closed disc $\overline{E}$ around $q$. We may move $q$ into the tube. Let $J \subset S^1$ be an open arc, short, and let $\overline{E}$ be a disc that contains $(S^1 \setminus J) \times [-1, 1]$ and reaches a little into both tori. Then $\Sigma \setminus \overline{E}$ lies in the union of $T_1 \setminus D_1$, $T_2 \setminus D_2$ and the band $J \times [-1, 1]$.

*The immersion.* The compact set $T \setminus D_i$ lies in the open set $W$ of the example. So $g$ is an immersion in a neighbourhood of it. Use $g$ for the first torus, and $g$ followed by a long translation to the right for the second one. If $J$ is short, $g$ is injective near the arc $J$ of the circle $\partial D_i$. Choose a path in the plane that leaves the image of the first arc on the side of $D_1$, orthogonally, and arrives at the image of the second arc from the side of $D_2$, orthogonally. A thin strip around this path is an immersion of the band. It may cross the other parts of the picture. The surface is oriented and all pieces keep the orientation, so the strip fits at both ends without a twist. After a smoothing near the two arcs we have an immersion of $\Sigma \setminus \overline{E}$.

2. Let $f$ be an immersion of a surface $B$ in the plane. Call a basis $(u, v)$ of $T_xB$ positive if $\det(df_x(u), df_x(v)) > 0$. This is an orientation of $B$. The Möbius band has no orientation (@prop:stk-mobius). So it has no immersion in the plane.

The same argument works for a formal immersion $(f, A)$, with $A_x$ in place of $df_x$. So @thm:hpri-open-manifolds is not contradicted: the Möbius band is open, but there is no formal immersion.
:::

::: solution exr:hpri-loop-plane
1. The set $\operatorname{conv} \Omega$ is open, since $\Omega$ is open. So it contains a small square with the centre $g$. Each corner is a convex combination of finitely many points of $\Omega$. Let $q_1, \dots, q_r$ be all these points. Then $g$ is in the interior of their convex hull. Since $\Omega$ is open and connected, there is a closed polygon $\kappa \colon [0, 1] \to \Omega$ from $b$ through $q_1, \dots, q_r$ and back to $b$. Let $z = \int_0^1 \kappa$ be its mean. The loop runs along $\kappa$ with the time multiplied by $\varepsilon$, and it stops at $q_i$ for the time $\tau_i$. The whole time is $\varepsilon + \sum \tau_i = 1$, and the mean is
$$ \varepsilon z + \sum_{i=1}^r \tau_i q_i . $$

2. Put $g_\varepsilon = (g - \varepsilon z)/(1 - \varepsilon)$. For $\varepsilon \to 0$ this tends to $g$. So for small $\varepsilon > 0$ it lies in the convex hull of the $q_i$, and $g_\varepsilon = \sum \lambda_i q_i$ with $\lambda_i \geq 0$ and $\sum \lambda_i = 1$. Take $\tau_i = (1 - \varepsilon)\lambda_i$. Then $\varepsilon + \sum \tau_i = 1$, and the mean is $\varepsilon z + (1 - \varepsilon) g_\varepsilon = g$.

3. Make $\kappa$ smooth before the times are chosen: run along each edge with the step $h$ of @eq:pou-step. Then $\kappa$ is constant near each corner, near the $q_i$ and near its ends. A stop at $q_i$ and the periodic extension keep the loop smooth. The points stay the same. The mean $z$ may be another one, and parts 1 and 2 work with it.

4. The polygon needs that $\Omega$ is connected and open: a connected open set is connected by polygons. That $g$ is in the *interior* of the hull of finitely many points needs that $\Omega$ is open. In @exr:hpri-half-circle the set is not open, and the points $si$ with $|s| < 1$ of its hull are not means.
:::

::: solution exr:hpri-torus-curves
1. A formal immersion is a pair $(f, \alpha)$ of maps $f \colon S^1 \to T$ and $\alpha \colon S^1 \to \mathbb{R}^2 \setminus \{\mathbf{0}\}$, and the two can be moved independently. Lift $f$ to $\tilde{f} \colon \mathbb{R} \to \mathbb{R}^2$ with $\tilde{f}(s + 1) = \tilde{f}(s) + (a, b)$, where $(a, b) \in \mathbb{Z}^2$. This vector does not depend on the lift, and it is constant during a homotopy, since it is an integer vector that depends continuously on the time. If two maps have the same vector, the segments between their lifts give a homotopy. For $\alpha$ the degree $k$ of $\alpha/|\alpha|$ is the only invariant (@prop:fgrp-circle-classes). So the classes correspond to the triples $(a, b, k)$.

2. Since $1 < 2$, @thm:hpri-smale-hirsch applies. The classes of immersions correspond to the triples $(a, b, k)$ too, and each triple occurs.

3. For $k \neq 0$ and $R > |(a, b)|$ the curve
$$ c(s) = s \, (a, b) + \frac{R}{2\pi i k} \, e^{2\pi i k s} \quad \text{has the derivative} \quad c'(s) = (a, b) + R e^{2\pi i k s} . $$
The derivative has no zero, and its degree is $k$. So $c$ belongs to $(a, b, k)$, also for $(a, b) = (0, 0)$. For $k = 0$ and $(a, b) \neq (0, 0)$ take $c(s) = s(a, b)$ with a constant derivative. The triple $(0, 0, 0)$ belongs to a small figure eight.

The line $c(s) = (s, 0)$ and the curve of the class $(1, 0, 1)$ are homotopic as loops, but not regularly homotopic. The second one looks like the line with one small loop.
:::

::: solution exr:hpri-diffeo-turning
We have $\psi(tx) - \psi(\mathbf{0}) = \int_0^1 \frac{d}{d\tau} \psi(\tau t x) \, d\tau = t \int_0^1 d\psi_{\tau t x}(x) \, d\tau$. So $\psi_t(x) = \int_0^1 d\psi_{\tau t x}(x) \, d\tau$ for $t \neq 0$. The right side is smooth in $(t, x)$ for all $t$, and $\psi_0 = d\psi_{\mathbf{0}}$. For $t \neq 0$ the map $\psi_t$ is a diffeomorphism, and $\psi_0$ is an invertible linear map. So $\psi_t \circ c$, $0 \leq t \leq 1$, is a regular homotopy from $d\psi_{\mathbf{0}} \circ c$ to $\psi \circ c - \psi(\mathbf{0})$. A translation does not change the derivative. So $\operatorname{tn}(\psi \circ c) = \operatorname{tn}(d\psi_{\mathbf{0}} \circ c)$ by @prop:hpri-turning.

If $\det d\psi_{\mathbf{0}} > 0$, there is a smooth path of invertible matrices from $d\psi_{\mathbf{0}}$ to $I$, and it gives a regular homotopy from $d\psi_{\mathbf{0}} \circ c$ to $c$. If the determinant is negative, there is such a path to the reflection $(x, y) \mapsto (x, -y)$. The mirror image of $c$ has the turning number $-\operatorname{tn}(c)$. The sign of $\det d\psi$ is the same at all points, since the plane is connected.
:::

::: solution exr:hpri-frames
1. In the proof of @prop:hpri-explicit the map $C$ is injective for $p = 1$, and $E$ is injective on a set that contains the values of $C \circ G_{t,1}$. So for points that are not poles, $F_{t,1}$ takes the same value at some points exactly if $G_{t,1}$ does. The two poles both go to $\mathbf{0}$. No other point goes there: $E(w, z) = \mathbf{0}$ needs $w = 0$ and $z = -1/a$, and this violates $1 + 2az > 0$. So $\mathbf{0}$ is the image of two points only. The maps $F_{-t,1}$ and $F_{t,1}$ differ by a diffeomorphism of the sphere and a rotation of space, so they have equally many triple points.

2. For $t = 0$ we have $w = i(hu + \overline{u})$, and this is $0$ exactly if $h = -\overline{u}^2$. The right side must be real, so $\overline{u}^2 = 1$ and $h = -1$, or $\overline{u}^2 = -1$ and $h = 1$. This gives the four points $(h, \varphi) = (-1, 0), (-1, \pi), (1, \frac{\pi}{2}), (1, -\frac{\pi}{2})$. In each case $\sin 2\varphi = 0$, so $z = 0$. Four sheets meet at the origin.

3. The program is `TriplePoints` in `examples/G9/immersions/triple.go`. The unknowns are three points of the cylinder, so six numbers, and the equations $G(h_1, \varphi_1) = G(h_2, \varphi_2) = G(h_3, \varphi_3)$ are six too. The method starts at a grid of triples and drops the solutions where two of the points are equal. It finds

- one point for $t = 0$, the quadruple point of part 2;
- four triple points for each $t = 0.015 \, i$ with $i \leq 37$, so for $t \leq 0.555$;
- no triple point for $i \geq 38$, so for $t \geq 0.570$.

Bednorz and Bednorz compute the time at which the triple points meet in pairs and disappear: $t = (\sqrt{17} - 3)/2 \approx 0.5616$ [@bednorz2019]. It lies between $0.555$ and $0.570$.

For small $t$ the quadruple point splits into four triple points: each of them belongs to three of the four sheets.

The program does not prove the counts. A solution can be missed if no starting point leads to it. Also a small remainder in floating point does not prove that an exact solution is near. An interval version of Newton's method would prove the solutions that are found. For the claim that there are no others one needs a test of all boxes, as in @alg:hpri-crease-test.

That a quadruple point occurs is no accident. A theorem of Banchoff and Max says that each eversion of the sphere has a quadruple point. Hughes gave another proof [@hughes1985].
:::

::: solution exr:hpri-lean-loop
Take a circle around the point $(g_1, g_2)$ with the radius $R = 1 + |g_1| + |g_2|$, at the constant height $g_3$. Its mean is $g$, since the means of cosine and sine over a period are $0$. The axis is a point inside the circle, because $g_1^2 + g_2^2 < R^2$.

```lean
import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv

open Real

example (g : ℝ × ℝ × ℝ) : ∃ γ : ℝ → ℝ × ℝ × ℝ,
    ContDiff ℝ ⊤ γ ∧ (∀ s, γ (s + 1) = γ s) ∧
    (∀ s, (γ s).1 ≠ 0 ∨ (γ s).2.1 ≠ 0) ∧
    ∫ s in (0 : ℝ)..1, (γ s).1 = g.1 ∧
    ∫ s in (0 : ℝ)..1, (γ s).2.1 = g.2.1 ∧
    ∫ s in (0 : ℝ)..1, (γ s).2.2 = g.2.2 := by
  obtain ⟨a, b, c⟩ := g
  set R := 1 + |a| + |b| with hR
  have hcos : ∫ s in (0 : ℝ)..1, cos (2 * π * s) = 0 := by
    rw [intervalIntegral.integral_comp_mul_left cos (by positivity : 2 * π ≠ 0)]
    simp [sin_two_pi]
  have hsin : ∫ s in (0 : ℝ)..1, sin (2 * π * s) = 0 := by
    rw [intervalIntegral.integral_comp_mul_left sin (by positivity : 2 * π ≠ 0)]
    simp [cos_two_pi]
  refine ⟨fun s => (a + R * cos (2 * π * s), b + R * sin (2 * π * s), c),
    by fun_prop, fun s => ?_, fun s => ?_, ?_, ?_, by simp⟩
  · have h : 2 * π * (s + 1) = 2 * π * s + 2 * π := by ring
    simp only [h, cos_add_two_pi, sin_add_two_pi]
  · by_contra! h
    have h1 : R * cos (2 * π * s) = -a := by linarith [h.1]
    have h2 : R * sin (2 * π * s) = -b := by linarith [h.2]
    have h3 : R ^ 2 = a ^ 2 + b ^ 2 := by
      calc R ^ 2 = (R * cos (2 * π * s)) ^ 2 + (R * sin (2 * π * s)) ^ 2 := by
            linear_combination -R ^ 2 * sin_sq_add_cos_sq (2 * π * s)
        _ = a ^ 2 + b ^ 2 := by rw [h1, h2]; ring
    nlinarith [abs_nonneg a, abs_nonneg b, sq_abs a, sq_abs b,
      mul_nonneg (abs_nonneg a) (abs_nonneg b)]
  · rw [intervalIntegral.integral_add (by simp) (by
      apply Continuous.intervalIntegrable; fun_prop)]
    simp [hcos]
  · rw [intervalIntegral.integral_add (by simp) (by
      apply Continuous.intervalIntegrable; fun_prop)]
    simp [hsin]
```
:::

::: solution exr:hpri-space-classes
1. This is the case $N = \mathbb{R}^n$ of part 2: any two loops in $\mathbb{R}^n$ are homotopic.

2. With a trivialization of $TN$ a formal immersion of $S^1$ in $N$ is a pair of maps $f \colon S^1 \to N$ and $\alpha \colon S^1 \to \mathbb{R}^n \setminus \{\mathbf{0}\}$. The second space is homotopy equivalent to $S^{n-1}$, and $n - 1 \geq 2$. So it is connected and simply connected (@prop:fgrp-sphere), and all maps $\alpha$ are homotopic. So two formal immersions are homotopic exactly if their maps $f$ are homotopic, where the base point may move. By @thm:hpri-smale-hirsch, which applies since $1 < n$, the same is true for regular homotopy of immersions.

A loop in $N$ is homotopic to a smooth one $f$ (@cor:trnv-smooth-homotopy). With a constant $\alpha \neq \mathbf{0}$ it is a formal immersion. Part 1 of the theorem joins it to an immersion, and the base maps are a homotopy of loops.

3. The groups $S^3$ and $SO(3)$ are parallelizable (@prop:lgp-orientable), and so is $S^1 \times \mathbb{R}^2$.

- In $S^3$ all loops are homotopic, so there is one class.
- The group $\pi_1(SO(3))$ has two elements. It is abelian, so a base point that moves does not matter, and there are two classes.
- In $S^1 \times \mathbb{R}^2$ the loops are classified by the degree of their first component. So there is one class for each integer.
:::

::: solution exr:hpri-sphere-two-classes
By @ex:hpri-sphere-curves regularly homotopic curves have the same sign. We show the converse.

1. Since $1/z = \overline{z}/|z|^2$, we get
$$ \psi(1/z) = \frac{\bigl( 2\overline{z}/|z|^2, \ 1/|z|^2 - 1 \bigr)}{1/|z|^2 + 1} = \frac{\bigl( 2\overline{z}, \ 1 - |z|^2 \bigr)}{1 + |z|^2} . $$
So $\psi(1/z)$ comes from $\psi(z) = (x, y, z')$ by the map $(x, y, z') \mapsto (x, -y, -z')$. This is the rotation by the angle $\pi$ around the first axis. The rotations by $\pi t$ with $0 \leq t \leq 1$ move $\psi \circ c$ to $\psi \circ (1/c)$ through regular curves on the sphere.

2. The derivative of $1/c$ is $-c'/c^2$. So it has no zero, and the degree of its direction is the degree of $c'$ minus twice the degree of $c$. The factor $-1$ has the degree $0$.

3. Choose $\mu$ with $1/|k| < \mu < 1$ and put $c(s) = e^{2\pi i s} + \mu e^{2\pi i k s}$. The first term is larger in absolute value, so the winding number around $0$ is $1$. In the derivative $2\pi i (e^{2\pi i s} + \mu k e^{2\pi i k s})$ the second term is larger, so the turning number is $k$. For the winding number $-1$ take $e^{-2\pi i s} + \mu e^{2\pi i k s}$ in the same way.

4. Let $c$ be a regular closed curve on $S^2$. All points of $S^1$ are critical, so by @thm:pou-sard there is a point outside the image. A rotation of the sphere brings it to the north pole, and the rotations on the way give a regular homotopy. So a curve that passes through the north pole is moved away from it first, and each curve is regularly homotopic to $\psi \circ c$ with a curve $c$ in the plane. By @thm:hpri-whitney-graustein its class on the sphere depends only on $k = \operatorname{tn}(c)$. Write $[k]$ for this class.

Parts 1 to 3 give $[k] = [k - 2]$ and $[k] = [k + 2]$ for $|k| \geq 2$. The circle $e^{2\pi i s}$ has $k = 1$ and $w = 1$, so $[1] = [-1]$. So for even $k$ we go in steps of $2$ to $[0]$, and for odd $k$ to $[1]$. The sign is $\varepsilon = (-1)^k$. So two curves with the same sign are in the same class, and there are exactly two classes.
:::

::: solution exr:hpri-twice-dimension
1. @cor:trnv-generic, since $2m \geq 2m$. The immersions are near $f$ in every distance $d_q$, so with all derivatives up to the order $q$. The proof there uses transversality to the sets of jets of small rank.

2. By @thm:msrd-whitney we may take $M \subseteq \mathbb{R}^K$. Let $UM$ be the set of the unit tangent vectors of $M$. It is a manifold of dimension $2m - 1$, a level set of the function $|v|^2$ on $TM$. Let $\mathcal{L}$ be the space of the linear maps $B \colon \mathbb{R}^K \to \mathbb{R}^{2m}$, and let $\Phi(v, B) = Bv$ on $UM \times \mathcal{L}$. Since $v \neq \mathbf{0}$, each vector of $\mathbb{R}^{2m}$ has the form $B'v$. So $\Phi$ is a submersion. By @thm:trnv-parametric the map $v \mapsto Bv$ is transverse to $\{\mathbf{0}\}$ for almost all $B$. Since $\dim UM < 2m$, this map has no zero. So the restriction $g_0$ of $B$ to $M$ is an immersion.

3. The target is $\mathbb{R}^{2m}$, so all its tangent spaces are the same. So $(f, dg_0)$ is a formal immersion with the base map $f$. Since $m < 2m$, the relation of immersions is open and ample. @thm:hpri-ample with a point for $P$ and $C = \varnothing$ gives a homotopy from $(f, dg_0)$ to a holonomic pair $(g, dg)$ with $|g - f| < \delta$.

4. The pair $(f, e^{2\pi i k s})$ is a formal immersion of $S^1$ in $\mathbb{C}$. As in part 3 there is a regular closed curve $c$ with $|c - f| < \varepsilon$, and $(c, c')$ is homotopic to $(f, e^{2\pi i k s})$. So the degree of $c'/|c'|$ is $k$.

In part 1 the derivatives are near too. If $f$ is regular and $d_1(f, g)$ is small, then $g$ has the same turning number. In the present part only the values are near. The curve $c$ follows $f$ with many small waves or loops, and $c'$ is far from $f'$.
:::

::: solution exr:hpri-corrugation-constant
1. Let $\beta(s) = \gamma_q(s) - \partial_jf(q)$. Its integral over $[0, 1]$ is $\mathbf{0}$. So for $0 \leq u \leq 1$ we have $\Gamma(q, u) = \int_0^u \beta = -\int_u^1 \beta$, and
$$ 2 |\Gamma(q, u)| \leq \int_0^u |\beta| + \int_u^1 |\beta| = \int_0^1 |\beta| . $$
Since $\Gamma$ has period $1$ in $u$, this holds for all $u$.

2. By the inequality of Cauchy and Schwarz and since $\partial_jf$ is the mean of $\gamma_q$,
$$ \Bigl( \int_0^1 |\beta| \Bigr)^2 \leq \int_0^1 |\beta|^2 = \int_0^1 |\gamma_q|^2 - |\partial_jf(q)|^2 \leq \ell^2 - |\partial_jf(q)|^2 . $$
Now $|f_N - f| = |\Gamma(q, Nx_j)|/N$ and part 1 give the claim.

3. Let $f = 0$ on $\mathbb{R}$. For small $\mu > 0$ let $\gamma$ be a smooth loop with values in $[-1, 1]$ that is odd, at least $0$ on $[0, \frac{1}{2}]$ and equal to $1$ on $[\mu, \frac{1}{2} - \mu]$. Its mean is $0$, and $\ell = 1$. So the bound is $1/2N$. At $x = 1/2N$ we have $f_N(x) = \frac{1}{N} \int_0^{1/2} \gamma \geq \frac{1}{N}(\frac{1}{2} - 2\mu)$. For $\mu \to 0$ this comes as near to the bound as we like.

4. Here $|c'| = 2\pi$ and $\ell = 6\pi$. So $\frac{1}{2}\sqrt{36\pi^2 - 4\pi^2} = 2\sqrt{2}\,\pi \approx 8.886$, and $|c_N - c| \leq 8.886/N$. The table has about $3.7/N$. The bound is true for all loops with these values, and the special loops of the example are better: they pass through their mean direction twice in each period. The distance is certainly at most $0.01$ for $N \geq 889$.
:::

::: solution exr:hpri-stable-range
Let $\mathcal{L}$ be the space of the linear maps $B \colon \mathbb{R}^K \to \mathbb{R}^n$ and let $UM$ be the manifold of the unit tangent vectors, of dimension $2m - 1$. On $UM \times (0, 1) \times \mathcal{L}$ let
$$ \Phi(v, t, B) = d(f_t)(v) = (1 - t) \, df_0(v) + t \, df_1(v) + t(1 - t) \, Bv . $$
The derivative in the direction $B' \in \mathcal{L}$ is $t(1 - t)B'v$. Since $v \neq \mathbf{0}$ and $t(1 - t) \neq 0$, these vectors fill $\mathbb{R}^n$. So $\Phi$ is a submersion. By @thm:trnv-parametric the map $\Phi(\cdot, \cdot, B)$ is transverse to $\{\mathbf{0}\}$ for almost all $B$. Its domain has the dimension $2m < n$. So it has no zero. For such a $B$ all $f_t$ with $0 < t < 1$ are immersions, and $f_0$, $f_1$ are immersions by assumption. The family is smooth in $(x, t)$. So it is a regular homotopy.

For $m = 1$ and $2m = 2$ the statement is false: two closed curves in the plane with different turning numbers are not regularly homotopic. The proof fails since a map from a manifold of dimension $2$ to $\mathbb{R}^2$ can have zeros that survive each small change.
:::

::: solution exr:hpri-boy
1. A tangent vector of $\mathbb{RP}^2$ at the point $\{x, -x\}$ is a pair $\{(x, v), (-x, -v)\}$, since the map $x \mapsto -x$ has the differential $v \mapsto -v$. We have $A_{-x}(-v) = (-x) \times (-v) = A_x(v)$. So $A$ is well defined on the tangent bundle of $\mathbb{RP}^2$. It is smooth, and it is injective, since $|x \times v| = |v|$ for $v$ orthogonal to $x$. Together with the constant map $\mathbf{0}$ it is a formal immersion of $\mathbb{RP}^2$ in $\mathbb{R}^3$. Since $2 < 3$, part 1 of @thm:hpri-smale-hirsch gives an immersion $b$. Boy found one by hand, long before this theorem, and the surface has a name after him.

2. Let $\alpha(x) = -x$. This is a diffeomorphism of $S^2$, so $H_t \circ \alpha$ is an immersion for each $t$. We have $g \circ \alpha = g$. Go from $\iota$ to $g$ along $H_t$, and then from $g = g \circ \alpha$ to $\iota \circ \alpha = -\iota$ along $H_{1-t} \circ \alpha$. With the step $h$ the two parts fit together smoothly. So the second half shows the first half backwards, with the opposite points of the sphere exchanged. The homotopy $H$ exists by @cor:hpri-smale-sphere. Francis and Morin describe one that can be drawn, found by Shapiro [@francismorin1980].

3. Let $(u, v)$ be a positive basis of $T_xS^2$. Then $\det(-x, -v, -u) = \det(x, u, v) > 0$, so $(-v, -u)$ is a positive basis of $T_{-x}S^2$. From $g \circ \alpha = g$ we get $dg_{-x}(-v) = dg_x(v)$ and $dg_{-x}(-u) = dg_x(u)$. So $\nu(-x)$ has the direction of $dg_x(v) \times dg_x(u)$, and $\nu(-x) = -\nu(x)$. So $g_\varepsilon(-x) = g(x) - \varepsilon\nu(x) = g_{-\varepsilon}(x)$. For $\varepsilon = 0$ the map $g_\varepsilon$ is an immersion, $S^2$ is compact, and the rank condition is open. So $g_\varepsilon$ is an immersion for small $|\varepsilon|$.

For small $\varepsilon > 0$ the surface $g_\varepsilon(S^2)$ covers the surface of Boy with two sheets, one on each side at the distance $\varepsilon$. When $\varepsilon$ goes through $0$, the sheets come together, pass through each other and exchange their places. The set $g_{-\varepsilon}(S^2)$ is equal to $g_\varepsilon(S^2)$, but the red side and the blue side have changed their roles.

4. The middle of @prop:hpri-explicit satisfies $F_{0,1}(\zeta, s) = R \bigl( F_{0,1}(i\zeta, -s) \bigr)$. In both cases a diffeomorphism of the sphere that reverses the orientation belongs to a motion of space: here $(\zeta, s) \mapsto (i\zeta, -s)$ and the quarter turn $R$, there $\alpha$ and the identity. In both cases the second half of the eversion is the first half backwards, composed with these two maps. In part 2 each point of the middle surface is covered twice. In @prop:hpri-explicit this is not so: the map $F_{0,1}$ is injective outside a set of curves.
:::
