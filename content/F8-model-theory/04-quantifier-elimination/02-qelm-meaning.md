---
title: What elimination gives
---

In an elimination each quantifier disappears, and what is left can be checked in the smallest structure that contains the parameters. This section draws three consequences: embeddings become elementary, theories become complete, and sentences become decidable. Then it shows that every theory eliminates quantifiers if we change the language.

## Recall

A theory $T$ eliminates quantifiers if each formula $\varphi(x_1, \dots, x_n)$ is equivalent modulo $T$ to a formula $\theta(x_1, \dots, x_n)$ without quantifiers (@def:dfn-quantifier-elimination). "Equivalent modulo $T$" means that $T \models \forall x \, (\varphi \leftrightarrow \theta)$. We call a formula without quantifiers *quantifier-free*. Atomic formulas and their negations are the *literals*. It is enough to eliminate one quantifier from the formulas $\exists x \, \psi$ in which $\psi$ is a conjunction of literals (@lem:dfn-qe-one). The rest is induction.

::: example ex:qelm-between (Between two solutions)
Which $x$ in a dense order without endpoints lie strictly between two solutions of the condition $a < y < b$? The formula is
$$ \exists y \, \exists z \, (a < y \wedge y < b \wedge a < z \wedge z < b \wedge y < x \wedge x < z) . $$
First we eliminate $z$. It must be above $a$ and $x$ and below $b$. In a dense order such a $z$ exists if and only if $a < b$ and $x < b$. The formula becomes $a < b \wedge x < b \wedge \exists y \, (a < y \wedge y < b \wedge y < x)$. The second step is similar: a $y$ exists if and only if $a < b$ and $a < x$. The result is $a < b \wedge x < b \wedge a < x$, or shorter $a < x \wedge x < b$. So the points between two solutions are the solutions.

In $(\mathbb{Z}, <)$ this is false. For $a = 0$ and $b = 3$ the solutions are $1$ and $2$, and no integer lies strictly between them. The elimination used that the order is dense, twice.
:::

## Embeddings and complete theories

::: proposition prop:qelm-elementary (Submodels are elementary)
Let $T$ eliminate quantifiers, and let $\mathfrak{M}$ and $\mathfrak{N}$ be models of $T$.

1. If $\mathfrak{A}$ is a substructure of $\mathfrak{M}$ and of $\mathfrak{N}$, then $\mathfrak{M} \models \varphi(a)$ if and only if $\mathfrak{N} \models \varphi(a)$, for each formula $\varphi(x)$ and each tuple $a$ in $A$.
2. If $\mathfrak{M} \subseteq \mathfrak{N}$, then $\mathfrak{M} \preccurlyeq \mathfrak{N}$.
:::

::: proof
1. Let $\theta(x)$ be quantifier-free and equivalent to $\varphi(x)$ modulo $T$. A quantifier-free formula has the same truth for $a$ in a structure and in its substructures (@prop:fol-substructure-qf). So $\mathfrak{M} \models \varphi(a)$ if and only if $\mathfrak{A} \models \theta(a)$, and the same holds for $\mathfrak{N}$.
2. Take $\mathfrak{A} = \mathfrak{M}$ in part 1.
:::

So $(\mathbb{Q}, <) \preccurlyeq (\mathbb{R}, <)$, and each infinite subset of a set is an elementary substructure. The even integers in $(\mathbb{Z}, <)$ are not (@ex:mstr-even-integers). Hence the theory of $(\mathbb{Z}, <)$ does not eliminate quantifiers.

::: proposition prop:qelm-complete (Complete by one small structure)
Let $T$ eliminate quantifiers and have a model.

1. If some $\mathcal{L}$-structure $\mathfrak{A}$ can be embedded into each model of $T$, then $T$ is complete.
2. If $\mathcal{L}$ has no constant symbols, then $T$ is complete.
:::

::: proof
Let $\sigma$ be a sentence, and let $\theta$ be a quantifier-free sentence that is equivalent to $\sigma$ modulo $T$.

1. An embedding is an isomorphism from $\mathfrak{A}$ to a substructure. So for each model $\mathfrak{M}$ of $T$ we have $\mathfrak{M} \models \sigma$ if and only if $\mathfrak{A} \models \theta$. The right side does not depend on $\mathfrak{M}$. So $\sigma$ is true in all models of $T$, or false in all.
2. Without constants there is no term without variables, so the only atomic sentence is $\bot$. Hence $\theta$ is equivalent to $\bot$ or to $\neg \bot$, and $\sigma$ is false in all models of $T$ or true in all.
:::

In part 1 the structure $\mathfrak{A}$ need not be a model of $T$. For infinite vector spaces we can take the space $0$. The condition cannot be dropped. Chapter 5 eliminates the quantifiers for all algebraically closed fields together, and that theory does not decide the sentence $1 + 1 = 0$. No ring embeds both in $\mathbb{C}$ and in a field of characteristic $2$.

## Decision

A quantifier-free sentence has no variables. It speaks about finitely many elements that have names, and often we can compute its truth.

::: remark rem:qelm-decision (From elimination to decision)
Let $T$ be as in part 1 of the proposition. Suppose that one program finds for each formula an equivalent quantifier-free one, and that another program decides for each quantifier-free sentence if it is true in $\mathfrak{A}$. Then the two programs together decide if $T \models \sigma$, for each sentence $\sigma$.

If we know only that the elimination is possible, but a program lists the axioms of $T$, then there is still a program that finds the quantifier-free formula. It lists all proofs from $T$ and waits for a proof of $\forall x \, (\varphi \leftrightarrow \theta)$ with a quantifier-free $\theta$. We know that it stops, but we have no bound for the time.
:::

The second way needs no idea about $T$, and it is useless in practice. Sections 4.6 and 4.9 follow the first way.

## A larger language

Elimination depends on the language, as we saw for $\mathbb{R}$. We can force it by a name for each formula.

For an $\mathcal{L}$-theory $T$, let $\mathcal{L}^+$ be $\mathcal{L}$ with a new predicate $P_\varphi$ of $n$ places for each $\mathcal{L}$-formula $\varphi(x_1, \dots, x_n)$ and each list of $n \geq 1$ variables that contains its free variables. Let $T^+$ be $T$ together with the sentences $\forall x \, (P_\varphi(x) \leftrightarrow \varphi(x))$.

::: proposition prop:qelm-every-theory (Elimination by names)
1. Each model of $T$ has exactly one expansion to a model of $T^+$, and the reduct of each model of $T^+$ is a model of $T$.
2. Each $\mathcal{L}^+$-formula $\psi(x_1, \dots, x_n)$ with $n \geq 1$ is equivalent modulo $T^+$ to a formula $P_\varphi(x_1, \dots, x_n)$.
3. If $\mathcal{L}$ has a constant symbol, then $T^+$ eliminates quantifiers. If not, then $T^+$ eliminates quantifiers if and only if $T$ is complete or has no model.
:::

::: proof
1. The axioms say what the set of $P_\varphi$ is, and they are true with this choice.
2. An atomic formula $P_\chi(t_1, \dots, t_k)$ is equivalent to $\chi(t_1, \dots, t_k)$, after a change of the bound variables of $\chi$. Replace all atomic parts of $\psi$ that have new predicates in this way. The result is an $\mathcal{L}$-formula $\varphi(x_1, \dots, x_n)$, and it is equivalent to $P_\varphi(x_1, \dots, x_n)$.
3. For $n \geq 1$ use part 2. Now let $\sigma$ be an $\mathcal{L}^+$-sentence. By part 2, with a variable $x$ that does not occur in $\sigma$, it is equivalent to $P_\varphi(x)$ for each value of $x$. If there is a constant symbol $c$, then $\sigma$ is equivalent to the quantifier-free sentence $P_\varphi(c)$. Suppose that there is none. If $T$ is complete, replace the new predicates in $\sigma$ as in part 2. The result is an $\mathcal{L}$-sentence, so it is true in all models of $T$ or in none, and $\sigma$ is equivalent to $\neg \bot$ or to $\bot$. If $T$ has no model, all sentences are equivalent modulo $T^+$. If $T$ has a model and $T^+$ eliminates quantifiers, then $T^+$ is complete by part 2 of @prop:qelm-complete, and so is $T$.
:::

The proposition is easy, and it gives no information about $T$: the new atomic formulas are as complicated as the old formulas. An elimination is useful if we understand the sets that atomic formulas define. So the art is to choose a language with few symbols. For the real field the order is enough, and for addition of integers the divisibility by fixed numbers.

::: check chk:qelm-meaning

1. Let $T$ be the theory of infinite sets with two constants $c$ and $d$, without an axiom about them. $T$ eliminates quantifiers. Is it complete?
2. Eliminate the quantifiers from $\forall y \, (y < a \to y < b)$ in dense orders without endpoints.
3. Let $T$ eliminate quantifiers, and let $\mathfrak{A}$ be a substructure of a model $\mathfrak{M}$ of $T$. Is $\mathfrak{A} \preccurlyeq \mathfrak{M}$?
:::
