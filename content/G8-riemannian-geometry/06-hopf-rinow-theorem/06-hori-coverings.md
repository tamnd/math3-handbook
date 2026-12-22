---
title: Local isometries and coverings
---

Let $F \colon M \to N$ be a local isometry between manifolds of the same dimension $n$. It maps geodesics to geodesics. Does it have to be onto, and does it have to be a covering map? The inclusion of the open unit disc in the plane shows that the answer is no in general. The trouble is that a geodesic of the disc stops while its image runs on. If $M$ is complete, this cannot happen.

::: theorem thm:hori-covering (Local isometries from complete manifolds)
Let $M$ be a complete Riemannian manifold that is not empty, let $N$ be a connected Riemannian manifold, and let $F \colon M \to N$ be a local isometry. Then $N$ is complete, and $F$ is a covering map from $M$ onto $N$.
:::

::: proof
*Lifts of geodesics.* Let $x \in M$, and let $\sigma$ be a geodesic of $N$ with $\sigma(0) = F(x)$. Let $v \in T_xM$ be the vector with $dF_x v = \sigma'(0)$. The geodesic $\gamma_v$ runs for all times, and $F \circ \gamma_v$ is a geodesic of $N$ with the same point and the same velocity as $\sigma$ at $0$. So $\sigma$ extends to all times, $\sigma = F \circ \gamma_v$, and $\gamma_v$ is the only lift of $\sigma$ to a geodesic from $x$. In other words, $\exp_{F(x)}$ is defined on all of $T_{F(x)}N$, and
$$ F(\exp_x v) = \exp_{F(x)}(dF_x v) \qquad (v \in T_xM) . $$ {#eq:hori-lift}

*$N$ is complete, and $F$ is onto.* Fix $x \in M$, and let $y = F(x)$. Since $\exp_y$ is defined on all of $T_yN$ and $N$ is connected, @thm:hori-hopf-rinow applies with the one point $y$. It says that $N$ is complete and that each point of $N$ is $\exp_y w$ for some $w$. By @eq:hori-lift this is $F(\exp_x v)$ with $dF_x v = w$.

*The sheets.* Let $q \in N$, and let $B = \exp_q(B_\varepsilon(0))$ be a normal ball. For $\alpha \in F^{-1}(q)$ let $U_\alpha = \exp_\alpha(B_\varepsilon(0))$, with the ball $B_\varepsilon(0) \subset T_\alpha M$. We show that $B$ is evenly covered with the sheets $U_\alpha$.

*Each sheet maps onto $B$.* By @eq:hori-lift, $F \circ \exp_\alpha = \exp_q \circ \, dF_\alpha$. On $B_\varepsilon(0)$ the right side is a diffeomorphism onto $B$, since $dF_\alpha$ maps the ball in $T_\alpha M$ onto the ball in $T_qN$. So $\exp_\alpha$ is injective on $B_\varepsilon(0)$, and its derivative is invertible there. Hence $U_\alpha$ is open, $\exp_\alpha \colon B_\varepsilon(0) \to U_\alpha$ is a diffeomorphism, and so is $F \colon U_\alpha \to B$.

*The sheets cover $F^{-1}(B)$.* Let $F(x) \in B$. Then $F(x) = \exp_q w$ with $|w| < \varepsilon$. Let $\sigma(t) = \exp_q((1 - t)w)$, the geodesic from $F(x)$ to $q$. Its lift $\tilde{\sigma}$ from $x$ has the end $\alpha = \tilde{\sigma}(1) \in F^{-1}(q)$. The geodesic $t \mapsto \tilde{\sigma}(1 - t)$ starts at $\alpha$, has the speed $|w| < \varepsilon$, and arrives at $x$ at the time $1$. So $x \in U_\alpha$ (@fig:hori-covering).

*The sheets are disjoint.* Let $x \in U_\alpha \cap U_\beta$, so $x = \exp_\alpha v = \exp_\beta v'$ with $|v|, |v'| < \varepsilon$. By @eq:hori-lift, $\exp_q(dF_\alpha v) = \exp_q(dF_\beta v')$, so $dF_\alpha v = dF_\beta v' = w$. The geodesics $\exp_\alpha((1 - t)v)$ and $\exp_\beta((1 - t)v')$ both start at $x$ and are lifts of $\sigma(t) = \exp_q((1 - t)w)$. There is only one such lift, so their ends agree: $\alpha = \beta$.
:::

::: figure fig:hori-covering {fig=g8-hori-covering width=1.0}
The covering of a flat torus by the plane, in the proof of @thm:hori-covering. (a) Four sheets $U_\alpha$ over the ball $B$. The ray $\sigma$ from $F(x)$ to $q$ has one lift from $x$, and its end $\alpha$ tells in which sheet $x$ lies. (b) The ball $B$ around $q$ in the torus.
:::

::: corollary cor:hori-covering-complete (Coverings of complete manifolds)
Let $\pi \colon \tilde{M} \to M$ be a covering map and a local isometry, with $M$ connected and $\tilde{M}$ not empty. Then $\tilde{M}$ is complete exactly if $M$ is complete.
:::

::: proof
If $\tilde{M}$ is complete, then so is $M$ by the theorem. Let $M$ be complete, and let $\tilde{\gamma}$ be a geodesic of $\tilde{M}$ with $\tilde{\gamma}(0) = x$. The geodesic $\gamma$ of $M$ that contains $\pi \circ \tilde{\gamma}$ runs for all times. By @cor:covr-path-lifting it has a lift from $x$ that is defined on $\mathbb{R}$. This lift is a geodesic, since $\pi$ is a local isometry, and it extends $\tilde{\gamma}$.
:::

So the universal cover of a compact Riemannian manifold is complete, with the metric of @prop:rmet-covering-metric. Quotients also inherit completeness.

::: example ex:hori-hyperbolic-cylinder (The hyperbolic cylinder)
For $\lambda > 1$ the maps $z \mapsto \lambda^k z$, $k \in \mathbb{Z}$, are isometries of the half-plane $\mathbb{H}^2$ with the metric $(dx^2 + dy^2)/y^2$. The quotient $C_\lambda$ is a surface by @prop:rmet-covering-metric, and it is complete by @cor:hori-covering-complete. In the coordinates $z = e^{s + i\varphi}$ with $s \in \mathbb{R}$ and $0 < \varphi < \pi$ the metric is
$$ \frac{ds^2 + d\varphi^2}{\sin^2\varphi} , $$ {#eq:hori-cylinder}
and $C_\lambda$ arises when $s$ and $s + \log\lambda$ are identified. So it is diffeomorphic to $S^1 \times \mathbb{R}$. Section 6.7 finds its closed geodesic.
:::

If $N$ is simply connected and $M$ is connected, then a covering map $M \to N$ is a homeomorphism (@cor:covr-simply-connected-lift). In this case $F$ in @thm:hori-covering is an isometry. Chapter 8 uses this for the exponential map of a manifold with curvature $K \le 0$, and Chapter 10 for the complete manifolds of constant curvature.

::: check chk:hori-coverings
1. Why does the proof use @thm:hori-hopf-rinow in the form with one point?
2. Let $M$ have two components. Can $F$ in the theorem have different numbers of sheets on them?
3. Does the theorem hold if $N$ is complete and $M$ is not?
:::
