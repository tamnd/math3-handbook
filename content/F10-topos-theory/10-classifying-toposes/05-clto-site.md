---
title: The syntactic site
---

The joins in the axioms of a theory become covers in its syntactic category. This section defines the topology and proves that the models of the theory in a topos are the continuous functors that preserve finite limits.

## The topology

For an arrow $f$ of $\mathcal{C}_{\mathbb{T}}$ with codomain $c$, write $\operatorname{im} f$ for its image in $\operatorname{Sub}(c)$ (@prop:clto-syntactic-structure, part 4). Recall that a sieve $S$ on $c$ is a set of arrows into $c$, closed under composition on the right.

::: proposition prop:clto-syntactic-topology (The syntactic topology) {lean="none: this chapter has no Lean ties"}
For an object $c = \{\vec{x} . \varphi\}$ of $\mathcal{C}_{\mathbb{T}}$, let $J_{\mathbb{T}}(c)$ be the set of sieves $S$ on $c$ with $\bigvee_{f \in S} \operatorname{im} f = c$ in $\operatorname{Sub}(c)$. Then $J_{\mathbb{T}}$ is a Grothendieck topology on $\mathcal{C}_{\mathbb{T}}$, and it is subcanonical.
:::

We call $(\mathcal{C}_{\mathbb{T}}, J_{\mathbb{T}})$ the **syntactic site** of $\mathbb{T}$. A family $(f_i)_{i \in I}$ of arrows into $c$ generates a covering sieve exactly when $\bigvee_i \operatorname{im} f_i = c$, since $\operatorname{im}(f h) \le \operatorname{im} f$. In formulas, $\varphi \vdash_{\vec{x}} \bigvee_{i} \exists \vec{y}_i \, \theta_i$ for $f_i = \theta_i$. The category is small, so each sieve is a set and the join is a join over a set. For the formula $\varphi \vdash \bigvee_i \psi_i$ with $\psi_i \vdash \varphi$, the inclusions of the $\{\vec{x} . \psi_i\}$ form a covering family. So the joins in the axioms become covers.

::: proof
*Plan.* Each step is a property of images and pullbacks from @prop:clto-syntactic-structure.

*Maximal sieve.* It contains $1_c$, whose image is $c$.

*Stability.* Let $S \in J_{\mathbb{T}}(c)$ and $\theta \colon d \to c$. For $f \in S$, let $p$ be the pullback of $f$ along $\theta$. Then $\theta p$ factors through $f$, so $p \in \theta^\ast S$. By parts 3 and 5, $\operatorname{im} p = \theta^\ast \operatorname{im} f$. Pullback preserves joins, so $\bigvee_{f} \operatorname{im} p = \theta^\ast c = d$. @fig:clto-square draws this step.

*Transitivity.* Let $S \in J_{\mathbb{T}}(c)$, and let $R$ be a sieve on $c$ with $f^\ast R \in J_{\mathbb{T}}(\operatorname{dom} f)$ for each $f \in S$. The map $\exists_f$ is a left adjoint, so it preserves joins, and $\exists_f \operatorname{im} h = \operatorname{im}(f h)$. So $\operatorname{im} f = \exists_f \bigvee_{h \in f^\ast R} \operatorname{im} h = \bigvee_{h} \operatorname{im}(f h)$, and each $f h$ lies in $R$. Thus $\bigvee_{g \in R} \operatorname{im} g \ge \bigvee_{f \in S} \operatorname{im} f = c$.

*Subcanonical.* Two remarks come first. If $\alpha \vdash \beta$ for two arrows with the same ends, then $\alpha \dashv\vdash \beta$. Indeed, $\beta \vdash \exists \vec{y}' \, \alpha'$ by totality of $\alpha$, and $\beta \wedge \alpha' \vdash \beta \wedge \beta' \vdash \vec{y} = \vec{y}'$, so $\beta \vdash \alpha$. Next, a covering family is jointly epic. Let $\theta f = \theta' f$ for each $f \colon \{\vec{z} . \omega\} \to c$ of $S$. Then $\theta \wedge f \vdash \theta f = \theta' f \vdash \exists \vec{x}' \, (f' \wedge \theta')$, and single values of $f$ give $\theta \wedge f \vdash \theta'$. Since $\theta \vdash \varphi \vdash \bigvee_f \exists \vec{z} \, f$, the distributive and Frobenius laws give $\theta \vdash \theta'$.

Let $e = \{\vec{y} . \psi\}$, and let $(\theta_f \colon \operatorname{dom} f \to e)_{f \in S}$ be a matching family. Put
$$ \gamma = \bigvee_{f \in S} \exists \vec{z}_f \, (f \wedge \theta_f) \quad \text{in context } \vec{x}, \vec{y} . $$
Then $\gamma \vdash \varphi \wedge \psi$. It is total, since $\varphi \vdash \bigvee_f \exists \vec{z}_f \, f$ and $f \vdash \omega_f \vdash \exists \vec{y} \, \theta_f$. For single values, take $f$ and $g$ in $S$. Their pullback is $\{\vec{z}, \vec{w} . \exists \vec{x} \, (f \wedge g)\}$, and the matching condition says that $\theta_f$ and $\theta_g$ agree on it. So $f \wedge g \wedge \theta_f \wedge \theta_g[\vec{y}'/\vec{y}] \vdash \theta_g \wedge \theta_g[\vec{y}'/\vec{y}] \vdash \vec{y} = \vec{y}'$. The distributive and Frobenius laws bring $\gamma \wedge \gamma[\vec{y}'/\vec{y}]$ to a join of these cases. Last, $\theta_f \vdash \exists \vec{x} \, (f \wedge \gamma) = \gamma f$, so $\gamma f = \theta_f$ by the first remark. The second remark makes $\gamma$ unique.
:::

::: figure fig:clto-square {fig=f10-clto-square width=0.85}
Stability of covers. On the right, an object $c$ with a covering family $f_1, f_2$ whose images are two overlapping regions that fill $c$. On the left, an arrow $\theta \colon d \to c$ and the pullbacks $p_1, p_2$ of the $f_i$, whose images $\theta^\ast \operatorname{im} f_i$ fill $d$. The program computes the preimages on a finite model and checks that their union is all of $d$.
:::

## Models are continuous functors

Recall from @thm:gmor-continuous that $\mathsf{Flat}_J(\mathcal{C}, \mathcal{E})$ is the category of the flat functors $\mathcal{C} \to \mathcal{E}$ that send covering sieves to jointly epic families. The category $\mathcal{C}_{\mathbb{T}}$ has finite limits, so by @thm:gmor-lex-extension its flat functors are those that preserve finite limits.

::: lemma lem:clto-homomorphisms (Homomorphisms keep geometric formulas) {lean="none: this chapter has no Lean ties"}
Let $h \colon M \to N$ be a homomorphism of $\Sigma$-structures in $\mathcal{E}$, and write $h_{\vec{x}} = h_{A_1} \times \dots \times h_{A_n}$. Then $[\![ \vec{x} . \varphi ]\!]_M \le h_{\vec{x}}^{-1} [\![ \vec{x} . \varphi ]\!]_N$ for each geometric formula.
:::

::: proof
By induction on $\varphi$. A homomorphism commutes with the meanings of terms, so it sends an equalizer into the equalizer. For $R(\vec{t})$ this is the definition of a homomorphism, pulled back along $[\![ \vec{t} ]\!]$. The cases $\top$, $\wedge$ and $\bigvee$ follow since $h_{\vec{x}}^{-1}$ preserves the order. For $\exists y \, \varphi$, the projection $\pi$ satisfies $\pi \, h_{\vec{x}, y} = h_{\vec{x}} \, \pi$. So $h_{\vec{x}, y}^{-1}(B) \le \pi^{-1} h_{\vec{x}}^{-1} \exists_\pi B$ for each $B$, and the adjunction $\exists_\pi \dashv \pi^{-1}$ gives $\exists_\pi h_{\vec{x}, y}^{-1}(B) \le h_{\vec{x}}^{-1} \exists_\pi B$.
:::

::: theorem thm:clto-models-functors (Models are continuous lex functors) {lean="none: this chapter has no Lean ties"}
Let $\mathbb{T}$ be a geometric theory and $\mathcal{E}$ a Grothendieck topos. There is an equivalence of categories
$$ \mathsf{Mod}_{\mathbb{T}}(\mathcal{E}) \simeq \mathsf{Flat}_{J_{\mathbb{T}}}(\mathcal{C}_{\mathbb{T}}, \mathcal{E}) , $$
natural in $\mathcal{E}$ for the inverse images of geometric morphisms. It sends a model $M$ to the functor $F_M$ with $F_M\{\vec{x} . \varphi\} = [\![ \vec{x} . \varphi ]\!]_M$.
:::

::: proof
*From models to functors.* Let $\theta \colon \{\vec{x} . \varphi\} \to \{\vec{y} . \psi\}$. By @thm:clto-soundness, the three sequents of @def:clto-syntactic-category are valid in $M$. So the projection $[\![ \theta ]\!]_M \to [\![ \varphi ]\!]_M$ is a mono and an epi, hence an isomorphism (@prop:etop-balanced). Let $F_M \theta$ be its inverse followed by the projection to $[\![ \psi ]\!]_M$. Soundness also shows that equivalent formulas have the same meaning, and @prop:intl-substitution handles renaming. The meaning of $\exists \vec{y} \, (\theta \wedge \eta)$ is the graph of the composite, so $F_M$ is a functor. By @prop:intl-substitution, $[\![ \vec{x}, \vec{y} . \varphi \wedge \psi ]\!]_M = [\![ \varphi ]\!]_M \times [\![ \psi ]\!]_M$, and the equalizer formula means the equalizer. So $F_M$ preserves finite limits. If $\varphi \vdash \bigvee_i \exists \vec{y}_i \, \theta_i$, then $[\![ \varphi ]\!]_M$ is the join of the images of the $F_M \theta_i$, so these maps are jointly epic.

*From functors to models.* Let $F$ preserve finite limits and be continuous. Put $M_F A = F\{x \colon A . \top\}$. A symbol $f$ gives the arrow $y = f(\vec{x})$ from $\{\vec{x} . \top\}$ to $\{y . \top\}$, and $F$ of it is $M_F f$, since $F\{\vec{x} . \top\} \cong \prod_i M_F A_i$. A relation $R$ gives the mono $F$ of the inclusion of $\{\vec{x} . R(\vec{x})\}$. We claim that $[\![ \vec{x} . \varphi ]\!]_{M_F} = F\{\vec{x} . \varphi\}$ as subobjects of $F\{\vec{x} . \top\}$. Equations, $R(\vec{t})$ and $\wedge$ are equalizers and pullbacks, which $F$ preserves. An arrow with image all of its codomain forms a covering family by itself, so $F$ sends it to an epi. Thus $F$ preserves monos and images, and this gives $\exists$. The inclusions of the $\{\vec{x} . \varphi_i\}$ cover $\{\vec{x} . \bigvee_i \varphi_i\}$, so their images under $F$ are jointly epic, and $F\{\vec{x} . \bigvee_i \varphi_i\}$ is the join. An axiom $\varphi \vdash \psi$ gives an inclusion, so $M_F$ is a model.

*The composites.* $M_{F_M} A = MA$ and $M_{F_M} f = M f$. By the claim, $F_{M_F}\{\vec{x} . \varphi\} = F\{\vec{x} . \varphi\}$. For an arrow $\theta$, the object $\{\vec{x}, \vec{y} . \theta\}$ is the graph of $\theta$ in $\mathcal{C}_{\mathbb{T}}$, and $F$ sends it to the graph of $F\theta$. So $F_{M_F} \cong F$.

*Transformations.* A homomorphism $h \colon M \to N$ maps $[\![ \varphi ]\!]_M$ into $[\![ \varphi ]\!]_N$ by @lem:clto-homomorphisms. These maps form a transformation $F_M \Rightarrow F_N$, since they commute with graphs. Conversely, a transformation $\alpha \colon F \Rightarrow G$ gives $h_A = \alpha_{\{x . \top\}}$. Naturality for the projections makes $\alpha_{\{\vec{x} . \top\}}$ the product of the $h_{A_i}$. Naturality for the arrows of the symbols and for the inclusions makes $h$ a homomorphism, and fixes $\alpha$ on each $\{\vec{x} . \varphi\}$. So the functor is full and faithful.

*Naturality.* For a geometric morphism $g$, @prop:clto-inverse-image gives $F_{g^\ast M} \cong g^\ast F_M$.
:::

::: check chk:clto-site
1. For the theory of linear orders, which family covers $\{x, y . \top\}$ because of the axiom of totality?
2. In the empty theory of one sort, does the empty sieve cover $\{() . \top\}$? Does it cover $\{x . \bot\}$?
:::
