---
title: The derivative of the exponential map
---

All geodesics of a family can start at one point. Then $J$ vanishes there, and the end points of the geodesics are values of $\exp_p$.

::: proposition prop:jac-dexp (Derivative of the exponential map)
Let $v \in \mathcal{E}_p$, $w \in T_pM$ and $\gamma(t) = \exp_p(tv)$ for $0 \le t \le 1$. The Jacobi field along $\gamma$ with $J(0) = 0$ and $J'(0) = w$ is
$$ J(t) = d(\exp_p)_{tv}(tw) . $$ {#eq:jac-dexp}
In particular $d(\exp_p)_v(w) = J(1)$.
:::

::: proof
Let $f(s, t) = \exp_p(t(v + sw))$. The set $\mathcal{E}_p$ is open and contains the compact segment $\{tv : 0 \le t \le 1\}$. So $f$ is defined and smooth on $(-\delta, \delta) \times [0, 1]$ for some $\delta > 0$. For fixed $s$ the curve $t \mapsto f(s, t)$ is a geodesic. By part 1 of @thm:jac-equation, $J(t) = \partial_s f(0, t)$ is a Jacobi field, and by the chain rule it is the right side of @eq:jac-dexp. We have $f(s, 0) = p$, so $J(0) = 0$. The curve $s \mapsto \partial_t f(s, 0) = v + sw$ stays in the vector space $T_pM$, so $J'(0) = D_t \partial_s f = D_s \partial_t f = w$ at $(0, 0)$.
:::

The lemma of Gauss is the tangential part of this statement. By @eq:jac-tangential $\langle J, \gamma' \rangle = \alpha + \beta t$, with $\alpha = 0$ and $\beta = \langle w, v \rangle$. For $t = 1$ this is @eq:rgeo-gauss.

::: figure fig:jac-dexp {fig=g8-jac-dexp width=1.0}
(a) A square with the side $0.3$ in the tangent plane of the unit sphere, at the distance $2$ from $0$. (b) Its image under $\exp_p$. The sides along the rays keep their length. The sides across are multiplied by about $\frac{\sin 2}{2} = 0.455$.
:::

## Constant curvature

::: proposition prop:jac-constant (Constant curvature)
Let $M$ have the constant curvature $k$, and let $\gamma$ be a geodesic of unit speed with $\gamma(0) = p$. Let $w \perp \gamma'(0)$, and let $E$ be the parallel field along $\gamma$ with $E(0) = w$.

1. The Jacobi field with $J(0) = 0$ and $J'(0) = w$ is $J(t) = \mathrm{sn}_k(t) E(t)$.
2. Let $\exp_p$ map $B_\rho(0)$ diffeomorphically onto its image. In the coordinates $(r, \xi)$ with $q = \exp_p(r\xi)$, $0 < r < \rho$ and $|\xi| = 1$, the metric is $dr^2 + \mathrm{sn}_k(r)^2 ds^2$, where $ds^2$ is the metric of the unit sphere of $T_pM$.
:::

::: proof
1. Parallel transport keeps $E \perp \gamma'$, so $R_\gamma E = kE$. Then $J'' + R_\gamma J = (\mathrm{sn}_k'' + k \, \mathrm{sn}_k) E = 0$, with $J(0) = 0$ and $J'(0) = \mathrm{sn}_k'(0) E(0) = w$.

2. Let $\Phi(r, \xi) = \exp_p(r\xi)$. Then $d\Phi(\partial_r) = \gamma'(r)$ for the geodesic $\gamma$ with $\gamma'(0) = \xi$. A vector $w$ tangent to the unit sphere at $\xi$ is orthogonal to $\xi$, and $d\Phi(w) = d(\exp_p)_{r\xi}(rw) = J(r) = \mathrm{sn}_k(r) E(r)$. So $\langle d\Phi(w), \gamma' \rangle = 0$, and $\langle d\Phi(w), d\Phi(w') \rangle = \mathrm{sn}_k(r)^2 \langle w, w' \rangle$, because transport is an isometry.
:::

So near each point a metric of constant curvature $k$ is the model metric of Section 1.3, and the dimension and $k$ determine it.

For any metric the same computation gives the length of $d\Phi(w)$ as $|J(r)|$ for the Jacobi field with $J(0) = 0$ and $J'(0) = w$. So the metric in polar coordinates is
$$ \langle d\Phi(w), d\Phi(w') \rangle = \langle J_w(r), J_{w'}(r) \rangle , \qquad |d\Phi(\partial_r)| = 1 , \quad d\Phi(\partial_r) \perp d\Phi(w) . $$ {#eq:jac-polar}
For $n = 2$ and a unit vector $w$ we have $J_w = fE$, where $E$ is a parallel unit field and $f'' + Kf = 0$. This is @thm:geo-jacobi-polar.

::: example ex:jac-ellipse (A small circle after a long way)
Let $M = S^2 \times \mathbb{R}$, and let $\gamma$ be a great circle in the factor $S^2$. The parallel field $E_1$ tangent to $S^2$ and orthogonal to $\gamma'$ has $R_\gamma E_1 = E_1$, and $E_2 = \partial_z$ has $R_\gamma E_2 = 0$. The field with $J'(0) = aE_1 + bE_2$ is $a \sin t \, E_1 + b t \, E_2$. So $d(\exp_p)$ maps a small disc orthogonal to the ray at the distance $t$ to an ellipse, with its axes multiplied by $\frac{\sin t}{t}$ and $1$. At $t = \pi$ the ellipse is a segment.
:::

::: check chk:jac-dexp
1. By what factor does $\exp_p$ on $\mathbb{H}^2$ stretch a short vector at $v$ with $|v| = 2$, if it is orthogonal to $v$? And if it is parallel to $v$?
2. Which Jacobi field describes $d(\exp_p)_v(v)$?
3. On a manifold of constant curvature $k > 0$, how large can $\rho$ in @prop:jac-constant be at most?
:::
