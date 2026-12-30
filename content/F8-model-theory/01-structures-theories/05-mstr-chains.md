---
title: Chains
---

Many structures are built step by step, and the last step is a union. This section shows that a union keeps the truth of all formulas if each step is elementary. An example shows what happens if the steps are only isomorphic to each other.

## The union of a chain

Let $(I, <)$ be a nonempty linear order. A *chain* of $\mathcal{L}$-structures is a family $(\mathfrak{M}_i)_{i \in I}$ with $\mathfrak{M}_i \subseteq \mathfrak{M}_j$ for $i < j$. It is an **elementary chain** if $\mathfrak{M}_i \preccurlyeq \mathfrak{M}_j$ for $i < j$. The most common index sets are $\mathbb{N}$ and the ordinals, but the theorem below needs no well-order.

The *union* $\mathfrak{M} = \bigcup_{i \in I} \mathfrak{M}_i$ of a chain has the universe $M = \bigcup_{i \in I} M_i$. A finite tuple $a$ in $M$ lies in one $M_i$, because its entries lie in finitely many members of the chain and one of these members is the largest. The value $f(a)$ and the truth of $R(a)$ in $\mathfrak{M}$ are the ones in $\mathfrak{M}_i$. They do not depend on $i$, since of two members one is a substructure of the other. A constant has the same value in all members. So $\mathfrak{M}$ is an $\mathcal{L}$-structure, and $\mathfrak{M}_i \subseteq \mathfrak{M}$ for each $i$.

::: theorem thm:mstr-elementary-chain (Union of an elementary chain)
Let $\mathfrak{M}$ be the union of an elementary chain $(\mathfrak{M}_i)_{i \in I}$.

1. $\mathfrak{M}_i \preccurlyeq \mathfrak{M}$ for each $i \in I$.
2. If $\mathfrak{N}$ is a structure with $\mathfrak{M}_i \preccurlyeq \mathfrak{N}$ for each $i \in I$, then $\mathfrak{M} \preccurlyeq \mathfrak{N}$.
:::

::: lean thm:mstr-elementary-chain
:::

A natural attempt fixes $i$ and uses induction on the formula. It fails at a quantifier: the witness in $M$ can lie outside $M_i$, and then the hypothesis about $\mathfrak{M}_i$ says nothing. So the induction treats all members at the same time.

::: proof
1. We show by induction on $\varphi(x)$: for all $i \in I$ and all tuples $a$ in $M_i$, $\mathfrak{M}_i \models \varphi(a)$ if and only if $\mathfrak{M} \models \varphi(a)$. For a formula without quantifiers this is @prop:fol-substructure-qf, since $\mathfrak{M}_i \subseteq \mathfrak{M}$. The steps for the connectives follow from the definition of truth. A universal quantifier is written as $\neg \exists \neg$. So let $\varphi(x)$ be $\exists y \, \psi(x, y)$, and suppose that the claim holds for $\psi$, for all members of the chain.

   Let $\mathfrak{M}_i \models \exists y \, \psi(a, y)$. Then $\mathfrak{M}_i \models \psi(a, b)$ for some $b \in M_i$, so $\mathfrak{M} \models \psi(a, b)$ by the hypothesis for $\mathfrak{M}_i$. Conversely, let $\mathfrak{M} \models \psi(a, b)$ with $b \in M$. Choose $j \geq i$ with $b \in M_j$. By the hypothesis for $\mathfrak{M}_j$, we get $\mathfrak{M}_j \models \psi(a, b)$, so $\mathfrak{M}_j \models \exists y \, \psi(a, y)$. The chain is elementary, so $\mathfrak{M}_i \models \exists y \, \psi(a, y)$.

2. Let $a$ be a tuple in $M$, and choose $i$ such that $a$ lies in $M_i$. By part 1 and by the assumption on $\mathfrak{N}$, the formula $\varphi(a)$ has the same truth value in $\mathfrak{M}$, in $\mathfrak{M}_i$ and in $\mathfrak{N}$.
:::

The proof uses the linear order only to find one member that contains finitely many given elements. So the theorem holds for each nonempty family of structures in which two members always lie in a third one, as elementary substructures. @exr:mstr-lean-chain treats such a family inside one structure in Lean.

## Steps that are cut in half

::: example ex:mstr-halved-steps (The orders with steps of length $2^{-n}$)
For $n \geq 0$ let $2^{-n}\mathbb{Z}$ be the set of the numbers $k / 2^n$ with $k \in \mathbb{Z}$, and let $\mathfrak{M}_n = (2^{-n}\mathbb{Z}, <)$. Then $\mathfrak{M}_0 \subseteq \mathfrak{M}_1 \subseteq \mathfrak{M}_2 \subseteq \cdots$, and @fig:mstr-chain shows a part of the first members. The map $x \mapsto 2^n x$ is an isomorphism from $\mathfrak{M}_n$ to $(\mathbb{Z}, <)$. So all members are isomorphic to each other, and they satisfy the same sentences.

No step is elementary. The points $0$ and $2^{-n}$ are neighbors in $\mathfrak{M}_n$, so $\mathfrak{M}_n \models \nu(0, 2^{-n})$ with the formula $\nu$ of @ex:mstr-even-integers. In $\mathfrak{M}_{n + 1}$ the point $2^{-n-1}$ lies between them.

The union $\mathfrak{M}$ is the order of the *dyadic* rational numbers, the fractions with a power of 2 as denominator. It is dense, because $(p + q)/2$ is dyadic if $p$ and $q$ are. It has no endpoints, and it is countable. So by Cantor's theorem (@thm:dfn-cantor) it is isomorphic to $(\mathbb{Q}, <)$. The sentence $\exists x \, \exists y \, \nu(x, y)$ is true in each member and false in the union.
:::

::: figure fig:mstr-chain {fig=f8-mstr-chain width=0.95}
The points of $\mathbb{Z}$, $\frac{1}{2}\mathbb{Z}$, $\frac{1}{4}\mathbb{Z}$ and $\frac{1}{8}\mathbb{Z}$ between 0 and 2, and below them the union of all $2^{-n}\mathbb{Z}$. In each of the four rows each point has a next point. In the union no point has a next one, and the lowest row can only suggest this.
:::

So "elementary" cannot be replaced by "isomorphic to each other" in the theorem. The two orders of @fig:mstr-opening are the first step of this chain with the scale doubled: $2\mathbb{Z} \subseteq \mathbb{Z}$ becomes $\mathbb{Z} \subseteq \frac{1}{2}\mathbb{Z}$ if we divide by 2.

The union of a chain that is not elementary still keeps some sentences. For example, the union of a chain of dense orders is dense, and the union of a chain of groups is a group (@exr:mstr-union-groups). Chapter 2 finds the exact form of the sentences that are always kept.

::: check chk:mstr-chains
1. Let $I$ have a largest element $m$. What is the union of the chain $(\mathfrak{M}_i)_{i \in I}$?
2. Is the chain $(\mathbb{Q}, <) \subseteq (\mathbb{Q} \cup \{\sqrt{2}\}, <) \subseteq (\mathbb{R}, <)$ elementary?
3. Why does the theorem not say that $\mathfrak{M}$ has the same size as the members?
:::
