---
title: Several sorts, and types that can be empty
---

F2 derives formulas of one sort, in a structure whose domain has an element. A topos has many types, and a type can be empty, or empty at some stages, like $\mathsf{y}(0)$ in @ex:intl-chain-double-negation. So we record the variables of each step.

A **sequent in context** is an expression $\phi \vdash_{\vec{x}} \psi$, where $\phi$ and $\psi$ are formulas in the context $\vec{x}$. It *holds* in $\mathcal{E}$ if $[\![ \vec{x} . \phi ]\!] \leq [\![ \vec{x} . \psi ]\!]$. A formula $\vec{x} . \phi$ is valid exactly when $\top \vdash_{\vec{x}} \phi$ holds.

::: definition def:intl-deduction (Intuitionistic deduction with contexts) {lean="none: this chapter has no Lean ties"}
A sequent is *derivable* from a set $T$ of sequents if it is in $T$ or follows by these rules. A rule with $\iff$ works in both directions. In each rule all formulas are in the context of the sequent.

1. *Structure.* $\phi \vdash_{\vec{x}} \phi$. From $\phi \vdash_{\vec{x}} \psi$ and $\psi \vdash_{\vec{x}} \chi$ infer $\phi \vdash_{\vec{x}} \chi$. From $\phi \vdash_{\vec{x}} \psi$ infer $\phi[\vec{t}/\vec{x}] \vdash_{\vec{y}} \psi[\vec{t}/\vec{x}]$, for terms $\vec{t}$ in context $\vec{y}$.
2. *Equality.* $\top \vdash_{x} x = x$, and $(\vec{x} = \vec{y}) \wedge \phi \vdash_{\vec{z}} \phi[\vec{y}/\vec{x}]$, where $\vec{z}$ holds the variables of $\vec{x}$ and $\vec{y}$.
3. *Conjunction.* $\phi \vdash_{\vec{x}} \top$, $\phi \wedge \psi \vdash_{\vec{x}} \phi$, $\phi \wedge \psi \vdash_{\vec{x}} \psi$. From $\phi \vdash_{\vec{x}} \psi$ and $\phi \vdash_{\vec{x}} \chi$ infer $\phi \vdash_{\vec{x}} \psi \wedge \chi$.
4. *Disjunction.* $\bot \vdash_{\vec{x}} \phi$, $\phi \vdash_{\vec{x}} \phi \vee \psi$, $\psi \vdash_{\vec{x}} \phi \vee \psi$. From $\phi \vdash_{\vec{x}} \chi$ and $\psi \vdash_{\vec{x}} \chi$ infer $\phi \vee \psi \vdash_{\vec{x}} \chi$.
5. *Implication.* $\phi \wedge \psi \vdash_{\vec{x}} \chi$ $\iff$ $\phi \vdash_{\vec{x}} \psi \Rightarrow \chi$.
6. *Quantifiers.* For a variable $y$ that is not in $\vec{x}$: $\phi \vdash_{\vec{x}, y} \psi$ $\iff$ $\exists y \, \phi \vdash_{\vec{x}} \psi$, and $\psi \vdash_{\vec{x}, y} \phi$ $\iff$ $\psi \vdash_{\vec{x}} \forall y \, \phi$. Here $\psi$ has its free variables in $\vec{x}$.
7. *Terms.* $\top \vdash \pi_1 \langle x, y \rangle = x$, $\top \vdash \pi_2 \langle x, y \rangle = y$, $\top \vdash \langle \pi_1 z, \pi_2 z \rangle = z$ and $\top \vdash_{z \colon 1} z = *$, in the evident contexts.
:::

The substitution rule with $\vec{t} = \vec{x}$ in the context $\vec{x}, z$ is *weakening*: a new variable may enter the context. A variable leaves the context only by the substitution of a term of its type, or when rule 6 binds it. The rules for $\vee$, $\Rightarrow$, $\exists$ and $\forall$ are the rules of F2 in the form of sequents (@def:pnd-intuitionistic, @def:fnd-forall-rules, @def:fnd-exists-rules), and rule 2 gives the rules for equality (@def:fnd-equality-rules). The law of excluded middle and the rule of indirect proof are not among the rules.

## From "for all" to "there is"

In F2, $\forall y \, \phi \to \exists y \, \phi$ is derivable. With contexts we get less. From $\forall y \, \phi \vdash_{\vec{x}} \forall y \, \phi$, rule 6 gives $\forall y \, \phi \vdash_{\vec{x}, y} \phi$. From $\exists y \, \phi \vdash_{\vec{x}} \exists y \, \phi$ it gives $\phi \vdash_{\vec{x}, y} \exists y \, \phi$. A cut gives
$$ \forall y \, \phi \vdash_{\vec{x}, y} \exists y \, \phi . $$
To remove $y$ we need a term $t \colon B$ in the context $\vec{x}$. Substitution of $t$ for $y$ then gives $\forall y \, \phi \vdash_{\vec{x}} \exists y \, \phi$. Without a term the step is not possible, and the next example shows that the sequent can fail.

::: example ex:intl-empty-sort (An empty sort)
In $\mathsf{Set}$ let $B = \varnothing$, and let $\phi$ be $\bot$ in the context $y \colon B$. The sentence $\forall y \, \bot$ means $\forall_\pi(\varnothing) = 1$, as $\pi^{-1}(1) = \varnothing$. The sentence $\exists y \, \bot$ means $0$. So $\forall y \, \bot \vdash \exists y \, \bot$ fails in the empty context. In the context $y \colon B$ it holds, since $[\![ y ]\!] = \varnothing$ has one subobject.
:::

The same happens for $B = \mathsf{y}(0)$ on a chain, where $B$ has elements at one stage. There, $\exists y \colon B \, \top$ holds at stage $0$ and fails at the other stages, and so the sequent $\top \vdash \exists y \, \top$ fails, while $\top \vdash_{y} \exists y \, \top$ holds.

::: pitfall
A proof on paper often says "let $y$ be an element of $B$" and uses $y$ in the conclusion. This adds $y$ to the context. A conclusion without $y$ then needs an element of $B$, that is, the sentence $\exists y \colon B \, \top$ or a term of type $B$. Rule 6 removes $y$ only after an $\exists$ in the hypothesis.
:::

::: check chk:intl-sequents
1. Derive $\exists y \, \top \wedge \forall y \, \phi \vdash \exists y \, \phi$, for $\phi$ in the context $y$.
2. Derive $\phi \wedge \exists y \, \psi \vdash_{\vec{x}} \exists y \, (\phi \wedge \psi)$, for $\phi$ in the context $\vec{x}$.
3. Why is $\top \vdash_{x \colon B} \exists y \colon B \; y = x$ derivable for each type $B$?
:::
