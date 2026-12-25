---
title: Holomorphic maps
---

A map between two Riemann surfaces is holomorphic when it is holomorphic in charts. This section proves that such a map looks like $z \mapsto z^k$ near each point, draws the consequences for compact surfaces, and finds the automorphisms of $\mathbb{P}^1$ and of $\mathbb{C}$.

## Holomorphic maps and the local normal form

::: definition def:rsurf-holomorphic-map (Holomorphic map)
Let $X$ and $Y$ be Riemann surfaces. A continuous map $F \colon X \to Y$ is a **holomorphic map** if $\psi \circ F \circ \varphi^{-1}$ is holomorphic on $\varphi(U \cap F^{-1}(U'))$ for each chart $\varphi \colon U \to V$ of $X$ and each chart $\psi \colon U' \to V'$ of $Y$. A **biholomorphic map** is a bijective holomorphic map whose inverse is holomorphic. An automorphism of $X$ is a biholomorphic map of $X$ onto itself, and the automorphisms form a group $\operatorname{Aut}(X)$ under composition.
:::

::: lean def:rsurf-holomorphic-map
:::

As for functions, it is enough to check one atlas of $X$ and one of $Y$. A holomorphic function on $X$ is a holomorphic map to $\mathbb{C}$, and a composite of holomorphic maps is holomorphic. The charts of $X$ are biholomorphic maps onto open sets of $\mathbb{C}$. The quotient map $\pi \colon \mathbb{C} \to \mathbb{C}/\Lambda$ is holomorphic, and so is the map $E$ of @ex:rsurf-cylinder, which is biholomorphic.

A holomorphic map $F$ that is constant on a nonempty open set of $X$ is constant. Indeed, let $q$ be the value, and let $A$ be the interior of $F^{-1}(q)$. If $x$ lies in the closure of $A$, then $F(x) = q$ by continuity. In charts at $x$ and at $q$, the function $\psi \circ F \circ \varphi^{-1}$ is constant on an open part of a disc, so on the whole disc by @thm:cif-identity. So $A$ is open and closed, and it is $X$ since $X$ is connected.

::: theorem thm:rsurf-local-normal-form (Local normal form)
Let $F \colon X \to Y$ be a holomorphic map that is not constant, and let $p \in X$. There are a unique integer $k \ge 1$, a chart $z$ centred at $p$ and a chart $w$ centred at $F(p)$ such that $F$ reads
$$ w = z^k $$ {#eq:rsurf-normal-form}
in these charts. Each point near $F(p)$, other than $F(p)$, has exactly $k$ preimages near $p$.
:::

::: proof
Take charts $\varphi$ centred at $p$ and $w$ centred at $F(p)$, and let $g = w \circ F \circ \varphi^{-1}$ near $0$. Then $g(0) = 0$, and $g$ is not constant near $0$ by the paragraph above. So $g$ has a zero of some order $k \ge 1$ at $0$. By @thm:argp-local-form, $g = h^k$ on a disc about $0$, with $h(0) = 0$ and $h'(0) \ne 0$. So $h$ is univalent on a smaller disc, with a holomorphic inverse by @thm:argp-inverse, and $z = h \circ \varphi$ is a chart centred at $p$. If $u = \varphi(x)$ and $z = h(u)$, then $w(F(x)) = g(u) = h(u)^k = z^k$, which is @eq:rsurf-normal-form. A point $w_0 \neq 0$ near $0$ has exactly the $k$ preimages $z$ with $z^k = w_0$, all near $0$. This count is the same for all charts, so $k$ is unique.
:::

::: lean thm:rsurf-local-normal-form
:::

@fig:rsurf-local-form shows the case $k = 3$.

::: figure fig:rsurf-local-form {fig=g6-rsurf-local-form width=0.9}
The local normal form $w = z^3$. (a) Three sectors of angle $2 \pi / 3$ in the $z$-disc, each mapped onto the whole $w$-disc minus a ray, and the three preimages of the point $w_0 = 0.5 i$. (b) The $w$-disc with $w_0$. A small circle about $0$ in the $z$-disc maps to a circle that winds three times about $0$.
:::

The form @eq:rsurf-normal-form is the **local normal form** of $F$ at $p$, and the integer $k$ is the *multiplicity* of $F$ at $p$. In charts it is the order of the zero of $g$ at $0$, so it is $1$ exactly when $g'(0) \neq 0$. Chapter 2 counts the points where $k > 1$. A holomorphic map that is injective has $k = 1$ at each point, so it is a local biholomorphism, and its inverse is holomorphic in charts by @thm:argp-inverse. So a bijective holomorphic map is biholomorphic.

## Consequences

::: theorem thm:rsurf-open-mapping (Open mapping theorem)
A holomorphic map $F \colon X \to Y$ that is not constant is open.
:::

::: proof
Let $W \subseteq X$ be open and $p \in W$. In the charts of @thm:rsurf-local-normal-form, with the disc $|z| < r$ inside $W$, the image of this disc is the disc $|w| < r^k$. So $F(W)$ contains a neighbourhood of $F(p)$.
:::

::: lean thm:rsurf-open-mapping
:::

::: proposition prop:rsurf-onto (Maps from a compact surface)
Let $X$ be compact, and let $F \colon X \to Y$ be holomorphic and not constant. Then $F$ is onto, and $Y$ is compact.
:::

::: proof
The image $F(X)$ is open by @thm:rsurf-open-mapping. It is compact, so it is closed in the Hausdorff space $Y$. It is not empty, and $Y$ is connected, so $F(X) = Y$, and $Y$ is compact as a continuous image of $X$.
:::

::: lean prop:rsurf-onto
:::

The proposition gives @thm:rsurf-compact-constant again, since $\mathbb{C}$ is not compact. It also shows that a nonconstant holomorphic map from $\mathbb{P}^1$ or a torus can only go to a compact surface.

::: proposition prop:rsurf-meromorphic-maps (Meromorphic functions are maps to the sphere) {lean="none: the statement is about maps to the Riemann sphere, which Mathlib does not make a complex manifold"}
Let $X$ be a Riemann surface. Setting $F(p) = \infty$ at the poles of $f$ gives a bijection from the meromorphic functions $f$ on $X$ to the holomorphic maps $F \colon X \to \mathbb{P}^1$ that are not the constant $\infty$.
:::

::: proof
Let $f$ be meromorphic with poles $P$. The map $F$ is continuous, since $|f(x)| \to \infty$ at each pole. Off $P$, in the chart $\varphi_0$ of @eq:rsurf-sphere-charts, $F$ is $f$. Near a pole $p$, in the chart $\varphi_1$, it is $1/f$, which is holomorphic near $p$ with the value $0$ at $p$. So $F$ is holomorphic. Conversely, let $F$ be holomorphic and not the constant $\infty$. By the paragraph before @thm:rsurf-local-normal-form, $F$ is not $\infty$ on any open set, and by the local normal form the set $P = F^{-1}(\infty)$ has no limit point. The function $f = F$ on $X \setminus P$ is holomorphic, and near $p \in P$ the function $1/f = \varphi_1 \circ F$ is holomorphic with a zero at $p$. So $f$ has a pole at $p$.
:::

So a meromorphic function on a compact surface $X$ takes every value in $\mathbb{P}^1$ unless it is constant, by @prop:rsurf-onto. A rational function $p/q$ is a holomorphic map $\mathbb{P}^1 \to \mathbb{P}^1$, by @prop:rsurf-sphere-functions.

## Automorphisms

::: theorem thm:rsurf-automorphisms (Automorphisms of the simplest surfaces) {lean="none: part 1 needs the Riemann sphere as a complex manifold, which Mathlib does not have, and Mathlib does not describe all the automorphisms of the plane and of the disc"}
1. The automorphisms of $\mathbb{P}^1$ are the [[mobius-transformation|Möbius maps]] $z \mapsto (az + b)/(cz + d)$ with $ad - bc \neq 0$.
2. The automorphisms of $\mathbb{C}$ are the maps $z \mapsto az + b$ with $a \neq 0$.
3. The automorphisms of $\mathbb{D}$ are the maps $e^{i \theta} (z - a)/(1 - \bar{a} z)$ with $a \in \mathbb{D}$ and $\theta \in \mathbb{R}$, and those of $H$ are the maps $(az + b)/(cz + d)$ with real $a, b, c, d$ and $ad - bc = 1$.
:::

::: proof
Part 2. Let $F$ be an automorphism of $\mathbb{C}$, an injective entire function. Suppose that $\infty$ is an essential singularity of $F$. The set $F(\{ |z| < 1 \})$ is open by @thm:rsurf-open-mapping and not empty. By @thm:laur-casorati-weierstrass, applied to $F(1/w)$, the set $F(\{ |z| > 1 \})$ is dense, so it meets $F(\{ |z| < 1 \})$. This contradicts injectivity. So $\infty$ is a pole, since $F$ is not constant, and $F$ is a polynomial of some degree $m \ge 1$ by @thm:laur-entire-polynomial. If $m \ge 2$, then $F'$ has a zero $z_0$, and $F$ has multiplicity at least $2$ at $z_0$. By @thm:rsurf-local-normal-form, $F$ is then not injective near $z_0$. So $m = 1$. Conversely, each map $az + b$ with $a \ne 0$ has the inverse $(w - b)/a$.

Part 1. A Möbius map $T$ is a rational function, so it is a holomorphic map $\mathbb{P}^1 \to \mathbb{P}^1$. Its inverse is a Möbius map by @thm:conf-mobius-group, so $T$ is an automorphism. Let $F$ be an automorphism of $\mathbb{P}^1$, and choose a Möbius map $T$ with $T(F(\infty)) = \infty$, as $T(z) = 1/(z - F(\infty))$ if $F(\infty) \neq \infty$. Then $T \circ F$ fixes $\infty$, so it maps $\mathbb{C}$ biholomorphically onto $\mathbb{C}$. By part 2, $T \circ F(z) = az + b$, and $F = T^{-1} \circ (az + b)$ is a Möbius map.

Part 3. The surfaces $\mathbb{D}$ and $H$ have one chart each, so their automorphisms are the biholomorphic maps of N5. These were found in @thm:conf-disc-automorphisms and @prop:conf-half-plane-automorphisms.
:::

So $\operatorname{Aut}(\mathbb{P}^1)$ is the group of invertible $2 \times 2$ complex matrices modulo the scalars, by @thm:conf-mobius-group. It acts transitively on triples of distinct points. The groups $\operatorname{Aut}(\mathbb{D})$ and $\operatorname{Aut}(H)$ are conjugate by the Cayley map $z \mapsto (z - i)/(z + i)$, which maps $H$ biholomorphically onto $\mathbb{D}$. Readers of G2 met them as the groups of isometries of the hyperbolic plane that keep the orientation. Chapter 9 shows that each simply connected Riemann surface is $\mathbb{P}^1$, $\mathbb{C}$ or $\mathbb{D}$, and Chapter 10 studies the quotients of $\mathbb{D}$ by groups of these automorphisms.

::: check chk:rsurf-maps
1. Find charts in which $F(z) = z^2 + z$ reads $w = z^2$ near $p = -\frac{1}{2}$, and find $k$ at each point of $\mathbb{C}$.
2. Find the Möbius map that sends $0, 1, \infty$ to $1, \infty, 0$, and check that it has order $3$ in $\operatorname{Aut}(\mathbb{P}^1)$.
3. Show that $z \mapsto e^z$ is a holomorphic map $\mathbb{C} \to \mathbb{C} \setminus \{ 0 \}$ with $k = 1$ at each point that is not injective.
:::
