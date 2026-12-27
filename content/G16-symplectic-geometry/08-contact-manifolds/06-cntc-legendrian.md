---
title: Legendrian curves
---

No surface is tangent to the planes of a contact structure in dimension $3$, but many curves are. The path of a skate in its space of positions is one. How large can a submanifold be if it is tangent to $\xi$? And what do the closed curves of this kind know about $\xi$?

::: definition def:cntc-legendrian (Legendrian submanifold) {lean="none: Mathlib has no contact manifolds"}
Let $\xi = \ker\alpha$ be a contact structure on a manifold $N$ of dimension $2n + 1$. A **Legendrian submanifold** is a submanifold $L$ of dimension $n$ with $T_xL \subset \xi_x$ for all $x \in L$.
:::

The dimension $n$ is the largest one possible. If $L$ is tangent to $\xi$, then $\alpha|_L = 0$, so $d\alpha|_L = 0$. So $T_xL$ is an isotropic subspace of the symplectic space $(\xi_x, d\alpha)$, which has the dimension $2n$. In the case $\dim L = n$ it is Lagrangian. The definition depends only on $\xi$. For a function $f$ on $Q$, the points $(x, df_x, f(x))$ form a Legendrian submanifold of $J^1Q$ with the form $dz - \lambda$, because $\lambda$ pulls back to $df$.

## The neighborhood of a Legendrian submanifold

Near a point all contact structures look the same. The next theorem says this along a whole Legendrian submanifold.

::: theorem thm:cntc-legendrian-neighborhood (Neighborhood of a Legendrian submanifold) {lean="none: Mathlib has no contact manifolds and no tubular neighborhood theorem"}
Let $L$ be a closed Legendrian submanifold of $N$, and let $\alpha$ be a contact form with $\xi = \ker\alpha$. There is a diffeomorphism $\Phi$ from a neighborhood of $L \times \{0\} \times \{0\}$ in $J^1L = T^*L \times \mathbb{R}$ onto a neighborhood of $L$ in $N$ with
$$ \Phi^*\alpha = dz - \lambda , \qquad \Phi(x, 0, 0) = x \quad (x \in L) . $$ {#eq:cntc-legendrian-neighborhood}
:::

::: proof
We build a hypersurface that contains $L$, apply Weinstein's theorem in it, and use the Reeb flow for the last direction.

*Step 1: the hypersurface.* For $x \in L$ let $N_x$ be the orthogonal complement of $T_xL$ in $\xi_x$, for some Riemannian metric. The spaces $N_x \oplus \mathbb{R}R(x)$ form a complement of $TL$. By @thm:darb-tubular the exponential map takes small vectors of this complement diffeomorphically onto a neighborhood of $L$. Let $\Sigma$ be the image of the small vectors in the spaces $N_x$. This is a submanifold of dimension $2n$ that contains $L$, and $T_x\Sigma = \xi_x$ for $x \in L$.

*Step 2: Weinstein's theorem.* Let $\beta = \alpha|_\Sigma$. The form $d\beta$ is nondegenerate at the points of $L$, so it is symplectic on $\Sigma$ if we take $\Sigma$ small. By the remark after the definition, $L$ is Lagrangian in $(\Sigma, d\beta)$. So @thm:lagr-weinstein gives a diffeomorphism $\chi$ from a neighborhood $V$ of the zero section in $T^*L$ onto a neighborhood of $L$ in $\Sigma$, with $\chi^*d\beta = -d\lambda$ and $\chi(x, 0) = x$. We can take $V$ such that it contains with $(x, p)$ all points $(x, tp)$, $0 \le t \le 1$.

*Step 3: the last coordinate.* The form $\chi^*\beta + \lambda$ on $V$ is closed. Its restriction to the zero section is $\alpha|_L = 0$. By @lem:darb-relative-poincare, with the maps $(x, p) \mapsto (x, h(t)p)$ for the smooth step $h$ of @lem:pou-step, there is a function $f$ on $V$ with $df = \chi^*\beta + \lambda$ and $f(x, 0) = 0$. Let $\varphi_s$ be the flow of $R$, and put
$$ \Phi(x, p, z) = \varphi_{z - f(x, p)}\big(\chi(x, p)\big) . $$
It is defined near $z = 0$, $p = 0$. The flow of $R$ keeps $\alpha$, and $\alpha(R) = 1$. So $(s, x, p) \mapsto \varphi_s(\chi(x, p))$ pulls $\alpha$ back to $ds + \chi^*\beta$. With $s = z - f$ this becomes $dz - df + \chi^*\beta = dz - \lambda$.

*Step 4: a diffeomorphism.* The map $\Phi$ pulls the volume form $\alpha \wedge (d\alpha)^n$ back to a form without zeros. So its derivative is an isomorphism at each point. As $\Phi(x, 0, 0) = x$ and $L$ is compact, $\Phi$ is injective near $L \times \{0\} \times \{0\}$, by the argument in part 3 of @prop:cntc-contact-type.
:::

So a closed Legendrian submanifold has no invariants near itself, except for its own shape as a manifold. For a closed Legendrian curve the model is $J^1S^1$, and everything interesting is about how the curve lies in $N$.

## Fronts

Now let $N = \mathbb{R}^3$ with $\alpha_0 = dz - p \, dq$. A curve $(q, p, z)$ is Legendrian exactly if $z' = pq'$. The **front projection** is the map $(q, p, z) \mapsto (q, z)$, and the image of a Legendrian curve is its *front*. The coordinate that we drop comes back as a slope:
$$ p = \frac{dz}{dq} . $$ {#eq:cntc-front}
This has three consequences.

- A front has no vertical tangents, since $p$ is finite.
- Where $q' = 0$, also $z' = 0$, and then $p' \ne 0$ for a curve with a derivative that is never $0$. If $q'' \ne 0$ there, the front has a *cusp*. The model is $q = t^2$, $p = t$, $z = \frac23t^3$. The front turns back in $q$, and its two branches have a common tangent.
- The orientation of $\mathbb{R}^3$ is that of $\alpha_0 \wedge d\alpha_0 = dq \wedge dp \wedge dz$. If we draw $q$ to the right and $z$ upward, the direction to the reader is $-p$. So at a crossing the strand with the smaller slope is in front.

We draw only fronts with finitely many cusps, where $q'' \ne 0$, and with finitely many crossings, where two strands of different slopes meet away from the cusps. @fig:cntc-fronts shows four of them. A front without a gap at the crossings loses nothing: the slopes say which strand is in front. The curve in (a) is
$$ q = \cos t , \qquad p = \sin 2t , \qquad z = -\tfrac23\sin^3t . $$ {#eq:cntc-unknot}

::: figure fig:cntc-fronts {fig=g16-cntc-fronts width=1.0}
Four fronts, with $q$ to the right and $z$ upward. At a crossing the strand with the smaller slope is in front. (a) An unknot with two cusps. (b) An unknot with one more zigzag, so with four cusps. (c) A right trefoil with four cusps and three crossings. (d) A left trefoil with four cusps and four crossings.
:::

## Every knot has a Legendrian neighbor

A *knot* is the image of a smooth embedding $K \colon \mathbb{R}/\mathbb{Z} \to \mathbb{R}^3$. Two knots are *isotopic* if a smooth family of embeddings joins them. Can the condition $z' = pq'$ restrict the kind of a knot? No: zigzags give any height that we need.

::: proposition prop:cntc-legendrian-approximation (Legendrian approximation) {lean="none: Mathlib has no contact manifolds and no isotopies of knots"}
Let $K$ be a knot in $\mathbb{R}^3$ and $\delta > 0$. There is a Legendrian knot $L$, with a parametrization by $\mathbb{R}/\mathbb{Z}$, such that $|L(t) - K(t)| < \delta$ for all $t$. Moreover, $L$ and $K$ are joined by an isotopy of knots $K_\tau$ with $|K_\tau(t) - K(t)| < \delta$ for all $\tau$ and $t$.
:::

The curve $L$ follows the projection of $K$ to the plane of $q$ and $p$. Then the condition $z' = pq'$ determines its height, and this is wrong in general. Small loops in the plane of $q$ and $p$ repair the height. One turn of a loop has two points with $q' = 0$, so it is a zigzag of the front, as in @fig:cntc-zigzag.

::: proof
*Step 1: a good projection.* Let $c = (q, p)$ be the projection of $K$ along the $z$-axis. We may assume that $c' \ne 0$ everywhere, and that $c$ has finitely many double points, at which it crosses itself transversally. For this we look at the map $(s, t) \mapsto (K(t) - K(s))/|K(t) - K(s)|$ for $s \ne t$ and at the map $K'/|K'|$, both with values in $S^2$. By @thm:pou-sard there are directions $u$ as close to the $z$-axis as we like such that $u$ and $-u$ are regular values of both. A linear map $A$ near the identity takes $u$ to the $z$-axis. We replace $K$ by $AK$, and the maps $(1 - \tau)\,\mathrm{id} + \tau A$ give the isotopy. Since $c$ is injective near each parameter, the double points stay away from $s = t$, and there are finitely many. So there is a $g > 0$ with $|z(s) - z(t)| \ge g$ if $c(s) = c(t)$ and $s \ne t$.

We use this *gap* several times: if $\hat z$ is a function with $|\hat z - z| < g/2$, then $(c, \hat z)$ is a knot. The heights $(1 - \tau)z + \tau\hat z$ join it to $K$ by an isotopy.

*Step 2: the lift and its errors.* Choose points $s_0 < s_1 < \dots < s_m = s_0 + 1$ such that no $c(s_i)$ is a double point. Near each $s_i$ we replace $c$ by its linear Taylor polynomial, with a cut-off. The change of $c$ and of $c'$ is as small as we like. So $K$ stays a knot, isotopic to the old one, and the gap is still at least $g/2$. Now $c$ is a straight segment near each $s_i$. Let
$$ e_i = \int_{s_{i-1}}^{s_i}(z' - pq') \, ds . $$
Start at $s_0$ with the height $z(s_0)$ and follow the solution of $\hat z' = pq'$ along $c$. At $s_1$ this height differs from $z(s_1)$ by $-e_1$. If we can raise it there by $e_1$, and in the same way at each $s_i$ by $e_i$, the curve closes at $s_m$. The error between two points is at most $C\max(s_i - s_{i-1})$ with $C = 2\max|z' - pq'|$. We choose the points so close that it is smaller than $\delta/4$ and $g/8$.

*Step 3: loops.* Fix $i$ and suppose $e_i > 0$. The map $(q, p, z) \mapsto (q - q_0, \, p - p_0, \, z - z_0 - p_0(q - q_0))$ keeps $\alpha_0$, so we move the point to the origin. With $v = z - \frac12qp$ we get $\alpha_0 = dv + \frac12(q \, dp - p \, dq)$. This form does not change under rotations of the plane. So there are coordinates $(x, y)$ of the plane in which $c$ runs along the $x$-axis to the right, and on a Legendrian curve
$$ v' = \tfrac12(yx' - xy') . $$ {#eq:cntc-loop}
On the $x$-axis $v$ is constant. A closed loop changes $v$ by the area that it encloses, and a clockwise loop raises it.

We leave the axis near $0$, run $N$ times clockwise around a circle of radius $r$ that touches the axis at $0$, and go on along the axis. This curve is smooth except for jumps of its curvature between $0$ and $-1/r$. We replace the curvature by a smooth function of the arc length that is symmetric about the midpoint, that differs from the old one only near the jumps, and that has the same integral $-2\pi N$. The tangent at the midpoint is horizontal. So the reflection in the vertical line through the midpoint maps the new curve to itself, and the curve comes back to the axis with the direction of the axis. It is as close as we like to the old one, together with its unit tangent. So it raises $v$ by nearly $N\pi r^2$. A scaling with a factor near $1$ makes this exactly $e_i$, for $r = \sqrt{e_i/(N\pi)}$. If $N$ is large, $r$ is small. For $e_i < 0$ we run counterclockwise, and for $e_i = 0$ we do nothing.

*Step 4: embedded and isotopic.* Take $r$ so small that the disc $D_i$ of radius $3r$ around $c(s_i)$ meets $c$ only in one straight piece. Let $L$ be the Legendrian curve with all loops. We compare it with the curve $\hat K = (c, \hat z)$. Here $\hat z$ is the height of $L$ outside the discs, and in $D_i$ the coordinate $v$ goes monotonically to its new value. By step 2, and since the heights in the discs differ little, $|\hat z - z| < g/4$ for $N$ large. So $\hat K$ is a knot, isotopic to $K$.

In $D_i$ put $m = \pm v + \mu x$ with the sign of $e_i$ and $\mu = r/2$. On the straight pieces $m' = \mu$ per unit length. On the circle with the angle $\phi$ from the point $0$ we have $\pm v' = \frac12r^2(1 - \cos\phi)$ and $x' = r\cos\phi$. So
$$ \frac{dm}{d\phi} = \tfrac12r^2(1 - \cos\phi) + \tfrac12r^2\cos\phi = \tfrac12r^2 > 0 . $$
The smooth loop is close to the circles together with its tangent, so $m$ increases along it too. It also increases along $\hat K$. So we can use $m$ as the parameter on both strands in $D_i$. They have the same ends. We interpolate linearly in $(x, y, v)$ between points with the same $m$. Since $m$ is a linear function, each curve of the family has $m$ as its parameter, so it does not meet itself. It stays over the convex disc $D_i$, where there is no other strand. So $L$ is a knot, isotopic to $\hat K$. All points over $D_i$ stay close to $K(s_i)$, and with fine choices all distances are smaller than $\delta$.
:::

::: figure fig:cntc-zigzag {fig=g16-cntc-zigzag width=0.95}
Approximation by a front. (a) A piece of a curve, dashed, in the plane of $q$ and $z$, with $p = 0$ along it. The front has many zigzags, and all its slopes are small. (b) One turn of a clockwise loop in the plane of $q$ and $p$. It raises $z$ by the enclosed area. The points mark $q' = 0$, the cusps of the front.
:::

## Two numbers of a Legendrian knot

An isotopy through Legendrian knots is a stronger relation than an isotopy. Two integers show the difference. The first counts how the planes turn along the knot. It uses the *linking number* of two disjoint knots $K$ and $K'$ with orientations. This is the degree (@def:drc-degree) of the map
$$ \Gamma \colon \mathbb{R}/\mathbb{Z} \times \mathbb{R}/\mathbb{Z} \to S^2 , \qquad \Gamma(s, t) = \frac{K'(t) - K(s)}{|K'(t) - K(s)|} , $$ {#eq:cntc-linking}
and we write $\operatorname{lk}(K, K')$ for it. It does not change when the two knots move and stay disjoint.

::: lemma lem:cntc-linking (Counting crossings) {lean="none: Mathlib has no degree of a map between manifolds"}
Draw $K$ and $K'$ from the direction $u$, and suppose that $K$ and $K'$ cross each other transversally in the picture. Call a crossing *positive* if the shortest turn from the direction of the strand in front to that of the strand behind is counterclockwise, and *negative* otherwise. Then $\operatorname{lk}(K, K')$ is half the number of positive crossings of $K$ with $K'$ minus half the number of negative ones.
:::

::: proof
Let $u$ point to the reader. The points with $\Gamma = u$ are the crossings at which $K'$ is in front of $K$. At such a point $d\Gamma(\partial_s)$ and $d\Gamma(\partial_t)$ are positive multiples of $-\dot K$ and $\dot K'$, up to multiples of $u$. So $u$ is a regular value at this point, and the sign of the Jacobian is that of $\det(u, -\dot K, \dot K') = \det(\dot K', \dot K, u)$. This is the sign of the crossing. By @prop:drc-degree-count the degree is the sum of the signs of these crossings. The value $-u$ gives the crossings at which $K$ is in front of $K'$. There the sign is that of $\det(-u, -\dot K, \dot K') = \det(\dot K, \dot K', u)$, again the sign of the crossing. The degree is half of the two sums together.
:::

In a Legendrian front the strand in front has the smaller slope. So a crossing is positive if both strands run to the right or both run to the left, and negative otherwise. The *writhe* $w$ of a front of one knot is the number of its positive crossings minus the number of the negative ones. It does not depend on the orientation of the knot.

::: definition def:cntc-tb (Thurston-Bennequin number and rotation number) {lean="none: Mathlib has no linking numbers"}
Let $L$ be a Legendrian knot in $(\mathbb{R}^3, \alpha_0)$ with an orientation.

1. The **Thurston-Bennequin number** is $\operatorname{tb}(L) = \operatorname{lk}(L, L + \varepsilon\partial_z)$ for small $\varepsilon > 0$, where $L + \varepsilon\partial_z$ is $L$ moved by the Reeb flow for the time $\varepsilon$.
2. The *rotation number* $\operatorname{rot}(L)$ is the number of turns of the vector $(q', p')$ along $L$, counterclockwise as positive.
:::

For small $\varepsilon$ the two knots are disjoint, since $R$ is transversal to $L$ and $L$ is embedded and compact. So $\operatorname{tb}$ is well defined, and it stays the same under an isotopy through Legendrian knots. The other orientation of $L$ changes both strands of each crossing, and so it does not change $\operatorname{tb}$. The vector $(q', p')$ consists of the coordinates of $L'$ in the basis $\partial_q + p\partial_z$, $\partial_p$ of $\xi$, on which $d\alpha_0$ is $1$. It is never $0$, so $\operatorname{rot}$ is an integer with the same invariance. The other orientation changes its sign.

::: proposition prop:cntc-tb-front (The two numbers from a front) {lean="none: Mathlib has no linking numbers"}
Let the front of $L$ have the writhe $w$ and $k$ cusps. Let $k_-$ be the number of cusps that $L$ runs through downward, and $k_+$ the number of those that it runs through upward. Then
$$ \operatorname{tb}(L) = w - \frac{k}{2} , \qquad \operatorname{rot}(L) = \frac{k_- - k_+}{2} . $$ {#eq:cntc-tb-front}
:::

::: proof
*The first formula.* The front of $L + \varepsilon\partial_z$ is the front of $L$ moved up by $\varepsilon$. For small $\varepsilon$ the two fronts meet only near crossings and cusps. Near a crossing of strands $A$ and $B$ there are two crossings, one of $A$ with the moved $B$ and one of $B$ with the moved $A$. Both have the sign of the old one.

Near a cusp let $z_1 \ge z_2$ be the heights of the two branches as functions of $q$. The moved branch 2 meets branch 1 where $z_1 - z_2 = \varepsilon$. The derivative of $z_1 - z_2$ is the difference of the slopes $p$. It is not $0$, since $p$ is strictly monotone in the parameter near the cusp. So there is exactly one crossing, and it is transversal. One branch runs to the right and the other to the left, so the crossing is negative. By @lem:cntc-linking $\operatorname{tb}(L) = \frac12(2w - k)$.

*The second formula.* The vector $(q', p')$ crosses the vertical axis exactly at the cusps. One full turn has two such crossings, so $\operatorname{rot}$ is half of the counterclockwise crossings minus half of the clockwise ones. Take a cusp at which $q'$ changes from positive to negative. It is a cusp at the right end of its branches, and $(q', p')$ turns counterclockwise there exactly if $p' > 0$. Then $L$ leaves along the branch with the larger slope. To the left of the cusp this is the lower branch. So $L$ runs downward. For a cusp at the left end $q'$ changes from negative to positive, and counterclockwise means $p' < 0$. Then $L$ leaves along the branch with the smaller slope, and this is again the lower one.
:::

The figure gives the first values. In (a) there are two cusps and no crossing, one run down and one run up, so $\operatorname{tb} = -1$ and $\operatorname{rot} = 0$. In (b) there are four cusps, three in one direction. So $\operatorname{tb} = -2$ and $\operatorname{rot} = \pm1$, with the sign of the orientation. The knots (a) and (b) are isotopic, but not through Legendrian knots. In (c) all three crossings are positive, so $\operatorname{tb} = 3 - 2 = 1$ and $\operatorname{rot} = 0$. In (d) all four crossings are negative, so $\operatorname{tb} = -4 - 2 = -6$ and $\operatorname{rot} = \pm1$. The program in `examples/G16/contact` computes both numbers from a list of cusps and crossings.

A zigzag makes $\operatorname{tb}$ smaller. Can it be large? Each knot is the boundary of a compact connected oriented surface in $\mathbb{R}^3$. Its *genus* $g$ is the least possible number of handles of such a surface. **Bennequin's inequality**, which we state without proof [@bennequin1983; @etnyre2005], says that
$$ \operatorname{tb}(L) + |\operatorname{rot}(L)| \le 2g - 1 . $$ {#eq:cntc-bennequin}
For the unknot $g = 0$, so $\operatorname{tb} \le -1$, and the front (a) is the best one. A trefoil has the genus $1$, so $\operatorname{tb} \le 1$, and the front (c) is the best one for the right trefoil. For the left trefoil the inequality is not sharp. The greatest value is $-6$, as in (d), which we also state [@etnyre2005]. So the contact structure tells a knot from its mirror image.

::: check chk:cntc-legendrian
1. Verify that @eq:cntc-unknot is Legendrian, and find its cusps.
2. Why is there no closed Legendrian curve whose front has no cusps?
3. Put two zigzags into the front (a), without a crossing. Compute $\operatorname{tb}$. Which values can $\operatorname{rot}$ have?
:::
