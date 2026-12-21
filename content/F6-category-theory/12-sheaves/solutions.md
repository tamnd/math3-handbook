---
title: Solutions
---

## Check yourself

::: answer chk:shv-opening
1. Yes. The glued function $f$ is continuous, and $f(x) = f_i(x) > 0$ for an $i$ with $x \in U_i$. Positivity is a local condition.
2. A locally constant function is constant on each of the $3$ intervals, so there are $2^3 = 8$ of them, and $2$ of them are constant.
3. If $|f_i| \le M_i$ on $U_i$ for $i = 1, \dots, n$, then the glued function satisfies $|f| \le \max(M_1, \dots, M_n)$.
:::

::: answer chk:shv-presheaves
1. One morphism for each pair $U \subseteq V$ of subsets. Each point lies in neither, in $V$ only, or in both, so there are $3^3 = 27$ morphisms.
2. Yes, since identity maps compose to identity maps. It is not a sheaf, since $F(\varnothing)$ has $2$ elements.
3. The open sets $W$ with $W \cap \{a, b\} = \{a\}$. Since $X \cap \{a, b\} = \{a, b\}$, only $W = \{a\}$.
:::

::: answer chk:shv-sheaves
1. No. It is the constant presheaf $P_{\mathbb{R}}$, and $(0, 1) \cup (2, 3)$ is a nonempty open set that is not connected, so @prop:shv-constant-connected applies.
2. Yes. $F(\varnothing)$ is a point, so it is a sheaf by @prop:shv-sierpinski.
3. By @ex:shv-span, $F(\{a, b\}) \cong F(\{a\}) \times F(\{b\})$, with $2 \cdot 3 = 6$ elements.
:::

::: answer chk:shv-stalks
1. They are the same. A continuous function is bounded on $[-1/2, 1/2]$, so its germ at $0$ is the germ of a bounded function on $(-1/2, 1/2)$. So the map $B_0 \to C_0$ is a bijection.
2. $U_0 = S$ and $U_1 = \{1\}$, so $F_0 = F(S)$ and $F_1 = F(\{1\})$.
3. At $0$, no: $\max(0, x) > 0$ for $x > 0$, so the functions differ on each interval around $0$. At $-1$, yes: both are $0$ on $(-2, 0)$.
:::

::: answer chk:shv-etale
1. The set has $3$ components, so there are $2^3 = 8$ sections.
2. The map $t \mapsto t^2$ on $\mathbb{R}$ is not injective on any open set around $0$, so it is not a local homeomorphism. On $\mathbb{R} \setminus \{0\}$ it maps each of the two half-lines homeomorphically onto the open set $(0, \infty)$, so it is a local homeomorphism.
3. $\pi$ maps the basic open set of $s \in F(U)$ onto $U$, and each open set of $\operatorname{Et}(F)$ is a union of basic open sets.
:::

::: answer chk:shv-sheafification
1. The sheaf $C$. A continuous function is bounded on an open set around each point, so the inclusion $B \to C$ is a bijection on stalks. So the morphism $B^{\#} \to C$ that it induces is a bijection on stalks, and an isomorphism by @thm:shv-stalks-iso.
2. $(a_\ast A)(\{b\})$ is a point, since $a \notin \{b\}$. The stalk at $c$ is $(a_\ast A)(U_c) = (a_\ast A)(X) = A$.
3. Yes. The cokernel has the stalks $G_x / \varphi_x(F_x) = 0$ by @thm:shv-abelian, so it is $0$ by @thm:shv-stalks-iso, and a morphism with cokernel $0$ is an epimorphism.
:::

::: answer chk:shv-images
1. $f_\ast F = F(p) \times F(q)$, a set with $6$ elements, and $f^{-1}$ of it is the constant sheaf with this value. Its stalks at $p$ and $q$ have $6$ elements, and its global sections $36$.
2. $j_\ast \underline{\mathbb{Z}}((-1, 2)) = \underline{\mathbb{Z}}((-1, 2) \cap (0, 1)) = \underline{\mathbb{Z}}((0, 1)) = \mathbb{Z}$.
3. By @eq:shv-inverse-stalk, the stalk is $G_y$ at each $x$.
:::

## Exercises

::: solution exr:shv-continuous-presheaf
Sums, products and constants of continuous functions are continuous, and restriction preserves them, so restriction is a ring homomorphism. The functions $0$ and $\max(0, x - 1)$ agree on $(0, 1)$, so restriction is not injective. The function $1/x$ on $(0, 1)$ is not bounded, while a continuous function on $\mathbb{R}$ is bounded on $[0, 1]$, so restriction is not onto.
:::

::: solution exr:shv-two-components
The intervals do not meet, and $P(\varnothing)$ is a point, so all $4$ pairs are compatible. $P(X) = \{0, 1\}$ has $2$ elements, whose restrictions are the constant pairs. By @prop:shv-constant, $P^{\#}(X)$ is the set of the locally constant functions, with $2^2 = 4$ elements.
:::

::: solution exr:shv-constant-stalks
A locally constant $f$ is constant on an open set $V$ around $x$, so its germ at $x$ is the germ of the constant $f(x)$. So $[f]_x \mapsto f(x)$ is a well-defined map $\underline{A}_x \to A$. It is onto, since constants are locally constant. If $f(x) = g(x)$, then $f$ and $g$ agree on an open set around $x$ on which both are constant, so the map is injective.
:::

::: solution exr:shv-section-restriction
A section $s$ over $U$ satisfies $s(x) = x$ for each $x \in U$, so it exists only if $U \subseteq E$, and then it is the inclusion, which is continuous for the subspace topology. For $V \subseteq U$, the restriction map sends the point to the point when $U \subseteq E$, and it is the empty map when $U \not\subseteq E$. The stalk at $x$ is nonempty exactly when some open set $U$ with $x \in U \subseteq E$ exists, that is, when $x$ is an interior point, and then it is a point.
:::

::: solution exr:shv-indiscrete
A cover of $X$ has union $X$, so it contains $X$, and imposes no condition. So the only condition is the empty cover of $\varnothing$: $F(\varnothing)$ is a point. A morphism of sheaves is then a map $F(X) \to G(X)$, since the component at $\varnothing$ is forced. Each set $A$ is $F(X)$ for the sheaf with $F(X) = A$ and $F(\varnothing)$ a point, so $F \mapsto F(X)$ is an equivalence. The only open set around $x$ is $X$, so $F_x = F(X)$.
:::

::: solution exr:shv-sierpinski-morphisms
Each cover of $S$ contains $S$, since only $S$ contains $0$, and each cover of $\{1\}$ contains $\{1\}$. A cover that contains $U$ itself imposes no condition, since a compatible family is the restriction of its component on $U$. So $F$ is a sheaf exactly when $F(\varnothing)$ is a point, and then $F$ is the map $F(S) \to F(\{1\})$. A morphism has the components $\varphi_S$ and $\varphi_{\{1\}}$, the component at $\varnothing$ is forced, and naturality for $\{1\} \subseteq S$ says that the square commutes. With $|F(S)|, |F(\{1\})| \in \{1, 2\}$, the numbers of maps are $1^1 + 1^2 + 2^1 + 2^2 = 8$.
:::

::: solution exr:shv-locally-bounded
Let $L(U)$ be the set of the locally bounded functions on $U$. Restriction keeps a function locally bounded. Locality holds for functions. A glued function is bounded on an open set around $x$ inside some $U_i$, so gluing holds. The inclusion $B' \to L$ is injective on stalks, and onto, since a locally bounded function is bounded on an open set around $x$. So the morphism $B'^{\#} \to L$ is a bijection on stalks, and an isomorphism by @thm:shv-stalks-iso. The function $1/x$ on $(0, 1)$ is locally bounded and not bounded.
:::

::: solution exr:shv-skyscraper-image
$(i_\ast A)(U) = A(i^{-1}(U))$, which is $A$ when $x \in U$ and the one-point set $A(\varnothing)$ when $x \notin U$. These are the sets and the maps of $x_\ast A$. By @thm:shv-image-adjunction and @eq:shv-inverse-stalk, morphisms $O \to a_\ast A$ match maps $O_a \to A$. Here $O_a = O(\{a\}) = \{\varnothing, \{a\}\}$, so there are $2^2 = 4$ morphisms.
:::

::: solution exr:shv-germ-units
If $f(x) \ne 0$, then $f \ne 0$ on an open set $V$ around $x$, and $1/f \in C(V)$ gives the inverse germ. If $[f]_x [g]_x = 1$, then $f(x) g(x) = 1$, so $f(x) \ne 0$. The germs with $f(x) = 0$ form the kernel of the evaluation $C_x \to \mathbb{R}$, an ideal with quotient the field $\mathbb{R}$, so a maximal ideal. Each proper ideal consists of non-units, so it lies in this kernel, which is therefore the only maximal ideal.
:::

::: solution exr:shv-equalizer-ab
For homomorphisms, $(p - q)(t) = 0$ exactly when $p(t) = q(t)$, so the kernel of $p - q$ is the set of the compatible families. Exactness at $F(U)$ says that $e$ is injective, and exactness at $\prod F(U_i)$ says that its image is this kernel. Together they say that $e$ is a bijection onto the compatible families, which is the condition of @thm:shv-equalizer.
:::

::: solution exr:shv-separated
Let locality hold, and let $\eta_U(s) = \eta_U(t)$. Then $s$ and $t$ have the same germ at each $x \in U$, so they agree on open sets $W_x$ around the points, which cover $U$. Locality gives $s = t$. Conversely, let each $\eta_U$ be injective, and let $s|_{U_i} = t|_{U_i}$ for a cover. Then $s$ and $t$ have the same germs, so $\eta_U(s) = \eta_U(t)$ and $s = t$.
:::

::: solution exr:shv-double-cover
On an open arc $A = \{ e^{i \theta} : \alpha < \theta < \beta \}$ with $\beta - \alpha \le 2 \pi$, the maps $e^{i \theta} \mapsto \pm e^{i \theta / 2}$ are two sections, and $p$ maps each of the two arcs of $p^{-1}(A)$ homeomorphically onto $A$. So $p$ is a local homeomorphism. For two continuous square roots $s$ and $s'$ on $A$, the quotient $s / s'$ is continuous with values $\pm 1$ on a connected set, so it is constant, and there are exactly $2$ sections. A section $s$ on $S^1$ would give $s(e^{i \theta}) = \varepsilon e^{i \theta / 2}$ with a constant sign $\varepsilon$ for $0 \le \theta < 2 \pi$. As $\theta \to 2 \pi$ this tends to $-\varepsilon \ne s(1)$, a contradiction. On an arc $A$ with the root $r$, $s \mapsto s / r$ is an isomorphism to the locally constant functions to $\{\pm 1\}$, so the sheaf is locally constant. A constant sheaf with $2$ sections over arcs would have $2$ sections over the connected $S^1$, not $0$.
:::

::: solution exr:shv-polynomial
Restricting twice is restricting once, so $\mathrm{Pol}$ is a presheaf, and locality holds since sections are functions. The locally polynomial functions form a sheaf $L$, since the condition is local. The inclusion $\mathrm{Pol} \to L$ is a bijection on stalks, so the induced map $\mathrm{Pol}^{\#} \to L$ is a bijection on stalks, and $\mathrm{Pol}^{\#} \cong L$ by @thm:shv-stalks-iso. On an interval, the set of the points near which $f$ equals a fixed polynomial $q$ is open, and so is its complement, since two polynomials that agree on an open set are equal. So $f = q$ on the whole interval. On $(0, 1) \cup (2, 3)$, the function that is $0$ on $(0, 1)$ and $x$ on $(2, 3)$ is in $L$, and a polynomial that vanishes on $(0, 1)$ is $0$.
:::

::: solution exr:shv-images-compose
$(g \circ f)_\ast F(W) = F(f^{-1}(g^{-1}(W))) = (g_\ast f_\ast F)(W)$, with the same restriction maps. By @thm:shv-image-adjunction, $f^{-1} \circ g^{-1}$ is left adjoint to $g_\ast \circ f_\ast = (g \circ f)_\ast$, and so is $(g \circ f)^{-1}$. Two left adjoints of one functor are isomorphic. For $W \subseteq U$ open, $j^{-1} G(W) = G(W)$ by @ex:shv-images, so $j^{-1} j_\ast F(W) = j_\ast F(W) = F(W \cap U) = F(W)$, with the same restriction maps. So $j^{-1} j_\ast F \cong F$.
:::

::: solution exr:shv-leray
The complement of $K$ is a disjoint union of open intervals. Extend $f$ linearly on each bounded gap $(a, b)$ with $a, b \in K$, and as a constant on an unbounded gap. At a point $x \in K$, the extension is continuous from each side. On a gap that ends at $x$ the linear function tends to $f(x)$, and otherwise the nearby new values lie between values of $f$ at points of $K$ near $x$. Restricting this extension to each open set $U \supseteq K$ shows that the map from the colimit is onto. For $K = \{0\}$ the colimit is the stalk $C_0$, and the germs of $0$ and of $x$ both map to $0 \in C(\{0\}) = \mathbb{R}$, but they differ.
:::

::: solution exr:shv-godement
On a disk $D$ with center $z_0$, lift $t \mapsto g(z_0 + t (z - z_0))$ along $\exp$ from a fixed logarithm of $g(z_0)$. The lifts are unique, and a compactness argument shows that the end points depend continuously on $z$, so $g$ has a continuous logarithm on $D$ and $Q(D) = 0$. For $g$ on $X$, a lift $L$ on $[0, 2 \pi]$ exists by the same argument, and $\exp(L(2 \pi)) = \exp(L(0))$, so the number $(L(2 \pi) - L(0)) / (2 \pi i)$ is an integer. It adds under products, and it is $0$ for $g = \exp \circ f$, with $L(t) = f(e^{it})$, so it is defined on $Q(X)$. It is $n$ for $g(z) = z^n$, so it is onto. If it is $0$, lifting along the rays from the circle gives a continuous logarithm of $g$ on $X$, so the map is injective.
:::

::: solution exr:shv-compute
The program prints $904$ and $26$. By @ex:shv-span, a sheaf has $F(\{a, b\}) \cong F(\{a\}) \times F(\{b\})$, so with sets of at most $2$ elements one of $F(\{a\})$ and $F(\{b\})$ is a point. If both are points, $F(X)$ has $1$ or $2$ elements: $2$ sheaves. If $|F(\{b\})| = 2$, the map $F(\{a, b\}) \to F(\{b\})$ is one of $2$ bijections, and $F(X) \to F(\{a, b\})$ is one of $2 + 4$ maps: $12$ sheaves. The case $|F(\{a\})| = 2$ gives $12$ more, so $2 + 12 + 12 = 26$. On the Sierpiński space, $\sum o^s e^o = 36$ over the sizes $e, o, s \in \{1, 2\}$ of $F(\varnothing)$, $F(\{1\})$ and $F(S)$, and the $8$ sheaves are the terms with $e = 1$.
:::

::: solution exr:shv-lean
The theorem `TopCat.Sheaf.eq_of_locally_eq` has exactly this statement, so the proof is one line.

```lean
example {X : TopCat.{0}} (F : TopCat.Sheaf (Type 0) X) {ι : Type} (U : ι → Opens X)
    (s t : F.1.obj (op (iSup U)))
    (h : ∀ i, F.1.map (Opens.leSupr U i).op s = F.1.map (Opens.leSupr U i).op t) :
    s = t :=
  F.eq_of_locally_eq U s t h
```
:::
