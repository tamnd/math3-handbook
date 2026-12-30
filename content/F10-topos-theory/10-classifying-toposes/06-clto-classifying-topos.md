---
title: The classifying topos
---

The sheaves on the syntactic site form a topos with one special model. Each model in each Grothendieck topos is an inverse image of it, in one way up to isomorphism. This section proves this, and derives completeness for models in toposes.

## The theorem

::: theorem thm:clto-classifying-topos (Classifying topos) {lean="none: this chapter has no Lean ties"}
Let $\mathbb{T}$ be a geometric theory, and let $\mathsf{Set}[\mathbb{T}] = \mathsf{Sh}(\mathcal{C}_{\mathbb{T}}, J_{\mathbb{T}})$. There is a model $G_{\mathbb{T}}$ of $\mathbb{T}$ in $\mathsf{Set}[\mathbb{T}]$ with the following property. For each Grothendieck topos $\mathcal{E}$, the functor
$$ \mathsf{Geom}(\mathcal{E}, \mathsf{Set}[\mathbb{T}]) \to \mathsf{Mod}_{\mathbb{T}}(\mathcal{E}) , \qquad f \mapsto f^\ast G_{\mathbb{T}} , $$
is an equivalence. It is natural in $\mathcal{E}$: for $g \colon \mathcal{F} \to \mathcal{E}$, $(f g)^\ast G_{\mathbb{T}} \cong g^\ast f^\ast G_{\mathbb{T}}$. Each pair $(\mathcal{B}, N)$ of a Grothendieck topos and a model with the same property has $\mathcal{B} \simeq \mathsf{Set}[\mathbb{T}]$, by an equivalence that sends $N$ to a model isomorphic to $G_{\mathbb{T}}$.
:::

The topos $\mathsf{Set}[\mathbb{T}]$ is the **classifying topos** of $\mathbb{T}$, and $G_{\mathbb{T}}$ is its **generic model**. Many books say "universal model". In F8 the words "universal model" have another meaning, so we keep "generic". The geometric morphism $f$ with $f^\ast G_{\mathbb{T}} \cong M$ *classifies* $M$.

::: proof
*Plan.* Compose three equivalences: geometric morphisms into sheaves, continuous flat functors on a site with finite limits, and models.

The topology $J_{\mathbb{T}}$ is subcanonical by @prop:clto-syntactic-topology, so the Yoneda embedding $\mathsf{y}$ lands in $\mathsf{Set}[\mathbb{T}]$, and $\mathbf{a} \mathsf{y} \cong \mathsf{y}$. By @thm:gmor-continuous, $f \mapsto f^\ast \mathsf{y}$ is an equivalence $\mathsf{Geom}(\mathcal{E}, \mathsf{Set}[\mathbb{T}]) \simeq \mathsf{Flat}_{J_{\mathbb{T}}}(\mathcal{C}_{\mathbb{T}}, \mathcal{E})$. Its hypothesis is a small site, and $\mathcal{C}_{\mathbb{T}}$ is small by @lem:clto-normal-form. By @thm:gmor-lex-extension, the flat functors on $\mathcal{C}_{\mathbb{T}}$ are those that preserve finite limits, since $\mathcal{C}_{\mathbb{T}}$ has finite limits (@prop:clto-syntactic-structure). Then @thm:clto-models-functors turns them into models.

The identity of $\mathsf{Set}[\mathbb{T}]$ corresponds to $\mathsf{y}$, so $\mathsf{y}$ is a continuous functor that preserves finite limits. Let $G_{\mathbb{T}}$ be its model. Then $G_{\mathbb{T}} A = \mathsf{y}\{x \colon A . \top\}$. For each $f$, the model of $f^\ast \mathsf{y}$ has the sorts $f^\ast \mathsf{y}\{x \colon A . \top\} = f^\ast(G_{\mathbb{T}} A)$, and the same holds for the symbols. So the composite of the three equivalences is $f \mapsto f^\ast G_{\mathbb{T}}$. Naturality holds since $(f g)^\ast \cong g^\ast f^\ast$. These isomorphisms are the canonical ones, so they satisfy the coherence laws.

*Uniqueness.* Let $(\mathcal{B}, N)$ have the property. The model $G_{\mathbb{T}}$ gives $p \colon \mathsf{Set}[\mathbb{T}] \to \mathcal{B}$ with $p^\ast N \cong G_{\mathbb{T}}$, and $N$ gives $q \colon \mathcal{B} \to \mathsf{Set}[\mathbb{T}]$ with $q^\ast G_{\mathbb{T}} \cong N$. Then $(q p)^\ast G_{\mathbb{T}} \cong p^\ast N \cong G_{\mathbb{T}}$. The functor $f \mapsto f^\ast G_{\mathbb{T}}$ is full and faithful. So the isomorphism $(q p)^\ast G_{\mathbb{T}} \cong 1^\ast G_{\mathbb{T}}$ is the image of an isomorphism $q p \cong 1$. In the same way, $p q \cong 1$.
:::

By the proof of @thm:clto-models-functors, the generic model interprets each formula by the representable sheaf of its object:
$$ [\![ \vec{x} . \varphi ]\!]_{G_{\mathbb{T}}} = \mathsf{y}\{\vec{x} . \varphi\} \subseteq \mathsf{y}\{\vec{x} . \top\} . $$
@fig:clto-generic draws the theorem. For the empty theory of one sort, the object classifier of Section 10.1 has the same property. So the uniqueness part gives $\mathsf{Set}[\mathbb{T}] \simeq [\mathsf{FinSet}, \mathsf{Set}]$, with $U$ as the generic model. @ex:clto-bare-sort found $\mathsf{FinSet}^{\mathrm{op}}$ inside $\mathcal{C}_{\mathbb{T}}$.

::: figure fig:clto-generic {fig=f10-clto-generic width=0.85}
The universal property. The classifying topos $\mathsf{Set}[\mathbb{T}]$ at the top holds the generic model $G_{\mathbb{T}}$. Three toposes below it, $\mathsf{Set}$, a topos of sheaves on a space, and a topos of $G$-sets, each hold a model $M$. One geometric morphism $f$ goes from each of them to $\mathsf{Set}[\mathbb{T}]$, and $f^\ast G_{\mathbb{T}} \cong M$. The program checks that each arrow ends at the top box and that the labels sit off the arrows.
:::

## Completeness

::: theorem thm:clto-completeness (Completeness for models in toposes) {lean="none: this chapter has no Lean ties"}
Let $\mathbb{T}$ be a geometric theory and $\varphi \vdash_{\vec{x}} \psi$ a geometric sequent. The following are equivalent.

1. $\mathbb{T}$ proves $\varphi \vdash_{\vec{x}} \psi$.
2. The sequent is valid in each model of $\mathbb{T}$ in each Grothendieck topos.
3. The sequent is valid in the generic model $G_{\mathbb{T}}$.
:::

::: proof
Part 1 gives part 2 by @thm:clto-soundness, and part 2 gives part 3. Assume part 3. Then $\mathsf{y}\{\vec{x} . \varphi\} \le \mathsf{y}\{\vec{x} . \psi\}$ in $\operatorname{Sub}(\mathsf{y}\{\vec{x} . \top\})$. So $\mathsf{y}$ of the inclusion of $\varphi$ factors through $\mathsf{y}$ of the inclusion of $\psi$. Sheaves form a full subcategory of presheaves, and $\mathsf{y}$ is full and faithful (@thm:yon-embedding). So the inclusion of $\varphi$ factors through the inclusion of $\psi$ in $\mathcal{C}_{\mathbb{T}}$. By part 2 of @prop:clto-syntactic-structure, this says that $\mathbb{T}$ proves $\varphi \vdash_{\vec{x}} \psi$.
:::

The proof used two facts: $J_{\mathbb{T}}$ is subcanonical, so the meanings are representable, and $\mathsf{y}$ is full and faithful. In general there are not enough models in $\mathsf{Set}$. Section 10.8 gives a consistent theory with no model in $\mathsf{Set}$, and proves completeness for $\mathsf{Set}$-models of coherent theories.

::: check chk:clto-classifying-topos
1. A model $M$ in $\mathcal{E}$ and a geometric morphism $g \colon \mathcal{F} \to \mathcal{E}$ are given. Which geometric morphism classifies $g^\ast M$?
2. Let $\mathbb{T}$ prove $\top \vdash_{()} \bot$. Show that $\mathsf{Set}[\mathbb{T}]$ is equivalent to the topos with one object.
:::
