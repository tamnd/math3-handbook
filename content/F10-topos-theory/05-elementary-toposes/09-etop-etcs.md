---
title: The category of sets as one topos
---

Which toposes look like the category of sets? In $\mathsf{Set}$, a set is determined by its elements, and an element is a map from $1$. A topos with this property is called well-pointed. Lawvere's elementary theory of the category of sets adds natural numbers and choice to it. This section states these axioms as a list of conditions that one can check one at a time. It proves their first consequences and shows one thing they do not give. Chapter 9 checks the same list for a topos built from a filter.

## The axioms

::: definition def:etop-etcs (The elementary theory of the category of sets) {lean="none: Mathlib has no elementary toposes, and this chapter has no Lean ties"}
Consider these four conditions on a topos $\mathcal{E}$.

1. *Nondegenerate:* $0$ and $1$ are not isomorphic.
2. *The point $1$ generates:* for each two maps $f \neq g \colon X \to Y$ there is a map $x \colon 1 \to X$ with $f x \neq g x$.
3. *Natural numbers:* $\mathcal{E}$ has a natural numbers object (@def:etop-nno).
4. *Choice:* each epi $e \colon X \to Y$ has a section, a map $t \colon Y \to X$ with $e t = 1_Y$.

A topos with conditions 1 and 2 is a **well-pointed topos**. The theory of a topos with all four conditions is the elementary theory of the category of sets, called **ETCS** for short.
:::

Each condition is a statement about the objects and maps of $\mathcal{E}$, in the first-order language of categories. So ETCS is a first-order theory, as the axioms of Zermelo and Fraenkel are. The category $\mathsf{Set}$ satisfies all four conditions when the axiom of choice holds. Leinster states the same theory as ten axioms about sets and functions [@leinster2014b], and the theory goes back to Lawvere [@lawvere1964].

## Well-pointed toposes

::: proposition prop:etop-well-pointed (Consequences of well-pointedness) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E}$ be a well-pointed topos.

1. Each object that is not initial has a global element.
2. $\operatorname{Sub}(1) = \{0, 1\}$ with $0 \neq 1$. So $\top$ and $\bot$ are the only two global elements of $\Omega$, and $\top \neq \bot$.
3. A map $e \colon X \to Y$ is an epi if and only if each $y \colon 1 \to Y$ factors through $e$. A map $f$ is a mono if and only if $f x = f x'$ gives $x = x'$ for global elements $x, x'$.
4. $\mathcal{E}$ is Boolean.
:::

::: proof
*1.* Let $X$ be an object with no global element. The two maps $\iota_1 !_X, \iota_2 !_X \colon X \to 1 + 1$ agree on all global elements of $X$, since there are none. By condition 2 they are equal. Then $(!_X, !_X)$ is a map from $X$ into the pullback of $\iota_1$ and $\iota_2$, which is $0$ (@prop:etop-exactness). So $X$ is initial, since $0$ is strict.

*2.* Let $U \rightarrowtail 1$ be a subobject that is not $0$. Then $U$ is not initial, since otherwise $U$ would be the subobject $0$. By part 1 there is a map $u \colon 1 \to U$. The composite $1 \to U \to 1$ is $1_1$, so the mono $U \to 1$ has a section and is an isomorphism. Thus $U = 1$, and $0 \neq 1$ by condition 1. The bijection $\operatorname{Sub}(1) \cong \mathcal{E}(1, \Omega)$ sends $1$ to $\top$ and $0$ to $\bot$.

*3.* Let $e$ be an epi and $y \colon 1 \to Y$. The pullback $P \to 1$ of $e$ along $y$ is an epi by @lem:etop-epi-stable. If $P$ were initial, the map $0 \to 1$ would be an epi. It is a mono by @prop:etop-exactness, and $\mathcal{E}$ is balanced (@prop:etop-balanced), so it would be an isomorphism. Condition 1 excludes this. So $P$ has a global element $p$ by part 1, and its image in $X$ is a global element $x$ with $e x = y$. Conversely, suppose that each $y$ factors through $e$, and let $a e = b e$. Then $a y = a e x = b e x = b y$ for each $y$, so $a = b$ by condition 2. For monos, let $f a = f b$ with $a, b \colon T \to X$. For each $t \colon 1 \to T$, $f a t = f b t$ gives $a t = b t$. By condition 2, $a = b$. The converse is clear.

*4.* We check part 4 of @thm:etop-boolean-forms. Let $p \colon 1 \to 1 + 1$. By part 2 of @prop:etop-exactness, $1$ is the sum of $p^{-1}(\iota_1)$ and $p^{-1}(\iota_2)$, two disjoint subobjects of $1$. By part 2 each is $0$ or $1$. They are not both $0$, as $0 + 0 = 0 \neq 1$. They are not both $1$, as their meet is $0$. So $p$ factors through $\iota_1$ or through $\iota_2$, and $p = \iota_1$ or $p = \iota_2$. These two differ, since their pullback is $0$ and $0 \neq 1$. Thus $1 + 1$ has exactly the two global elements $\iota_1, \iota_2$, and $[\top, \bot]$ sends them to $\top \neq \bot$. By parts 2 and 3, $[\top, \bot]$ is an epi and a mono, so it is an isomorphism.
:::

The degenerate topos satisfies condition 2, since in it each two parallel maps are equal. Condition 1 excludes it. Finite graphs are not well-pointed. The edge graph $\mathsf{y}(E)$ has no loop, so it has no map from the terminal graph, and it is not initial.

## What choice says

Let $p \colon X \to I$ be a map. By the adjunction $!_I^* \dashv \Pi_I$ of @thm:etop-pullback-functor, a global element of the product $\Pi_I(X, p)$ is a map $(I, 1_I) \to (X, p)$ over $I$, that is, a section of $p$. Let the topos be well-pointed. By part 3 of @prop:etop-well-pointed, $p$ is an epi exactly when the pullback of $p$ along each $y \colon 1 \to I$ has a global element. So condition 4 says: if each member of a family has an element, the product of the family has an element. This is the axiom of choice in its usual form.

Diaconescu proved that a topos in which each epi has a section is Boolean [@diaconescu1975]. In a well-pointed topos this adds nothing, by part 4. No result of this chapter uses condition 4. It is needed in ETCS where set theory needs choice, for example to compare any two sets by size.

## Logical functors

::: definition def:etop-logical (Logical functor) {lean="none: this chapter has no Lean ties"}
A functor $F \colon \mathcal{E} \to \mathcal{F}$ between toposes is a **logical functor** if it preserves finite limits and power objects. That is, for each $X$, the object $F(PX)$ with the mono $F(\in_X)$ is a power object of $FX$. Here $F(\in_X)$ is read in $F(PX) \times FX \cong F(PX \times X)$.
:::

A logical functor preserves monos, since they are the maps whose kernel pair has equal projections. It preserves names: $F(\rho)$ is the name of $F(R)$, by the uniqueness in the power object of $FX$. It preserves $\Omega = P1$ and $\top$. By @thm:etop-ccc and its proof, it preserves the exponentials $B^A$, since these are made from power objects and finite limits. The singleton map $\{\}_B$ is the name of the diagonal of $B$, which $F$ keeps.

::: proposition prop:etop-logical-pullback (Pullback is logical) {lean="none: this chapter has no Lean ties"}
Let $f \colon A \to B$ be a map in a topos $\mathcal{E}$. Then $f^* \colon \mathcal{E}/B \to \mathcal{E}/A$ is a logical functor.
:::

::: proof
The functor $f^*$ is a right adjoint by @thm:etop-pullback-functor, so it preserves all limits (@thm:adj-preserves-limits). By @lem:etop-power-exponential, the power object of $X$ in $\mathcal{E}/B$ is $\Omega_B^X$, with $\in_X$ classified by $\operatorname{ev} \colon \Omega_B^X \times X \to \Omega_B$, where $\Omega_B = \Omega \times B$. By part 4 of @thm:etop-pullback-functor, $f^*(\Omega_B^X) \cong (f^*\Omega_B)^{f^*X}$ by the map $\varphi$, under which $f^*(\operatorname{ev})$ becomes the evaluation. By part 3, $\theta \colon f^*\Omega_B \cong \Omega_A$ carries $f^*(\top_B)$ to $\top_A$. As $f^*$ preserves pullbacks, $f^*(\in_X)$ is the pullback of $f^*(\top_B)$ along $f^*(\operatorname{ev})$. So, after the two isomorphisms, $f^*(\in_X)$ is the subobject of $\Omega_A^{f^*X} \times f^*X$ classified by the evaluation. By @lem:etop-ccc-power this is the power object of $f^*X$.
:::

## What ETCS does not give

In the set theory of Zermelo and Fraenkel, the axiom of replacement builds the set $\mathbb{N} \sqcup P\mathbb{N} \sqcup PP\mathbb{N} \sqcup \cdots$. ETCS does not prove that such an object exists. Here is a model of ETCS without it, built in ordinary set theory with choice.

Let $\beth_\omega = \sup_n \beth_n$ (@def:crd-beth). It is a strong limit cardinal. Indeed, let $\lambda < \beth_\omega$. Then $\lambda \leq \beth_n$ for some $n$, so $2^\lambda \leq 2^{\beth_n} = \beth_{n+1} < \beth_{n+2} \leq \beth_\omega$. By @prop:etop-examples, $\mathsf{Set}_{<\beth_\omega}$ is a topos. Its finite limits and monos are those of $\mathsf{Set}$. An epi $e \colon X \to Y$ in it is onto. If not, the classifying maps in $\mathsf{Set}$ of $Y$ and of the image of $e$ are two different maps $Y \to \{0, 1\}$ that agree after $e$. Maps with $f \neq g$ differ at a point, and $\{0\}$ is not empty, so it is well-pointed. Since $\beth_\omega > \aleph_0$, it has the natural numbers object $\mathbb{N}$ by @sec:etop-numbers. Each surjection in it has a section by the axiom of choice, and the section is a map of the subcategory. So it satisfies the four conditions.

This category is a proper class, and a model of a theory is a set. So take the full subcategory on the sets in $V_{\omega + \omega}$. By @prop:cum-stage-sizes, $|V_{\omega + n}| = \beth_n$ for each $n$. So each set in $V_{\omega + \omega}$ has fewer than $\beth_\omega$ elements. Conversely, a set with at most $\beth_n$ elements has a bijection with a subset of $V_{\omega + n}$, and this subset is a member of $V_{\omega + n + 1}$. Thus the subcategory is equivalent to $\mathsf{Set}_{<\beth_\omega}$. The four conditions do not change under an equivalence, so it is a model of ETCS.

The iterated power objects of $\mathbb{N}$ in $\mathsf{Set}_{<\beth_\omega}$ are $P^n \mathbb{N}$, with $|P^n \mathbb{N}| = \beth_n$. Let $Z$ be any object. Then $|Z| < \beth_\omega$, so $|Z| < \beth_n$ for some $n$, and $P^n \mathbb{N}$ has no mono into $Z$. So no object holds a copy of every $P^n \mathbb{N}$, and the same is true in the model. Leinster adds replacement to ETCS as an eleventh axiom, and he notes that ETCS without it is weaker than ZFC [@leinster2014b]. By his account, ETCS matches Zermelo's set theory with bounded comprehension and choice. The details are in Section VI.10 of Mac Lane and Moerdijk [@maclanemoerdijk1992].

::: check chk:etop-etcs
1. Let $G$ be a finite group with more than one element. Is the topos of finite $G$-sets well-pointed? Use the $G$-set $G$.
2. In a well-pointed topos, let $f \colon X \to Y$ be a map that is a bijection on global elements. Show that $f$ is an isomorphism.
3. Why does the topos $\mathsf{Set}_{<\beth_\omega}$ need $\beth_\omega > \aleph_0$, and which condition of @def:etop-etcs would fail for $\mathsf{Set}_{<\aleph_0}$?
:::
