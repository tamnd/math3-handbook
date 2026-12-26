---
title: "The rules"
---

A judgement of the calculus has two parts on the left. The context $\Gamma$ holds the local variables, as in Chapter 7. The global environment holds the constants, with their types and, for a definition, its value.

::: definition def:cic-environment (Global environment) {lean="none: this library has only environments for a fragment with Nat built in, not inductive declarations"}
A **global environment** $\mathcal{E}$ is a finite list of declarations, each of one of three kinds:

1. an axiom $c : A$;
2. a definition $c : A := t$;
3. an inductive declaration of a type former $T$ with its constructors, as in @def:indt-declaration, which adds the constants $T$, $T.c$ for each constructor $c$, and the recursors $T.\mathrm{rec}$.

A name is declared at most once, and each declaration uses only the constants declared before it. The environment is well formed when, for each declaration, $A$ is a type and $t : A$ in the environment before it, and each inductive declaration satisfies @def:cic-inductive there.
:::

The constants of an environment have closed types, so a constant can be used in each context. A definition $c : A := t$ gives the δ-step $c \to_\delta t$.

::: definition def:cic-judgement (The rules) {lean="none: this library has only a fragment with simple types, not the sorts and the dependent types of the book"}
The sorts are $\mathrm{Sort}\,u$ for $u = 0, 1, 2, \dots$, with $\mathrm{Prop} = \mathrm{Sort}\,0$ and $\mathrm{Type}\,u = \mathrm{Sort}\,(u+1)$. Let $\mathrm{imax}(u, 0) = 0$ and $\mathrm{imax}(u, v) = \max(u, v)$ for $v > 0$. The terms are those of @def:dept-pts with constants added:
$$ t ::= x \mid c \mid \mathrm{Sort}\,u \mid \Pi x{:}t.t \mid \lambda x{:}t.t \mid t\,t. $$
The judgement $\mathcal{E}; \Gamma \vdash t : A$ is given by the rules
$$ \dfrac{}{\mathcal{E}; \Gamma \vdash \mathrm{Sort}\,u : \mathrm{Sort}\,(u+1)}\ \mathrm{sort} \qquad \dfrac{x : A \in \Gamma}{\mathcal{E}; \Gamma \vdash x : A}\ \mathrm{var} \qquad \dfrac{(c : A) \in \mathcal{E}}{\mathcal{E}; \Gamma \vdash c : A}\ \mathrm{const} $$
$$ \begin{gathered} \dfrac{\mathcal{E}; \Gamma \vdash A : \mathrm{Sort}\,u \quad \mathcal{E}; \Gamma, x : A \vdash B : \mathrm{Sort}\,v}{\mathcal{E}; \Gamma \vdash \Pi x{:}A.B : \mathrm{Sort}\,(\mathrm{imax}(u, v))}\ \Pi \\[8pt] \dfrac{\mathcal{E}; \Gamma, x : A \vdash b : B \quad \mathcal{E}; \Gamma \vdash \Pi x{:}A.B : \mathrm{Sort}\,u}{\mathcal{E}; \Gamma \vdash \lambda x{:}A.b : \Pi x{:}A.B}\ \lambda \end{gathered} $$
$$ \dfrac{\mathcal{E}; \Gamma \vdash f : \Pi x{:}A.B \quad \mathcal{E}; \Gamma \vdash a : A}{\mathcal{E}; \Gamma \vdash f\,a : B[x := a]}\ \mathrm{app} \qquad \dfrac{\mathcal{E}; \Gamma \vdash t : A \quad \mathcal{E}; \Gamma \vdash B : \mathrm{Sort}\,u \quad A \equiv B}{\mathcal{E}; \Gamma \vdash t : B}\ \mathrm{conv} $$
where $\mathcal{E}$ is well formed, $\Gamma$ is a well-formed context in $\mathcal{E}$, and $(c : A) \in \mathcal{E}$ means that $\mathcal{E}$ declares $c$ with the type $A$. Conversion $\equiv$ is the least congruence on terms that contains

1. the β-steps $(\lambda x{:}A.b)\,a \to_\beta b[x := a]$;
2. the δ-steps $c \to_\delta t$ for each definition $c : A := t$ of $\mathcal{E}$;
3. the ι-steps of the recursors of $\mathcal{E}$, as in @def:indt-recursor;
4. the η-equations $\lambda x{:}A.f\,x \equiv f$, where $x$ is not free in $f$.
:::

The rules for sorts, Π, λ and application are those of the pure type system with the sorts $\mathrm{Sort}\,u$, the axioms $\mathrm{Sort}\,u : \mathrm{Sort}\,(u+1)$ and the rules $(u, v, \mathrm{imax}(u, v))$. The rule for Π has two cases. If $B$ is a proposition, then $v = 0$ and $\Pi x{:}A.B$ is a proposition, whatever the sort of $A$: this is the impredicativity of `Prop`, the rule $(\square, *)$ of the calculus of constructions. Otherwise the level is the maximum, and the hierarchy above `Prop` is predicative: $\Pi x{:}\mathrm{Type}.\,x$ has the type $\mathrm{Type}\,1$, not $\mathrm{Type}$. The axiom $\mathrm{Sort}\,u : \mathrm{Sort}\,u$ would give the paradox of Girard, which Chapter 10 builds.

Each ι-step is a computation of a recursor on a constructor. For the recursor of `Nat`, with the motive $M$ and the cases $z$ and $s$, the two steps are
$$ \mathrm{Nat.rec}\,M\,z\,s\,\mathrm{Nat.zero} \to_\iota z, \qquad \mathrm{Nat.rec}\,M\,z\,s\,(\mathrm{Nat.succ}\,n) \to_\iota s\,n\,(\mathrm{Nat.rec}\,M\,z\,s\,n). $$
The η-equation is part of conversion in Lean, and makes $\lambda x{:}\mathrm{Nat}.\,\mathrm{Nat.succ}\,x$ equal to $\mathrm{Nat.succ}$. It is not a step of the rewriting relation $\to$: in this chapter $\to$ is the union of $\to_\beta$, $\to_\delta$ and $\to_\iota$, and $\twoheadrightarrow$ is its reflexive and transitive closure. @fig:cic-conversion shows the four on one example.

::: figure fig:cic-conversion {fig=f7-cic-conversion width=1.0}
The four kinds of conversion on one example, with `Nat.add` the definition add of @eq:cic-add. The η-equation turns `Nat.succ` into a λ-term. A δ-step unfolds `Nat.add`, two β-steps put the arguments in place, and the recursor computes on $1 = \mathrm{Nat.succ}\,0$ by an ι-step, two β-steps and an ι-step. The kernel prints the same steps.
:::

In this chapter $\mathrm{add}$ is the definition
$$ \mathrm{add} : \mathrm{Nat} \to \mathrm{Nat} \to \mathrm{Nat} := \lambda (n\,m : \mathrm{Nat}).\,\mathrm{Nat.rec}\,(\lambda \_.\,\mathrm{Nat})\,n\,(\lambda (k\,\mathit{ih} : \mathrm{Nat}).\,\mathrm{Nat.succ}\,\mathit{ih})\,m, $$ {#eq:cic-add}
which recurses on its second argument, as Lean's `Nat.add` does. A δ-step, two β-steps and one ι-step give $\mathrm{add}\,n\,0 \twoheadrightarrow n$, so $\mathrm{Eq}\,\mathrm{Nat}\,(\mathrm{add}\,n\,0)\,n \equiv \mathrm{Eq}\,\mathrm{Nat}\,n\,n$. The term $\mathrm{add}\,0\,n$ is stuck: its recursor waits for $n$ to be a constructor.

::: check chk:cic-rules
1. Which sort does $\Pi A{:}\mathrm{Prop}.\,A$ have, and which does $\Pi A{:}\mathrm{Type}.\,A$ have?
2. Write the steps that turn $\mathrm{add}\,2\,0$ into $2$.
:::
