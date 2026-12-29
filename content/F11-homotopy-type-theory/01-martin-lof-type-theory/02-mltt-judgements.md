---
title: Judgements
---

A type theory states its facts as judgements. A judgement is not a statement inside the theory. It is a statement about the theory, which a rule derives and a checker verifies. This volume uses four kinds of judgement. F7 gave the rules of most of them for its own systems (@def:cic-judgement, @def:dept-conversion), and here we fix the forms that the volume uses.

## Contexts and the four forms

A *context* $\Gamma$ is a list $x_1 : A_1, \dots, x_n : A_n$ of distinct variables with their types. Each type $A_k$ may use the variables $x_1, \dots, x_{k-1}$ before it. The empty context is allowed, and we then write nothing before the sign $\vdash$. The four forms of judgement are

$$ \Gamma \vdash A \ \mathsf{type}, \qquad \Gamma \vdash A \equiv B \ \mathsf{type}, \qquad \Gamma \vdash a : A, \qquad \Gamma \vdash a \equiv b : A. $$

We read them as follows. In the context $\Gamma$, $A$ is a type; $A$ and $B$ are the same type; $a$ is an element of $A$; $a$ and $b$ are the same element of $A$. @fig:mltt-judgements gives one example of each form.

::: figure fig:mltt-judgements {fig=f11-mltt-judgements width=1.0}
The four forms of judgement, each with an example. A judgement $A \ \mathsf{type}$ says that $A$ is a type. A judgement $A \equiv B \ \mathsf{type}$ says that two expressions name the same type; here the function type $\mathbf{2} \to \mathbf{2}$ is by definition a Π-type. A judgement $a : A$ gives an element of a type, here in a context with a variable $x$. A judgement $a \equiv b : A$ says that two elements are the same by computation.
:::

From @sec:mltt-universes on, each type lies in a universe $\mathcal{U}_i$, and we write $\Gamma \vdash A : \mathcal{U}_i$ in place of $\Gamma \vdash A \ \mathsf{type}$. A *family* of types over $A$ is a type $B$ in the context $\Gamma, x : A$. We write $B(x)$ for it, and $B(a)$ for the result of the substitution $B[x := a]$.

The structural rules are those of F7, Chapters 7 and 9. A variable of the context is an element of its type. A judgement stays valid when we add a variable to the context. Substitution holds: from $\Gamma, x : A \vdash b : B(x)$ and $\Gamma \vdash a : A$ we get $\Gamma \vdash b[x := a] : B(a)$, and the same for the other three forms. Judgmental equality is reflexive, symmetric and transitive, and each construction of the theory respects it. Last, the *conversion rule* moves an element from a type to a judgmentally equal type: from $\Gamma \vdash a : A$ and $\Gamma \vdash A \equiv B \ \mathsf{type}$ we get $\Gamma \vdash a : B$.

## Two kinds of equality

The judgement $a \equiv b : A$ and the type $a =_A b$ are two different things, and the volume needs both. We recall the identity type of F7 (@def:idty-identity) now, and @sec:mltt-identity gives its full rules. For $a, b : A$ there is a type $a =_A b$, and for each $a : A$ there is an element $\mathrm{refl}_a : a =_A a$. We write $a = b$ when the type $A$ is clear. An element $p : a = b$ is a *path* from $a$ to $b$.

A judgmental equality is a fact about two expressions. A checker tests it by computation: it unfolds definitions, applies the computation rules, and compares the results. It is never a hypothesis. A context lists variables with their types, and $a \equiv b$ is not a type, so no context can assume it. No proof by induction can give it, since induction proves elements of types.

A path is an element of a type. It can be a hypothesis $p : a = b$ in a context, a function can produce it, and later chapters count paths. The two kinds of equality meet in one rule. If $a \equiv b : A$, then the types $a = a$ and $a = b$ are judgmentally equal, so the conversion rule gives $\mathrm{refl}_a : a = b$. The converse fails. In @sec:mltt-data we build, for a variable $n : \mathbb{N}$, a path $0 + n = n$, but $0 + n \equiv n$ is not a judgement of the theory.

## Definitions

A *definition* $c := t$ introduces a new name $c$ for a term $t$, with the judgement $c \equiv t$. This is the δ-rule of F7 (@def:dept-conversion). We write $f(x) := t$ for the definition $f := \lambda x.\, t$, so that $f(a) \equiv t[x := a]$ by the β-rule of @sec:mltt-pi-sigma. A definition by cases, as for $\mathrm{exch}$ in @sec:mltt-opening, is a short way to write an application of an eliminator. Its lines become judgements by the following rule.

::: definition def:mltt-computation-rule (Judgmental computation rule) {lean="none: a rule of the type theory, not a statement of Lean or Mathlib"}
Let $T$ be a type of this chapter with constructors and an eliminator. These are $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$, the sums $A + B$, the Σ-types, $\mathbb{N}$, $\mathbb{Z}$ and the identity types. The eliminator of $T$ takes a family over $T$, one case for each constructor, and an element of $T$. A **judgmental computation rule** of $T$ says what the eliminator does on a constructor. Applied to $c(a_1, \dots, a_k)$, the eliminator is judgmentally equal to the case for $c$ at $a_1, \dots, a_k$, with the eliminator applied again at each argument $a_j$ of type $T$.
:::

The rule is the ι-rule of F7 (@def:indt-recursor), written as a judgement $\equiv$. For example, the first line of $\mathrm{exch}$ is the computation rule $\mathrm{exch}(0_{\mathbf{2}}) \equiv 1_{\mathbf{2}}$. Every type of this chapter has its computation rules as judgements. The higher inductive types of Chapter 6 differ: their rules on points are judgements, but their rules on paths hold only up to a path. @sec:mltt-axioms lists both kinds.

## What we do not use from Lean

Lean has a sort $\mathrm{Prop}$ with [[definitional-proof-irrelevance|definitional proof irrelevance]]: any two proofs of the same proposition are judgmentally equal (@prop:univ-irrelevance). This volume has no such sort. Each type, also each identity type, lies in a universe $\mathcal{U}_i$, and two elements of an identity type can differ. The opening section needs exactly this. F7 proved that the univalence axiom contradicts Lean's $\mathrm{Prop}$ (@thm:idty-not-lean). So a Lean exercise of this volume uses Lean's $\mathrm{Eq}$ only for facts that do not depend on the number of paths.

::: check chk:mltt-judgements

1. Write the judgement that says that $\mathrm{exch}(1_{\mathbf{2}})$ and $0_{\mathbf{2}}$ are the same element of $\mathbf{2}$. Which of the four forms is it?
2. Explain why a context cannot contain the hypothesis $x \equiv 0_{\mathbf{2}}$, while it can contain $p : x = 0_{\mathbf{2}}$.
3. Show that $\mathrm{refl}_{1_{\mathbf{2}}}$ is an element of $\mathrm{exch}(0_{\mathbf{2}}) = 1_{\mathbf{2}}$. Name each rule that the checker uses.
:::
