---
title: Approximation
---

## Polytopes

A polytope is the convex hull of finitely many points. Many proofs in later chapters work first for polytopes, or first for bodies with smooth support functions, and then pass to all bodies by a limit. This section supplies both kinds of approximation.

::: theorem thm:cbod-polytopes (Approximation by polytopes) {lean="none: Mathlib does not have this statement"}
Let $K$ be a convex body and $\varepsilon > 0$.

1. There is a polytope $P \subseteq K$ with $d_H(P, K) \le \varepsilon$.
2. If $0$ is an interior point of $K$, then there is a polytope $P$ with $P \subseteq K \subseteq (1 + \varepsilon) P$.
:::

::: proof
1. The open balls of radius $\varepsilon$ about the points of $K$ cover $K$, so finitely many of them cover $K$, say about $x_1, \dots, x_k$. Let $P = \operatorname{conv}\{x_1, \dots, x_k\}$. Then $P \subseteq K$, and $K \subseteq \{x_1, \dots, x_k\} + \varepsilon B \subseteq P + \varepsilon B$.
2. Let $\rho B \subseteq K$ with $\rho > 0$, so $h_K(u) \ge \rho$ for unit $u$. Let $\delta = \varepsilon\rho/(1 + \varepsilon)$, and take $P$ from part 1 with $d_H(P, K) \le \delta$. For unit $u$, @eq:cbod-metric gives
$$ h_K(u) \le h_P(u) + \delta \le h_P(u) + \frac{\delta}{\rho} h_K(u) . $$
Since $1 - \delta/\rho = 1/(1 + \varepsilon)$, this says $h_K(u) \le (1 + \varepsilon) h_P(u)$. By homogeneity and @prop:cbod-support-rules, $K \subseteq (1 + \varepsilon)P$.
:::

If $K$ has no interior points, part 2 still holds inside the affine hull of $K$ about a point of the relative interior. @fig:cbod-polygons shows both inclusions of part 2 for a plane body.

::: figure fig:cbod-polygons {fig=g26-cbod-polygons width=0.75}
An oval body $K$, a heptagon $P$ with its corners on the boundary of $K$, and the dilate $\lambda P$ with $\lambda \approx 1.14$, the least factor with $K \subseteq \lambda P$. The dot is the origin.
:::

::: example ex:cbod-regular-polygons (Polygons in a disc)
Let $P_m$ be the regular $m$-gon with its corners on the unit circle. Its support function is largest, with value $1$, in the directions of the corners. It is least in the directions of the outer normals of the edges, where it is the distance $\cos(\pi/m)$ of an edge from the centre. So by @eq:cbod-metric
$$ d_H(P_m, B) = 1 - \cos\frac{\pi}{m} \approx \frac{\pi^2}{2m^2} , \qquad P_m \subseteq B \subseteq \frac{1}{\cos(\pi/m)} P_m . $$ {#eq:cbod-regular-polygons}
For $m = 3, 4, 6, 8, 12$ the distance is $0.5$, $0.2929$, $0.1340$, $0.0761$ and $0.0341$, and the factor $1/\cos(\pi/m)$ is $2$, $1.4142$, $1.1547$, $1.0824$ and $1.0353$. The tests of our Go package compute these distances from the support functions and find the same values.
:::

## Smooth support functions

For $x \ne 0$ we have $h(x) = |x| \, h(x/|x|)$, so a support function is determined by its values on the sphere. Conversely, each function $f$ on $S^{n-1}$ has the extension $\bar f(x) = |x| \, f(x/|x|)$ for $x \ne 0$, with $\bar f(0) = 0$. We call $f$ of class $C^k$ if $\bar f$ is of class $C^k$ on $\mathbb{R}^n \setminus \{0\}$.

::: definition def:cbod-smooth-body (Smooth body with positive curvature) {lean="none: Mathlib does not have the support function of a convex body"}
A convex body $L$ is *of class $C^\infty_+$* if $h_L$ is of class $C^\infty$ on $\mathbb{R}^n \setminus \{0\}$ and, for each unit vector $u$, the matrix $D^2 h_L(u)$ of second derivatives is positive definite on $u^\perp$. That is, $\langle D^2 h_L(u) v, v \rangle > 0$ for all $v \ne 0$ with $\langle v, u \rangle = 0$.
:::

The direction $u$ itself must be left out. By @prop:euler-homogeneous, $\langle \nabla h_L(x), x \rangle = h_L(x)$ near $u$. The derivative of this identity is $D^2 h_L(x) x = 0$, so $D^2 h_L(u) u = 0$. For the ball, $D^2 |x|$ at a unit vector $u$ is $I - u u^{\mathsf T}$, the orthogonal projection onto $u^\perp$, so $B$ is of class $C^\infty_+$.

::: theorem thm:cbod-smooth-approximation (Approximation by smooth bodies) {lean="none: Mathlib does not have this statement"}
For each convex body $K$ and each $\varepsilon > 0$ there is a convex body $L$ of class $C^\infty_+$ with $d_H(K, L) \le \varepsilon$.
:::

The proof has four steps.

1. Average $h = h_K$ over small balls whose radius grows with $|x|$: $Th(x) = \int h(x + |x|z) \, \varphi(|z|) \, dz$.
2. The average keeps homogeneity and subadditivity, so $Th$ is the support function of a body near $K$.
3. The substitution $y = x + |x|z$ moves $x$ into a smooth kernel, so $Th$ is smooth off $0$.
4. Adding $\delta|x|$ adds $\delta(I - uu^{\mathsf T})$ to the second derivative at $u$, and this gives positive curvature.

::: proof
Let $K \subseteq RB$ and $0 < \delta < 1/2$. The function $g(s) = e^{-1/s}$ for $s > 0$, $g(s) = 0$ for $s \le 0$ is smooth (@exr:tay-bump, after @ex:tay-flat). Let $\varphi(r) = c \, g(\delta^2 - r^2)$, with $c > 0$ such that $\int_{\mathbb{R}^n} \varphi(|z|) \, dz = 1$. Then $z \mapsto \varphi(|z|)$ is smooth, nonnegative, and $0$ for $|z| \ge \delta$. Define $Th$ as in step 1.

Homogeneity and distance. For $\lambda \ge 0$ we have $h(\lambda x + |\lambda x| z) = \lambda h(x + |x|z)$, so $Th(\lambda x) = \lambda \, Th(x)$. By @eq:cbod-support-lipschitz, $|h(x + |x|z) - h(x)| \le R\delta|x|$ for $|z| \le \delta$, so $|Th(x) - h(x)| \le R\delta |x|$.

Subadditivity. Fix $x$ and $y$, and let $G(r) = \int h(x + y + rz) \, \varphi(|z|) \, dz$ for $r \in \mathbb{R}$. As an average of convex functions of $r$, $G$ is convex. The substitution $z \mapsto -z$ shows that $G$ is even. For $0 \le r < s$ we can write $r$ as a convex combination of $s$ and $-s$, so $G(r) \le G(s)$. With $|x + y| \le |x| + |y|$ and subadditivity of $h$,
$$ Th(x + y) = G(|x + y|) \le G(|x| + |y|) \le \int \big( h(x + |x|z) + h(y + |y|z) \big) \varphi(|z|) \, dz = Th(x) + Th(y) . $$
By @thm:cbod-support, $Th = h_{K'}$ for a convex body $K'$, and $d_H(K, K') \le R\delta$ by @prop:cbod-metric.

Smoothness. For $x \ne 0$ the substitution $y = x + |x|z$, @thm:cvar-linear and the translation invariance of Lebesgue measure give
$$ Th(x) = \int h(y) \, k(x, y) \, dy , \qquad k(x, y) = |x|^{-n} \Phi\big( (y - x) / |x| \big) , $$
with $\Phi(z) = \varphi(|z|)$. The kernel $k$ is smooth on $(\mathbb{R}^n \setminus \{0\}) \times \mathbb{R}^n$. Fix $x_0 \ne 0$ and let $|x - x_0| \le |x_0|/2$. Then $k(x, y) = 0$ unless $|y| \le (1 + \delta)|x| \le 3|x_0|$. Each partial derivative of $k$ in $x$ is continuous, so it is bounded on this compact set of pairs $(x, y)$, and $h$ is bounded on $3|x_0| B$. By @thm:mct-parameter-derivative, used once for each partial derivative, $Th$ has continuous partial derivatives of all orders near $x_0$.

Curvature. Let $H = Th + \delta |x|$, the support function of $L = K' + \delta B$. Then $d_H(K, L) \le (R + 1)\delta$. Fix a unit vector $u$. The function $Th$ is convex and of class $C^2$ on a ball about $u$ that misses $0$, so $D^2 Th(u)$ is positive semidefinite by @prop:ext-convex-hessian. For $v \perp u$ we get $\langle D^2 H(u) v, v \rangle \ge \delta \langle (I - uu^{\mathsf T}) v, v \rangle = \delta |v|^2$. So $L$ is of class $C^\infty_+$, and $\delta \le \varepsilon/(R + 1)$ gives $d_H(K, L) \le \varepsilon$.
:::

## Differences of support functions

A smooth function on the sphere is a difference of two support functions, one of them a multiple of $h_B = |x|$. So a statement that is linear in the support function extends to all $C^2$ functions on the sphere.

::: proposition prop:cbod-differences (Differences of support functions) {lean="none: Mathlib does not have the support function of a convex body"}
Let $f$ be a function of class $C^2$ on $S^{n-1}$. Then there are a convex body $K$ and a number $r \ge 0$ with $f = h_K - r h_B$ on $S^{n-1}$.
:::

::: proof
For $n = 1$ the sphere is $\{1, -1\}$. A function $g$ on $\mathbb{R}$ that is positively homogeneous is sublinear if and only if $g(1) + g(-1) \ge 0$. With $r = \max(|f(1)|, |f(-1)|)$, the extension of $f + r$ satisfies this.

Let $n \ge 2$ and $g = \bar f + r|x|$, with $r$ chosen below. Then $g$ is positively homogeneous and continuous. A positively homogeneous convex function is sublinear, since $g(x + y) = 2g\big(\frac{x + y}{2}\big) \le g(x) + g(y)$. So by @thm:cbod-support it suffices to show that $g$ is convex.

As for $h_L$ above, $D^2 \bar f(u) u = 0$ for unit $u$, and $D^2\bar f(u)$ is symmetric by @thm:schwarz. Let $M$ be the maximum of the operator norm of $D^2 \bar f$ on the sphere, and let $r \ge M$. For $v = \alpha u + w$ with $w \perp u$,
$$ \langle D^2 g(u) v, v \rangle = \langle D^2 \bar f(u) w, w \rangle + r |w|^2 \ge (r - M)|w|^2 \ge 0 . $$
The first derivatives of $g$ are homogeneous of degree $0$, so $D^2 g(x) = |x|^{-1} D^2 g(x/|x|)$, and $D^2 g(x)$ is positive semidefinite for all $x \ne 0$.

Let $a, b \in \mathbb{R}^n$ and $0 \le t \le 1$. If the line through $a$ and $b$ misses $0$, then $s \mapsto g(a + s(b - a))$ has a nonnegative second derivative on $\mathbb{R}$, so it is convex by @prop:convex-second-derivative. If the line passes through $0$, move $a$ and $b$ by a small vector that is not parallel to $b - a$. This is possible since $n \ge 2$. The convexity inequality for the moved points passes to the limit, since $g$ is continuous. So $g$ is convex, $g = h_K$, and $f = h_K - r$ on $S^{n-1}$.
:::

::: check chk:cbod-approximation
1. For which $m$ is $d_H(P_m, B) < 0.01$ by @eq:cbod-regular-polygons?
2. Why does $Th$ in the proof of @thm:cbod-smooth-approximation fail to be smooth at $0$ for $K = B$?
3. Show that the segment $[-e_1, e_1]$ in $\mathbb{R}^2$ is not of class $C^\infty_+$.
:::
