---
title: Small balls and circles
---

A small ball in a curved space does not have the volume of a ball in $\mathbb{R}^n$. The first correction is the scalar curvature.

## The metric in normal coordinates

Let $x$ be normal coordinates at $p$ (Section 3.3). They are the coordinates in which each line $t \mapsto tx$ is a geodesic, and $g_{ij}(0) = \delta_{ij}$.

::: theorem thm:rcur-normal-expansion (Expansion of the metric)
In normal coordinates at $p$, with $R_{ijkl}$ and $\operatorname{Ric}_{kl}$ at $p$,
$$ g_{ij}(x) = \delta_{ij} - \tfrac{1}{3} R_{iklj} \, x^k x^l + O(|x|^3) , \qquad \sqrt{\det g(x)} = 1 - \tfrac{1}{6} \operatorname{Ric}_{kl} \, x^k x^l + O(|x|^3) . $$ {#eq:rcur-normal}
:::

::: proof
*A first identity.* The line $t \mapsto tx$ is a geodesic, so $\Gamma^k_{ij}(tx) \, x^i x^j = 0$. With the index lowered this is
$$ \big( \partial_j g_{ik} - \tfrac{1}{2} \, \partial_i g_{jk} \big)(tx) \, x^j x^k = 0 . $$ {#eq:rcur-line}
Its product with $x^i$ is $\frac{1}{2} \frac{d}{dt} \big( g_{jk}(tx) x^j x^k \big) = 0$. So $g_{jk}(y) y^j y^k = |y|^2$ for all $y$. Differentiate this by $y^i$ and put $y = tx$:
$$ t^2 \, \partial_i g_{jk}(tx) \, x^j x^k = 2t \, \big( x^i - g_{ik}(tx) x^k \big) . $$
Let $h_i(t) = g_{ik}(tx) x^k - x^i$. By @eq:rcur-line the derivative $h_i'(t) = \partial_j g_{ik}(tx) \, x^j x^k$ is half of $\partial_i g_{jk}(tx) x^j x^k$. So $t h_i' = -h_i$, and $t h_i(t)$ is constant. It is $0$ at $t = 0$. Hence $h_i = 0$, and
$$ g_{ik}(x) \, x^k = x^i \qquad \text{for all small } x . $$ {#eq:rcur-radial}

*Taylor coefficients.* Write $g_{ij,k}$ and $g_{ij,kl}$ for the first and second derivatives at $0$. The part of order $2$ of @eq:rcur-radial is $g_{ik,l} \, x^k x^l = 0$ for all $x$. So $g_{ik,l}$ is skew in $k, l$, and it is symmetric in $i, k$. Then it is $0$: three exchanges of each kind return to the start with the sign $-1$. The part of order $3$ is $g_{ij,kl} \, x^j x^k x^l = 0$ for all $x$. The sum over the permutations of $j, k, l$ is $0$, so
$$ g_{ij,kl} + g_{ik,lj} + g_{il,jk} = 0 . $$ {#eq:rcur-cyclic}

*The quadratic part.* Fix $x$ and $i, j$, and write an index $x$ for a sum with $x^k$, for example $g_{ij,xx} = g_{ij,kl} x^k x^l$. Let $a = g_{ij,xx}$. By @eq:rcur-cyclic with two of the last three indices equal to $x$, $a = -2 g_{ix,jx}$. If we exchange $i$ and $j$, we get $a = -2 g_{jx,ix}$. By @eq:rcur-cyclic with the first index $x$, $g_{xi,jx} + g_{xj,xi} + g_{xx,ij} = 0$, so $g_{xx,ij} = a$. The first derivatives vanish at $0$, so @eq:rcur-chart gives
$$ R_{ixxj} = \tfrac{1}{2} \big( g_{xj,ix} + g_{ix,xj} - g_{xx,ij} - g_{ij,xx} \big) = \tfrac{1}{2} \big( {-\tfrac{a}{2}} - \tfrac{a}{2} - a - a \big) = -\tfrac{3}{2} \, a . $$
So the quadratic part of $g_{ij}$ is $\frac{1}{2} a = -\frac{1}{3} R_{iklj} x^k x^l$. The rest in Taylor's formula is $O(|x|^3)$, because $g$ is smooth.

*The determinant.* For a small matrix $A$, $\sqrt{\det(1 + A)} = 1 + \frac{1}{2} \operatorname{tr} A + O(|A|^2)$. Here $\operatorname{tr} A = -\frac{1}{3} \sum_i R_{ikli} x^k x^l + O(|x|^3)$, and $\sum_i R_{ikli} = \operatorname{Ric}_{kl}$.
:::

So the curvature tensor at $p$ gives all second derivatives of the metric in normal coordinates. This is the answer to the question of Section 4.1. The Ricci curvature has a meaning now: in the direction of a unit vector $v$ the volume density at the distance $t$ is $1 - \frac{1}{6} \operatorname{Ric}(v, v) t^2 + O(t^3)$.

## Volume and length

Let $\omega_n$ be the volume of the unit ball of $\mathbb{R}^n$, and let $B_r(p)$ be the ball of radius $r$ around $p$. For small $r$ it is the image of $\{ |x| < r \}$ in normal coordinates (Section 3.4).

::: corollary cor:rcur-small-balls (Small balls and circles)
1. For $r \to 0$
$$ \frac{\mathrm{vol}(B_r(p))}{\omega_n r^n} = 1 - \frac{\operatorname{scal}(p)}{6(n+2)} \, r^2 + O(r^4) . $$ {#eq:rcur-ball}
2. Let $u, v$ be orthonormal in $T_pM$. The curve $c_r(\theta) = \exp_p(r \cos\theta \, u + r \sin\theta \, v)$, $0 \le \theta \le 2\pi$, has the length
$$ L(c_r) = 2\pi r \Big( 1 - \frac{K(u, v)}{6} \, r^2 + O(r^3) \Big) . $$ {#eq:rcur-circle}
:::

::: proof
For 1, integrate $\sqrt{\det g}$ over $\{ |x| < r \}$. The integral of $x^k x^l$ is $0$ for $k \ne l$. For $k = l$ it is $\frac{1}{n} \int |x|^2 dx = \frac{\omega_n}{n+2} r^{n+2}$. So the quadratic term gives $-\frac{1}{6} \operatorname{scal}(p) \frac{\omega_n}{n+2} r^{n+2}$. The Taylor terms of order $3$ are odd, and their integral is $0$. The rest is $O(|x|^4)$.

For 2, take coordinates with $\partial_1 = u$ and $\partial_2 = v$ at $p$. At $x = c_r(\theta)$ the velocity is $r\tau$ with $\tau = -\sin\theta \, u + \cos\theta \, v$, and $x = r\xi$ with $\xi = \cos\theta \, u + \sin\theta \, v$. By @eq:rcur-normal the square of its length is $r^2 \big( 1 - \frac{1}{3} R(\tau, \xi, \xi, \tau) r^2 + O(r^3) \big)$. The pair $\tau, \xi$ is orthonormal in the plane of $u, v$, so $R(\tau, \xi, \xi, \tau) = K(u, v)$. Take the square root and integrate.
:::

::: example ex:rcur-balls (Balls in the three model spaces)
In $S^3$ the ball of radius $r$ has the volume $4\pi \int_0^r \sin^2 s \, ds = 2\pi (r - \sin r \cos r)$, by @eq:rmet-warped-volume. The ratio to $\frac{4\pi}{3} r^3$ is $\frac{3(r - \sin r \cos r)}{2r^3}$. With $\operatorname{scal} = 6$ and $n = 3$ the formula predicts $1 - \frac{r^2}{5}$. For $r = \frac{1}{2}$ the ratio is $0.951174$ and the prediction $0.95$. For $r = 1$ they are $0.818027$ and $0.8$. In $\mathbb{H}^3$ the ratios are $1.051207$ and $1.220145$, against $1.05$ and $1.2$ (@fig:rcur-small-balls).
:::

::: figure fig:rcur-small-balls {fig=g8-rcur-small-balls width=1.0}
(a) The ratio of the volume of a ball of radius $r$ to the volume in $\mathbb{R}^3$, for $\mathbb{H}^3$, $\mathbb{R}^3$ and $S^3$. The dashed parabolas are $1 + \frac{r^2}{5}$ and $1 - \frac{r^2}{5}$. (b) The difference between ratio and parabola, divided by $r^4$. It has the limit $\frac{2}{105}$ in both spaces, so the error is of order $4$.
:::

Conversely, volumes of small balls measure $\operatorname{scal}$, and lengths of small circles measure the sectional curvature. Someone who can only measure lengths inside $M$ can therefore find the whole tensor $R$, by @prop:rcur-sectional-determines.

::: check chk:rcur-small
1. A small disc on a surface with $K = -1$ has the radius $0.1$. Is its boundary longer or shorter than $0.2\pi$, and by how much, approximately?
2. The manifold $S^2 \times \mathbb{H}^2$ has $\operatorname{scal} = 0$. What does @cor:rcur-small-balls say about its small balls?
3. Write @eq:rcur-normal for a metric of constant curvature $k$.
:::
