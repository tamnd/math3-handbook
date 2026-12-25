---
title: The first variation
---

A soap film is at rest if no small motion makes its area smaller. To test this we move the space with a vector field and take the derivative of the area. @fig:vrfd-variation shows a curve and its image under a small motion.

Let $X \in C_c^1(U; \mathbb{R}^n)$ be a vector field. The *divergence of $X$ along the plane $S$* is
$$ \operatorname{div}_S X(x) = \operatorname{tr}(P_S \, DX(x)) = \sum_{i=1}^m \tau_i \cdot DX(x) \tau_i , $$ {#eq:vrfd-divergence}
where $\tau_1, \dots, \tau_m$ is an orthonormal basis of $S$. For $m = n$ this is the ordinary divergence.

::: figure fig:vrfd-variation {fig=n20-vrfd-variation width=0.95}
(a) An arc and its image under $\varphi_t = \mathrm{id} + tX$, with the field $tX$ drawn as arrows. (b) The vector $\vec H$ of a circle points to the center. A field that points outward makes the circle longer. (c) For a segment the first variation sees only the two ends, with the outer unit vectors.
:::

::: theorem thm:vrfd-first-variation (The derivative of the mass) {lean="none: Mathlib has no varifolds"}
Let $V$ be an $m$-dimensional varifold in $U$, let $X \in C_c^1(U; \mathbb{R}^n)$, and let $K \subset U$ be a compact set that contains the support of $X$. For small $|t|$ the map $\varphi_t(x) = x + tX(x)$ is a diffeomorphism of $U$ onto itself with $\varphi_t(K) = K$, and
$$ \frac{d}{dt} \Big|_{t = 0} \lVert (\varphi_t)_\# V \rVert(K) = \int \operatorname{div}_S X(x) \, dV(x, S) . $$ {#eq:vrfd-first-variation}
:::

::: proof
*The maps.* Extend $X$ by $0$ to $\mathbb{R}^n$. It is of class $C^1$ and has a Lipschitz constant $L$. Let $|t| L < 1$. Then $|\varphi_t(x) - \varphi_t(y)| \ge (1 - |t|L) |x - y|$, so $\varphi_t$ is injective and its derivative is invertible. The image of $\mathbb{R}^n$ is open by the inverse function theorem. It is closed, because $|\varphi_t(x)| \to \infty$ for $|x| \to \infty$. So $\varphi_t$ is a diffeomorphism of $\mathbb{R}^n$. It is the identity outside the support of $X$, hence it maps the support onto itself. So it maps $K$ onto $K$ and $U$ onto $U$.

*The Jacobian.* Let $\tau_1, \dots, \tau_m$ be an orthonormal basis of $S$. Then $D\varphi_t \tau_i = \tau_i + t \, DX \tau_i$, and
$$ J_S \varphi_t(x)^2 = \det \big( \delta_{ij} + t (\tau_i \cdot DX \tau_j + \tau_j \cdot DX \tau_i) + t^2 \, DX\tau_i \cdot DX\tau_j \big) = 1 + 2t \operatorname{div}_S X(x) + t^2 R , $$
where $|R|$ has a bound that depends only on $n$ and $\sup |DX|$, for $|t| \le 1$. So $J_S \varphi_t(x) = 1 + t \operatorname{div}_S X(x) + t^2 R'$ for small $|t|$, with $|R'| \le C$ for all $x$ and $S$.

*The mass.* By @eq:vrfd-image and $\varphi_t^{-1}(K) = K$ we have $\lVert (\varphi_t)_\# V \rVert(K) = \int_{K \times \mathbf{G}(n, m)} J_S \varphi_t(x) \, dV$. This is $\lVert V \rVert(K) + t \int \operatorname{div}_S X \, dV$ up to an error of at most $C t^2 \lVert V \rVert(K)$.
:::

Other motions $\varphi_t = \mathrm{id} + tX + o(t)$, with $o(t)$ in the $C^1$ norm, give the same derivative. So the flow of $X$ gives it too.

::: definition def:vrfd-first-variation (First variation) {lean="none: Mathlib has no varifolds"}
The **first variation of a varifold** $V$ is the linear map
$$ \delta V(X) = \int \operatorname{div}_S X(x) \, dV(x, S) \qquad \text{for } X \in C_c^1(U; \mathbb{R}^n) . $$ {#eq:vrfd-delta}
For open $W \subset U$ let $|\delta V|(W) = \sup \{ \delta V(X) : X \in C_c^1(W; \mathbb{R}^n), \, |X| \le 1 \}$. The first variation is *locally bounded* if $|\delta V|(W) < \infty$ for every open $W \Subset U$. If $\delta V = 0$, then $V$ is a **stationary varifold**.
:::

If $\delta V$ is locally bounded, then it extends by density to $C_c(U; \mathbb{R}^n)$, and @thm:hcov-vector-riesz represents it by a vector measure. Of most use is the case in which this measure has a density with respect to the weight.

::: definition def:vrfd-mean-curvature (Generalized mean curvature) {lean="none: Mathlib has no varifolds"}
Let $\vec H \colon U \to \mathbb{R}^n$ be locally integrable for $\lVert V \rVert$. If
$$ \delta V(X) = - \int \vec H \cdot X \, d\lVert V \rVert \qquad \text{for all } X \in C_c^1(U; \mathbb{R}^n) , $$ {#eq:vrfd-mean-curvature}
then $\vec H$ is the **generalized mean curvature** of $V$. Let $\Lambda \ge 0$. The varifold $V$ has *mean curvature bounded by $\Lambda$* if it has such an $\vec H$ with $|\vec H| \le \Lambda$ almost everywhere for $\lVert V \rVert$.
:::

The vector $\vec H$ is unique up to a null set of $\lVert V \rVert$. The definition says that $\delta V$ has no other part. Equivalent to a mean curvature bounded by $\Lambda$ is the inequality
$$ |\delta V(X)| \le \Lambda \int |X| \, d\lVert V \rVert \qquad \text{for all } X \in C_c^1(U; \mathbb{R}^n) . $$ {#eq:vrfd-bounded-curvature}
Indeed @eq:vrfd-bounded-curvature gives $|\delta V|(W) \le \Lambda \lVert V \rVert(W)$ for open $W$. So the measure of @thm:hcov-vector-riesz is absolutely continuous with respect to $\lVert V \rVert$, and its density is at most $\Lambda$ by @thm:hcov-differentiation. We prefer @eq:vrfd-bounded-curvature in proofs. It passes to limits, and it does not say in which direction $\vec H$ points.

## Smooth surfaces

For a smooth surface the sign in @eq:vrfd-mean-curvature gives the usual vector. Let $M \subset U$ be a relatively closed submanifold of class $C^2$, possibly with a boundary $\partial M$. Let $\tau_1, \dots, \tau_m$ be tangent fields of class $C^1$ near $x \in M$ that are orthonormal at each point. The *mean curvature vector* is
$$ \vec H = \Big( \sum_{i=1}^m D_{\tau_i} \tau_i \Big)^\perp , $$ {#eq:vrfd-smooth-curvature}
where $\perp$ denotes the part orthogonal to $T_xM$. The *outer conormal* $\nu$ at a point of $\partial M$ is the unit vector tangent to $M$, orthogonal to $\partial M$, that points out of $M$.

::: proposition prop:vrfd-smooth (The first variation of a smooth surface) {lean="none: Mathlib has no varifolds"}
For $V = \mathbf{v}(M)$ and $X \in C_c^1(U; \mathbb{R}^n)$
$$ \delta V(X) = - \int_M \vec H \cdot X \, d\mathcal{H}^m + \int_{\partial M} X \cdot \nu \, d\mathcal{H}^{m-1} . $$ {#eq:vrfd-smooth}
:::

::: proof
Both sides are linear in $X$. By a partition of unity we can assume that the support of $X$ lies in the image of one chart $g \colon G \to M$ of class $C^2$, where $G$ is open in $\mathbb{R}^m$ or in the half-space $u_m \ge 0$. Write $X = X^T + X^\perp$ with the parts tangent and normal to $M$. Both are of class $C^1$ on $M$.

*The normal part.* From $X^\perp \cdot \tau_i = 0$ we get $\tau_i \cdot D_{\tau_i} X^\perp = - X^\perp \cdot D_{\tau_i} \tau_i$. The sum over $i$ is $\operatorname{div}_{T_xM} X^\perp = - X \cdot \vec H$. In particular $\vec H$ does not depend on the choice of the fields $\tau_i$.

*The tangential part.* Let $g_{ij} = \partial_i g \cdot \partial_j g$, let $(g^{ij})$ be the inverse matrix and $\gamma = \sqrt{\det(g_{ij})}$. Write $X^T = \sum_i a_i \partial_i g$ with functions $a_i$ of class $C^1$ and with compact support in $G$. The divergence along the tangent plane is
$$ \sum_{i, j} g^{ij} \, \partial_i X^T \cdot \partial_j g = \sum_i \partial_i a_i + \sum_k a_k \sum_{i,j} g^{ij} \, \partial_i \partial_k g \cdot \partial_j g = \sum_i \partial_i a_i + \sum_k a_k \frac{\partial_k \gamma}{\gamma} , $$
because $\partial_k g_{ij} = \partial_i \partial_k g \cdot \partial_j g + \partial_j \partial_k g \cdot \partial_i g$ and $\partial_k \log \gamma = \frac12 \sum_{i,j} g^{ij} \partial_k g_{ij}$. So the integral over $M$ is $\int_G \sum_i \partial_i(\gamma a_i) \, du$. This is $0$ if $G$ is open in $\mathbb{R}^m$. In the half-space it is $- \int_{\{u_m = 0\}} \gamma a_m \, du'$. There the outer conormal is $\nu = - (g^{mm})^{-1/2} \sum_j g^{mj} \partial_j g$, so $X \cdot \nu = - a_m (g^{mm})^{-1/2}$. The area element of $\partial M$ is $\gamma \sqrt{g^{mm}} \, du'$ by the rule of Cramer. The product is $- \gamma a_m \, du'$.
:::

::: example ex:vrfd-circle (A circle and a segment)
*Circle.* Let $M$ be the circle of radius $R$ around $0$ in the plane. With $\tau = (-\sin \frac{s}{R}, \cos \frac{s}{R})$ at the arc length $s$, the derivative of $\tau$ is $\vec H = - \frac{x}{R^2}$. It points to the center and has the length $\frac1R$. As a test take a field $X$ that is $x$ near the circle. Then $\operatorname{div}_S X = 1$, so $\delta \mathbf{v}(M)(X) = 2\pi R$. The other side of @eq:vrfd-mean-curvature is $\int_M \frac{x}{R^2} \cdot x \, d\mathcal{H}^1 = 2\pi R$. This is also the derivative of the length $2\pi R(1 + t)$. The package `varifolds` makes the same test with a polygon of $2000$ corners.

*Segment.* Let $M$ be the segment from $a$ to $b$ with the unit vector $\tau = \frac{b - a}{|b - a|}$. Here $\vec H = 0$, and $\nu = \tau$ at $b$ and $\nu = -\tau$ at $a$. So
$$ \delta \mathbf{v}(M)(X) = X(b) \cdot \tau - X(a) \cdot \tau . $$ {#eq:vrfd-segment}
In an open set $U$ that does not contain $a$ and $b$ the segment is stationary. In $\mathbb{R}^2$ it is not, and it has no generalized mean curvature either: $\delta \mathbf{v}(M)$ has point masses at $a$ and $b$, and $\lVert \mathbf{v}(M) \rVert$ has none.
:::

::: example ex:vrfd-rays (Rays and half-planes with weights)
Let $u_1, \dots, u_k$ be different unit vectors in $\mathbb{R}^n$, let $\theta_i > 0$, and let $V$ be the sum of the varifolds $\mathbf{v}(\{ s u_i : s > 0 \}, \theta_i)$. By @eq:vrfd-segment, $\delta V(X) = - X(0) \cdot \sum_i \theta_i u_i$. So $V$ is stationary if and only if
$$ \sum_i \theta_i u_i = 0 . $$ {#eq:vrfd-balance}
The three rays with $120°$ and the two crossing lines have this property. A network of straight segments with weights is stationary away from its end points if and only if @eq:vrfd-balance holds at each inner node.

In $\mathbb{R}^3$ replace each ray by the half-plane $\{ s u_i + t e_3 : s > 0, \, t \in \mathbb{R} \}$ with $u_i \perp e_3$. By @eq:vrfd-smooth the first variation is $- \int_{\mathbb{R}} X(t e_3) \cdot \sum_i \theta_i u_i \, dt$. Three half-planes with angles of $120°$ are stationary. No density $\theta$ and no orientation has to be chosen on the edge, since it is a null set.
:::

::: example ex:vrfd-zigzag-variation (The first variation of the zigzags)
At each of the $2k - 1$ inner corners of $Z_k$ the two unit vectors along the sides are orthogonal, so their sum has the length $\sqrt2$. Hence $|\delta \mathbf{v}(Z_k)|(\mathbb{R}^2) = (2k - 1) \sqrt2 + 2$, and this is not bounded. The limit $V$ of @eq:vrfd-zigzag is worse. The matrices $P_{S_+}$ and $P_{S_-}$ have the sum $1$, the unit matrix. So
$$ \delta V(X) = \frac{1}{\sqrt2} \int_0^1 (\partial_1 X_1 + \partial_2 X_2)(s, 0) \, ds . $$
The derivative $\partial_2 X_2$ goes across the segment and can be large when $|X| \le 1$. So $\delta V$ is not locally bounded.
:::

::: pitfall pit:vrfd-perpendicular (Is the vector orthogonal to the surface?)
For a smooth surface $\vec H$ is orthogonal to the tangent plane. For a rectifiable varifold this can fail. Take $\theta = e^{x}$ on the line $\mathbb{R}$, with $m = n = 1$. Then $\delta V(X) = \int X' e^x \, dx = - \int X e^x \, dx$, so $\vec H = 1$, a tangent vector. For *integral* varifolds with a generalized mean curvature Brakke proved that $\vec H$ is orthogonal to the surface almost everywhere [@brakke1978]. We do not use this result. All proofs below work with @eq:vrfd-bounded-curvature.
:::

::: check chk:vrfd-first-variation
1. Compute $\operatorname{div}_S X$ for a constant field $X = e$, and for $X = \zeta e$ with a function $\zeta$.
2. A segment has the multiplicity $2$ on its left half and $1$ on its right half. Find its first variation at the point in the middle.
3. The unit sphere in $\mathbb{R}^3$ has $\vec H = -2x$. Which sign has $\delta V(X)$ for a field that points into the ball?
:::
