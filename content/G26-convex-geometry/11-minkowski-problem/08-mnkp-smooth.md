---
title: Smooth bodies and new problems
---

For a smooth body, the surface area measure has a density, and this density is the reciprocal of the Gauss curvature. We prove this, we state the main results on the equation that follows, and we tell three problems that grew out of the Minkowski problem.

## Curvature as a density

In this section $K$ is a convex body in $\mathbb{R}^n$, $n \ge 2$, such that $h_K$ is of class $C^2$ on $\mathbb{R}^n \setminus \{0\}$ and $H_K(u)$ is positive definite on $u^\perp$ for each unit vector $u$. Here $H_K(u)$ is the restriction of $D^2 h_K(u)$ to $u^\perp$, as in @sec:mixv-smooth. The bodies of class $C^\infty_+$ (@def:cbod-smooth-body) have these properties. We put $G(u) = \nabla h_K(u)$ for $u \in S^{n-1}$.

::: proposition prop:mnkp-gauss-curvature (Surface area measure and Gauss curvature) {lean="none: Mathlib has no support function of a convex body and no Gauss curvature"}
Let $K$ be as above.

1. $G$ is a bijection of $S^{n-1}$ onto $\partial K$. Each boundary point $x$ has exactly one outer unit normal $\nu(x)$, and $\nu = G^{-1}$.
2. Let $x = G(u)$. There is a map $\Psi$ of class $C^1$ on an open neighborhood $U$ of $x$ with $\Psi = \nu$ on $U \cap \partial K$. The derivative $D\Psi(x)$ maps $u^\perp$ onto $u^\perp$, and there it is $H_K(u)^{-1}$. This restriction does not depend on the choice of $\Psi$.
3. Let $\kappa(x) = 1 / \det H_K(\nu(x))$, the determinant of the map in part 2. Then $S_K$ has the density $u \mapsto 1/\kappa(G(u))$ with respect to $\sigma$.
:::

Here $H_K(u)^{-1}$ is the Weingarten map of $\partial K$ at $x$. Its eigenvalues are the principal curvatures, and $\kappa(x)$ is the Gauss curvature. Volume G3 gives these words for all surfaces.

::: proof
Part 1. The proof of @thm:mixv-smooth, Step 1, shows the following for a body whose $H(u)$ is positive definite for each $u$. Each boundary point is $G(u)$ for one unit vector $u$, and $u$ is the only outer unit normal there. By @cor:cbod-gradient, $G(u)$ is the only point of $F(K, u)$. So $G$ maps $S^{n-1}$ onto $\partial K$, it is one to one, and $\nu(G(u)) = u$.

Part 2. On $\mathbb{R}^n \setminus \{0\}$ put $F(y) = \nabla h_K(y) + (|y| - 1) \, y / |y|$. This map is of class $C^1$, and $F = G$ on $S^{n-1}$. The second term has the derivative $u u^{\mathsf T}$ at the unit vector $u$, since its first factor is $0$ there. So $DF(u) = D^2 h_K(u) + u u^{\mathsf T}$. This map is $H_K(u)$ on $u^\perp$ and sends $u$ to $u$, since $D^2 h_K(u) u = 0$. So it is invertible.

By the inverse function theorem (@thm:inverse-function) there are open sets $V \ni u$ and $U \ni x$ such that $F$ is a bijection of $V$ onto $U$ with an inverse $\Psi$ of class $C^1$. Let $z \in U \cap \partial K$. We claim $\Psi(z) = \nu(z)$. The point $v = \nu(z)$ satisfies $F(v) = z$, so it suffices that $v \in V$. The normal map $\nu = G^{-1}$ is continuous, since $G$ is a continuous bijection of a compact space onto a Hausdorff space. So $\nu(z) \in V$ when $U$ is small, and we shrink $U$ and $V$ to have this.

$D\Psi(x) = DF(u)^{-1}$ maps $u^\perp$ onto $u^\perp$ as $H_K(u)^{-1}$. Let $\Psi'$ be a second map with the same property, and let $w \in u^\perp$. Choose a curve $\gamma$ on $S^{n-1}$ with $\gamma(0) = u$ and $\gamma'(0) = H_K(u)^{-1} w$. Then $G \circ \gamma$ is a curve in $\partial K$ with velocity $w$ at $0$. Since $\Psi$ and $\Psi'$ agree on $\partial K$, the chain rule gives $D\Psi(x) w = D\Psi'(x) w = \gamma'(0)$.

Part 3. By part 1 of @thm:mixv-smooth, $S_K$ has the density $\det H_K(u)$, and $\det H_K(u) = 1/\kappa(G(u))$ by the definition of $\kappa$.
:::

In the plane let $g(\theta) = h_K(\cos\theta, \sin\theta)$. After @thm:mixv-smooth we saw that $\det H_K(u) = g + g''$. So $g + g''$ is the radius of curvature of the boundary at the point with normal angle $\theta$.

::: example ex:mnkp-ellipsoid-density
Let $A$ be a symmetric positive definite matrix, and let $E = AB$, an ellipsoid. We find the density of $S_E$ and check the volume.

By @prop:cbod-support-rules, $h_E(y) = h_B(A y) = |A y|$. Put $r = |A u|$ for a unit vector $u$, $w = A u / r$ and $z = A^{-1} u$. Then $\nabla h_E(y) = A^2 y / |A y|$, and
$$ D^2 h_E(u) = \frac{1}{r} A (I - w w^{\mathsf T}) A . $$
Since $D^2 h_E(u)$ maps $u^\perp$ into $u^\perp$ and sends $u$ to $0$, the determinant of $H_E(u)$ equals $\det(D^2 h_E(u) + u u^{\mathsf T})$. With $u u^{\mathsf T} = A z z^{\mathsf T} A$ this is
$$ \det H_E(u) = \frac{\det(A)^2}{r^n} \det\big( I - w w^{\mathsf T} + r z z^{\mathsf T} \big) . $$
The last matrix $M$ is the identity on the vectors orthogonal to $w$ and $z$. Since $r \langle z, w \rangle = 1$, it maps $w$ to $z$ and $z$ to $-w/r + (1 + r|z|^2) z$. On the plane of $w$ and $z$ its determinant is $1/r$, and if $w$ and $z$ are parallel, $M = I + (1/r - 1) w w^{\mathsf T}$ also has determinant $1/r$. So
$$ \det H_E(u) = \frac{\det(A)^2}{|A u|^{n+1}}, \qquad \kappa(\nabla h_E(u)) = \frac{|A u|^{n+1}}{\det(A)^2} . $$
For $A = \operatorname{diag}(2, 1)$ and $u = e_1$ this gives the radius of curvature $4/8 = 1/2$ at the vertex $(2, 0)$ of the ellipse $x^2/4 + y^2 \le 1$.

Check of the volume. By a linear change of variables (@thm:cvar-linear), the Gaussian integral (@prop:cvar-gaussian) and polar coordinates (@thm:cvar-polar),
$$ \frac{\pi^{n/2}}{\det A} = \int_{\mathbb{R}^n} e^{-|A y|^2} \, dy = \int_{S^{n-1}} \int_0^\infty t^{n-1} e^{-t^2 |A u|^2} \, dt \, d\sigma(u) = \frac{\Gamma(n/2)}{2} \int_{S^{n-1}} \frac{d\sigma(u)}{|A u|^n} . $$
With $\sigma(S^{n-1}) = 2 \pi^{n/2} / \Gamma(n/2)$ (@prop:cvar-sphere-area) we get $\int |A u|^{-n} \, d\sigma = \sigma(S^{n-1}) / \det A$. Part 1 of @prop:mnkp-area-measure then gives
$$ \operatorname{vol}(E) = \frac{1}{n} \int_{S^{n-1}} |A u| \, \frac{\det(A)^2}{|A u|^{n+1}} \, d\sigma(u) = \frac{\det(A) \, \sigma(S^{n-1})}{n} = \kappa_n \det A , $$
which is right.
:::

## The equation and its smooth solutions

By part 3, the problem for a measure $f \sigma$ with a positive continuous $f$ asks for $h_K$ with $\det H_K = f$ on $S^{n-1}$. With the covariant second derivatives $h_{ij}$ of G3 this reads $\det(h_{ij} + h \delta_{ij}) = f$, an equation of Monge-Ampère type [@loftinwangyang2010, Section 11.6]. If $\int u f(u) \, d\sigma(u) = 0$, it has a weak solution by @thm:mnkp-general, unique up to a translation by @thm:mnkp-uniqueness. Is this solution smooth?

In the theorem we use the Hölder classes. Let $0 < \alpha < 1$. A function on an open set of $\mathbb{R}^n$ is of class $C^{m, \alpha}$ if its derivatives of order at most $m$ exist and are continuous. In addition, each derivative $\phi$ of order $m$ must satisfy $|\phi(y) - \phi(y')| \le C |y - y'|^\alpha$ on each compact subset. The constant $C$ can change with the subset.

::: theorem thm:mnkp-regularity (Regularity, after Cheng and Yau) {lean="none: Mathlib has no support function and no Minkowski problem"}
Let $K$ be as at the start of this section, and let $f_K$ be the function on $\mathbb{R}^n \setminus \{0\}$ that is homogeneous of degree $-n-1$ and equals $\det H_K$ on $S^{n-1}$. If $k \ge 3$ and $f_K$ is of class $C^k$, then $h_K$ is of class $C^{k+1, \alpha}$ on $\mathbb{R}^n \setminus \{0\}$ for each $\alpha \in (0, 1)$.
:::

We do not prove this theorem. It is Theorem 1 of [@loftinwangyang2010, Section 12.1], which credits it to Cheng and Yau [@chengyau1976]. The same place says that Pogorelov proved it independently, and that results of Evans and Krylov extend it to $k \ge 2$. The sketch of the proof in Section 12.2 there also gives existence by the continuity method. Each positive $\phi$ of class $C^k$, $k \ge 3$, with $\int u \phi \, d\sigma = 0$ is the density of a body with $h_K$ of class $C^{k+1, \alpha}$.

## New problems

*The $L_p$ and the logarithmic problems.* Let $0 \in \operatorname{int} K$ and $p \in \mathbb{R}$. The $L_p$ surface area measure $S_p(K, \cdot)$ is the measure with the density $h_K^{1-p}$ with respect to $S_K$. [@boroczkylutwakyangzhang2013, formula (1.3)] writes it as an integral over $\partial K$. For $p = 1$ it is $S_K$. For $p = 0$, $V_K = \frac{1}{n} S_0(K, \cdot)$ is the cone-volume measure. Its mass is $\operatorname{vol}(K)$ by part 1 of @prop:mnkp-area-measure. For a polytope, $V_K$ has the atom $\frac{1}{n} h_K(u_i) \operatorname{vol}_{n-1}(F_i)$ at the normal $u_i$ of the facet $F_i$. This is the volume of the cone from $0$ over $F_i$. The $L_p$ Minkowski problem asks which measures are $S_p(K, \cdot)$ for some $K$. Lutwak introduced the $L_p$ measures and solved the problem for even measures when $p > 1$ and $p \ne n$ [@lutwak1993], as [@boroczkylutwakyangzhang2013, Section 1] reports.

A finite Borel measure $\mu$ on $S^{n-1}$ satisfies the *subspace concentration condition* if each linear subspace $\xi$ with $0 < \dim \xi < n$ has
$$ \mu(\xi \cap S^{n-1}) \le \frac{\dim \xi}{n} \, \mu(S^{n-1}) , $$
and if equality for $\xi$ gives a complementary subspace $\xi'$ such that $\mu$ is concentrated on $S^{n-1} \cap (\xi \cup \xi')$. Böröczky, Lutwak, Yang and Zhang proved the following [@boroczkylutwakyangzhang2013, Theorem 1.1]. A nonzero finite even Borel measure on $S^{n-1}$ is the cone-volume measure of a convex body $K = -K$ if and only if it satisfies the subspace concentration condition. For the cube $[-1, 1]^n$ each of the $2n$ cones has the volume $2^n / (2n)$. The line through $e_1$ carries the mass $2^n / n = \frac{1}{n} \operatorname{vol}$, so equality holds, and the measure is concentrated on that line and its orthogonal complement.

The same authors conjectured the *logarithmic Brunn-Minkowski inequality*. For a positive continuous function $f$ on $S^{n-1}$ let $W[f]$ be the intersection of the half-spaces $\{x : \langle x, u \rangle \le f(u)\}$, $u \in S^{n-1}$. The conjecture says that bodies $K = -K$ and $L = -L$ with interior points satisfy
$$ \operatorname{vol}\big( W[h_K^{1-\lambda} h_L^\lambda] \big) \ge \operatorname{vol}(K)^{1-\lambda} \operatorname{vol}(L)^\lambda, \qquad 0 \le \lambda \le 1 . $$
A preprint of OpenAI of 23 September 2026 claims a proof in every dimension [@openai2026logbm, Theorem 1.1]. Its introduction credits the conjecture to Böröczky, Lutwak, Yang and Zhang, and their proof of the planar case. We have not checked the preprint, and for this book the statement stays a conjecture.

*Petty's inequalities.* Petty proved that every convex body $K$ with interior points satisfies
$$ \operatorname{vol}(K)^{n-1} \operatorname{vol}\big( (\Pi K)^\circ \big) \le \Big( \frac{\kappa_n}{\kappa_{n-1}} \Big)^n , $$
with equality exactly for the ellipsoids. Here $(\Pi K)^\circ$ is the polar body of @sec:plbd-polar. [@lutwakyangzhang2000, Section 1] states this inequality with a projection body that is smaller by the factor $\kappa_{n-1}$, so that its right side is $\kappa_n^n$. The same place credits the proof to Petty, and the sharp lower bound, which simplices attain, to Zhang. Petty's conjecture of @sec:mnkp-projections is a lower bound for $\operatorname{vol}(\Pi K) / \operatorname{vol}(K)^{n-1}$ by its value $\kappa_{n-1}^n \kappa_n^{2-n}$ at the ellipsoids [@petty1972]. It is stronger than the inequality above: the Blaschke-Santaló inequality (@thm:plbd-blaschke-santalo) for the symmetric body $\Pi K$ gives $\operatorname{vol}((\Pi K)^\circ) \le \kappa_n^2 / \operatorname{vol}(\Pi K)$, and the two bounds multiply to $(\kappa_n / \kappa_{n-1})^n$.

::: check chk:mnkp-smooth

1. Find the density of $S_{rB}$ and the Gauss curvature of the sphere of radius $r$.
2. Find the radius of curvature of the ellipse $x^2/9 + y^2/4 \le 1$ at the point $(0, 2)$.
3. For which $\alpha, \beta > 0$ is $\alpha(\delta_{e_1} + \delta_{-e_1}) + \beta(\delta_{e_2} + \delta_{-e_2})$ the cone-volume measure of a symmetric body in the plane? Which body?
:::
