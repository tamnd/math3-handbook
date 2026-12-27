---
title: Quotients of the three models
---

A Riemann surface that is not simply connected has a simply connected covering space, and this is one of the three models. So each Riemann surface is a quotient of $\mathbb{P}^1$, $\mathbb{C}$ or $\mathbb{D}$ by a group of automorphisms.

## The covering by a model

::: lemma lem:unfm-cover (Coverings of Riemann surfaces) {lean="none: Mathlib has covering maps but does not lift a complex manifold structure along them"}
Let $X$ be a Riemann surface and $\pi \colon Y \to X$ a covering map with $Y$ connected. Then $Y$ has exactly one complex structure for which $\pi$ is holomorphic. With it $Y$ is a Riemann surface, $\pi$ is locally biholomorphic, and each continuous lift to $Y$ of a holomorphic map to $X$ is holomorphic.
:::

::: proof
Let $U_1, U_2, \dots$ be countably many evenly covered coordinate discs that cover $X$, with charts $z_n$. On each sheet $V$ over $U_n$ take the chart $z_n \circ \pi$. A change of charts is locally $z_m \circ z_n^{-1}$, so it is holomorphic. The last two claims follow, since $\pi$ is locally the identity in these charts. The structure is unique: if $\pi$ is holomorphic for some structure, then it is locally injective, so the maps $z_n \circ \pi$ are charts of this structure.

Two points of $Y$ with different images have disjoint neighbourhoods, since $X$ is Hausdorff, and two points with the same image lie in disjoint sheets. It remains to find a countable base. Each sheet has one, so it is enough that there are only countably many sheets. A given sheet $V$ meets at most countably many sheets over $U_m$, since they cut disjoint open sets out of $V$. So the sheets that can be reached from one sheet by a finite chain, in which neighbours meet, are countably many. Their union is open, and so is the union of the other sheets. Since $Y$ is connected, there are no others.
:::

::: theorem thm:unfm-quotients (Riemann surfaces as quotients) {lean="none: the proof uses the uniformization theorem and the lifted structure on a covering, which Mathlib does not have"}
Let $X$ be a Riemann surface.

1. There is a holomorphic covering map $\pi \colon M \to X$, where $M$ is one of $\mathbb{P}^1$, $\mathbb{C}$ and $\mathbb{D}$. The model $M$ is determined by $X$.
2. Let $\Gamma$ be the group of the automorphisms $g$ of $M$ with $\pi \circ g = \pi$. It acts by a covering space action, so no $g \neq 1$ in $\Gamma$ has a fixed point. The map $\pi$ gives a homeomorphism $M/\Gamma \to X$, and $\Gamma \cong \pi_1(X)$.
3. Let $\pi' \colon M' \to X'$ and $\Gamma'$ belong to a second Riemann surface $X'$. Then $X$ and $X'$ are biholomorphic if and only if $M = M'$ and $\Gamma' = g \Gamma g^{-1}$ for some $g \in \operatorname{Aut}(M)$.
:::

::: proof
1. A surface is locally a disc, so $X$ has a simply connected covering space (@thm:covr-universal). By @lem:unfm-cover it is a simply connected Riemann surface, and by @thm:unfm-uniformization it is biholomorphic to a model. By @thm:covr-universal any two simply connected covering spaces of $X$ are isomorphic. The isomorphism is a lift, so it is biholomorphic by @lem:unfm-cover. So $M$ is determined.
2. A deck transformation is a lift of $\pi$, so it is holomorphic, and $\Gamma$ is the deck group. So $\Gamma \cong \pi_1(X)$ by @thm:covr-deck-group. Let $\pi(y) = \pi(y')$. By @cor:covr-simply-connected-lift there is a lift $g \colon M \to M$ of $\pi$ with $g(y) = y'$. The lift with $y' \mapsto y$ is its inverse by @prop:covr-unique-lift. So $\Gamma$ acts transitively on each fibre. The covering map $\pi$ is open and onto, so it gives a homeomorphism $M/\Gamma \to X$. Let $V$ be a connected sheet over an evenly covered set. If $gV$ meets $V$, then $g$ fixes a point of $V$, since $\pi$ is injective on $V$, and $g = 1$ by @prop:covr-unique-lift. So the action is a covering space action.
3. Let $F \colon X \to X'$ be biholomorphic. By @cor:covr-simply-connected-lift the maps $F \circ \pi$ and $F^{-1} \circ \pi'$ have lifts $g \colon M \to M'$ and $g' \colon M' \to M$ that are inverse to each other, if we choose the base points to match. They are holomorphic. So $M = M'$, and $g$ is an automorphism with $\pi' \circ g = F \circ \pi$. So $g \Gamma g^{-1} = \Gamma'$. Conversely, if $g \Gamma g^{-1} = \Gamma'$, then $g$ maps orbits of $\Gamma$ onto orbits of $\Gamma'$. So it gives a bijection $X \to X'$, and in local sheets this map is $\pi' \circ g \circ \pi^{-1}$, which is holomorphic, and so is its inverse.
:::

::: definition def:unfm-hyperbolic-surface (Hyperbolic Riemann surface)
A **hyperbolic Riemann surface** is a Riemann surface whose simply connected covering space is biholomorphic to $\mathbb{D}$.
:::

::: lean def:unfm-hyperbolic-surface
:::

## The list

::: proposition prop:unfm-list (The list of Riemann surfaces) {lean="none: the proof uses that each Riemann surface is a quotient of its universal cover, which rests on the uniformization theorem that Mathlib does not have"}
Let $X$ be a Riemann surface.

1. If $X$ is not hyperbolic, then it is biholomorphic to $\mathbb{P}^1$, to $\mathbb{C}$, to $\mathbb{C} \setminus \{ 0 \}$ or to a torus $\mathbb{C}/\Lambda$.
2. If $X$ is hyperbolic and $\pi_1(X)$ is abelian, then $\pi_1(X)$ is trivial or infinite cyclic.
3. If $X$ is compact of genus $g$, then $X \cong \mathbb{P}^1$ for $g = 0$, $X$ is a torus $\mathbb{C}/\Lambda$ for $g = 1$, and $X$ is hyperbolic for $g \geq 2$.
4. The surface $\mathbb{C} \setminus \{ 0, 1 \}$ is hyperbolic.
:::

::: proof
We use $\pi \colon M \to X$ and $\Gamma$ from @thm:unfm-quotients.

1. If $M = \mathbb{P}^1$, then $\Gamma$ is trivial by @prop:unfm-models, and $X \cong \mathbb{P}^1$. Let $M = \mathbb{C}$. By the same proposition $\Gamma$ consists of translations $z \mapsto z + b$. The numbers $b$ form a subgroup of $\mathbb{C}$. Since $\Gamma$ acts by a covering space action, there is no $b \neq 0$ near $0$, so the subgroup is discrete. It is $\{ 0 \}$, a group $\mathbb{Z} b$, or a lattice $\Lambda$ (@exr:ell-period-group). In the first case $X \cong \mathbb{C}$. In the second case $z \mapsto e^{2 \pi i z / b}$ gives $X \cong \mathbb{C} \setminus \{ 0 \}$, as in @ex:rsurf-cylinder. In the third case $X \cong \mathbb{C}/\Lambda$.
2. Take $H$ in place of $\mathbb{D}$. By @prop:conf-half-plane-automorphisms the elements of $\Gamma$ are $T(z) = \frac{az + b}{cz + d}$ with real coefficients and $ad - bc = 1$. Let $T \in \Gamma$, $T \neq 1$. A fixed point satisfies $c z^2 + (d - a) z - b = 0$. This equation has no solution in $H$, so it has no two conjugate solutions. So $T$ has one or two fixed points on $\mathbb{R} \cup \{ \infty \}$ and none elsewhere. After a conjugation in $\operatorname{Aut}(H)$ they are $\infty$, or $0$ and $\infty$. Each $S \in \Gamma$ commutes with $T$, so it permutes the fixed points of $T$.

   If $T$ fixes only $\infty$, then $T(z) = z + b$ with real $b \neq 0$, and $S(z) = \lambda z + \mu$ with $\lambda > 0$. From $ST = TS$ we get $\lambda b = b$, so $S$ is a real translation. If $T$ fixes $0$ and $\infty$, then $T(z) = \kappa z$ with $\kappa > 0$ and $\kappa \neq 1$. If $S$ exchanged $0$ and $\infty$, it would be $- \mu / z$ with $\mu > 0$ and fix $i \sqrt{\mu}$. So $S(z) = \mu z$ with $\mu > 0$. In both cases $\Gamma$ is isomorphic to a subgroup of $\mathbb{R}$, by $\mu \mapsto \log \mu$ in the second case. It is discrete, since $\Gamma$ acts by a covering space action. So it is $\mathbb{Z} b$ (@exr:ell-period-group).
3. If $g = 0$, then $X$ is homeomorphic to $S^2$, so it is simply connected and compact, and $X \cong \mathbb{P}^1$ by @thm:unfm-uniformization. If $g = 1$, then $\pi_1(X) \cong \mathbb{Z}^2$ (@prop:svk-surfaces). By part 2, $X$ is not hyperbolic, and in the list of part 1 only a torus has this group. If $g \geq 2$, then $\pi_1(X)$ is not abelian (@exr:svk-genus-onto-free), but all surfaces of part 1 have abelian groups.
4. The group $\pi_1(\mathbb{C} \setminus \{ 0, 1 \})$ is free on two generators (@ex:svk-figure-eight), so it is not abelian. Now argue as in part 3.
:::

So most Riemann surfaces are hyperbolic. @fig:unfm-quotient-list shows the list.

::: figure fig:unfm-quotient-list {fig=g6-unfm-quotient-list width=1.0}
Riemann surfaces by their simply connected covering space. Top row: the sphere covers only itself. Middle row: the plane covers itself, the punctured plane and the tori. Bottom row: the disc covers itself, the rings, and among many others the plane without two points and each compact surface of genus $g \geq 2$. Here genus $2$ is drawn.
:::

::: example ex:unfm-running (The running surfaces in the list)
The sphere $\mathbb{P}^1$ is its own covering space, and a torus $\mathbb{C}/\Lambda$ is covered by $\mathbb{C}$. The surface of $y^2 = x^5 - 1$ has genus $2$ and the Klein quartic has genus $3$ (@prop:brc-klein-automorphisms), so both are $\mathbb{D}/\Gamma$. The Fermat curve of degree $d$ has the genus $\frac{(d - 1)(d - 2)}{2}$ (@prop:brc-plane-curve-genus). So it is $\mathbb{P}^1$ for $d = 1$ and $d = 2$, a torus for $d = 3$, and hyperbolic for $d \geq 4$. The theorem says that a group $\Gamma$ exists. It does not name generators. Chapter 10 finds such groups from tilings of the disc.
:::

::: example ex:unfm-rings (Rings)
For $\lambda > 1$ let $\Gamma$ be the group of the maps $z \mapsto \lambda^n z$ of $H$. Let $\log$ be the branch on $H$ with $0 < \operatorname{Im} \log z < \pi$, and put
$$ w = \exp \Big( \! - \frac{2 \pi i}{\log \lambda} \log z \Big) , \qquad |w| = \exp \Big( \frac{2 \pi \arg z}{\log \lambda} \Big) . $$ {#eq:unfm-ring}
Two points have the same $w$ exactly when their logarithms differ by a multiple of $\log \lambda$, that is, when they are in one orbit. So $H/\Gamma$ is the ring $1 < |w| < R$ with $R = e^{2 \pi^2 / \log \lambda}$. Conjugate groups have generators with the same trace up to sign, $\sqrt{\lambda} + 1/\sqrt{\lambda}$, so $\lambda$ is determined by $\Gamma$. By part 3 of @thm:unfm-quotients, rings with different $R$ are not biholomorphic. The group of the maps $z \mapsto z + n$ gives $w = e^{2 \pi i z}$ and the punctured disc $0 < |w| < 1$.
:::

::: check chk:unfm-quotients
1. Which model covers $\mathbb{C}$ without three points? Which covers a torus without one point?
2. Why is there no Riemann surface with $\pi_1(X) \cong \mathbb{Z}/2$?
3. Find $\lambda$ for the ring $1 < |w| < 2$.
:::
