---
title: The classification theorem
---

A bundle $E$ of rank $k$ over $X$ puts a $k$-plane $E_x$ over each point. If we can place these planes in one large space $\mathbb{F}^\infty$ in a continuous way, we get a map from $X$ to the Grassmannian. This section shows that such a map exists, and that it is unique up to homotopy.

::: definition def:clsp-classifying-map (Classifying map) {lean="none: Mathlib has Bundle.Pullback, but no Grassmannian with its tautological bundle"}
Let $E$ be a bundle of rank $k$ over $X$. A **classifying map** of $E$ is a map $f \colon X \to \operatorname{Gr}_k(\mathbb{F}^\infty)$ with $E \cong f^* \gamma_k$. The bundle $\gamma_k$ over $\operatorname{Gr}_k(\mathbb{F}^\infty)$ is the **universal vector bundle** of rank $k$.
:::

Let $W_k \subseteq (\mathbb{F}^\infty)^k$ be the set of the independent lists of $k$ vectors, and let $S \colon W_k \to \operatorname{Gr}_k(\mathbb{F}^\infty)$ send a list to its span. By @lem:clsp-union-products, applied $k - 1$ times, $(\mathbb{F}^\infty)^k$ has the final topology of the spaces $(\mathbb{F}^N)^k$. The set $W_k \cap (\mathbb{F}^N)^k$ is open in $(\mathbb{F}^N)^k$, since it is given by a minor that is not $0$. So $W_k$ is open, and it has the final topology of these sets. On each of them $S$ is Gram and Schmidt followed by $q$, so $S$ is continuous.

::: lemma lem:clsp-injections (Maps to a large space) {lean="none: Mathlib has ContinuousLinearMap, but no Grassmannian with its tautological bundle"}
Let $E$ be a bundle of rank $k$ over $X$, and let $g \colon E \to \mathbb{F}^\infty$ be continuous and linear and injective on each fibre. Then $f(x) = g(E_x)$ is a continuous map $X \to \operatorname{Gr}_k(\mathbb{F}^\infty)$, and $e \mapsto (p(e), (f(p(e)), g(e)))$ is an isomorphism $E \to f^* \gamma_k$. Conversely, each isomorphism $E \cong f^* \gamma_k$, followed by the map $(x, (Q, v)) \mapsto v$, is such a map $g$.
:::

::: proof
Near a point, let $s_1, \dots, s_k$ be a frame of $E$ over an open set $U$. On $U$ we have $f = S \circ (g s_1, \dots, g s_k)$, so $f$ is continuous. The map $E \to f^* \gamma_k$ is continuous, since $\gamma_k$ is a subspace of $\operatorname{Gr}_k(\mathbb{F}^\infty) \times \mathbb{F}^\infty$ by @prop:clsp-tautological. It is a linear isomorphism on each fibre, so it is an isomorphism by @lem:vbd-fibrewise-iso, whose proof holds here word for word. The converse holds since the map $(x, (Q, v)) \mapsto v$ is continuous and is the identity from the fibre $Q$ onto $Q \subseteq \mathbb{F}^\infty$.
:::

Define the linear maps $\mathrm{od}, \mathrm{ev} \colon \mathbb{F}^\infty \to \mathbb{F}^\infty$ by
$$ \mathrm{od}(x) = (x_1, 0, x_2, 0, x_3, \dots) , \qquad \mathrm{ev}(x) = (0, x_1, 0, x_2, 0, \dots) , $$
and for $t \in I$ let $A_t = (1 - t) \mathrm{id} + t \, \mathrm{od}$ and $B_t = (1 - t) \mathrm{id} + t \, \mathrm{ev}$.

::: lemma lem:clsp-odd-even (Moving to the odd and even coordinates) {lean="none: Mathlib has LinearMap.ker, but not these maps"}
For each $t \in I$ the maps $A_t$ and $B_t$ are linear and injective. The maps $(x, t) \mapsto A_t x$ and $(x, t) \mapsto B_t x$ from $\mathbb{F}^\infty \times I$ to $\mathbb{F}^\infty$ are continuous, and they map $\mathbb{F}^N \times I$ into $\mathbb{F}^{2N}$.
:::

::: proof
The maps are linear, since each coordinate is linear. Let $x \neq 0$, and let $m$ be the largest index with $x_m \neq 0$. If $m = 1$, then $(A_t x)_1 = (1 - t) x_1 + t x_1 = x_1 \neq 0$. If $m \geq 2$, then $2m - 1 > m$, so $x_{2m-1} = 0$ and $(A_t x)_{2m - 1} = t x_m$. This is not $0$ for $t > 0$, and $A_0 = \mathrm{id}$. In the same way $(B_t x)_{2m} = t x_m$ for $t > 0$, since $2m > m$. The image of $\mathbb{F}^N \times I$ lies in $\mathbb{F}^{2N}$, and on $\mathbb{F}^N \times I$ the maps are polynomial. By @lem:clsp-union-products, with the constant sequence $I$, the space $\mathbb{F}^\infty \times I$ has the final topology of the sets $\mathbb{F}^N \times I$. So the maps are continuous.
:::

::: theorem thm:clsp-classification (Classification of vector bundles) {lean="none: Mathlib has Bundle.Pullback and ContinuousMap.Homotopic, but no Grassmannian with its tautological bundle"}
Let $X$ be paracompact and Hausdorff.

1. The map $[f] \mapsto f^* \gamma_k$ is a bijection from $[X, \operatorname{Gr}_k(\mathbb{F}^\infty)]$ onto $\operatorname{Vect}_k(X)$.
2. The map $[f] \mapsto f^* \tilde{\gamma}_k$ is a bijection from $[X, \widetilde{\operatorname{Gr}}_k]$ onto the set of the oriented real bundles of rank $k$ over $X$, up to isomorphisms that preserve the orientations.
:::

::: proof
*Plan.* By @lem:clsp-injections it is enough to construct maps $g$ that are injective on the fibres, and to join two of them through such maps. The odd and even coordinates of @lem:clsp-odd-even do the joining.

*The map is well defined.* Homotopic maps give isomorphic pullbacks, by @cor:clsp-homotopy-equivalence.

*Onto.* Let $E$ be a bundle of rank $k$ over $X$. Apply step 3 of the proof of @thm:clsp-homotopy to the cover of $X$ by the open sets over which $E$ is trivial. It gives open sets $V_1, V_2, \dots$ that cover $X$, with trivializations $h_i \colon E|_{V_i} \to V_i \times \mathbb{F}^k$. Let $(\varphi_i)$ be a partition of unity dominated by $(V_i)$ (@thm:metz-partition), and let $\bar{h}_i \colon E|_{V_i} \to \mathbb{F}^k$ be the second component of $h_i$. The map $\varphi_i \bar{h}_i$ on $E|_{V_i}$, and $0$ over $X \setminus \operatorname{supp} \varphi_i$, is continuous on $E$. Let
$$ g(e) = \big( \varphi_1 \bar{h}_1(e), \ \varphi_2 \bar{h}_2(e), \ \dots \big) \in (\mathbb{F}^k)^\infty = \mathbb{F}^\infty . $$
Each point has a neighbourhood that meets only finitely many supports. Over it, $g$ maps into some $\mathbb{F}^{kn}$ and is continuous there, so $g$ is continuous. On $E_x$ some $\varphi_i(x)$ is positive, and then $\varphi_i \bar{h}_i$ is injective on $E_x$. So $g$ is injective on each fibre, and @lem:clsp-injections gives $f$ with $E \cong f^* \gamma_k$.

*Injective.* Let $f_0^* \gamma_k \cong f_1^* \gamma_k$, and call this bundle $E$. By @lem:clsp-injections we get $g_0, g_1 \colon E \to \mathbb{F}^\infty$, injective on the fibres, with $g_j(E_x) = f_j(x)$. Let $\pi \colon E \times I \to E$ be the projection, a bundle over $X \times I$. The three maps
$$ A_t g_0 , \qquad (1 - t) \, \mathrm{od} \, g_0 + t \, \mathrm{ev} \, g_1 , \qquad B_{1-t} \, g_1 $$
are continuous on $E \times I$ by @lem:clsp-odd-even and @lem:clsp-union-products, and injective on each fibre $E_x \times \{ t \}$. For the middle one, $\mathrm{od}$ and $\mathrm{ev}$ use disjoint sets of coordinates, so a vector in the kernel has $(1 - t) \mathrm{od} \, g_0(e) = 0$ and $t \, \mathrm{ev} \, g_1(e) = 0$, and $e = 0$. By @lem:clsp-injections for the bundle $E \times I$, each map gives a homotopy $X \times I \to \operatorname{Gr}_k(\mathbb{F}^\infty)$. They join $f_0$ to $x \mapsto \mathrm{od} f_0(x)$, then to $x \mapsto \mathrm{ev} f_1(x)$, then to $f_1$.

*Part 2.* For an oriented bundle, the map $f$ sends $x$ to $g(E_x)$ with the orientation of $E_x$. Let $\widetilde{S}$ send an independent list to its span, oriented by the list. It is continuous by the argument for $S$, with $\tilde{q}$ in place of $q$. Over an oriented frame $s_1, \dots, s_k$ we have $f = \widetilde{S} \circ (g s_1, \dots, g s_k)$, and the isomorphism $E \to f^* \tilde{\gamma}_k$ preserves the orientations. The three homotopies carry the orientations of the fibres along, and part 3 of @thm:clsp-homotopy shows that homotopic maps give pullbacks with an isomorphism that preserves the orientations.
:::

::: corollary cor:clsp-compact (Compact bases) {lean="none: Mathlib has CompactSpace, but no Grassmannian with its tautological bundle"}
Let $X$ be compact and Hausdorff, and let $E$ be a bundle of rank $k$ over $X$.

1. There is an $N$ and a map $f \colon X \to \operatorname{Gr}_k(\mathbb{F}^N)$ with $E \cong f^* \gamma_k(\mathbb{F}^N)$.
2. If $f_0, f_1 \colon X \to \operatorname{Gr}_k(\mathbb{F}^N)$ have isomorphic pullbacks of $\gamma_k(\mathbb{F}^N)$, then $f_0$ and $f_1$ are homotopic as maps to $\operatorname{Gr}_k(\mathbb{F}^{2N})$.
:::

::: proof
For part 1, finitely many sets $V_1, \dots, V_n$ of trivializations cover $X$, and @thm:metz-partition for this finite cover gives a finite partition of unity. The map $g$ of the proof above takes values in $\mathbb{F}^{kn}$, so $f$ takes values in $\operatorname{Gr}_k(\mathbb{F}^{kn})$. For part 2, the maps $g_0$ and $g_1$ take values in $\mathbb{F}^N$, and by @lem:clsp-odd-even the three homotopies take values in $\mathbb{F}^{2N}$. The map $S$ restricted to $(\mathbb{F}^{2N})^k$ is continuous into $\operatorname{Gr}_k(\mathbb{F}^{2N})$.
:::

::: example ex:clsp-gauss (Gauss maps)
Let $M \subseteq \mathbb{R}^N$ be a smooth submanifold of dimension $n$. The *Gauss map* $x \mapsto T_x M$ from $M$ to $\operatorname{Gr}_n(\mathbb{R}^N)$ is a classifying map of $TM$, since $TM = \{ (x, v) : v \in T_x M \}$ is its pullback of $\gamma_n(\mathbb{R}^N)$. @fig:clsp-gauss shows two cases in $\mathbb{R}^3$. For the sphere $S^2$ the Gauss map is $x \mapsto x^\perp$. For the torus of revolution
$$ \big( (2 + \cos v) \cos u , \ (2 + \cos v) \sin u , \ \sin v \big) $$
the outer unit normal is $n(u, v) = (\cos v \cos u, \cos v \sin u, \sin v)$, and the Gauss map is $x \mapsto n(x)^\perp$. The map $n$ sends the outer part, where $\cos v > 0$, bijectively onto $S^2$ without its two poles, and the inner part, where $\cos v < 0$, too. The fields $\partial / \partial u$ and $\partial / \partial v$ form a frame of the tangent bundle of the torus, so this bundle is trivial by @thm:vbd-frame-trivial. By @cor:clsp-compact its Gauss map is homotopic to a constant map in $\operatorname{Gr}_2(\mathbb{R}^6)$. Section 1.6 shows that $TS^2$ is not trivial, so the Gauss map of $S^2$ is homotopic to a constant in no $\operatorname{Gr}_2(\mathbb{R}^N)$.
:::

::: figure fig:clsp-gauss {fig=g11-clsp-gauss width=0.97}
Gauss maps. (a) The sphere $S^2$, with the tangent plane at a point $x$ and the normal $x$. The Gauss map sends $x$ to the plane $x^\perp$ through $0$. (b) A section of the torus of revolution through its axis. An outer point and an inner point have the same normal $n$, so the same tangent plane $n^\perp$.
:::

The classes in the cohomology of $\operatorname{Gr}_k$ now become invariants of all bundles. Fix an abelian group $\Lambda$ of coefficients, for example $\mathbb{Z}$ or $\mathbb{Z}/2$, a degree $n$, and the singular cohomology of @def:coh-cohomology. A characteristic class $c$ of rank $k$ and degree $n$ assigns to each bundle $E$ of rank $k$ over a base $X$ of @def:clsp-base a class $c(E) \in H^n(X; \Lambda)$. It must satisfy $c(E) = c(E')$ if $E \cong E'$, and $c(h^* E) = h^* c(E)$ for each map $h \colon X' \to X$ of bases.

::: proposition prop:clsp-classes-yoneda (Characteristic classes are classes of the Grassmannian) {lean="none: Mathlib has CategoryTheory.yoneda, but no singular cohomology of Grassmannians"}
The map $c \mapsto c(\gamma_k)$ is a bijection from the characteristic classes of rank $k$ and degree $n$ with coefficients in $\Lambda$ onto $H^n(\operatorname{Gr}_k; \Lambda)$. The same holds for oriented bundles and $\widetilde{\operatorname{Gr}}_k$.
:::

::: proof
The space $\operatorname{Gr}_k$ is a CW complex, so it is a base by @thm:clsp-schubert. The same holds for $\widetilde{\operatorname{Gr}}_k$. If $f$ is a classifying map of $E$, then $c(E) = c(f^* \gamma_k) = f^* c(\gamma_k)$, so $c$ is determined by $c(\gamma_k)$. Conversely, let $a \in H^*(\operatorname{Gr}_k; \Lambda)$, and put $c(E) = f^* a$ for a classifying map $f$ of $E$. By @thm:clsp-classification, two classifying maps are homotopic, so they give the same class by part 1 of @thm:coh-cohomology-axioms, and isomorphic bundles have the same classifying maps. If $f$ classifies $E$, then $f h$ classifies $h^* E$, so $c(h^* E) = h^* f^* a = h^* c(E)$. The identity classifies $\gamma_k$, so $c(\gamma_k) = a$.
:::

::: check chk:clsp-classification

1. Give a map $g \colon \gamma_1(\mathbb{R}^2) \to \mathbb{R}^\infty$, injective on the fibres, that is not the inclusion, and the classifying map that it gives.
2. Why is $A_t$ injective for $t = \tfrac12$ on the vector $x = (1, -1, 0, 0, \dots)$? Compute $A_{1/2} x$.
3. Over a point, what does @thm:clsp-classification say about $\operatorname{Gr}_k(\mathbb{F}^\infty)$?
:::
