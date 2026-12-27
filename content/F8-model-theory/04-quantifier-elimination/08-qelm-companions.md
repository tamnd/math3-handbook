---
title: The best theory above a theory
---

The existentially closed linear orders are the models of $\operatorname{DLO}$. So the property "all possible solutions exist" can be written with first-order axioms in this case. When is this possible, and what do we gain?

## Companions

::: definition def:qelm-model-companion (Model companion)
Let $T$ be an $\mathcal{L}$-theory. A **model companion** of $T$ is a model complete $\mathcal{L}$-theory $T^*$ such that each model of $T$ is a substructure of a model of $T^*$, and each model of $T^*$ is a substructure of a model of $T$.
:::

By @thm:cpct-universal-part the condition on substructures says that $T$ and $T^*$ have the same universal consequences, $T_\forall = T^*_\forall$. So the companion adds no new universal statement. It adds solutions.

::: example ex:qelm-companions (Three companions)
1. $T_\infty$ is a model companion of the empty theory in the language without symbols. Each set lies in an infinite set.
2. $\operatorname{DLO}$ is a model companion of the theory of linear orders. A linear order $L$ lies in the dense order $L \times \mathbb{Q}$, and $\operatorname{DLO}$ is model complete.
3. $T_K$ is a model companion of the theory of all vector spaces over $K$.

Chapter 5 shows that the theory of algebraically closed fields is the companion of the theory of fields. Chapter 6 shows the same for real closed fields and ordered fields.
:::

::: theorem thm:qelm-companion (Existence and uniqueness of the companion)
Let $T$ be an $\mathcal{L}$-theory.

1. Two model companions of $T$ have the same models.
2. Let $T$ be inductive. If $T^*$ is a model companion of $T$, then the models of $T^*$ are exactly the existentially closed models of $T$.
3. Let $T$ be inductive. If a set $T^*$ of $\mathcal{L}$-sentences has the existentially closed models of $T$ as its models, then $T^*$ is a model companion of $T$.
:::

::: proof
We prove part 2 first. It uses the following fact.

(∗) *Let $\mathfrak{M} \subseteq \mathfrak{N}$, let $\mathfrak{M}$ be existentially closed in $\mathfrak{N}$, and let $\sigma$ be a $\forall\exists$-sentence that is true in $\mathfrak{N}$. Then $\sigma$ is true in $\mathfrak{M}$.* Indeed, let $\sigma$ be $\forall x \, \exists y \, \theta(x, y)$, and let $a$ be a tuple in $M$. The existential formula $\exists y \, \theta(a, y)$ is true in $\mathfrak{N}$, so it is true in $\mathfrak{M}$.

*Part 2, models of $T^*$ are existentially closed models of $T$.* Let $\mathfrak{M} \models T^*$. We first take any model $\mathfrak{N} \supseteq \mathfrak{M}$ of $T$ and show that $\mathfrak{M}$ is existentially closed in $\mathfrak{N}$. There is a model $\mathfrak{M}' \supseteq \mathfrak{N}$ of $T^*$. Since $T^*$ is model complete, $\mathfrak{M} \preccurlyeq \mathfrak{M}'$. So $\mathfrak{M}$ is existentially closed in $\mathfrak{N}$ by @lem:qelm-ec-sandwich. Now $T$ has $\forall\exists$-axioms, and there is at least one model $\mathfrak{N} \supseteq \mathfrak{M}$ of $T$. By (∗) the axioms are true in $\mathfrak{M}$. So $\mathfrak{M}$ is a model of $T$, and it is existentially closed.

*Part 2, the converse.* Let $\mathfrak{M}$ be an existentially closed model of $T$. There is a model $\mathfrak{M}' \supseteq \mathfrak{M}$ of $T^*$. By the first half $\mathfrak{M}'$ is a model of $T$, so $\mathfrak{M}$ is existentially closed in $\mathfrak{M}'$. The theory $T^*$ is inductive, because it is model complete: a chain of its models is an elementary chain, so its union is a model, and @thm:cpct-chang-los-suszko applies (@exr:qelm-inductive). By (∗) the $\forall\exists$-axioms of $T^*$ are true in $\mathfrak{M}$.

*Part 1.* Let $T^*$ be a model companion of $T$. The models of $T_\forall$ are the substructures of models of $T$, and these are the substructures of models of $T^*$. So $T^*$ is also a model companion of $T_\forall$. The theory $T_\forall$ is universal, so it is inductive. By part 2 the models of $T^*$ are the existentially closed models of $T_\forall$. This class depends on $T$ only.

*Part 3.* Let $\mathfrak{M} \subseteq \mathfrak{N}$ be models of $T^*$. Both are models of $T$, and $\mathfrak{M}$ is an existentially closed model of $T$. So $\mathfrak{M}$ is existentially closed in $\mathfrak{N}$, and $T^*$ is model complete by @thm:qelm-robinson-test. Each model of $T^*$ is a model of $T$. Each model of $T$ lies in a model of $T^*$ by @thm:qelm-existentially-closed.
:::

So for an inductive theory the companion exists if and only if the class of its existentially closed models has first-order axioms. The model companion need not be complete. The one of fields is not, since the characteristic is free.

## Groups have none

For fields it is easy to say when a system of equations can be solved in a larger field: it must not lead to $1 = 0$. For groups this kind of condition can need infinitely many formulas, and then no companion exists.

::: theorem thm:qelm-groups (No companion for groups)
The theory of groups in the language $\{\cdot, {}^{-1}, 1\}$ has no model companion.
:::

::: proof
Let $\chi(x, y)$ be the formula $\forall z \, (zx = xz \to zy = yz)$. It says that $y$ commutes with everything that commutes with $x$. We use two facts from @exr:qelm-groups, and its solution proves them.

1. An existentially closed group $G$ has an elementary extension $G'$ with elements $a \neq 1$ and $c$ such that $\chi(a, c)$ is true and $c$ is not a power of $a$.
2. If $c$ is not a power of $a \neq 1$ in a group $G'$, then $G'$ is a subgroup of a group $H$ with an element $t$ that commutes with $a$ and not with $c$.

Suppose that $T^*$ is a model companion. The theory of groups is inductive, so it has an existentially closed model $G$ by @thm:qelm-existentially-closed, and $G$ is a model of $T^*$ by @thm:qelm-companion. Take $G' \succcurlyeq G$ with $a$ and $c$ from fact 1. Then $G'$ is a model of $T^*$, because it satisfies the same sentences as $G$. Take $H \supseteq G'$ from fact 2, and a model $K \supseteq H$ of $T^*$. Since $T^*$ is model complete, $G' \preccurlyeq K$, so $\chi(a, c)$ is true in $K$. But $t \in K$ commutes with $a$ and not with $c$, a contradiction.
:::

The first fact is the reason for the failure. In an existentially closed group with $a \neq 1$, the formula $\chi(a, c)$ is true if and only if $c$ is a power of $a$, by the second fact. "Power of $a$" speaks of infinitely many exponents, and compactness adds an element that is no power. Eklof and Sabbagh studied this question for groups and for modules over a ring [@eklofsabbagh1971].

::: check chk:qelm-companions

1. Find the model companion of the theory of linear orders with a first element, in the language $\{<, c\}$ with a constant $c$ for this element.
2. Let $T$ be model complete. What is its model companion?
3. Is $T_\infty$ a model companion of the theory of sets with at most $5$ elements?
:::
