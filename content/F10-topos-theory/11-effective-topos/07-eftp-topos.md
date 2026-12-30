---
title: The realizability topos is a topos
---

This section builds power objects in $\mathsf{RT}(\mathbb{A})$, computes its logic in the tripos, and places the assemblies inside it. As before, $\mathbb{A}$ is a nontrivial partial combinatory algebra, and we prove sequents by @lem:eftp-deduction.

Fix an object $(X, \delta)$. A predicate on $X$ is an element of the set $\mathcal{P}(\mathbb{A})^X$, so the expression $\phi(x)$ is a predicate on $\mathcal{P}(\mathbb{A})^X \times X$: the generic predicate reindexed along evaluation. With it we write, for $\phi$ a variable of sort $\mathcal{P}(\mathbb{A})^X$,
$$ \operatorname{St}(\phi) = \forall x \, (\phi(x) \Rightarrow E(x)) \wedge \forall x \, \forall x' \, (\phi(x) \wedge \delta(x, x') \Rightarrow \phi(x')) . $$
Let $PX$ be the set $\mathcal{P}(\mathbb{A})^X$ with
$$ \delta_P(\phi, \phi') = \operatorname{St}(\phi) \wedge \operatorname{St}(\phi') \wedge \forall x \, (\phi(x) \Leftrightarrow \phi'(x)) , $$
where $\phi \Leftrightarrow \psi$ is $(\phi \Rightarrow \psi) \wedge (\psi \Rightarrow \phi)$. Symmetry and transitivity follow by the rules, so $PX$ is an object. The predicate $\theta(\phi, x) = \operatorname{St}(\phi) \wedge E(x) \wedge \phi(x)$ on $PX \times X$ is strict and extensional. Let $\in_X$ be the subobject $m_\theta$ of $PX \times X$.

::: theorem thm:eftp-effective-topos (The realizability topos is a topos) {lean="none: this chapter has no Lean ties"}
For each nontrivial partial combinatory algebra $\mathbb{A}$, the category $\mathsf{RT}(\mathbb{A})$ is a topos, with power objects $PX$ and membership $\in_X$ as above. In particular $\mathsf{Eff}$ is a topos.
:::

::: proof
Finite limits exist by @prop:eftp-finite-limits. Let $R \rightarrowtail Y \times X$ be a mono. By @lem:eftp-subobjects it is $m_\psi$ for a strict extensional $\psi(y, x)$ on $Y \times X$. Define $N(y, \phi) = E(y) \wedge \operatorname{St}(\phi) \wedge \forall x \, (\phi(x) \Leftrightarrow \psi(y, x))$.

*$N$ is functional $Y \to PX$.* Strictness is clear. Extensionality uses that of $\psi$ in $y$: from $\varepsilon(y, y')$ and $\psi(y, x)$ we get $\psi(y', x)$, since $\psi(y, x)$ gives $E(x)$. Single-valuedness: two predicates equivalent to $\psi(y, {-})$ are equivalent to each other. Totality: the function $y \mapsto \psi(y, {-})$ is a term of sort $\mathcal{P}(\mathbb{A})^X$. Strictness and extensionality of $\psi$ give $E(y) \vdash \operatorname{St}(\psi(y, {-}))$, so this term is a witness.

*$N$ names $R$.* By part 5 of @lem:eftp-subobjects, the pullback of $\in_X$ along $N \times 1_X$ is $m_{\psi'}$ with $\psi'(y, x) \dashv\vdash \exists \phi \, (N(y, \phi) \wedge \theta(\phi, x))$. From the right side, $\phi(x)$ and $\phi(x) \Leftrightarrow \psi(y, x)$ give $\psi(y, x)$. Conversely, $\psi(y, x)$ gives $E(y)$, $E(x)$ and the witness $\psi(y, {-})$. So $\psi' \dashv\vdash \psi$, and the pullback is $R$ by part 3.

*The name is unique.* Let $G : Y \to PX$ also pull $\in_X$ back to $R$, so $\exists \phi \, (G(y, \phi) \wedge \theta(\phi, x)) \dashv\vdash \psi(y, x)$. From $G(y, \phi)$ we get $E(y)$ and $\operatorname{St}(\phi)$. If $\phi(x)$, then $E(x)$ and $\theta(\phi, x)$, so $\psi(y, x)$. If $\psi(y, x)$, then some $\phi'$ has $G(y, \phi') \wedge \phi'(x)$. Single-valuedness of $G$ gives $\delta_P(\phi, \phi')$, so $\phi(x)$. Thus $G \vdash N$, and $G \dashv\vdash N$ by @lem:eftp-category.

This is @def:etop-topos.
:::

The subobject classifier is $P1$. On $1$ the predicate $\operatorname{St}(\phi)$ is realized always, so $\Omega \cong (\mathcal{P}(\mathbb{A}), \Leftrightarrow)$ with $\delta_\Omega(p, q) = (p \Rightarrow q) \wedge (q \Rightarrow p)$. The map "true" picks $\mathbb{A}$.

## The logic of the topos

::: lemma lem:eftp-logic (Logic in the realizability topos) {lean="none: this chapter has no Lean ties"}
Identify $\operatorname{Sub}(X)$ with the strict extensional predicates on $(X, \delta)$ up to $\dashv\vdash$, by @lem:eftp-subobjects. Then meets and joins are $\phi \wedge \psi$ and $\phi \vee \psi$, the least and greatest subobjects are $\varnothing$ and $E$, implication is $E \wedge (\phi \Rightarrow \psi)$, and $\neg \phi = E \wedge (\phi \Rightarrow \varnothing)$. For the projection $\pi : X \times Y \to X$ and $\eta$ on $X \times Y$:
$$ \exists_\pi \eta (x) = \exists y \, \eta(x, y) , \qquad \forall_\pi \eta (x) = E(x) \wedge \forall y \, (E(y) \Rightarrow \eta(x, y)) . $$
:::

::: proof
Each predicate shown is strict and extensional; for the implication, extensionality of $\phi$ and $\psi$ moves $\phi(x) \Rightarrow \psi(x)$ along $\delta(x, x')$. Meets, joins and bounds follow from @prop:eftp-tripos and the order $\vdash$. For strict $\xi$ we have $\xi \wedge \phi \vdash \psi$ exactly when $\xi \vdash E \wedge (\phi \Rightarrow \psi)$, since $\xi \vdash E$. By part 5 of @lem:eftp-subobjects, $\pi^{-1}$ sends $\phi$ to $E(y) \wedge \phi(x)$, up to $\dashv\vdash$. Then $\exists y \, \eta(x, y) \vdash \phi(x)$ exactly when $\eta(x, y) \vdash E(y) \wedge \phi(x)$, as $\eta$ is strict. Also $E(y) \wedge \phi(x) \vdash \eta(x, y)$ exactly when $\phi(x) \vdash E(x) \wedge \forall y \, (E(y) \Rightarrow \eta(x, y))$, as $\phi$ is strict.
:::

So the meaning of a formula in $\mathsf{RT}(\mathbb{A})$ is computed in the tripos, clause by clause, as in @def:intl-interpretation. A sentence is valid when its predicate on $1$ is $\dashv\vdash \mathbb{A}$, that is, when it has a realizer. The topos is not Boolean in general; @sec:eftp-arithmetic gives an instance. By @chk:eftp-tripos, the tripos predicate $\neg \neg \phi$ is $\mathbb{A}$ where $\phi$ is nonempty and $\varnothing$ elsewhere.

## Assemblies inside the topos

For an assembly $X$ let $I X = (|X|, \delta_X)$, where $\delta_X(x, x) = E_X(x)$ and $\delta_X(x, x') = \varnothing$ for $x \ne x'$. For a map $f$ let $I f$ be the relation $F_f(x, y) = E_X(x)$ if $y = f(x)$ and $F_f(x, y) = \varnothing$ if not. If $t$ tracks $f$, then $\lambda^* a . \, \mathsf{p} \, a \, (t \, a)$ realizes strictness, and the other laws have realizers of the same kind. Also $F_{g f}$ is $\dashv\vdash$ the composite of $F_f$ and $F_g$, and $F_1 = \delta_X$. So $I$ is a functor.

An object $(X, \delta)$ is $\neg\neg$-*separated* if its diagonal is closed for the topology of @def:lawt-double-negation, as in @prop:lawt-separated. The diagonal is the equalizer of the projections, which is $\delta$ as a predicate on $X \times X$, and by @lem:eftp-logic its closure is $E(x) \wedge E(x') \wedge \neg \neg \delta(x, x')$. So $(X, \delta)$ is separated exactly when
$$ E(x) \wedge E(x') \wedge \neg \neg \delta(x, x') \vdash \delta(x, x') . \tag{2} $$

::: proposition prop:eftp-assemblies-embed (Assemblies are the separated objects) {lean="none: this chapter has no Lean ties"}
$I : \mathsf{Asm}(\mathbb{A}) \to \mathsf{RT}(\mathbb{A})$ is a full and faithful functor that keeps finite limits. An object of $\mathsf{RT}(\mathbb{A})$ is iso to some $I X$ exactly when it is $\neg\neg$-separated.
:::

::: proof
*Faithful.* $F_f(x, f(x)) = E_X(x) \ne \varnothing$. If $F_f \vdash F_g$, then $F_g(x, f(x)) \ne \varnothing$, so $g(x) = f(x)$.

*Full.* Let $G : I X \to I Y$ be functional. By single-valuedness, $G(x, y)$ and $G(x, y')$ are both nonempty only if $y = y'$. By totality, for each $x$ some $y$ has $G(x, y) \ne \varnothing$, as $E_X(x) \ne \varnothing$. Let $f(x)$ be this unique $y$; no choice is needed. If $c$ realizes totality and $s$ realizes strictness, then $\lambda^* a . \, \mathsf{p}_1 (s \, (c \, a))$ tracks $f$, and $G \dashv\vdash F_f$.

*Limits.* $I 1 = 1$, and $I (X \times Y)$ is equal to the product of @prop:eftp-finite-limits, as both have the realizers $\mathsf{p} \, a \, b$ on the diagonal. A strict predicate $\phi$ on $I X$ gives the subobject $I S$, where $S$ is the assembly of the $x$ with $\phi(x) \ne \varnothing$, and $E_S = \phi$. For the equalizer $S$ of $f, g$, the predicate $\exists y \, (F_f(x, y) \wedge F_g(x, y))$ is nonempty exactly on $S$, and there it is $\dashv\vdash E_X$.

*Separated objects.* For $I X$, the left side of (2) is empty unless $x = x'$, and then the first part of a realizer lies in $\delta_X(x, x)$. Conversely, let $(X, \delta)$ satisfy (2), realized by $s$. Let $X^+ = \{ x : E(x) \ne \varnothing \}$, with $x \sim x'$ when $\delta(x, x') \ne \varnothing$; this is an equivalence relation. Let $A$ be the assembly of the classes $\xi$, with $E_A(\xi) = \bigcup_{x \in \xi} E(x)$. Put $G(\xi, x) = E(x)$ for $x \in \xi$, and $\varnothing$ if not. Then $G : I A \to (X, \delta)$ is functional. For single-valuedness, $x, x' \in \xi$ gives $\delta(x, x') \ne \varnothing$, so $\neg \neg \delta(x, x') = \mathbb{A}$, and $s$ turns realizers of $E(x)$ and $E(x')$ into one of $\delta(x, x')$. The converse $G^{\circ}$ is functional too. It is total, since $E(x) \ne \varnothing$ gives $x \in [x]$. It is single-valued, since $x$ lies in one class only and $E(x) \subseteq E_A([x])$. So $G$ is an iso by @lem:eftp-category.
:::

::: example ex:eftp-not-assembly (An object that is not an assembly)
The object $(\mathbb{A}, \delta_R)$ of @ex:eftp-quotient-object fails (2). Each $\delta_R(a, b)$ is nonempty, so $\neg \neg \delta_R = \mathbb{A}$. A realizer of (2) would compute $\mathsf{p} \, a \, (\mathsf{p} \, b \, w_{ab})$ from realizers of $E(a)$ and $E(b)$. With $b = \mathsf{k}$ this computes $a \mapsto w_{a \mathsf{k}}$, which @sec:eftp-assemblies showed impossible. So $\mathsf{RT}(\mathbb{A})$ has more objects than $\mathsf{Asm}(\mathbb{A})$.
:::

::: check chk:eftp-topos
Show that $\delta_\Omega(p, q) \ne \varnothing$ exactly when $p$ and $q$ are both empty or both nonempty. Then compare: is the map $\neg \neg : \Omega \to \Omega$ equal to the identity of $\Omega$?
:::
