---
title: A language for each topos
---

In sets, the formula "there is $y$ with $(x, y) \in R$" names the set of the $x$ that have a partner. In a topos we want the same: a formula with free variables names a subobject of a product. This section fixes the language and its meaning. Throughout, $\mathcal{E}$ is a topos.

## Types, terms and formulas

::: definition def:intl-language (Internal language) {lean="none: this chapter has no Lean ties"}
The **internal language of a topos** $\mathcal{E}$ is built in three steps.

1. *Types.* Each object of $\mathcal{E}$ is a type, and so are $1$ and $\Omega$. If $A$ and $B$ are types, then $A \times B$ and $PA$ are types. Each type names an object of $\mathcal{E}$, with products for $\times$, power objects for $P$ and $\Omega = P1$. We write the object with the same letter.
2. *Terms.* For each type there are infinitely many variables $x \colon A$. If $\sigma \colon A$ is a term and $f \colon A \to B$ is an arrow of $\mathcal{E}$, then $f(\sigma) \colon B$ is a term. There are the term $* \colon 1$, pairs $\langle \sigma, \tau \rangle \colon A \times B$, projections $\pi_1 \sigma$ and $\pi_2 \sigma$, and for each formula $\phi$ the term $\{ y \colon B \mid \phi \} \colon PB$.
3. *Formulas.* The atomic formulas are $\top$, $\bot$, $\sigma = \tau$ for terms of the same type, and $\sigma \in \tau$ for $\sigma \colon B$ and $\tau \colon PB$. If $\phi$ and $\psi$ are formulas, then so are $\phi \wedge \psi$, $\phi \vee \psi$, $\phi \Rightarrow \psi$, $\exists y \colon B \, \phi$ and $\forall y \colon B \, \phi$.
:::

We write $\neg \phi$ for $\phi \Rightarrow \bot$ and $\phi \Leftrightarrow \psi$ for $(\phi \Rightarrow \psi) \wedge (\psi \Rightarrow \phi)$. As $\Omega = P1$, a term $\sigma \colon \Omega$ gives the formula $* \in \sigma$, which we write $\sigma$. The free and bound variables are as in F2 (@def:fol-term). The new feature is that each formula comes with a list of variables.

A *context* is a list $\vec{x} = (x_1 \colon A_1, \dots, x_n \colon A_n)$ of distinct variables. A **formula in context** is a formula $\phi$ with a context $\vec{x}$ that holds all its free variables. We write $\vec{x} . \phi$. The list may hold variables that do not occur in $\phi$, and it may be empty. Write $[\![ \vec{x} ]\!] = A_1 \times \dots \times A_n$, with $[\![ () ]\!] = 1$.

## The meaning of a formula

We need quantifiers along an arrow $f \colon X \to Y$. Images give $\exists_f \colon \operatorname{Sub}(X) \to \operatorname{Sub}(Y)$ with $\exists_f \dashv f^{-1}$, by (I1) of @sec:etop-images. For the right adjoint, let $\Pi_f$ be the right adjoint of $f^* \colon \mathcal{E}/Y \to \mathcal{E}/X$ (@thm:etop-pullback-functor). A right adjoint keeps limits (@thm:adj-preserves-limits), so it keeps monos and the terminal object. Thus $\Pi_f$ sends a mono $A \rightarrowtail X$, an object of $\mathcal{E}/X$, to a mono into $1_Y$, that is, to a subobject $\forall_f(A)$ of $Y$. For $B \in \operatorname{Sub}(Y)$, the maps $B \to \forall_f(A)$ over $Y$ correspond to the maps $f^* B \to A$ over $X$. There is at most one map in each case, as both targets are monos. So
$$ B \leq \forall_f(A) \quad \Longleftrightarrow \quad f^{-1}(B) \leq A . $$

::: definition def:intl-interpretation (Interpretation) {lean="none: this chapter has no Lean ties"}
Let $\vec{x}$ be a context with $X = [\![ \vec{x} ]\!]$. A term $\sigma \colon B$ in context $\vec{x}$ gets an arrow $[\![ \vec{x} . \sigma ]\!] \colon X \to B$, and a formula in context gets a subobject $[\![ \vec{x} . \phi ]\!] \in \operatorname{Sub}(X)$, by recursion.

1. $x_i$ gives the projection $\pi_i$. $f(\sigma)$ gives $f [\![ \sigma ]\!]$, and $*$ gives $!_X$. Pairs and projections give pairs and projections of arrows.
2. $\{ y \colon B \mid \phi \}$ gives the name $X \to PB$ of the relation $[\![ \vec{x}, y . \phi ]\!] \rightarrowtail X \times B$ (@def:etop-topos).
3. $\top$ gives $X$, and $\bot$ gives $0$. $\sigma = \tau$ gives the equalizer of $[\![ \sigma ]\!]$ and $[\![ \tau ]\!]$. $\sigma \in \tau$ gives $([\![ \tau ]\!], [\![ \sigma ]\!])^{-1} (\in_B)$, as $\in_B \rightarrowtail PB \times B$.
4. $\wedge$, $\vee$ and $\Rightarrow$ give the operations of the Heyting algebra $\operatorname{Sub}(X)$ (@prop:etop-internal-heyting).
5. $\exists y \colon B \, \phi$ gives $\exists_\pi [\![ \vec{x}, y . \phi ]\!]$, and $\forall y \colon B \, \phi$ gives $\forall_\pi [\![ \vec{x}, y . \phi ]\!]$, where $\pi \colon X \times B \to X$ is the projection. If $y$ is already in $\vec{x}$, we first rename the bound $y$.
:::

For a subobject $A \rightarrowtail B$ with the name $\alpha \colon 1 \to PB$, we write $\sigma \in A$ for $\sigma \in \alpha(*)$. Then $[\![ y \colon B . \, y \in A ]\!] = (\alpha \times 1_B)^{-1}(\in_B) = A$, by the definition of a name.

A *sentence* is a formula in the empty context. Its meaning is a subobject of $1$, its *truth value*. The sentence is *valid* if this is all of $1$. A formula in context $\vec{x} . \phi$ is valid if $[\![ \vec{x} . \phi ]\!] = [\![ \vec{x} ]\!]$.

::: example ex:intl-sets-shadows (Quantifiers in sets)
In $\mathsf{Set}$, let $R \subseteq A \times B$ be the meaning of $x, y . \phi$. Then $\exists_\pi R$ is the set of the $a$ such that $(a, b) \in R$ for some $b$, the shadow of $R$ on $A$. And $\forall_\pi R$ is the set of the $a$ with $(a, b) \in R$ for all $b$, the points whose whole column lies in $R$. @fig:intl-quantifiers draws both. For presheaves and sheaves the two sets are those of @prop:shfs-quantifiers, since adjoints are unique.
:::

::: figure fig:intl-quantifiers {fig=f10-intl-quantifiers width=0.85}
A subset $R$ of the rectangle $A \times B$, drawn as a shaded region. Below it, the shadow $\exists_\pi R$: the points of $A$ above which some point of $R$ lies. Under that, the smaller set $\forall_\pi R$: the points of $A$ whose whole column lies in $R$. The program computes both sets on a grid and checks that $\forall_\pi R \subseteq \exists_\pi R$ and that each column of $\forall_\pi R$ is full.
:::

## Substitution

Let $\phi$ be a formula in context $\vec{x} = (x_1, \dots, x_n)$, and let $\vec{t} = (t_1, \dots, t_n)$ be terms in a context $\vec{y}$, with $t_i$ of the type of $x_i$. Then $\phi[\vec{t} / \vec{x}]$ is the formula in context $\vec{y}$ that replaces each free $x_i$ by $t_i$ at once. Before that, each bound variable of $\phi$ is renamed to a variable that is not in $\vec{y}$, so that no variable of $\vec{t}$ is captured. The same holds for terms. Write $[\![ \vec{t} ]\!] = ([\![ t_1 ]\!], \dots, [\![ t_n ]\!]) \colon [\![ \vec{y} ]\!] \to [\![ \vec{x} ]\!]$.

The quantifiers need a square of Beck and Chevalley for all arrows, not only for the monos of @lem:etop-beck-chevalley.

::: lemma lem:intl-beck-chevalley (Quantifiers and pullback) {lean="none: this chapter has no Lean ties"}
Let $f \colon X \to Y$ and $g \colon Z \to Y$ be arrows, and let $P$ be their pullback, with $f' \colon P \to Z$ and $g' \colon P \to X$. Then for each $A \in \operatorname{Sub}(X)$:
$$ g^{-1} \exists_f (A) = \exists_{f'} \, g'^{-1} (A) , \qquad g^{-1} \forall_f (A) = \forall_{f'} \, g'^{-1} (A) . $$
:::

::: proof
*For $\exists$.* Let $a \colon A \rightarrowtail X$. By part 3 of @lem:etop-epi-stable, $g^{-1} \exists_f(A)$ is the image of the pullback of $f a$ along $g$. Pull back $a$ along $g'$ to get $g'^{-1}(A) \rightarrowtail P$. By pasting of pullbacks, the composite $g'^{-1}(A) \to P \to Z$ is the pullback of $f a$ along $g$. Its image is $\exists_{f'} g'^{-1}(A)$.

*For $\forall$.* The same square, read with $f$ and $g$ in exchanged roles, is a pullback of $g$ along $f$. Let $B \in \operatorname{Sub}(Z)$. By the adjunctions and the first part for this square,
$$ \begin{aligned} B \leq g^{-1} \forall_f (A) & \iff \exists_g B \leq \forall_f A \iff f^{-1} \exists_g B \leq A \\ & \iff \exists_{g'} f'^{-1} B \leq A \iff f'^{-1} B \leq g'^{-1} A \iff B \leq \forall_{f'} g'^{-1} A . \end{aligned} $$
As this holds for each $B$, the two subobjects are equal.
:::

::: proposition prop:intl-substitution (Substitution is inverse image) {lean="none: this chapter has no Lean ties"}
With the notation above, $[\![ \vec{y} . \sigma[\vec{t} / \vec{x}] ]\!] = [\![ \vec{x} . \sigma ]\!] \, [\![ \vec{t} ]\!]$ for each term $\sigma$ in context $\vec{x}$, and
$$ [\![ \vec{y} . \phi[\vec{t} / \vec{x}] ]\!] = [\![ \vec{t} ]\!]^{-1} [\![ \vec{x} . \phi ]\!] . $$
In particular, adding a variable $z$ to the context pulls the meaning back along the projection, and renaming a bound variable does not change it.
:::

::: proof
*Plan.* We use induction on terms and formulas, for all contexts and all substitutions at once. Write $t = [\![ \vec{t} ]\!] \colon Y \to X$.

We first prove the claim for substitutions of variables for variables, which include renaming and weakening, by the same induction. In that case the terms that pass a quantifier are again variables. The general case then uses this special case for the terms $t_i$.

*Terms.* For a variable, $x_i[\vec{t}/\vec{x}] = t_i$, and $\pi_i t = [\![ t_i ]\!]$. The cases $f(\sigma)$, $*$, pairs and projections follow from the rules for composites. For $\{ z \colon B \mid \phi \}$, let $\rho \colon X \to PB$ be its meaning. By induction for the substitution of $(\vec{t}, z)$ for $(\vec{x}, z)$, the formula $\phi[\vec{t} / \vec{x}]$ in context $\vec{y}, z$ means $(t \times 1_B)^{-1} [\![ \phi ]\!]$. Now
$$ ((\rho t) \times 1_B)^{-1} (\in_B) = (t \times 1_B)^{-1} (\rho \times 1_B)^{-1} (\in_B) = (t \times 1_B)^{-1} [\![ \phi ]\!] . $$
Names are unique, so $\rho t$ is the meaning of the new term.

*Formulas.* For $\sigma = \tau$, the inverse image of an equalizer along $t$ is the equalizer of the composites. The case $\in$ is a composite of inverse images, and $\top$ is kept. The connectives are kept by $t^{-1}$, by part 3 of @prop:etop-internal-heyting. For $\exists z \colon B \, \phi$, the square with sides $t \times 1_B$, $t$ and the two projections is a pullback. So by @lem:intl-beck-chevalley,
$$ [\![ \vec{y} . \exists z \, \phi[\vec{t}/\vec{x}] ]\!] = \exists_{\pi'} (t \times 1_B)^{-1} [\![ \phi ]\!] = t^{-1} \exists_\pi [\![ \phi ]\!] . $$
The case $\forall$ is the same with the second equation of the lemma.

For the last claims, a new variable $z$ is the substitution $\vec{x} \mapsto \vec{x}$ from the context $\vec{x}, z$, whose arrow is the projection. A renaming of a bound variable changes no step of the recursion.
:::

::: pitfall
The same formula in two contexts has two meanings. The formula $\top$ means $1$ in the empty context and $B$ in the context $y \colon B$. The sentence $\exists y \colon B \, \top$ means the image of $B \to 1$. So it may be $0$ while $\top$ in context $y$ is valid. Section 6.4 builds the rules of proof on this difference.
:::

::: check chk:intl-language
1. In $\mathsf{Set}$, let $A = B = \{ 1, 2, 3 \}$ and $R = \{ (a, b) : a \leq b \}$. Compute $\exists_\pi R$ and $\forall_\pi R$ on $A$.
2. Show that $[\![ \vec{x} . x_1 = x_1 ]\!]$ is all of $[\![ \vec{x} ]\!]$.
3. Show that $\forall_f$ keeps meets. Which adjoint of $f^{-1}$ keeps joins?
:::
