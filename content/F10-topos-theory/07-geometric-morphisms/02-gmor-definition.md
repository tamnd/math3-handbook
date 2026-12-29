---
title: Geometric morphisms
---

From Chapter 5 on, a topos is an elementary topos (@def:etop-topos). This section defines the maps between toposes and their transformations, and it lists the first examples.

## The definition

::: definition def:gmor-geometric-morphism (Geometric morphism) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E}$ and $\mathcal{F}$ be toposes. A **geometric morphism** $f \colon \mathcal{F} \to \mathcal{E}$ is a pair of functors
$$ f^\ast \colon \mathcal{E} \to \mathcal{F} , \qquad f_\ast \colon \mathcal{F} \to \mathcal{E} , $$
with an adjunction $f^\ast \dashv f_\ast$, such that $f^\ast$ preserves finite limits. The functor $f^\ast$ is the **inverse image functor** of $f$, and $f_\ast$ is its direct image. For two geometric morphisms $f, g \colon \mathcal{F} \to \mathcal{E}$, a *transformation* $\alpha \colon f \Rightarrow g$ is a natural transformation $\alpha \colon f^\ast \Rightarrow g^\ast$. The geometric morphisms $\mathcal{F} \to \mathcal{E}$ and their transformations form a category $\mathsf{Geom}(\mathcal{F}, \mathcal{E})$, with the composition of natural transformations.
:::

The morphism $f$ points from $\mathcal{F}$ to $\mathcal{E}$, like its direct image. A transformation goes between the inverse images, in the same direction as its name: $\alpha \colon f \Rightarrow g$ is $f^\ast \Rightarrow g^\ast$.

For $f \colon \mathcal{F} \to \mathcal{E}$ and $g \colon \mathcal{E} \to \mathcal{D}$, the composite $g f \colon \mathcal{F} \to \mathcal{D}$ has $(g f)^\ast = f^\ast g^\ast$ and $(g f)_\ast = g_\ast f_\ast$. The adjunction comes from @prop:adj-compose, and $f^\ast g^\ast$ preserves finite limits since both factors do. The identity of $\mathcal{E}$ is the pair of identity functors.

The direct image is fixed by the inverse image up to a unique isomorphism, by @thm:adj-unique. So an isomorphism $f^\ast \cong g^\ast$ is an isomorphism $f \cong g$ in $\mathsf{Geom}(\mathcal{F}, \mathcal{E})$, and we often give a geometric morphism by its inverse image only.

We say that a geometric morphism with some property is *one, up to a unique isomorphism*, when the category of such morphisms is equivalent to the terminal category $1$. This means two things. There is at least one such morphism, and between any two of them there is exactly one transformation. The composite $f \Rightarrow g \Rightarrow f$ is then the only transformation $f \Rightarrow f$, the identity, so each transformation is an isomorphism.

## Examples

::: example ex:gmor-examples (Five geometric morphisms)
1. *Continuous maps.* A continuous $h \colon X \to Y$ gives $h \colon \mathsf{Sh}(X) \to \mathsf{Sh}(Y)$ with $h^\ast = h^{-1}$ and the direct image $h_\ast$ (@thm:shv-image-adjunction). The inverse image preserves finite limits. For an open $U$ of $X$, the open sets $V \supseteq h(U)$ form a nonempty set that is closed under finite intersection. So the colimit in @def:shv-images is filtered, and it commutes with finite limits (@thm:lim-filtered-commute). Finite limits of sheaves are computed at each stage, and sheafification preserves them (@thm:shfs-sheafification).
2. *Sheafification.* Let $(\mathcal{C}, J)$ be a small site. The inclusion $i \colon \mathsf{Sh}(\mathcal{C}, J) \to \mathsf{PSh}(\mathcal{C})$ has the left adjoint $\mathbf{a}$, which preserves finite limits (@thm:shfs-sheafification). So $(\mathbf{a}, i)$ is a geometric morphism $\mathsf{Sh}(\mathcal{C}, J) \to \mathsf{PSh}(\mathcal{C})$.
3. *Change of stages.* A functor $u \colon \mathcal{C} \to \mathcal{D}$ of small categories gives $\mathsf{PSh}(\mathcal{C}) \to \mathsf{PSh}(\mathcal{D})$ with the inverse image $u^\ast$ and the direct image $u_\ast$ (@thm:pshf-change-of-base). The functor $u^\ast$ preserves all limits, since it is a right adjoint of $u_!$.
4. *Groups.* For a homomorphism $\varphi \colon H \to G$, item 3 gives a geometric morphism from right $H$-sets to right $G$-sets. Its inverse image restricts a $G$-set along $\varphi$.
5. *Slices.* Let $X$ be an object of a topos $\mathcal{E}$. The pullback functor $X^\ast \colon \mathcal{E} \to \mathcal{E}/X$, $Y \mapsto (X \times Y \to X)$, has the adjoints $\Sigma_X \dashv X^\ast \dashv \Pi_X$ (@thm:etop-pullback-functor). As a right adjoint, $X^\ast$ preserves limits. The slice $\mathcal{E}/X$ is a topos (@thm:etop-slice). So $(X^\ast, \Pi_X)$ is a geometric morphism $\mathcal{E}/X \to \mathcal{E}$.
:::

## Maps to the topos of sets

::: proposition prop:gmor-to-sets (One geometric morphism to sets) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E}$ be a Grothendieck topos. Then $\mathsf{Geom}(\mathcal{E}, \mathsf{Set})$ is equivalent to the terminal category. The geometric morphism is $\gamma$, with $\gamma^\ast S = \coprod_{s \in S} 1$ and $\gamma_\ast X = \mathcal{E}(1, X)$.
:::

::: proof
Write $\Delta = \gamma^\ast$ and $\Gamma = \gamma_\ast$. The topos $\mathcal{E}$ has disjoint and stable small coproducts (@prop:gira-sums), so $\Delta S$ exists. A function $a \colon S \to T$ gives the map $\Delta a$ with $\Delta a \circ \iota_s = \iota_{a(s)}$.

*The adjunction.* Maps $\coprod_{s} 1 \to X$ correspond to families of maps $1 \to X$ indexed by $S$, that is, to functions $S \to \Gamma X$. The bijection is natural in $S$ and $X$. So $\Delta \dashv \Gamma$.

*Finite limits.* $\Delta 1 = 1$. For functions $a \colon S \to U$ and $b \colon T \to U$, @lem:gira-sum-pullback makes the pullback of $\Delta a$ and $\Delta b$ the sum of the pullbacks of $\iota_{a(s)}$ and $\iota_{b(t)}$ over all pairs $(s, t)$. When $a(s) = b(t)$, this pullback is $1$, since $\iota_{a(s)}$ is a mono. When $a(s) \neq b(t)$, it is $0$ by disjointness. Summands $0$ do not change a sum. So the pullback is $\coprod 1$ over the pairs with $a(s) = b(t)$, which is $\Delta(S \times_U T)$. A functor that preserves $1$ and pullbacks preserves finite limits.

*Each morphism is $\gamma$.* Let $f \colon \mathcal{E} \to \mathsf{Set}$ be a geometric morphism. As a left adjoint, $f^\ast$ preserves sums, and it preserves $1$. The maps $f^\ast(\iota_s) \colon 1 \cong f^\ast 1 \to f^\ast S$ give an isomorphism $\theta_S \colon \Delta S \to f^\ast S$. It is natural in $S$, since $f^\ast(a) \circ f^\ast(\iota_s) = f^\ast(\iota_{a(s)})$, where $\iota_s \colon 1 \to S$ is the element $s$. So $f \cong \gamma$.

*Transformations.* By the last step it is enough to show that the identity is the only natural transformation $\alpha \colon \Delta \Rightarrow \Delta$. The component $\alpha_1$ is a map $1 \to 1$, so it is the identity. For $s \in S$, naturality at the function $s \colon 1 \to S$ gives $\alpha_S \circ \iota_s = \iota_s \circ \alpha_1 = \iota_s$. By the universal property of the sum, $\alpha_S$ is the identity.
:::

The proof uses the small sums of $\mathcal{E}$. The topos $\mathcal{P}$ of finite sets with a permutation (@ex:etop-permutations) has no geometric morphism to $\mathsf{Set}$. An inverse image would send $\mathbb{N} = \coprod_{n} 1$ to a sum of countably many copies of $1$ in $\mathcal{P}$. As in that example, such a sum would have infinitely many maps to $2$, but it is a finite set.

## What an inverse image keeps

An inverse image preserves finite limits by definition. It is a left adjoint, so it preserves all colimits that exist (@thm:adj-preserves-limits). Thus it preserves monos, epis, images, the initial object and finite sums. It need not preserve the exponential or the subobject classifier. Here is a stalk that fails for an exponential.

::: example ex:gmor-stalk-exponential (A stalk that loses an exponential)
Let $X = \mathbb{R}$, and let $x = 0$ with the stalk functor $F \mapsto F_0$, the inverse image of the point $0$ (Section 7.1). Let $F$ be the subterminal sheaf with $F(U) = 1$ when $U \subseteq \mathbb{R} \setminus \{0\}$ and $F(U) = \varnothing$ otherwise. Let $G = 0$ be the initial sheaf, with $G(\varnothing) = 1$ and $G(U) = \varnothing$ for $U \neq \varnothing$.

By @prop:shfs-exponential, $G^F(U) = \operatorname{Hom}(\mathsf{y}(U) \times F, G)$. Here $\mathsf{y}(U) \times F = \mathsf{y}(U \setminus \{0\})$, and $\operatorname{Hom}(\mathsf{y}(W), G) = G(W)$ by the Yoneda lemma. So $G^F(U)$ has one element when $U \setminus \{0\} = \varnothing$ and none otherwise. No nonempty open set lies in $\{0\}$, so $G^F = 0$ and $(G^F)_0 = \varnothing$.

On the other side, no open set around $0$ lies in $\mathbb{R} \setminus \{0\}$, so $F_0 = \varnothing$. Also $G_0 = \varnothing$. The exponential of sets is $G_0^{F_0} = \varnothing^{\varnothing}$, which has one element, the empty function. So $(G^F)_0 \neq G_0^{F_0}$.
:::

::: check chk:gmor-definition
Let $1$ be the terminal category, and let $u \colon 1 \to \mathcal{C}$ pick an object $c$ of a small category $\mathcal{C}$. By item 3 of @ex:gmor-examples, $u$ gives a geometric morphism $\mathsf{Set} \to \mathsf{PSh}(\mathcal{C})$. What is its inverse image? Show that an arrow $g \colon d \to c$ gives a transformation between the morphisms for $c$ and for $d$, and say in which direction it goes.
:::
