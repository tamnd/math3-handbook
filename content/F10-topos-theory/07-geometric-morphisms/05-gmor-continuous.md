---
title: Morphisms into sheaves and maps of frames
---

Diaconescu's theorem describes the geometric morphisms into $\mathsf{PSh}(\mathcal{C})$. A topology $J$ on $\mathcal{C}$ cuts down the flat functors to those that respect covers. As before, $\mathcal{E} = \mathsf{Sh}(\mathcal{D}, K)$ is given by a small site, and now $(\mathcal{C}, J)$ is a small site too.

## Continuous flat functors

A functor $A \colon \mathcal{C} \to \mathcal{E}$ is *continuous* if for each $c$ and each $S \in J(c)$ the family of maps $A(g) \colon A(\operatorname{dom} g) \to A(c)$, for $g \in S$, is jointly epic. Let $\mathsf{Flat}_J(\mathcal{C}, \mathcal{E})$ be the full subcategory of $\mathsf{Flat}(\mathcal{C}, \mathcal{E})$ on the continuous flat functors.

::: theorem thm:gmor-continuous (Geometric morphisms into a topos of sheaves) {lean="none: this chapter has no Lean ties"}
The functor $f \mapsto f^\ast \mathbf{a} \mathsf{y}$, $\alpha \mapsto \alpha \mathbf{a} \mathsf{y}$, is an equivalence
$$ \mathsf{Geom}(\mathcal{E}, \mathsf{Sh}(\mathcal{C}, J)) \simeq \mathsf{Flat}_J(\mathcal{C}, \mathcal{E}) . $$
For a continuous flat $A$, the inverse image of the geometric morphism is the restriction of $- \otimes_{\mathcal{C}} A$ to sheaves, and the direct image is $X \mapsto \mathcal{E}(A(-), X)$.
:::

::: proof
Let $\iota \colon \mathsf{Sh}(\mathcal{C}, J) \to \mathsf{PSh}(\mathcal{C})$ be the geometric morphism with $\iota^\ast = \mathbf{a}$ and the inclusion as $\iota_\ast$ (@ex:gmor-examples). Composition with $\iota$ is a functor $\mathsf{Geom}(\mathcal{E}, \mathsf{Sh}(\mathcal{C}, J)) \to \mathsf{Geom}(\mathcal{E}, \mathsf{PSh}(\mathcal{C}))$, with $f \mapsto \iota f$ and $\alpha \mapsto \alpha \mathbf{a}$. Followed by $\Phi$ of @thm:gmor-diaconescu, it is the functor of the theorem. We show that it is fully faithful and that its essential image is the continuous flat functors.

*Fully faithful.* The inclusion $\iota_\ast$ is fully faithful, so the counit $\varepsilon \colon \mathbf{a} \iota_\ast \Rightarrow 1$ is an isomorphism (@thm:adj-reflective). A transformation $\alpha \colon f^\ast \Rightarrow g^\ast$ is recovered from $\alpha \mathbf{a}$ as $\alpha \mathbf{a} \iota_\ast$ conjugated by $\varepsilon$. Conversely, let $\beta \colon f^\ast \mathbf{a} \Rightarrow g^\ast \mathbf{a}$, and let $\alpha$ be $\beta \iota_\ast$ conjugated by $\varepsilon$. For a presheaf $P$ with the unit $\eta_P \colon P \to \iota_\ast \mathbf{a} P$, the map $\mathbf{a} \eta_P$ is an isomorphism with inverse $\varepsilon_{\mathbf{a} P}$, by the triangle identity. Naturality of $\beta$ at $\eta_P$ then gives $\alpha_{\mathbf{a} P} = \beta_P$. So $\alpha \mapsto \alpha \mathbf{a}$ is a bijection.

*Image in the continuous functors.* Let $A = f^\ast \mathbf{a} \mathsf{y}$. It is flat, since it is $\Phi(\iota f)$. Let $S \in J(c)$, viewed as a subpresheaf of $\mathsf{y}(c)$. The maps $\hat{g} \colon \mathsf{y}(\operatorname{dom} g) \to S$ for $g \in S$ are jointly epic, since $g = \hat{g}(1)$. The map $\mathbf{a}(S \to \mathsf{y}(c))$ is an isomorphism (@prop:shfs-local-iso). The left adjoints $\mathbf{a}$ and $f^\ast$ preserve jointly epic families. So the maps $A(g)$ are jointly epic, and $A$ is continuous.

*Each continuous flat functor is in the image.* Let $A$ be flat and continuous, and let $R(X) = \mathcal{E}(A(-), X)$. We show that $R(X)$ is a sheaf. Let $S \in J(c)$. By @prop:gtop-matching-map, the sheaf condition on $S$ says that each map $S \to R(X)$ extends in exactly one way along $S \subseteq \mathsf{y}(c)$. By the adjunction of @thm:kan-yoneda-extension, this says that each map $S \otimes A \to X$ extends in exactly one way along the map $m \colon S \otimes A \to \mathsf{y}(c) \otimes A = A(c)$. So it is enough that $m$ is an isomorphism. It is a mono, since $- \otimes A$ preserves monos. Its composites with the maps $\mathsf{y}(\operatorname{dom} g) \otimes A \to S \otimes A$ are the maps $A(g)$, which are jointly epic. So $m$ is an epi, and an isomorphism by @cor:shfs-balanced.

So $R$ takes values in sheaves. For a sheaf $F$, $\mathcal{E}(F \otimes A, X) \cong \operatorname{Hom}(F, R X)$, so the restriction of $- \otimes A$ to sheaves is left adjoint to $R$. It preserves finite limits, since the inclusion and $- \otimes A$ do. This gives a geometric morphism $f \colon \mathcal{E} \to \mathsf{Sh}(\mathcal{C}, J)$. For each presheaf $P$,
$$ \mathcal{E}(P \otimes A, X) \cong \operatorname{Hom}(P, R X) \cong \operatorname{Hom}(\mathbf{a} P, R X) \cong \mathcal{E}(\mathbf{a} P \otimes A, X) , $$
naturally in $X$, as $R X$ is a sheaf. By the Yoneda lemma, $P \otimes A \cong f^\ast \mathbf{a} P$. With $P = \mathsf{y}(c)$ this gives $f^\ast \mathbf{a} \mathsf{y} \cong A$.
:::

## Morphisms of sites

A functor in the other direction between sites gives a geometric morphism, if it is flat and respects covers.

::: definition def:gmor-site-morphism (Morphism of sites) {lean="none: this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ and $(\mathcal{D}, K)$ be small sites. A **morphism of sites** $(\mathcal{D}, K) \to (\mathcal{C}, J)$ is a functor $u \colon \mathcal{C} \to \mathcal{D}$ with two properties.

1. The functor $\mathbf{a} \mathsf{y} u \colon \mathcal{C} \to \mathsf{Sh}(\mathcal{D}, K)$ is flat.
2. For each $S \in J(c)$, the sieve generated by the arrows $u(g)$, $g \in S$, lies in $K(u c)$.
:::

The morphism of sites points against the functor $u$, in the direction of the geometric morphism that it gives. Many books ask instead that $u$ preserve finite limits. That makes sense only when $\mathcal{C}$ has finite limits, and the proposition shows that it is a special case.

::: proposition prop:gmor-site-morphism (A morphism of sites gives a geometric morphism) {lean="none: this chapter has no Lean ties"}
A morphism of sites $u$ gives a geometric morphism $f \colon \mathsf{Sh}(\mathcal{D}, K) \to \mathsf{Sh}(\mathcal{C}, J)$ with $f^\ast \mathbf{a} \mathsf{y}(c) \cong \mathbf{a} \mathsf{y}(u c)$. If $\mathcal{C}$ and $\mathcal{D}$ have finite limits, a functor $u$ that preserves finite limits and has property 2 is a morphism of sites.
:::

::: proof
Let $A = \mathbf{a} \mathsf{y} u$, which is flat. For continuity let $S \in J(c)$, and let $T \in K(u c)$ be the sieve generated by the $u(g)$. As in the proof of @thm:gmor-continuous, the maps $\mathbf{a} \mathsf{y}(h)$ for $h \in T$ are jointly epic onto $\mathbf{a} \mathsf{y}(u c)$. Each $h \in T$ has the form $u(g) h'$, so $\mathbf{a} \mathsf{y}(h)$ factors through $A(g)$. A family through which a jointly epic family factors is jointly epic. So $A$ is continuous, and @thm:gmor-continuous gives $f$ with $f^\ast \mathbf{a} \mathsf{y} \cong A$.

If $u$ preserves finite limits, so does $A$: the Yoneda embedding preserves limits, and $\mathbf{a}$ preserves finite limits. By @thm:gmor-lex-extension, $A$ is flat.
:::

For a continuous map $h \colon X \to Y$, the map $h^{-1} \colon \mathsf{Open}(Y) \to \mathsf{Open}(X)$ preserves finite intersections and covers. So it is a morphism of sites. Its geometric morphism is isomorphic to the one of @ex:gmor-examples, by the next proposition, since both inverse images send $\mathsf{y}(V)$ to $\mathsf{y}(h^{-1}(V))$.

## Frames and locales

For a frame $L$ write $\mathsf{Sh}(L)$ for $\mathsf{Sh}(L, J)$ with the join topology of @prop:gtop-join-topology. Here $\mathsf{y}(a)$ is a sheaf: $\mathsf{y}(a)(b)$ has one element when $b \leq a$ and none otherwise, and $\bigvee S = b$ with all $s \leq a$ forces $b \leq a$.

::: proposition prop:gmor-frames (Maps of frames are geometric morphisms) {lean="none: this chapter has no Lean ties"}
Let $L$ and $M$ be frames. Then $\mathsf{Geom}(\mathsf{Sh}(L), \mathsf{Sh}(M))$ is equivalent to the set of the maps of frames $M \to L$. Here $\varphi \leq \psi$ means that $\varphi(b) \leq \psi(b)$ for all $b$, and the ordered set is a category with at most one arrow from $\varphi$ to $\psi$. The morphism of $\varphi$ has $f^\ast \mathsf{y}(b) = \mathsf{y}(\varphi(b))$.
:::

::: proof
*Subterminal sheaves.* Let $F \subseteq 1$ be a subsheaf, and let $D$ be the set of the $b$ with $F(b) = 1$. It is a down-set. If $b = \bigvee S$ with $S \subseteq D$, the sheaf condition puts $b$ in $D$. So $D$ contains its join $a$, and $F = \mathsf{y}(a)$. As $\mathsf{y}(a) \leq \mathsf{y}(a')$ exactly when $a \leq a'$, the subobjects of $1$ are the $\mathsf{y}(a)$, ordered as $L$. A family $\mathsf{y}(a_i) \to \mathsf{y}(a)$ is jointly epic if and only if $\bigvee a_i = a$. This follows from @lem:gmor-jointly-epic at the element of $\mathsf{y}(a)(a)$: the sieve of the $d \leq a$ that lie below some $a_i$ must cover $a$.

*From morphisms to frame maps.* By @thm:gmor-continuous, a geometric morphism $f$ is given by the continuous flat functor $A = f^\ast \mathsf{y}$. As $f^\ast$ preserves monos and $1$, each $A(b)$ is subterminal, so $A(b) \cong \mathsf{y}(\varphi(b))$ for exactly one $\varphi(b) \in L$. Then $\varphi$ preserves finite meets, since $f^\ast$ preserves $1$ and pullbacks and $\mathsf{y}(b) \times \mathsf{y}(b') = \mathsf{y}(b \wedge b')$. Continuity at the sieve of a cover $b = \bigvee S$ gives $\varphi(b) = \bigvee \varphi(S)$. So $\varphi$ is a map of frames.

*From frame maps to morphisms.* Let $\varphi \colon M \to L$ be a map of frames, and let $A = \mathsf{y} \varphi$. It preserves finite meets and the top, which are the finite limits of $M$. So $A$ is flat by @thm:gmor-lex-extension. It is continuous by the criterion for jointly epic families above.

*Transformations.* A map into a subterminal object is unique if it exists. So there is at most one natural transformation $\mathsf{y} \varphi \Rightarrow \mathsf{y} \psi$, and there is one exactly when $\varphi \leq \psi$. Each continuous flat functor is isomorphic to exactly one $\mathsf{y} \varphi$. So $\mathsf{Flat}_J(M, \mathsf{Sh}(L))$ is equivalent to the ordered set of the frame maps.
:::

In the language of Chapter 2, a locale map $L \to M$ is a frame map $M \to L$. So the localic toposes, up to equivalence, with the geometric morphisms up to isomorphism, are the locales with their maps. This proves the statement of Chapter 4 after @thm:gira-localic.

For spaces the frame forgets some information. A continuous $h \colon X \to Y$ gives the frame map $h^{-1}$. Two maps can give the same frame map. Let $Y = \{p, q\}$ with the open sets $\varnothing$ and $Y$ only. The two maps $1 \to Y$ give the same frame map, so they give isomorphic geometric morphisms $\mathsf{Set} \to \mathsf{Sh}(Y)$. And a frame map need not come from a map: Section 7.6 finds a point of $\mathsf{Sh}(Z)$, for an infinite $Z$ with the cofinite topology, that is no point of $Z$. Both problems vanish for the sober spaces of Section 7.6.

::: check chk:gmor-continuous
Let $M = \{0 < m < 1\}$, the frame of the Sierpiński space, and $L = \{0 < 1\}$, the frame of a point. List the maps of frames $M \to L$ and their order. What does @prop:gmor-frames say about the points of the Sierpiński space?
:::
