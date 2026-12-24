---
title: Theories and consistency
---

In mathematics we derive from axioms. The axioms of groups in @sec:fnd-practice, the axioms of orders in Chapter 5 and the axioms of arithmetic in Chapter 10 are sentences. A proof from them is a derivation whose open assumptions are axioms.

::: definition def:fnd-consistent-theory (Theory, consistent theory)
Let $\mathcal{L}$ be a first-order language. A *theory* in $\mathcal{L}$ is a set $T$ of sentences of $\mathcal{L}$, and its elements are the *axioms* of $T$. A sentence $\sigma$ is a *theorem* of $T$ when $T \vdash \sigma$. A **consistent theory** is a theory $T$ with $T \nvdash \bot$.
:::

::: lean def:fnd-consistent-theory
:::

A theory may be infinite, but a derivation uses finitely many axioms, so $T \vdash \varphi$ holds exactly when $T_0 \vdash \varphi$ for a finite $T_0 \subseteq T$, as in @prop:pnd-finite-assumptions. The facts of @prop:psc-consistent-iff hold for theories with the same proofs, since those proofs use only the rules of Chapter 3. So $T$ is inconsistent exactly when it derives each formula, $T \nvdash \sigma$ exactly when $T \cup \{\neg \sigma\}$ is consistent, and $T$ is consistent exactly when each finite subset of $T$ is consistent.

Since the axioms are sentences, no axiom ever blocks a step of ${\forall}\mathrm{I}$. This gives the usual reading of a theorem with free variables, such as $x \cdot e = x$, as a statement about all $x$.

::: proposition prop:fnd-closure (Free variables in theorems)
Let $T$ be a theory, $\varphi$ a formula and $x$ a variable. Then $T \vdash \varphi$ if and only if $T \vdash \forall x \, \varphi$.
:::

::: proof
If $T \vdash \varphi$ by a derivation $D$, then the open assumptions of $D$ are axioms, and $x$ is not free in them, so ${\forall}\mathrm{I}$ gives $\forall x \, \varphi$. Conversely, ${\forall}\mathrm{E}$ with the term $x$ gives $\varphi$ from $\forall x \, \varphi$.
:::

::: lean prop:fnd-closure
:::

## Models give consistency

To show that a theory is inconsistent, we give one derivation of $\bot$. To show that it is consistent, we must exclude all derivations, and soundness reduces this to one structure.

::: corollary cor:fnd-consistent-if-model (A theory with a model is consistent)
If a theory $T$ has a model, then $T$ is consistent.
:::

::: proof
Let $\mathfrak{A} \models T$. If $T \vdash \bot$, then $T \models \bot$ by @thm:fnd-soundness, so $\mathfrak{A} \models \bot$, which is false.
:::

::: lean cor:fnd-consistent-if-model
:::

The axioms G1, G2 and G3 of @sec:fnd-practice form a consistent theory: the integers with addition and the constant $0$ for $e$ are a model. The same method shows that a sentence is independent of a theory. The sentence $\forall x \, \forall y \, (x \cdot y = y \cdot x)$ is not a theorem of G1, G2 and G3. The six permutations of $\{1, 2, 3\}$, with composition for $\cdot$ and the identity map for $e$, are a model of the axioms, and two of them do not commute. Its negation is not a theorem either, since the integers are a model in which it fails. A theory that derives neither $\sigma$ nor $\neg \sigma$ for some sentence $\sigma$ is called *incomplete*, and the theory of groups is incomplete in this sense.

Gödel's completeness theorem in Chapter 7 gives the converse of @cor:fnd-consistent-if-model: each consistent theory has a model. Chapter 11 shows the limit of the method. For the axioms of arithmetic, each proof of consistency must use more than the axioms themselves.

## The deduction theorem

In mathematics we prove "if $\sigma$, then $\varphi$" from the axioms by adding $\sigma$ as a new assumption. The rule ${\to}\mathrm{I}$ makes this a theorem.

::: theorem thm:fnd-deduction (Deduction theorem)
Let $T$ be a theory, $\sigma$ a sentence and $\varphi$ a formula. Then $T \cup \{\sigma\} \vdash \varphi$ if and only if $T \vdash \sigma \to \varphi$.
:::

::: proof
This is @prop:pnd-move-assumption for first-order derivations, which @sec:fnd-equality carried over. From a derivation of $\varphi$ with open assumptions in $T \cup \{\sigma\}$, a step of ${\to}\mathrm{I}$ that discharges the leaves $\sigma$ gives $\sigma \to \varphi$, and ${\to}\mathrm{I}$ has no condition. Conversely, ${\to}\mathrm{E}$ with an assumption $\sigma$ gives $\varphi$ from $\sigma \to \varphi$.
:::

::: lean thm:fnd-deduction
:::

In this calculus the proof works for each formula $\sigma$, not only for sentences. An assumption with a free variable $x$ stays a statement about one value of $x$, because the eigenvariable condition stops ${\forall}\mathrm{I}$ on $x$ below it. Some texts read an axiom with free variables as its universal closure, as in the remark after @def:fol-model, and let a derivation infer $\forall x \, \varphi$ from $\varphi$ in all cases. The Hilbert systems with the rule of generalization of @exr:fnd-hilbert are of this kind. Then $P(x)$ "derives" $\forall x \, P(x)$, but $P(x) \to \forall x \, P(x)$ is not valid, and the deduction theorem fails for the assumption $P(x)$ (@exr:fnd-deduction-free). With sentences as axioms, both readings agree, and this is why theories are sets of sentences.

::: check chk:fnd-theories
1. Show that the theory $\{\forall x \, P(x), \exists x \, \neg P(x)\}$ is inconsistent by a derivation of $\bot$.
2. Is the theory $\{\exists x \, \exists y \, \neg (x = y)\}$ consistent? Does it derive $\forall x \, \forall y \, (x = y)$?
3. Use @thm:fnd-deduction and RAA to show that $T \vdash \sigma$ if and only if $T \cup \{\neg \sigma\}$ is inconsistent, for each sentence $\sigma$.
:::
