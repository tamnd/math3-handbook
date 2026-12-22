---
title: Sphere theorems
---

On the sphere each point $p$ has one farthest point $q$, and the flow along the meridians goes from $p$ to $q$. This section finds such a flow on each complete manifold with $K \ge 1$ and a diameter of more than $\frac{\pi}{2}$.

## Critical points of a distance function

Let $M$ be complete and connected, $p \in M$ and $x \ne p$. The function $d(p, \cdot)$ is not smooth on the cut locus. But we know in which directions it decreases: along the shortest geodesics to $p$. Let $\Gamma_x \subset T_xM$ be the set of the initial vectors of all shortest geodesics of unit speed from $x$ to $p$. It is compact and not empty.

::: definition def:rtop-critical (Critical point)
The point $x$ is a **critical point of a distance function** $d(p, \cdot)$ if for each $v \in T_xM$ there is $u \in \Gamma_x$ with $\langle u, v \rangle \ge 0$. Also $p$ itself is called critical. Other points are *regular*.
:::

So $x$ is regular if and only if some $v$ has $\langle u, v \rangle < 0$ for all $u \in \Gamma_x$ (@fig:rtop-critical). Then we can move away from $p$ in the direction $v$.

::: lemma lem:rtop-berger-max (Berger)
If $d(p, \cdot)$ has a local maximum at $q \ne p$, then $q$ is critical for $p$.
:::

::: proof
Let $v \in T_qM$ be a unit vector and $c(t) = \exp_q(tv)$. For $t_j \to 0$, $t_j > 0$, let $u_j$ be the initial vector of a shortest geodesic $\sigma_j$ from $c(t_j)$ to $p$, and let $u_j \to u$ for a subsequence. Then $u \in \Gamma_q$. Let $\theta_j$ be the angle between $u_j$ and $-c'(t_j)$, which is the direction back to $q$. Fix a small $s > 0$. The distance from $\sigma_j(s)$ is smooth near $q$, with bounds that do not depend on $j$. So
$$ d(p, q) \le d(p, c(t_j)) - s + d(\sigma_j(s), q) \le d(p, c(t_j)) - t_j \cos\theta_j + C t_j^2 . $$ {#eq:rtop-berger-max}
For large $j$ we have $d(p, c(t_j)) \le d(p, q)$, so $\cos\theta_j \le Ct_j$. In the limit $\langle u, -v \rangle \le 0$.
:::

::: example ex:rtop-torus-critical (The square torus)
On $\mathbb{R}^2/\mathbb{Z}^2$ let $p = 0$. A point outside of the cut locus has only one $u$, so it is regular. On the cut locus (@ex:svar-cut-examples) a point $(\frac12, y)$ with $0 < |y| < \frac12$ has two vectors $u$, both with a part in the direction of $-y$. So it is regular. For $y = 0$ the two vectors are opposite, and the point is critical. The point $(\frac12, \frac12)$ with four vectors is critical too. So there are four critical points: $0$, $(\frac12, 0)$, $(0, \frac12)$ and $(\frac12, \frac12)$. A height function on the torus in $\mathbb{R}^3$ also has four.
:::

::: figure fig:rtop-critical {fig=g8-rtop-critical width=1.0}
The square torus with $p$ at the corners of the cell. The arrows are the vectors of $\Gamma_x$, and the lines are the shortest geodesics to $p$. (a) The point $(\frac12, 0)$ and the middle $(\frac12, \frac12)$ are critical: no half plane holds all arrows in its inside. (b) The point $(\frac12, 0.3)$ on the cut locus and the point $(0.3, 0.2)$ are regular. The dashed line has all arrows on one side.
:::

## The theorem of Grove and Shiohama

A **sphere theorem** concludes from bounds of the curvature and of the size that a manifold is a sphere.

::: theorem thm:rtop-grove-shiohama (Grove and Shiohama)
Let $M$ be a complete connected Riemannian manifold of dimension $n \ge 2$ with $K \ge 1$ and $\operatorname{diam} M > \frac{\pi}{2}$. Then $M$ is homeomorphic to $S^n$.
:::

::: proof
*Plan: take two points $p$ and $q$ with the largest distance. By Toponogov's theorem no other point is critical. So there is a vector field on $M \setminus \{p, q\}$ whose flow goes from $p$ to $q$.*

By @thm:svar-bonnet-myers $M$ is compact. Let $D = \operatorname{diam} M = d(p, q) > \frac{\pi}{2}$.

*Step 1. The angle at a third point.* Let $x \ne p, q$, with $a = d(x, p)$ and $b = d(x, q)$. Let $u \in \Gamma_x$, let $u'$ be the initial vector of a shortest geodesic from $x$ to $q$, and $\alpha$ the angle between them. We claim that $\alpha > \frac{\pi}{2}$. By @thm:rtop-toponogov and @eq:rtop-cosines for $k = 1$
$$ \cos D \ge \cos a \cos b + \sin a \sin b \cos\alpha . $$ {#eq:rtop-angle}
Here $0 < a, b \le D$ and $\cos D < 0$. Suppose that $\cos\alpha \ge 0$. Then $\cos a \cos b \le \cos D < 0$. So one of $a$ and $b$, let it be $a$, is less than $\frac{\pi}{2}$, and the other is larger. Since $b \le D$, we have $\cos b \ge \cos D$, but $|\cos b| \cos a < |\cos b| \le |\cos D|$ because $a > 0$. So $\cos a \cos b > \cos D$, a contradiction.

It follows that $q$ is the only point at the distance $D$ from $p$: another such point $x$ would be critical by @lem:rtop-berger-max. Then for $v = u'$ there would be $u \in \Gamma_x$ with $\langle u, u' \rangle \ge 0$. In the same way no $x \ne p, q$ is critical for $p$ or for $q$.

*Step 2. A vector field.* Let $\varepsilon > 0$ be smaller than $\operatorname{inj}(M)$ and $\frac{D}{4}$. We need a smooth field $X$ on $M \setminus \{p, q\}$ with
$$ \langle X(x), u \rangle < 0 \qquad \text{for all } x \ne p, q \text{ and } u \in \Gamma_x , $$ {#eq:rtop-field}
which is $\operatorname{grad} d(p, \cdot)$ for $0 < d(p, x) \le \varepsilon$ and $-\operatorname{grad} d(q, \cdot)$ for $0 < d(q, x) \le \varepsilon$.

For $x_0 \ne p, q$ let $Y$ be a smooth field near $x_0$ with $Y(x_0) = u'$ as in step 1. Then $\langle Y, u \rangle < 0$ for all $u \in \Gamma_x$, if $x$ is in a small neighbourhood $N$ of $x_0$. Otherwise there are $x_j \to x_0$ and $u_j \in \Gamma_{x_j}$ with $\langle Y, u_j \rangle \ge 0$. A limit of the $u_j$ is in $\Gamma_{x_0}$, against step 1. If $d(p, x_0) > \varepsilon$ and $d(q, x_0) > \varepsilon$, choose $N$ outside of the two closed balls. Together with the sets $0 < d(p, x) < 2\varepsilon$ and $0 < d(q, x) < 2\varepsilon$ and their radial fields these $N$ cover $M \setminus \{p, q\}$. We take $\varepsilon$ with $2\varepsilon < \operatorname{inj}(M)$. On the first set $\Gamma_x = \{-\operatorname{grad} d(p, \cdot)\}$, and on the second $-\operatorname{grad} d(q, \cdot) = u'$. So the radial fields satisfy @eq:rtop-field too. The condition @eq:rtop-field is convex in $X$. Glue with a partition of unity (@thm:pou-partition-exists). On the closed balls of radius $\varepsilon$ only one set of the cover counts, so $X$ is the radial field there.

*Step 3. The flow goes away from $p$.* Let $M_\varepsilon$ be the compact set of all $x$ with $d(p, x) \ge \varepsilon$ and $d(q, x) \ge \varepsilon$. The set of all $u \in \Gamma_x$ with $x \in M_\varepsilon$ is compact, so there is $\mu > 0$ with $\langle X, u \rangle \le -\mu$ on it. Let $\varphi(t)$ be a flow line of $X$ in $M_\varepsilon$, and $h(t) = d(p, \varphi(t))$. We claim that
$$ h(t) - h(t_1) \ge \mu (t - t_1) \qquad \text{for } t \ge t_1 . $$ {#eq:rtop-growth}
Fix $t$, let $u \in \Gamma_{\varphi(t)}$, and let $\sigma$ be the shortest geodesic to $p$ with $\sigma'(0) = u$. For a small $s > 0$ the function $\eta = d(\sigma(s), \cdot)$ is smooth near $\varphi(t)$ with the gradient $-u$ there. So for small $\tau > 0$
$$ h(t - \tau) \le h(t) - s + \eta(\varphi(t - \tau)) = h(t) + \tau \langle X, u \rangle + O(\tau^2) \le h(t) - \mu\tau + O(\tau^2) . $$
So for each $\mu_1 < \mu$ the function $h(t) - \mu_1 t$ is larger at $t$ than at all $t - \tau$ with small $\tau > 0$. A continuous function on $[t_1, t_2]$ with this property at each $t > t_1$ has no value below the value at $t_1$. For, let $m$ be the last point where the minimum over $[t_1, t_2]$ is reached. If $m > t_1$, there are smaller values shortly before $m$. This proves @eq:rtop-growth for $\mu_1$, and then for $\mu$.

*Step 4. The homeomorphism.* For a unit vector $\omega \in T_pM$ let $\varphi_\omega$ be the flow line with $\varphi_\omega(t) = \exp_p(t\omega)$ for $0 < t \le \varepsilon$. After $\varepsilon$ the distance from $p$ does not go below $\varepsilon$ again, since the field is radial there. By @eq:rtop-growth the line leaves $M_\varepsilon$ before the time $\varepsilon + \frac{D}{\mu}$. So it enters the ball of radius $\varepsilon$ around $q$, and there it runs along a radius to $q$. It reaches $q$ at a finite time $T(\omega)$. Conversely, let $x \ne p, q$. By the same argument for $-X$ the flow line through $x$ comes from $p$. So each $x \ne p, q$ is $\varphi_\omega(t)$ for exactly one $\omega$ and one $t \in (0, T(\omega))$.

The time at which $\varphi_\omega$ enters the ball around $q$ depends continuously on $\omega$, because the flow is continuous and $X$ is orthogonal to the boundary of the ball. So $T$ is continuous. Let $S$ be the unit sphere of $T_pM$. Define
$$ \Psi \colon S \times [0, 1] \to M , \qquad \Psi(\omega, s) = \varphi_\omega(s \, T(\omega)) , \quad \Psi(\omega, 0) = p , \ \Psi(\omega, 1) = q . $$ {#eq:rtop-homeo}
It is continuous: near $s = 0$ we have $d(p, \Psi(\omega, s)) = s \, T(\omega)$, and near $s = 1$ we have $d(q, \Psi(\omega, s)) = (1 - s) T(\omega)$. It is onto. Two points have the same image only if both have $s = 0$ or both have $s = 1$. The map $(\omega, s) \mapsto (\sin(\pi s) \, \omega, \cos(\pi s))$ from $S \times [0, 1]$ to the unit sphere of $T_pM \times \mathbb{R}$ is onto and glues the same points. So there is a bijection $S^n \to M$ that takes one map to the other. Both maps are continuous from a compact space onto a Hausdorff space, so both are quotient maps. Hence the bijection is continuous in both directions.
:::

::: figure fig:rtop-sphere {fig=g8-rtop-sphere width=1.0}
The ellipsoid with the half axes $0.7$, $0.85$, $1$, where $K \ge 1.3841$. (a) The poles $p$ and $q$ have the distance $2.6777$. The thick lines are flow lines of a field $X$ as in the proof. (b) The distance from $p$ along these flow lines increases.
:::

::: example ex:rtop-half-pi (The limit $\frac{\pi}{2}$)
For $n \ge 2$ the space $\mathbb{C}P^n$ with $1 \le K \le 4$ has the diameter $\frac{\pi}{2}$ (@ex:svar-cut-examples), and it is not homeomorphic to $S^{2n}$, since its homology in degree $2$ is not $0$. Also $\mathbb{R}P^n$ with $K = 1$ has the diameter $\frac{\pi}{2}$. So the theorem fails if the diameter is equal to $\frac{\pi}{2}$ (@exr:rtop-diameter-limit).
:::

## Pinched curvature

A Riemannian manifold with positive curvature has $\delta$-**pinched curvature** if $K(\sigma) \ge \delta \, K(\sigma')$ for all planes $\sigma$ and $\sigma'$, also at different points. If the inequality is strict, it is *strictly* $\delta$-pinched. After a multiplication of the metric by a constant this means $\delta \le K \le 1$.

::: theorem thm:rtop-sphere (Sphere theorem of Rauch, Berger and Klingenberg)
Let $M$ be a compact simply connected Riemannian manifold of dimension $n \ge 2$ with $\frac14 < K \le 1$. Then $M$ is homeomorphic to $S^n$.
:::

::: proof
The set of planes of a compact manifold is compact, so $K$ has a smallest value $\delta > \frac14$. A simply connected manifold is orientable: its orientation double cover (@prop:stk-double-cover) cannot be connected. If $n$ is even, then $\operatorname{inj}(M) \ge \pi$ by @thm:rtop-klingenberg. If $n$ is odd, we use the statement of Klingenberg from @sec:rtop-klingenberg, which we have not proved. A point and a cut point of it have at least the distance $\operatorname{inj}(M)$, so $\operatorname{diam} M \ge \pi$. Multiply the metric by $\delta$. Now $K \ge 1$ and $\operatorname{diam} M \ge \pi\sqrt{\delta} > \frac{\pi}{2}$. The claim is @thm:rtop-grove-shiohama.
:::

The metric of $\mathbb{C}P^n$ with $\frac14 \le K \le 1$ shows that $\frac14$ cannot be included. On $\mathbb{R}P^n$ we have $K = 1$, so "simply connected" is needed.

::: example ex:rtop-spheroid-pinching (Spheroids)
On the spheroid with the half axes $1, 1, c$, $c \ge 1$, the curvature is $\frac{c^2}{w^4}$ with $1 \le w \le c$ (@ex:rcur-spheroid). So it goes from $c^{-2}$ to $c^2$, and the pinching is $c^{-4}$. It is more than $\frac14$ for $c < \sqrt2$. For $c > \sqrt2$ the theorem says nothing, although the surface is a sphere.
:::

::: check chk:rtop-sphere
1. Which points of $S^n$ are critical for $p$? Which are critical on $\mathbb{R}P^2$?
2. Where does the proof of @thm:rtop-grove-shiohama use that the diameter is more than $\frac{\pi}{2}$?
3. A compact simply connected $M$ of dimension $4$ has $1 \le K \le 3.9$. What is $M$?
:::
