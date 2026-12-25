---
title: Regular and singular points
---

Let $V$ be an integral varifold with bounded mean curvature, and let $M$ be the support of $\lVert V \rVert$. A point $x \in M$ is *regular* if $M \cap B(x, s)$ is a submanifold of class $C^1$ and of dimension $m$ for some $s > 0$. The other points of $M$ are *singular*. How large is the set of the singular points?

::: corollary cor:vrfd-dense (Regular points are dense) {lean="none: Mathlib has no varifolds"}
Let $V$ be an integral varifold in $U$ with mean curvature bounded by $\Lambda$, and let $M$ be the support of $\lVert V \rVert$. The set of the regular points is open in $M$ and dense in $M$.
:::

::: proof
The set is open by definition. Let $\mu = \lVert V \rVert$ and $\Theta(x) = \Theta^m(\mu, x)$, and let $W \subset U$ be an open set that meets $M$. Then $\mu(W) > 0$. We look for a regular point in $W$.

*A smaller set with constant multiplicity.* The density is a positive integer at $\mu$-almost every point. Let $k$ be the least integer for which $\{ x \in W : \Theta(x) = k \}$ has positive weight. Then $\Theta \ge k$ almost everywhere in $W$, and by @cor:vrfd-density at every point of $M \cap W$. Choose $x \in M \cap W$ with $\Theta(x) = k$. The density is upper semicontinuous, so there is a ball $W' = B(x, s) \subset W$ with $\Theta < k + 1$ in $W'$. Hence $\Theta = k$ almost everywhere in $W'$.

*Division by $k$.* The varifold $V' = \frac1k V$ in $W'$ has the density $1$ almost everywhere, so it is integral, and it has the same support and the same $\vec H$. By @cor:hcov-lebesgue-points almost every $x' \in M \cap W'$ is a Lebesgue point of $y \mapsto P_{T_yM}$. For such an $x'$ with density $1$ and $T = T_{x'}M$, the excess of $V'$ in $B(x', r)$ with respect to $T$ tends to $0$ for $r \to 0$. The quotient $\frac{\lVert V' \rVert(B(x', r))}{\omega_m r^m}$ tends to $1$, and $\Lambda r \to 0$. So @thm:vrfd-allard applies to $V'$ in $B(x', r)$ for small $r$, and $x'$ is regular.
:::

A dense open set can have a small measure. So the corollary does not say that almost every point is regular, and for a bounded mean curvature this is false.

::: example ex:vrfd-big-singular (A singular set of positive measure)
Let $K \subset \mathbb{R}^m$ be a compact set with positive measure and without interior points, for example a product of Cantor sets of positive length. There is a function $u \ge 0$ of class $C^\infty$ on $\mathbb{R}^m$ with bounded derivatives and $\{ u = 0 \} = K$. To find it, cover the complement of $K$ by countably many balls $B_j$, take smooth functions $b_j$ that are positive exactly on $B_j$, and add them with small factors. Let $T = \mathbb{R}^m \times \{0\}$, and let $V$ be the sum of $\mathbf{v}(T)$ and $\mathbf{v}(\operatorname{graph} u)$ in $\mathbb{R}^{m+1}$.

Both parts have bounded mean curvature, so @eq:vrfd-bounded-curvature holds for $V$. The tangent planes of the two parts agree on $K$, since $u$ has a minimum there. So $V$ is integral, with the multiplicity $2$ on $K \times \{0\}$ and $1$ elsewhere.

Every point $x$ of $K \times \{0\}$ is singular. Suppose that the support $M$ is an $m$-dimensional submanifold near $x$. It contains the $m$-dimensional plane $T$, so it is equal to $T$ near $x$. But every ball around $x$ contains points of the graph with $u > 0$. This is a contradiction. The singular set has the measure $\mathcal{H}^m(K) > 0$.
:::

This varifold is not stationary. The regular points are those near which one sheet lies apart from the other.

## Magnification of a point

Let $V$ have bounded mean curvature and let $x \in U$. A limit of the varifolds $(\eta_{x, r_j})_\# V$ for a sequence $r_j \to 0$ is a *tangent varifold* of $V$ at $x$.

::: proposition prop:vrfd-tangent-varifold (Tangent varifolds have conical weight) {lean="none: Mathlib has no varifolds"}
Every sequence $r_j \to 0$ has a subsequence for which $(\eta_{x,r_j})_\# V$ converges to a varifold $V_0$ in $\mathbb{R}^n$. It is stationary, $\lVert V_0 \rVert(B(0, r)) = \Theta^m(\lVert V \rVert, x) \, \omega_m r^m$ for all $r > 0$, and $\lVert V_0 \rVert(\lambda A) = \lambda^m \lVert V_0 \rVert(A)$ for all Borel sets $A$ and $\lambda > 0$.
:::

::: proof
By @cor:vrfd-density the masses of $V_j = (\eta_{x, r_j})_\# V$ in $B(0, r)$ converge to $\Theta^m(\lVert V \rVert, x) \, \omega_m r^m$. The mean curvature of $V_j$ is bounded by $\Lambda r_j \to 0$. The $V_j$ live on open sets that grow to $\mathbb{R}^n$. So @thm:vrfd-compactness and a diagonal sequence give a stationary limit $V_0$. It has these masses, because $\Theta^m(\lVert V \rVert, x) \, \omega_m r^m$ is continuous in $r$. Its quotient is constant, and @thm:vrfd-monotonicity gives $P_{S^\perp} y = 0$ for $V_0$-almost every $(y, S)$.

Let $\psi$ be a $C^1$ function on $\mathbb{R}^n \setminus \{0\}$ with $\psi(\lambda y) = \psi(y)$ for $\lambda > 0$, and let $g \in C_c^1((0, \infty))$. For the field $X = g(|y|) \psi(y) y$ and $P_S y = y$ we get $\operatorname{div}_S X = \psi \cdot (m g + |y| g')$, because $P_S y \cdot \nabla \psi = y \cdot \nabla \psi = 0$. Let $\nu$ be the image of the measure $\psi \lVert V_0 \rVert$ under $y \mapsto |y|$. Then $\int (m g + s g') \, d\nu(s) = 0$. With $g(s) = s^{-m} k(s)$ this is $\int k'(s) s^{1-m} \, d\nu(s) = 0$ for all $k \in C_c^1((0, \infty))$. So $d\nu = c \, s^{m-1} ds$ with a constant $c$. This holds for every $\psi$, and it is the last claim for sets $A$ without the point $0$. The point $0$ has the weight $0$.
:::

If $V$ is integral, then $V_0$ is integral by @thm:vrfd-integral-compactness. So its weight determines it, and dilations do not change it: it is a cone. For a general varifold the planes can change from one scale to the next.

At a regular point the only tangent varifold is the tangent plane with a constant multiplicity. For three half-planes and a point of the edge the tangent varifold is $V$ itself. Taylor studied soap films in $\mathbb{R}^3$ as sets of a class defined by Almgren. They have only two kinds of singular tangent cones: three half-planes, and the cone over the edges of a regular tetrahedron [@taylor1976].

## What is open

Let $V$ be an integral varifold that is *stationary*. Has its singular set the measure $\mathcal{H}^m$ zero? In 2025 Brena, Decio and De Lellis listed this as an open conjecture, and as a stronger one that the dimension is at most $m - 1$ [@brenadeciodelellis2025]. The three half-planes have a singular set of dimension $m - 1$, so no better bound is possible. Two preprints of OpenAI claim proofs: of the measure zero in September 2026 [@openai2026sa], and of the bound for the dimension in October 2026 [@openai2026sb]. They are not refereed, and nothing in this book depends on them. For surfaces of *least* area much more is known. Chapter 11 treats the case of hypersurfaces.

::: check chk:vrfd-singular
1. Why does the proof of @cor:vrfd-dense divide by $k$ and not by the density at each point?
2. Let $V$ be two lines in the plane that cross at $0$. Find the singular set and all tangent varifolds at $0$.
3. Is every point of density $1$ regular, for a stationary integral varifold?
:::
