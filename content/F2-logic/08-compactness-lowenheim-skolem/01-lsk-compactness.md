---
title: Compactness
---

Chapter 4 proved the compactness theorem for propositional formulas (@thm:psc-compactness). This section proves it for first-order sentences. The proof is the same: a derivation is finite, and the completeness theorem turns models into derivations. In this chapter $\mathcal{L}$ is a language of any size, unless a statement says that it is countable.

## The theorem

A set $T$ of sentences of $\mathcal{L}$ is *satisfiable* when it has a model. It is *finitely satisfiable* when each finite subset of $T$ has a model, as in @def:psc-finitely-satisfiable. A satisfiable set is finitely satisfiable, since a model of $T$ is a model of each subset of $T$.

::: theorem thm:lsk-compactness (Compactness)
Let $T$ be a set of sentences of $\mathcal{L}$. Then $T$ has a model if and only if each finite subset of $T$ has a model.
:::

::: proof
One direction was shown above. For the other, let each finite subset of $T$ have a model, and suppose that $T$ has no model. By the model existence theorem (@thm:henk-model-existence, and @prop:henk-any-language when $\mathcal{L}$ is uncountable), $T$ is inconsistent. So there is a derivation of $\bot$ whose open assumptions lie in $T$. A derivation is a finite tree, so it has finitely many open assumptions. Let $T_0$ be the set of them. Then $T_0$ is a finite subset of $T$ and $T_0 \vdash \bot$. But $T_0$ has a model, so it is consistent by @cor:fnd-consistent-if-model. This is a contradiction.
:::

::: lean thm:lsk-compactness
:::

We call @thm:lsk-compactness the **compactness theorem for first-order logic**. It says nothing about derivations, but its proof uses them. @sec:lsk-ultraproducts gives a proof that builds the model directly. The theorem has a second form, about consequences.

::: corollary cor:lsk-compactness-consequence (Compactness for consequences)
Let $T$ be a set of sentences and $\sigma$ a sentence. If $T \models \sigma$, then $T_0 \models \sigma$ for some finite subset $T_0$ of $T$.
:::

::: proof
If $T \models \sigma$, then $T \cup \{\neg \sigma\}$ has no model. By @thm:lsk-compactness some finite subset of $T \cup \{\neg \sigma\}$ has no model. This subset is contained in $T_0 \cup \{\neg \sigma\}$ for a finite $T_0 \subseteq T$, so $T_0 \cup \{\neg \sigma\}$ has no model either. That is, $T_0 \models \sigma$.
:::

::: lean cor:lsk-compactness-consequence
:::

## How compactness is used

Most uses of compactness follow one pattern. We want a structure with a property that no finite list of sentences can force, such as an infinite universe or an element larger than all numbers. We write down a set $T$ of sentences, often with new constant symbols, whose models are the structures that we want. Then we check that each finite subset of $T$ has a model. Usually such a subset mentions finitely many of the new constants, and an old structure interprets them. Compactness then gives a model of all of $T$.

::: example ex:lsk-infinite (A theory with arbitrarily large models)
Let $\mathcal{L} = \{E\}$ with a binary relation symbol $E$, and let $T$ say that $E$ is an equivalence relation with each class of two elements:
$$ \forall x \, E(x, x), \quad \forall x \, \forall y \, (E(x, y) \to E(y, x)), \quad \forall x \, \forall y \, \forall z \, ((E(x, y) \wedge E(y, z)) \to E(x, z)), $$
$$ \forall x \, \exists y \, (E(x, y) \wedge \neg (x = y) \wedge \forall z \, (E(x, z) \to (z = x \vee z = y))) . $$
The finite models of $T$ have $2, 4, 6, \dots$ elements. Add the sentences $\lambda_n$ of @prop:fol-at-least-n, which say "at least $n$ elements". A finite subset of $T \cup \{\lambda_n : n \geq 1\}$ contains $\lambda_n$ for finitely many $n$, and a model of $T$ with $2m$ elements, for $2m$ larger than all these $n$, is a model of the subset. So $T$ has an infinite model. Here we know one, $\mathbb{N} \times \{0, 1\}$ with $(n, i) \mathrel{E} (m, j)$ when $n = m$, but the argument did not need it.
:::

The example is the pattern in its plainest form. @sec:lsk-uses proves the general statement and uses the same pattern in three more places.

::: check chk:lsk-compactness
1. Let $T = \{\lambda_1, \lambda_2, \lambda_3, \dots\} \cup \{\neg \lambda_{100}\}$. Is $T$ finitely satisfiable? Does it have a model? Which step of the proof of @thm:lsk-compactness would find a finite subset with no model?
2. Let $\mathcal{L} = \{c_0, c_1, c_2, \dots\}$ with countably many constant symbols, and let $T = \{\neg (c_i = c_j) : i < j\}$. Show with compactness that $T$ has a model, and then give one.
3. Show that the converse of @cor:lsk-compactness-consequence holds: if $T_0 \models \sigma$ for a finite $T_0 \subseteq T$, then $T \models \sigma$.
:::
