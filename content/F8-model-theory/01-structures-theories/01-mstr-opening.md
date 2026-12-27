---
title: What a formula can see
---

A formula says something about the elements of a structure. If we move the elements to another structure, the formula can change its truth. This section shows with orders of numbers when that happens and when it does not.

## Letters

We follow F2 with a few changes. A *structure* is $\mathfrak{M}$ or $\mathfrak{N}$, and its universe is $M$ or $N$. A universe is never empty. $\mathcal{L}$ is a first-order language, with equality, and $T$ is a set of sentences of $\mathcal{L}$. We call $T$ a theory, also when it does not contain all its consequences. The letters $a$, $b$, $c$ stand for elements or for finite tuples of elements, without a bar, and $x$, $y$, $z$ for variables or finite tuples of variables. For a tuple $a$ in $M$ we write $\mathfrak{M} \models \varphi(a)$ if $\varphi(x)$ is true in $\mathfrak{M}$ when $x$ takes the value $a$. F2 writes $\varphi[a]$ for this. The set of all tuples $a$ in $M$ with $\mathfrak{M} \models \varphi(a)$ is $\varphi(\mathfrak{M})$.

Recall that $\mathfrak{M} \equiv \mathfrak{N}$ means that the same sentences are true in both structures (@def:lsk-elementary-equivalence). For a substructure, $\mathfrak{M} \preccurlyeq \mathfrak{N}$ means more: for each formula $\varphi(x)$ and each tuple $a$ in $M$,
$$ \mathfrak{M} \models \varphi(a) \iff \mathfrak{N} \models \varphi(a) . $$
Then $\mathfrak{M}$ is an elementary substructure of $\mathfrak{N}$, and $\mathfrak{N}$ is an elementary extension of $\mathfrak{M}$ (@def:lsk-elementary-substructure). An elementary embedding is a map $f \colon M \to N$ with $\mathfrak{M} \models \varphi(a)$ if and only if $\mathfrak{N} \models \varphi(f(a))$, for all $\varphi$ and $a$ (@def:lsk-elementary-embedding). A tuple is mapped entry by entry.

## Two orders of integers

::: example ex:mstr-even-integers (The even integers in the integers)
Let $2\mathbb{Z}$ be the set of even integers. The map $x \mapsto x / 2$ is an isomorphism from $(2\mathbb{Z}, <)$ to $(\mathbb{Z}, <)$. An isomorphism keeps the truth of each formula (@thm:fol-isomorphism-invariance), so $(2\mathbb{Z}, <) \equiv (\mathbb{Z}, <)$. Take the formula
$$ \nu(x, y) = \bigl( x < y \wedge \neg \exists z \, (x < z \wedge z < y) \bigr) , $$
which says that $y$ is the next point after $x$. Then
$$ (2\mathbb{Z}, <) \models \nu(0, 2) \qquad \text{and} \qquad (\mathbb{Z}, <) \models \neg \nu(0, 2) , $$
because $1$ lies between $0$ and $2$ in $\mathbb{Z}$. So $(2\mathbb{Z}, <)$ is a substructure of $(\mathbb{Z}, <)$, and it is isomorphic to it, but it is not an elementary substructure.
:::

There is no contradiction. The isomorphism sends the pair $(0, 2)$ to the pair $(0, 1)$, and the two pairs satisfy the same formulas. "Elementary" compares the pair $(0, 2)$ in the small structure with the *same* pair $(0, 2)$ in the large one.

::: pitfall pit:mstr-same-theory (Equivalent is not elementary)
From $\mathfrak{M} \subseteq \mathfrak{N}$ and $\mathfrak{M} \equiv \mathfrak{N}$ it does not follow that $\mathfrak{M} \preccurlyeq \mathfrak{N}$, and an isomorphism between $\mathfrak{M}$ and $\mathfrak{N}$ does not help. To disprove $\mathfrak{M} \preccurlyeq \mathfrak{N}$, look for a formula with parameters in $M$ and a quantifier that finds its witness only outside $M$.
:::

## Rational and real numbers

The next pair behaves in the other way. The theory $\operatorname{DLO}$ of dense linear orders without endpoints is complete (@prop:dfn-dlo-complete), and $(\mathbb{Q}, <)$ and $(\mathbb{R}, <)$ are models of it. So they satisfy the same sentences. Even more is true: $(\mathbb{Q}, <) \preccurlyeq (\mathbb{R}, <)$, by @ex:lsk-q-in-r. Whatever a formula says about finitely many rational numbers in the order of the rational numbers, it also says in the order of the real numbers.

But the two orders are different. $\mathbb{Q}$ is countable and $\mathbb{R}$ is not. In $\mathbb{R}$ each nonempty set with an upper bound has a least upper bound, and in $\mathbb{Q}$ this is false. Since the two orders are equivalent, no sentence can say that the universe is countable, and no sentence can say that least upper bounds exist.

Vector spaces show the same effect. Let $K$ be a field, and let $\mathcal{L}_K$ be the language with $+$, $0$ and one unary function symbol for each scalar $\lambda \in K$, for the map $v \mapsto \lambda v$. A vector space over $K$ is a structure for $\mathcal{L}_K$. For $K = \mathbb{Q}$, all vector spaces different from $0$ have the same theory, as Section 1.7 proves. So a sentence cannot see the dimension.

## Three questions

These examples lead to the questions of the volume. Let $T$ be a complete theory, for example the set of all sentences that are true in one structure $\mathfrak{M}$. We write $\operatorname{Th}(\mathfrak{M})$ for this set.

1. How many models of each size does $T$ have, if isomorphic models count as one? Sections 1.6 and 1.7 begin with this question, and Chapter 11 has the main theorem.
2. Which sets can a formula define in a model of $T$? Sections 1.8 and 1.9 begin with this, and Chapters 4 to 6 answer it for the theories of algebra.
3. Which elements can be added to a model without a change of truth? Section 1.4 shows how to add them, and Chapter 7 describes them.

In all three questions the size of the language matters. We write $\lvert \mathcal{L} \rvert$ for the number of formulas of $\mathcal{L}$. It is the larger one of $\aleph_0$ and the number of symbols of $\mathcal{L}$ besides the logical ones, so it is always infinite. "Countable" means finite or of size $\aleph_0$. The letters $\kappa$, $\lambda$, $\mu$ stand for infinite cardinals, except where $\lambda$ is a scalar. The axiom of choice is used without mention in the arithmetic of cardinals, as in F3.

::: check chk:mstr-opening
1. Which formula shows that $(3\mathbb{Z}, <)$ is not an elementary substructure of $(\mathbb{Z}, <)$?
2. Is $(\mathbb{Q} \setminus \{0\}, <)$ an elementary substructure of $(\mathbb{Q}, <)$? Use that $\operatorname{DLO}$ has quantifier elimination (@thm:dfn-dlo-qe).
3. Can a sentence of the language $\{<\}$ be true in $(\mathbb{Q}, <)$ and false in $(\mathbb{R}, <)$?
:::
