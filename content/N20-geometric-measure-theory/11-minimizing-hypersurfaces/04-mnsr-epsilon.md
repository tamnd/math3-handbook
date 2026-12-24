---
title: Small excess implies smooth
---

When is the boundary of a minimizer near a point the graph of a Lipschitz function? Chapter 10 has an answer for varifolds: Allard's theorem. It asks for a small tilt excess and for a mass that is close to the area of one plane. For a minimizer the second condition follows from the first one, if we measure the tilt with the normal.

::: definition def:mnsr-regular (Regular and singular points) {lean="none: Mathlib has no sets of finite perimeter"}
Let $E$ be a minimizer in $U$. A point $x \in U \cap \partial E$ is *regular* if it has a neighborhood in which $\partial E$ is a hypersurface of class $C^\infty$ and $E$ is one side of it. The set of the regular points is $\operatorname{reg}(E)$. The **singular set** of $E$ is
$$ \operatorname{sing}(E) = (U \cap \partial E) \setminus \operatorname{reg}(E) . $$ {#eq:mnsr-singular-set}
:::

The set $\operatorname{reg}(E)$ is open in $U \cap \partial E$, so $\operatorname{sing}(E)$ is closed in $U$. By @thm:mnsr-lipschitz-smooth it is enough for a regular point that $\partial E$ is near $x$ a hypersurface of class $C^1$, or the graph of a Lipschitz function in some direction.

## The boundary is a stationary varifold

::: lemma lem:mnsr-varifold (The varifold of a minimizer) {lean="none: Mathlib has no varifolds"}
Let $E$ be a minimizer in $U$. Then $V_E = \mathbf{v}(\partial^*E)$ is an integral varifold with multiplicity $1$ in $U$. Its weight is $|D1_E|$, with the support $U \cap \partial E$, and it is stationary.
:::

::: proof
By @thm:fper-degiorgi the set $\partial^*E$ is $(n-1)$-rectifiable, and $|D1_E| = \mathcal{H}^{n-1} \llcorner \partial^*E$ is finite on compact subsets of $U$. This is the first claim, and @eq:mnsr-boundary gives the support.

Let $X \in C_c^1(U; \mathbb{R}^n)$ with support in the compact set $K$, and let $\varphi_t(x) = x + t X(x)$ as in @thm:vrfd-first-variation. Let $F = \varphi_t(E)$. The sets $E$ and $F$ agree outside $K$. If functions $u_h$ approximate $1_E$ as in @thm:fper-approximation in an open set $W$ with $K \subset W \Subset U$, then $u_h \circ \varphi_t^{-1} \to 1_F$ with bounded total variations. So $F$ has finite perimeter in $W$, and it is a competitor. The map $\varphi_t$ and its inverse are Lipschitz on $K$. So a point has density $0$ for $E$ if and only if its image has density $0$ for $F$, and the same holds for the complements. Hence $\varphi_t(U \cap \partial^eE) = U \cap \partial^eF$. By @thm:fper-federer $\partial^*F = \varphi_t(\partial^*E)$ up to a null set of $\mathcal{H}^{n-1}$, and @prop:vrfd-image gives $(\varphi_t)_\# V_E = V_F$. Now
$$ \lVert (\varphi_t)_\# V_E \rVert(K) = P(F; K) \ge P(E; K) = \lVert V_E \rVert(K) \qquad \text{for all small } |t| . $$ {#eq:mnsr-stationary}
The left side has a minimum at $t = 0$, so its derivative $\delta V_E(X)$ is $0$.
:::

We used only the competitors $\varphi_t(E)$. A cut through a corner is a different kind of competitor. So a stationary boundary need not be a minimizer: for the cross of @ex:mnsr-cross the varifold is stationary by @ex:vrfd-rays.

## Two kinds of excess

Let $E$ be a minimizer in $U$, $B(x, r) \Subset U$, and let $\nu$ be a unit vector. The *oriented excess* is
$$ \mathbf{e}(E; x, r, \nu) = r^{1-n} \int_{B(x, r)} |\nu_E - \nu|^2 \, d|D1_E| . $$ {#eq:mnsr-excess}
It does not change under dilations: $\mathbf{e}(E_{x,r}; 0, 1, \nu) = \mathbf{e}(E; x, r, \nu)$. Compare it with the tilt excess of @def:vrfd-excess. For the planes $S = \nu_E^\perp$ and $T = \nu^\perp$ and $c = \nu_E \cdot \nu$ we have $P_S - P_T = \nu \nu^T - \nu_E \nu_E^T$, and
$$ |P_S - P_T|^2 = 2 (1 - c^2) = (1 + c) \, |\nu_E - \nu|^2 \le 2 |\nu_E - \nu|^2 . $$ {#eq:mnsr-tilt}
There is no bound in the other direction. For $\nu_E = -\nu$ the left side is $0$ and $|\nu_E - \nu|^2 = 4$. The slab $\{ 0 < x_n < d \}$ has the tilt excess $0$ in each ball, and for $r \gg d$ its varifold has nearly the mass of two planes. The oriented excess sees that the two normals are opposite. So a small oriented excess excludes the slab, and it excludes a wrong mass as well.

::: lemma lem:mnsr-mass (Small excess fixes the mass) {lean="none: Mathlib has no sets of finite perimeter"}
For each $\delta > 0$ there is an $\varepsilon > 0$ that depends only on $n$ and $\delta$ with the following property. Let $E$ be a minimizer in $B(x, r)$ with $x \in \partial E$ and $\mathbf{e}(E; x, r, \nu) \le \varepsilon$ for some unit vector $\nu$. Then $P(E; B(x, \frac r2)) \le (1 + \delta) \, \omega_{n-1} (\frac r2)^{n-1}$.
:::

::: proof
We may take $x = 0$ and $r = 1$ and, after a rotation, always the same $\nu$. Suppose that the claim is false for some $\delta$. Then there are minimizers $E_j$ in $B = B(0, 1)$ with $0 \in \partial E_j$ and
$$ \int_B |\nu_{E_j} - \nu|^2 \, d|D1_{E_j}| \le \tfrac1j , \qquad P(E_j; B(0, \tfrac12)) > (1 + \delta) \, \omega_{n-1} 2^{1-n} . $$
By @thm:mnsr-compactness a subsequence converges to a minimizer $E$ in $B$, with $0 \in \partial E$. Let $\varphi \in C_c(B)$ and $\varphi \ge 0$. Since $D1_E = -\nu_E |D1_E|$, we have
$$ \int \varphi \, |\nu_E - \nu|^2 \, d|D1_E| = 2 \int \varphi \, d|D1_E| + 2 \nu \cdot \int \varphi \, dD1_E . $$ {#eq:mnsr-excess-measure}
The right side is continuous for the two weak-star convergences of @thm:mnsr-compactness. So the left side is $0$ for the limit, and $\nu_E = \nu$ almost everywhere for $|D1_E|$.

Let $\rho_h$ be a mollifier with support in $B(0, h)$. In $B(0, 1 - h)$ the function $v = 1_E * \rho_h$ has the gradient $-\nu \, (\rho_h * |D1_E|)$. So $v$ depends only on $y \cdot \nu$ and does not increase in it. For $h \to 0$ the same is true for $1_E$ in $B$, almost everywhere. A function with the values $0$ and $1$ of this kind is $1$ for $y \cdot \nu < a$ and $0$ for $y \cdot \nu > a$. Because $0 \in \partial E$, we have $a = 0$, and $E \cap B$ is a half-ball. The disc $\nu^\perp \cap \partial B(0, \frac12)$ is a null set for $\mathcal{H}^{n-1}$. So $P(E_j; B(0, \frac12)) \to \omega_{n-1} 2^{1-n}$ by part 3 of @thm:mnsr-compactness, a contradiction.
:::

## The theorem

::: theorem thm:mnsr-epsilon (The epsilon-regularity theorem) {lean="none: Mathlib has no sets of finite perimeter"}
There is a number $\varepsilon(n) > 0$ with the following property. Let $E$ be a minimizer in $U$, let $x \in \partial E$ and $B(x, r) \Subset U$. If
$$ \mathbf{e}(E; x, r, \nu) \le \varepsilon(n) $$ {#eq:mnsr-small-excess}
for some unit vector $\nu$, then $x$ is a regular point. More precisely, in the cylinder
$$ Z = \{ x + z + t\nu : z \in \nu^\perp, \, |z| < \tfrac r8 , \, |t| < \tfrac r8 \} $$ {#eq:mnsr-cylinder}
the set $E$ is the part $\{ t < f(z) \}$ below the graph of a function $f$ of class $C^\infty$, up to a null set.
:::

This is an **epsilon-regularity theorem**: a scale-invariant number is small in *one* ball, and then the object is smooth in a smaller ball. Theorems of this form exist for many equations and variational problems.

::: proof
Take $\alpha = \frac12$ and $m = n - 1$ in @thm:vrfd-allard, and let $\delta$ be its constant. Let $\varepsilon(n)$ be smaller than the number of @lem:mnsr-mass for this $\delta$, smaller than $2^{-n} \delta$ and smaller than $8^{1-n} \omega_{n-1}$. We check the hypotheses of @thm:vrfd-allard for $V_E$ in the ball $B(x, \frac r2)$. The varifold is integral and stationary by @lem:mnsr-varifold, so $\Lambda = 0$, and $x$ is in the support of its weight. The bound for the mass is @lem:mnsr-mass. By @eq:mnsr-tilt the tilt excess with respect to $T = \nu^\perp$ is at most
$$ \big( \tfrac r2 \big)^{1-n} \int_{B(x, r/2)} 2 |\nu_E - \nu|^2 \, d|D1_E| \le 2^n \, \mathbf{e}(E; x, r, \nu) \le \delta . $$
So $\partial E \cap Z$ is the graph of a function $f$ of class $C^{1,1/2}$ on the disc of radius $\frac r8$ in $\nu^\perp$. The bound @eq:vrfd-allard-bound shows that $f$ is Lipschitz. By @thm:mnsr-lipschitz-smooth $f$ is of class $C^\infty$, and $E$ is one side of the graph.

It remains to find the side. If $E$ is the side $\{ t > f(z) \}$, then $\nu_E \cdot \nu < 0$ and $|\nu_E - \nu|^2 > 2$ on the graph. The area of the graph is at least $\omega_{n-1} (\frac r8)^{n-1}$, and $Z \subset B(x, r)$. So $\mathbf{e}(E; x, r, \nu) > 2 \cdot 8^{1-n} \omega_{n-1} > \varepsilon(n)$, a contradiction.
:::

::: corollary cor:mnsr-reduced-regular (Regular almost everywhere) {lean="none: Mathlib has no sets of finite perimeter"}
Let $E$ be a minimizer in $U$. Then $\operatorname{reg}(E) = \partial^*E$. The singular set is closed in $U$, and $\mathcal{H}^{n-1}(\operatorname{sing}(E)) = 0$.
:::

::: proof
Let $x \in \partial^*E$ and $\nu = \nu_E(x)$. By @eq:fper-excess the mean of $|\nu_E - \nu|^2$ over $\overline{B}(x, r)$ tends to $0$, and $r^{1-n} P(E; B(x, r))$ is bounded by @prop:mnsr-density. So $\mathbf{e}(E; x, r, \nu) \to 0$, and $x$ is regular by @thm:mnsr-epsilon. Conversely let $x$ be regular. Near $x$ the normal is a continuous function on a smooth hypersurface by @prop:fper-lipschitz, so the limit @eq:fper-normal-limit exists and has the length $1$. The last claim is @cor:mnsr-boundary.
:::

So the soft information that $E$ has a normal at $x$ in the sense of measure makes the boundary smooth near $x$. @fig:mnsr-blowup shows how the excess falls at a regular point.

::: figure fig:mnsr-blowup {fig=n20-mnsr-blowup width=0.95}
The boundary of a set at a regular point, magnified by the factors $1$, $4$ and $16$. The curve is a section of the surface of Scherk. The oriented excess of the section in the disc of radius $1$ falls by about the factor $16$ from one picture to the next.
:::

::: pitfall pit:mnsr-one-ball (The point must lie on the boundary)
The theorem asks that $x \in \partial E$. If $B(x, r)$ contains no point of $\partial E$, then the excess is $0$, and there is no graph. A bound on the excess in $B(x, r)$ at one point gives regular points near $x$ only. For another point $x' \in \partial E$ in $B(x, r)$ we need the excess in a ball around $x'$. For $|x' - x| < \frac r2$ it is $\mathbf{e}(E; x', \frac r2, \nu) \le 2^{n-1} \, \mathbf{e}(E; x, r, \nu)$.
:::

::: check chk:mnsr-epsilon
1. Compute the oriented excess of a half-space $\{ y \cdot \nu' < 0 \}$ with respect to $\nu$ in the ball $B(0, 1)$. When is it $0$?
2. The boundary of the cross of @ex:mnsr-cross is a stationary varifold with multiplicity $1$ almost everywhere. Which hypothesis of @thm:vrfd-allard fails at $0$?
3. Does the proof of @lem:mnsr-mass give a value of $\varepsilon$?
:::
