---
title: Theories
---

In Chapter 6 a theory was any set of sentences (@def:fnd-consistent-theory). Two different sets can have the same models, and then they say the same thing. This section makes the notion of a theory independent of the chosen axioms, and asks when a theory decides each sentence.

## Deductively closed theories

For a set $\Sigma$ of sentences of $\mathcal{L}$, let $\operatorname{Cn}(\Sigma)$ be the set of sentences $\sigma$ of $\mathcal{L}$ with $\Sigma \models \sigma$, and let $\operatorname{Mod}(\Sigma)$ be the class of the models of $\Sigma$. By soundness and completeness, $\Sigma \models \sigma$ holds exactly when $\Sigma \vdash \sigma$ (@thm:henk-completeness). So $\operatorname{Cn}(\Sigma)$ is also the set of sentences that $\Sigma$ derives.

::: definition def:dfn-theory (Deductively closed theory)
A theory $T$ is **deductively closed** when each sentence $\sigma$ with $T \models \sigma$ lies in $T$, that is, when $\operatorname{Cn}(T) = T$. A set $\Sigma$ is a set of *axioms* for a theory $T$ when $\operatorname{Cn}(\Sigma) = \operatorname{Cn}(T)$.
:::

For each $\Sigma$ the set $\operatorname{Cn}(\Sigma)$ is deductively closed. A model of $\Sigma$ satisfies each sentence of $\operatorname{Cn}(\Sigma)$, so $\Sigma$ and $\operatorname{Cn}(\Sigma)$ have the same models, and hence the same consequences. Two sets of axioms for one theory have the same models. So a deductively closed theory is determined by its class of models, and the converse question is which classes of structures arise in this way.

::: definition def:dfn-axiomatizable (Axiomatizable class)
A class $\mathcal{K}$ of $\mathcal{L}$-structures is **axiomatizable** when $\mathcal{K} = \operatorname{Mod}(\Sigma)$ for a set $\Sigma$ of sentences. It is *finitely axiomatizable* when a finite $\Sigma$ will do.
:::

A finite set of axioms can be replaced by the conjunction of its elements, a single sentence. The linear orders are finitely axiomatizable in $\{<\}$, by the three sentences
$$
\forall x \, \neg (x < x) , \qquad \forall x \, \forall y \, \forall z \, ((x < y \wedge y < z) \to x < z) , \qquad \forall x \, \forall y \, (x < y \vee (x = y \vee y < x)) .
$$
The fields are finitely axiomatizable by the set $F$ of Chapter 8. The fields of characteristic $0$ form the class $\operatorname{Mod}(F \cup \{\neg \chi_n : n \geq 1\})$, which is axiomatizable but not finitely axiomatizable (@exr:lsk-char-zero). The class of finite structures is not axiomatizable (@prop:lsk-finite-not-axiomatizable).

A field $K$ is *algebraically closed* when each polynomial of degree at least $1$ with coefficients in $K$ has a root in $K$. For each $n \geq 1$ this is one sentence:
$$
\alpha_n = \forall y_0 \, \cdots \, \forall y_{n - 1} \, \exists x \, (x^n + y_{n - 1} \cdot x^{n - 1} + \cdots + y_1 \cdot x + y_0 = 0) ,
$$
where $x^k$ abbreviates the product of $k$ factors $x$. A monic polynomial suffices, since we may divide by the leading coefficient. Let $\mathrm{ACF}$ be $\operatorname{Cn}(F \cup \{\alpha_n : n \geq 1\})$, the theory of algebraically closed fields. For a prime $p$ let $\mathrm{ACF}_p = \operatorname{Cn}(\mathrm{ACF} \cup \{\chi_p\})$, and let $\mathrm{ACF}_0 = \operatorname{Cn}(\mathrm{ACF} \cup \{\neg \chi_n : n \geq 1\})$. The field $\mathbb{C}$ is a model of $\mathrm{ACF}_0$, by the fundamental theorem of algebra.

## The theory of a structure

::: definition def:dfn-theory-of-structure (Theory of a structure)
The **theory of a structure** $\mathfrak{A}$ is the set $\operatorname{Th}(\mathfrak{A})$ of all sentences $\sigma$ of $\mathcal{L}$ with $\mathfrak{A} \models \sigma$. For a class $\mathcal{K}$ of structures, $\operatorname{Th}(\mathcal{K})$ is the set of the sentences true in each member of $\mathcal{K}$.
:::

::: lean def:dfn-theory-of-structure
:::

Chapter 8 used $\operatorname{Th}(\mathfrak{A})$ already. It is deductively closed: if $\operatorname{Th}(\mathfrak{A}) \models \sigma$, then $\mathfrak{A}$, a model of $\operatorname{Th}(\mathfrak{A})$, satisfies $\sigma$, so $\sigma \in \operatorname{Th}(\mathfrak{A})$. In the same way $\operatorname{Th}(\mathcal{K})$ is deductively closed. If $\mathcal{K} = \operatorname{Mod}(\Sigma)$, then $\operatorname{Th}(\mathcal{K}) = \operatorname{Cn}(\Sigma)$.

## Complete theories

::: definition def:dfn-complete-theory (Complete theory)
A theory $T$ is **complete** when it has a model and, for each sentence $\sigma$ of $\mathcal{L}$, $T \models \sigma$ or $T \models \neg \sigma$.
:::

::: lean def:dfn-complete-theory
:::

A complete theory leaves no question about its models open that a sentence can ask. A deductively closed complete theory contains, for each sentence $\sigma$, exactly one of $\sigma$ and $\neg \sigma$.

::: proposition prop:dfn-th-complete (The theory of a structure is complete)
For each structure $\mathfrak{A}$, the theory $\operatorname{Th}(\mathfrak{A})$ is complete.
:::

::: proof
The structure $\mathfrak{A}$ is a model of $\operatorname{Th}(\mathfrak{A})$. For each sentence $\sigma$, either $\mathfrak{A} \models \sigma$ or $\mathfrak{A} \models \neg \sigma$, by @def:fol-satisfaction. So $\sigma$ or $\neg \sigma$ lies in $\operatorname{Th}(\mathfrak{A})$, and $\operatorname{Th}(\mathfrak{A})$ entails it.
:::

::: lean prop:dfn-th-complete
:::

::: proposition prop:dfn-complete-iff-equivalent (Complete theories and elementary equivalence)
Let $T$ have a model. Then $T$ is complete if and only if any two models of $T$ are elementarily equivalent. In that case $\operatorname{Cn}(T) = \operatorname{Th}(\mathfrak{A})$ for each model $\mathfrak{A}$ of $T$.
:::

::: proof
Let $T$ be complete, and let $\mathfrak{A}$ and $\mathfrak{B}$ be models of $T$. For a sentence $\sigma$, if $T \models \sigma$ then both structures satisfy $\sigma$, and if $T \models \neg \sigma$ then neither does. So they satisfy the same sentences, and $\mathfrak{A} \equiv \mathfrak{B}$.

Conversely, let any two models of $T$ be elementarily equivalent, and fix a model $\mathfrak{A}$. Each sentence of $\operatorname{Cn}(T)$ holds in $\mathfrak{A}$, so $\operatorname{Cn}(T) \subseteq \operatorname{Th}(\mathfrak{A})$. Let $\mathfrak{A} \models \sigma$. Each model $\mathfrak{B}$ of $T$ has $\mathfrak{B} \equiv \mathfrak{A}$, so $\mathfrak{B} \models \sigma$. So $T \models \sigma$, and $\operatorname{Th}(\mathfrak{A}) \subseteq \operatorname{Cn}(T)$. Now $\operatorname{Cn}(T) = \operatorname{Th}(\mathfrak{A})$, which is complete by @prop:dfn-th-complete.
:::

::: lean prop:dfn-complete-iff-equivalent
:::

The theory of linear orders is not complete. The sentence $\exists x \, \forall y \, (x = y \vee x < y)$, which says that there is a least element, is true in $(\mathbb{N}, <)$ and false in $(\mathbb{Z}, <)$. The theory of fields is not complete either: $\chi_2$ holds in $\mathbb{F}_2$ and fails in $\mathbb{Q}$. @fig:dfn-theory-models shows the two situations.

::: figure fig:dfn-theory-models {fig=f2-dfn-theory-models width=0.95}
Left: the models of a complete theory $T$. They need not be isomorphic, but they all satisfy the same sentences, so they form one class of elementarily equivalent structures. Right: the models of the theory of linear orders. The sentence $\sigma$ that says there is a least element splits them into two classes, so neither $\sigma$ nor $\neg \sigma$ follows from the axioms.
:::

A complete theory has a second property, which F5 makes precise. Say that a set of sentences is *listable* when a program prints its elements one after the other. Let $T$ be complete with a listable set of axioms. A program can list all derivations from the axioms, since each derivation is a finite object. For a given $\sigma$, it waits until a derivation of $\sigma$ or of $\neg \sigma$ appears, and one of them does appear, by completeness of $T$ and @thm:henk-completeness. So a program decides, for each $\sigma$, whether $T \models \sigma$.

::: remark rem:dfn-complete-decidable (Complete theories are decidable)
A complete theory with a listable set of axioms in a countable language is decidable: a program decides for each sentence whether it is a consequence. F5 proves this for finite languages, with an exact definition of programs.
:::

::: check chk:dfn-theories
1. Let $\mathcal{L} = \{<\}$. Is the empty set of sentences deductively closed? What is $\operatorname{Cn}(\emptyset)$?
2. Is $\operatorname{Th}(\mathbb{Z}, <)$ complete? Is the theory of linear orders complete?
3. Let $T \subseteq T'$, where $T$ is complete and $T'$ has a model. Show that $\operatorname{Cn}(T') = \operatorname{Cn}(T)$.
:::
