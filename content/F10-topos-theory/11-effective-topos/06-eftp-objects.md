---
title: Objects and maps of the realizability topos
---

An assembly fixes the equality of its elements: two elements are equal or not, and nothing more. The topos has objects whose equality is itself a predicate with realizers. In this section $\mathbb{A}$ is a nontrivial partial combinatory algebra, and all predicates live in its tripos.

We prove sequents in the tripos by intuitionistic reasoning with the rules of @def:intl-deduction other than equality. This is sound by @lem:eftp-deduction. The relation symbols are the predicates at hand, and the hypotheses are the laws below. For instance, from $\phi(x, y) \vdash \psi(x)$ we get $\exists y \, \phi(x, y) \vdash \psi(x)$, and from $\phi(x) \vdash \psi(x, y)$ for a term $y$ we get $\phi(x) \vdash \exists y \, \psi(x, y)$.

::: definition def:eftp-topos (The realizability topos) {lean="none: this chapter has no Lean ties"}
An *object* $(X, \delta)$ is a set $X$ with a predicate $\delta$ on $X \times X$ such that
$$ \delta(x, x') \vdash \delta(x', x) , \qquad \delta(x, x') \wedge \delta(x', x'') \vdash \delta(x, x'') . $$
We write $E(x) = \delta(x, x)$. A *functional relation* $F : (X, \delta) \to (Y, \varepsilon)$ is a predicate $F$ on $X \times Y$ with these four laws:

1. *strict*: $F(x, y) \vdash E(x) \wedge E(y)$;
2. *extensional*: $\delta(x, x') \wedge F(x', y') \wedge \varepsilon(y', y) \vdash F(x, y)$;
3. *single-valued*: $F(x, y) \wedge F(x, y') \vdash \varepsilon(y, y')$;
4. *total*: $E(x) \vdash \exists y \, F(x, y)$.

A map is a class of functional relations under $\dashv\vdash$. The composite of $F$ and $G : (Y, \varepsilon) \to (Z, \zeta)$ is $(G F)(x, z) = \exists y \, (F(x, y) \wedge G(y, z))$, and the identity of $(X, \delta)$ is $\delta$. This category is the **realizability topos** $\mathsf{RT}(\mathbb{A})$. The **effective topos** is $\mathsf{Eff} = \mathsf{RT}(\mathcal{K}_1)$.
:::

Read $\delta(x, x')$ as the realizers of "$x$ equals $x'$" and $E(x)$ as the realizers of "$x$ exists". An element with $E(x) = \varnothing$ is not there, and two elements with $\delta(x, x') \ne \varnothing$ are equal. Read $F(x, y)$ as the realizers of "$F$ sends $x$ to $y$". @fig:eftp-object shows these patterns on small sets.

::: figure fig:eftp-object {fig=f10-eftp-object width=0.9}
Which cells of $\delta$ and of $F$ are nonempty, for an object on $\{x_1, x_2, x_3, x_4\}$ and the diagonal equality on $\{y_1, y_2\}$. The elements $x_1$ and $x_2$ are equal, $x_4$ does not exist, and $F$ sends $x_1$ and $x_2$ to $y_1$ and $x_3$ to $y_2$. Only the pattern is drawn; the sets of realizers carry the content.
:::

::: lemma lem:eftp-category (The category of objects) {lean="none: this chapter has no Lean ties"}
1. $\mathsf{RT}(\mathbb{A})$ is a category: composites are functional, they respect $\dashv\vdash$, composition is associative, and $\delta$ is a unit.
2. If $F, G : X \to Y$ are functional and $F \vdash G$, then $F \dashv\vdash G$.
3. $F : X \to Y$ is an iso exactly when the converse $F^{\circ}(y, x) = F(x, y)$ is a functional relation $Y \to X$.
:::

::: proof
*1.* The composite is strict, by the strictness of $F$ and $G$. It is extensional: from $\delta(x, x') \wedge F(x', y) \wedge G(y, z') \wedge \zeta(z', z)$, strictness gives $\varepsilon(y, y)$, and extensionality gives $F(x, y) \wedge G(y, z)$. It is single-valued: from $F(x, y) \wedge G(y, z) \wedge F(x, y') \wedge G(y', z')$ we get $\varepsilon(y, y')$, then $G(y, z')$ by extensionality, then $\zeta(z, z')$. It is total: $E(x)$ gives some $y$ with $F(x, y)$, then $E(y)$, then some $z$ with $G(y, z)$. Composition is monotone in $F$ and $G$, so it respects $\dashv\vdash$. Both composites of three relations are $\dashv\vdash \exists y \, \exists z \, (F \wedge G \wedge H)$. By symmetry and transitivity, $\delta$ is a functional relation $X \to X$. Finally $\exists x' \, (\delta(x, x') \wedge F(x', y)) \vdash F(x, y)$ by extensionality and $\varepsilon(y, y)$. Conversely, $F(x, y)$ gives $E(x)$, and the term $x' = x$ gives the witness. The law $\exists y' \, (F(x, y') \wedge \varepsilon(y', y)) \dashv\vdash F(x, y)$ follows in the same way.

*2.* From $G(x, y)$ we get $E(x)$, so some $y'$ has $F(x, y')$. Then $G(x, y')$, and single-valuedness of $G$ gives $\varepsilon(y', y)$. Extensionality of $F$ gives $F(x, y)$. So $G \vdash F$.

*3.* If $F^{\circ}$ is functional, then $F^{\circ} F (x, x') = \exists y \, (F(x, y) \wedge F(x', y))$. From $\delta(x, x')$ we get $E(x)$, a $y$ with $F(x, y)$, and $F(x', y)$ by extensionality. So $\delta \vdash F^{\circ} F$, and part 2 gives $F^{\circ} F \dashv\vdash \delta$. In the same way $F F^{\circ} \dashv\vdash \varepsilon$. Conversely, let $G$ be an inverse of $F$. From $F(x, y)$ we get $E(y)$ and some $x'$ with $G(y, x')$. Then $(G F)(x, x')$ holds, so $\delta(x, x')$, and extensionality gives $G(y, x)$. So $F^{\circ} \vdash G$. The same steps with $F G \dashv\vdash \varepsilon$ give $G \vdash F^{\circ}$. So $F^{\circ} \dashv\vdash G$ is functional.
:::

## Subobjects

A predicate $\phi$ on $X$ is *strict* if $\phi(x) \vdash E(x)$ and *extensional* if $\phi(x) \wedge \delta(x, x') \vdash \phi(x')$. For such $\phi$, put $X_\phi = (X, \delta_\phi)$ with $\delta_\phi(x, x') = \phi(x) \wedge \delta(x, x')$. This is an object, and $M_\phi = \delta_\phi$, read as a relation $X_\phi \to X$, is functional. Let $m_\phi$ be its map.

::: lemma lem:eftp-subobjects (Subobjects as predicates) {lean="none: this chapter has no Lean ties"}
Let $\phi, \psi$ be strict and extensional on $(X, \delta)$.

1. A map $F : (W, \omega) \to X$ is a mono exactly when $F(w, x) \wedge F(w', x) \vdash \omega(w, w')$.
2. A map $H : Z \to X$ factors through $m_\phi$ exactly when $H(z, x) \vdash \phi(x)$.
3. $m_\phi$ is a mono, and $m_\phi \le m_\psi$ exactly when $\phi \vdash \psi$.
4. Each mono $F : W \to X$ is iso over $X$ to $m_\phi$ for $\phi(x) = \exists w \, F(w, x)$.
5. The pullback of $m_\phi$ along $F : Z \to X$ is $m_{\phi'}$ with $\phi'(z) = \exists x \, (F(z, x) \wedge \phi(x))$.
:::

::: proof
*2.* If $H = M_\phi G$, then $H(z, x)$ gives some $x'$ with $\phi(x') \wedge \delta(x', x)$, so $\phi(x)$. Conversely, if $H \vdash \phi$, then $H$ read as a relation $Z \to X_\phi$ is functional, since $E_{X_\phi}(x) = \phi(x) \wedge E(x)$. Also $M_\phi H \dashv\vdash H$, by extensionality and strictness.

*1, the condition is enough.* Let $F G \dashv\vdash F G'$ for $G, G' : Z \to W$. From $G(z, w)$ we get $E(w)$ and some $x$ with $F(w, x)$. Then $(F G')(z, x)$ gives $w'$ with $G'(z, w') \wedge F(w', x)$. The condition gives $\omega(w', w)$, and extensionality gives $G'(z, w)$. So $G \vdash G'$, and $G \dashv\vdash G'$ by @lem:eftp-category.

*3.* $M_\phi(x_1, x) \wedge M_\phi(x_2, x) \vdash \phi(x_1) \wedge \delta(x_1, x_2)$, so $m_\phi$ is a mono by part 1. By part 2, $m_\phi \le m_\psi$ exactly when $M_\phi \vdash \psi$, that is, when $\phi \vdash \psi$.

*1, the condition is needed.* Let $F$ be a mono. On $W \times W$ take the object $K$ with $\kappa((w_1, w_2), (v_1, v_2)) = \omega(w_1, v_1) \wedge \omega(w_2, v_2) \wedge \exists x \, (F(w_1, x) \wedge F(w_2, x))$, and the relations $P_i((w_1, w_2), v) = E_K(w_1, w_2) \wedge \omega(w_i, v)$ for $i = 1, 2$. These are functional $K \to W$. Single-valuedness and extensionality of $F$ give $F P_1 \dashv\vdash F P_2$. So $P_1 \dashv\vdash P_2$. Then $P_1((w_1, w_2), w_1)$ gives $P_2((w_1, w_2), w_1)$, so $E_K(w_1, w_2) \vdash \omega(w_2, w_1)$. Since $F(w_1, x) \wedge F(w_2, x) \vdash E_K(w_1, w_2)$, the condition holds.

*4.* The predicate $\phi$ is strict and extensional. By part 2, $F$ factors as $M_\phi F'$, where $F'(w, x) = F(w, x)$ as a relation $W \to X_\phi$. The converse of $F'$ is functional: it is single-valued by part 1, and it is total because $\phi(x) \vdash \exists w \, F(w, x)$. So $F'$ is an iso by @lem:eftp-category.

*5.* The laws of $F$ make $\phi'$ strict and extensional. By part 3 the map $m_\phi$ is a mono. So a square on $m_\phi$ and $F$ is a pullback when its maps into $Z$ are those $H$ with $F H$ through $m_\phi$. By part 2, $F H$ factors through $m_\phi$ exactly when $\exists z \, (H(t, z) \wedge F(z, x)) \vdash \phi(x)$. From this, $H(t, z)$ gives $E(z)$, some $x$ with $F(z, x)$, and $\phi(x)$, so $H \vdash \phi'$. Conversely, $H(t, z) \wedge F(z, x) \wedge F(z, x') \wedge \phi(x')$ gives $\delta(x', x)$ and $\phi(x)$. So the condition is $H \vdash \phi'$, which is the condition to factor through $m_{\phi'}$.
:::

So the subobjects of $X$ are the strict extensional predicates up to $\dashv\vdash$, ordered by $\vdash$. Part 5 is reindexing along $F$.

::: proposition prop:eftp-finite-limits (Finite limits) {lean="none: this chapter has no Lean ties"}
1. $1 = (\{ \ast \}, \delta(\ast, \ast) = \mathbb{A})$ is terminal.
2. The product of $(X, \delta)$ and $(Y, \varepsilon)$ is $X \times Y$ with $(\delta \wedge \varepsilon)((x, y), (x', y')) = \delta(x, x') \wedge \varepsilon(y, y')$. The projections are $E(y) \wedge \delta(x, x')$ and $E(x) \wedge \varepsilon(y, y')$, and $F, G$ pair to $F(z, x) \wedge G(z, y)$.
3. The equalizer of $F, G : X \to Y$ is $m_\phi$ for $\phi(x) = \exists y \, (F(x, y) \wedge G(x, y))$.

So $\mathsf{RT}(\mathbb{A})$ has finite limits.
:::

::: proof
*1.* $E(x)$ is a functional relation $X \to 1$. Each functional $G : X \to 1$ has $G(x, \ast) \dashv\vdash E(x)$, by strictness and totality.

*2.* The three relations are functional, and the pairing composed with the projections is $\dashv\vdash F$ and $G$. If $K : Z \to X \times Y$ has projections $\dashv\vdash F$ and $G$, then $K(z, (x, y))$ gives both composites with the witness $(x, y)$, so $K \vdash F \wedge G$. Now @lem:eftp-category gives $K \dashv\vdash F \wedge G$.

*3.* By @lem:eftp-subobjects it is enough that $F H \dashv\vdash G H$ exactly when $H \vdash \phi$, for $H : Z \to X$. If $F H \dashv\vdash G H$, then $H(z, x)$ gives some $y$ with $F(x, y)$, then $(G H)(z, y)$, and so $x'$ with $H(z, x') \wedge G(x', y)$. Then $\delta(x, x')$ and $G(x, y)$, so $\phi(x)$. If $H \vdash \phi$, then $H(z, x) \wedge F(x, y)$ gives $y'$ with $F(x, y') \wedge G(x, y')$, so $\varepsilon(y, y')$ and $G(x, y)$. So $F H \vdash G H$, and @lem:eftp-category gives $\dashv\vdash$.
:::

::: example ex:eftp-quotient-object (The missing quotient)
Let $R$ be the assembly of @ex:eftp-no-quotient. Then $(\mathbb{A}, \delta_R)$ with $\delta_R(a, b) = E_R(a, b)$ is an object. The two trackers that gave symmetry and transitivity in that example realize the two laws. Here each $\delta_R(a, b)$ is nonempty, so all elements are equal, but no single program computes a realizer of $\delta_R(a, b)$ from $a$ and $b$ for all $a, b$. In @sec:eftp-topos we see that this object is not an assembly.
:::

::: check chk:eftp-objects
Let $(X, \delta)$ be an object. Show that $\delta(x, x') \vdash E(x) \wedge E(x')$. Then show that $E$ is strict and extensional, so that $m_E$ is the greatest subobject of $X$.
:::
