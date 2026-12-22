---
title: Geodesics of submersions
---

Let $\pi \colon M \to B$ be a Riemannian submersion (@def:rmet-submersion). A vector of $M$ is horizontal if it is orthogonal to the fibre. For horizontal $v$ we have $|d\pi v| = |v|$, for all $v$ we have $|d\pi v| \le |v|$, and so $d(\pi(p), \pi(q)) \le d(p, q)$.

::: proposition prop:rgeo-horizontal (Horizontal geodesics)
Let $\gamma \colon I \to M$ be a geodesic with $\gamma'(t_0)$ horizontal for one $t_0 \in I$. Then $\gamma'(t)$ is horizontal for all $t \in I$, and $\pi \circ \gamma$ is a geodesic of $B$ with the same speed.
:::

::: proof
We first prove this near $t_0 = 0$. Let $p = \gamma(0)$ and $v = \gamma'(0)$. If $v = 0$, nothing is to show. Let $\alpha$ be the geodesic of $B$ with $\alpha'(0) = d\pi_p v \ne 0$. For small $|t|$ the curve $\alpha$ is embedded, and $\alpha'$ extends to a smooth field $Y$ on an open set of $B$. The horizontal lift $\bar{Y}$ is a smooth field on $M$. Let $\bar{\alpha}$ be its integral curve with $\bar{\alpha}(0) = p$. Then $\bar{\alpha}'$ is horizontal, $\bar{\alpha}'(0) = v$, and $\pi \circ \bar{\alpha}$ is the integral curve of $Y$ from $\pi(p)$, which is $\alpha$.

By @cor:rgeo-shortest-is-geodesic, $\alpha$ is shortest between $\alpha(t_1)$ and $\alpha(t_2)$ for $t_1 < t_2$ close to $0$. So
$$ L\big(\bar{\alpha}|_{[t_1, t_2]}\big) = L\big(\alpha|_{[t_1, t_2]}\big) = d\big(\alpha(t_1), \alpha(t_2)\big) \le d\big(\bar{\alpha}(t_1), \bar{\alpha}(t_2)\big) . $$ {#eq:rgeo-lift}
Hence $\bar{\alpha}$ is a shortest curve there. It has constant speed, so it is a geodesic by the same corollary. It has the same start as $\gamma$. So $\gamma = \bar{\alpha}$ near $0$, and the claim holds near $0$.

The set of all $t \in I$ for which $\gamma'(t)$ is horizontal is closed in $I$. By the first part it is also open, and it contains $t_0$. So it is all of $I$. By the first part again, $\pi \circ \gamma$ is a geodesic near each $t \in I$.
:::

So the geodesics of $B$ come from the horizontal geodesics of $M$: start with a horizontal lift of the velocity and project. A geodesic of $M$ that is not horizontal can have an image that is not a geodesic. Under the Hopf map the great circles of $S^3$ go to points, to great circles and also to smaller circles. @fig:rgeo-horizontal shows a horizontal one.

::: example ex:rgeo-cpn (Geodesics of $\mathbb{CP}^n$)
Let $\pi \colon S^{2n+1} \to \mathbb{CP}^n$ be the quotient by the unit complex numbers, $\pi(z) = [z]$, with the Fubini-Study metric (@def:rmet-fubini-study). The fibre through $z$ has the tangent vector $iz$. So a vector $w$ at $z$ is horizontal if the Hermitian product $\langle z, w \rangle_{\mathbb{C}}$ is $0$. By @prop:rgeo-horizontal the geodesics of unit speed are
$$ \gamma(t) = [\cos t \, z + \sin t \, w] , \qquad |z| = |w| = 1 , \quad \langle z, w \rangle_{\mathbb{C}} = 0 . $$ {#eq:rgeo-cpn}
We have $\gamma(t + \pi) = \gamma(t)$, since the point of the sphere only changes its sign. For $0 < t < \pi$ we have $\sin t \ne 0$, so $\gamma(t) \ne [z]$. So all geodesics of $\mathbb{CP}^n$ are closed, with the length $\pi$.

For $n = 1$, $\mathbb{CP}^1$ is the sphere of radius $\frac12$, and its great circles have the length $2\pi \cdot \frac12 = \pi$.

*The injectivity radius is $\frac{\pi}{2}$.* Suppose that $w$ and $w'$ are horizontal at $z$ with $|w|, |w'| < \frac{\pi}{2}$, and that $\exp_{[z]}$ maps both to the same point $[\zeta]$. The number $\langle z, \zeta \rangle_{\mathbb{C}}$ is not $0$. So exactly one unit vector $\zeta$ on the line has $\langle z, \zeta \rangle_{\mathbb{C}} > 0$. It gives back $|w| = \arccos \langle z, \zeta \rangle_{\mathbb{C}}$ and the direction of $w$, which is the direction of $\zeta - \cos|w| \, z$. So $w = w'$. The inverse map is smooth, because $\zeta$ depends smoothly on the point and $\zeta \mapsto w$ is an inverse of $\exp_z$ on the sphere. For $|w| = \frac{\pi}{2}$, the vectors $w$ and $-w$ give the same point $[w]$.
:::

::: figure fig:rgeo-horizontal {fig=g8-rgeo-horizontal width=1.0}
A horizontal geodesic of $S^3$. (a) In $\mathbb{R}^3$ by stereographic projection: the horizontal great circle $\cos t \, z + \sin t \, w$ (thick, dashed where the torus hides it) and the visible parts of eight fibres. It meets each of these fibres at a right angle, and twice. The dots are its visible points at $t = \frac{k\pi}{8}$. (b) Its image on the sphere of radius $\frac12$ is a great circle, which it covers twice.
:::

::: check chk:rgeo-submersions
1. Let $M = B \times F$ be a product with the projection to $B$. Which geodesics are horizontal?
2. The geodesic @eq:rgeo-cpn has a lift of length $2\pi$ that closes in $S^{2n+1}$. Why is this no contradiction to the length $\pi$?
3. Find the greatest distance between two points of $\mathbb{CP}^n$, given that each two points are joined by a shortest geodesic.
:::
