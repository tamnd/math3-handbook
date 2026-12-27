---
title: Embeddings that are elementary
---

By @prop:qelm-elementary, in a theory with quantifier elimination every embedding between models is elementary. Many consequences need only this property. It does not depend on the choice of names for definable sets as strongly as elimination does, and it has a test of its own.

## Model complete theories

::: definition def:qelm-model-complete (Model complete theory)
A **model complete theory** is a theory $T$ such that $\mathfrak{M} \preccurlyeq \mathfrak{N}$ for all models $\mathfrak{M} \subseteq \mathfrak{N}$ of $T$.
:::

So infinite sets and dense orders without endpoints have model complete theories. The theory of $(\mathbb{Z}, <)$ is complete, but it is not model complete, since $2\mathbb{Z} \subseteq \mathbb{Z}$ is not elementary. A model complete theory need not be complete either: the infinite sets with two constants in the check of Section 4.2 are an example. The name comes from an equivalent form. A theory $T$ is model complete if and only if $T \cup \operatorname{Diag}(\mathfrak{M})$ is a complete theory in $\mathcal{L}(M)$ for each model $\mathfrak{M}$ of $T$. The models of this set are the models of $T$ that extend $\mathfrak{M}$, up to the names of the elements (@prop:mstr-diagram). They all satisfy the same sentences of $\mathcal{L}(M)$ as $\mathfrak{M}$ if and only if all extensions of $\mathfrak{M}$ to models of $T$ are elementary.

::: proposition prop:qelm-submodel (A common submodel)
Let $T$ be model complete, and let $\mathfrak{A}$ be a model of $T$ that can be embedded into each model of $T$. Then $T$ is complete.
:::

::: proof
Each model $\mathfrak{M}$ of $T$ contains a copy of $\mathfrak{A}$, and this copy is a model of $T$. So it is an elementary substructure, and $\mathfrak{M} \equiv \mathfrak{A}$.
:::

Here $\mathfrak{A}$ must be a model of $T$, unlike in @prop:qelm-complete.

## Solutions in larger models

Let $\mathfrak{M} \subseteq \mathfrak{N}$. An existential formula that is true in $\mathfrak{M}$ is true in $\mathfrak{N}$, because the witnesses are still there. The other direction asks if $\mathfrak{M}$ already has the solutions that a larger structure offers. It is enough to look at systems of literals.

::: definition def:qelm-existentially-closed (Existentially closed structure)
A **primitive formula** is a formula $\exists y \, \psi(x, y)$, where $\psi$ is a conjunction of literals and $y$ is a finite tuple of variables. Let $\mathfrak{M} \subseteq \mathfrak{N}$. We say that $\mathfrak{M}$ is *existentially closed in* $\mathfrak{N}$ if for each primitive formula $\varphi(x)$ and each tuple $a$ in $M$, $\mathfrak{N} \models \varphi(a)$ implies $\mathfrak{M} \models \varphi(a)$.

Let $T$ be a theory. An **existentially closed structure** for $T$, or an *existentially closed model* of $T$, is a model $\mathfrak{M}$ of $T$ that is existentially closed in each model $\mathfrak{N} \supseteq \mathfrak{M}$ of $T$.
:::

Each quantifier-free formula is equivalent to a disjunction of conjunctions of literals, and $\exists y$ distributes over $\vee$. So the condition then holds for all existential formulas. For fields, a primitive formula is a finite system of polynomial equations and inequations with parameters. The field $\mathbb{Q}$ is not existentially closed in $\mathbb{R}$, because of $\exists y \, (y^2 = 2)$. The order $(\mathbb{Q}, <)$ is existentially closed in $(\mathbb{R}, <)$. The infinite sets are the existentially closed sets: for a set with $n$ elements, the primitive formula "there are $n + 1$ different elements" is false in the set and true in a larger one.

::: lemma lem:qelm-ec-sandwich (Existentially closed means sandwiched)
Let $\mathfrak{M} \subseteq \mathfrak{N}$. Then $\mathfrak{M}$ is existentially closed in $\mathfrak{N}$ if and only if there is an elementary extension $\mathfrak{M}^*$ of $\mathfrak{M}$ with $\mathfrak{M} \subseteq \mathfrak{N} \subseteq \mathfrak{M}^*$, up to the names of the elements of $\mathfrak{M}^*$ outside $M$.
:::

::: proof
Let $\mathfrak{N} \subseteq \mathfrak{M}^*$ and $\mathfrak{M} \preccurlyeq \mathfrak{M}^*$. A primitive formula $\varphi(a)$ with $a$ in $M$ that is true in $\mathfrak{N}$ is true in $\mathfrak{M}^*$, so it is true in $\mathfrak{M}$.

Conversely, let $\mathfrak{M}$ be existentially closed in $\mathfrak{N}$. *Step 1, the new symbols:* a constant for each element of $N$. *Step 2, the sentences:* $\Sigma = \operatorname{Diag}_{\mathrm{el}}(\mathfrak{M}) \cup \operatorname{Diag}(\mathfrak{N})$, where an element of $M$ has one name in both sets. *Step 3, a finite part:* the sentences from $\operatorname{Diag}(\mathfrak{N})$ in it have a conjunction $\psi(a, b)$ of literals, with a tuple $a$ in $M$ and a tuple $b$ of different elements of $N \setminus M$. *Step 4, a model of the finite part:* we have $\mathfrak{N} \models \exists y \, \psi(a, y)$, so $\mathfrak{M} \models \psi(a, b')$ for some tuple $b'$ in $M$. Let the constants of $b$ have the values $b'$. Then $\mathfrak{M}$ satisfies the finite part.

By compactness $\Sigma$ has a model. By @prop:mstr-diagram for $\mathfrak{N}$, we can take it as an extension $\mathfrak{M}^*$ of $\mathfrak{N}$ in which each constant names its own element. The elementary diagram of $\mathfrak{M}$ is true in it, so $\mathfrak{M} \preccurlyeq \mathfrak{M}^*$.
:::

## Robinson's test

::: theorem thm:qelm-robinson-test (Robinson's test)
For an $\mathcal{L}$-theory $T$ the following are equivalent.

1. $T$ is model complete.
2. If $\mathfrak{M} \subseteq \mathfrak{N}$ are models of $T$, then $\mathfrak{M}$ is existentially closed in $\mathfrak{N}$.
3. Each $\mathcal{L}$-formula $\varphi(x)$ is equivalent modulo $T$ to a universal formula $\psi(x)$.
4. Each $\mathcal{L}$-formula $\varphi(x)$ is equivalent modulo $T$ to an existential formula $\psi(x)$.
:::

::: proof
*From 1 to 3.* Let $\varphi(x)$ be a formula. If $\mathfrak{M} \subseteq \mathfrak{N}$ are models of $T$ and $\mathfrak{N} \models \varphi(a)$ with $a$ in $M$, then $\mathfrak{M} \models \varphi(a)$, since $\mathfrak{M} \preccurlyeq \mathfrak{N}$. By part 2 of @thm:cpct-los-tarski, $\varphi$ is equivalent modulo $T$ to a universal formula.

*Between 3 and 4.* The negation of a universal formula is equivalent to an existential one. So apply 3 or 4 to $\neg \varphi$.

*From 3 and 4 to 2.* A universal formula that is true in $\mathfrak{N}$ for a tuple in $M$ is true in $\mathfrak{M}$. By 3 this holds for all formulas, and so for the primitive ones.

*From 2 to 1.* Let $\mathfrak{M} \subseteq \mathfrak{N}$ be models of $T$. We build a chain
$$ \mathfrak{M} = \mathfrak{M}_0 \subseteq \mathfrak{N}_0 \subseteq \mathfrak{M}_1 \subseteq \mathfrak{N}_1 \subseteq \mathfrak{M}_2 \subseteq \cdots $$
with $\mathfrak{N}_0 = \mathfrak{N}$, $\mathfrak{M}_i \preccurlyeq \mathfrak{M}_{i + 1}$ and $\mathfrak{N}_i \preccurlyeq \mathfrak{N}_{i + 1}$ for all $i$. Then all members are models of $T$. Suppose that we have $\mathfrak{M}_i \subseteq \mathfrak{N}_i$. By 2, $\mathfrak{M}_i$ is existentially closed in $\mathfrak{N}_i$. So @lem:qelm-ec-sandwich gives $\mathfrak{M}_{i + 1}$ with $\mathfrak{N}_i \subseteq \mathfrak{M}_{i + 1}$ and $\mathfrak{M}_i \preccurlyeq \mathfrak{M}_{i + 1}$. Now $\mathfrak{N}_i \subseteq \mathfrak{M}_{i + 1}$ are models of $T$, and the same argument gives $\mathfrak{N}_{i + 1}$.

Let $\mathfrak{K}$ be the union of the chain. It is the union of the elementary chain of the $\mathfrak{M}_i$ and also of the elementary chain of the $\mathfrak{N}_i$. By @thm:mstr-elementary-chain, $\mathfrak{M} \preccurlyeq \mathfrak{K}$ and $\mathfrak{N} \preccurlyeq \mathfrak{K}$. Since $\mathfrak{M} \subseteq \mathfrak{N}$, we get $\mathfrak{M} \preccurlyeq \mathfrak{N}$ (@prop:lsk-elementary-chain).
:::

@fig:qelm-robinson shows the step from 2 to 1.

::: figure fig:qelm-robinson {fig=f8-qelm-robinson width=0.95}
The two chains in the proof. The zigzag of inclusions joins two rows. In each row a structure is an elementary substructure of the next one. Both rows have the same union $\mathfrak{K}$. The picture shows the first members of the infinite chains.
:::

Condition 2 speaks of primitive formulas only, and the zigzag carries it to all formulas. Compare the theorem with @thm:qelm-test. For elimination, two models must agree over each common substructure. For model completeness, they must agree over a common part that is itself a model.

## Definitions that are existential

Suppose that a theory eliminates quantifiers after we add some predicates. Can we drop them again? In general elimination is lost. Model completeness can stay.

::: proposition prop:qelm-drop-names (Dropping names)
Let $\mathcal{L}'$ be $\mathcal{L}$ with more predicates. Let $T$ be an $\mathcal{L}$-theory, and let $T'$ be $T$ with an axiom $\forall x \, (R(x) \leftrightarrow \rho_R(x))$ for each new predicate $R$, with an $\mathcal{L}$-formula $\rho_R$. Suppose that $\rho_R$ and $\neg \rho_R$ are both equivalent modulo $T$ to existential $\mathcal{L}$-formulas. If $T'$ is model complete, then $T$ is model complete.
:::

::: proof
Let $\mathfrak{M} \subseteq \mathfrak{N}$ be models of $T$, and let $a$ be a tuple in $M$. Existential formulas pass from $\mathfrak{M}$ to $\mathfrak{N}$. So $\mathfrak{M} \models \rho_R(a)$ implies $\mathfrak{N} \models \rho_R(a)$, and the same holds for $\neg \rho_R$. Hence the expansions of $\mathfrak{M}$ and $\mathfrak{N}$ to models of $T'$ are again a substructure and a structure. Since $T'$ is model complete, the inclusion is elementary for $\mathcal{L}'$, and so for $\mathcal{L}$.
:::

::: example ex:qelm-real-field (The real field without the order)
In the field $\mathbb{R}$ the relation $x \leq y$ is equivalent to $\exists z \, (y = x + z^2)$, and its negation to $\exists z \, (z \neq 0 \wedge x = y + z^2)$. Both formulas are existential. Chapter 6 proves that the theory of the ordered field $\mathbb{R}$ eliminates quantifiers. If we take this from there, then the theory of the field $\mathbb{R}$ is model complete by the proposition. It does not eliminate quantifiers, as Section 4.1 showed with the half line. An example with a proof in this chapter is @ex:qelm-integers-without-names.
:::

::: check chk:qelm-model-complete

1. Is the theory of the order $([0, 1], <)$ model complete? Look at $[0, 1] \subseteq [0, 2]$.
2. Let $T$ be model complete and $\mathfrak{M}$ a model of $T$. Show that $\mathfrak{M}$ is existentially closed in each model of $T$ that contains it.
3. Is the group $\mathbb{Z}$ existentially closed in the group $\mathbb{Q}$?
:::
