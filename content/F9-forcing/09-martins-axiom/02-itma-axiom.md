---
title: Martin's axiom
---

The lemma of Rasiowa and Sikorski is about every poset and countably many dense sets. If we ask for more dense sets, we have to pay with a condition on the posets. Two small examples show this.

- Let $\mathbb{P} = \operatorname{Fn}(\omega, \omega_1)$. For $\alpha < \omega_1$ let $D_\alpha$ be the set of the conditions that have $\alpha$ as a value. For $n \in \omega$ let $E_n$ be the set of the conditions that are defined at $n$. A filter that meets all these $\aleph_1$ dense sets gives a function from $\omega$ onto $\omega_1$. There is no such function.
- Let $\mathbb{P} = \operatorname{Fn}(\omega, 2)$, a countable poset. A filter that meets *all* dense sets of $\mathbb{P}$ gives a function $g: \omega \to 2$ that is different from each function $f: \omega \to 2$, and so from $g$. There is no such filter.

In the first example the poset has an uncountable antichain. In the second one the dense sets are too many. The axiom avoids both.

## The statement

In Sections 9.2 to 9.4 there is no model $M$ and no generic filter over a model. We work in ZFC, and we add a hypothesis when we need it.

::: definition def:itma-ma (Martin's axiom)
Let $\kappa$ be an infinite cardinal. $\mathrm{MA}(\kappa)$ is the statement:

> Let $\mathbb{P}$ be a forcing poset with the countable chain condition, and let $\mathcal{D}$ be a set of at most $\kappa$ dense subsets of $\mathbb{P}$. Then there is a filter $G$ on $\mathbb{P}$ with $G \cap D \ne \emptyset$ for each $D \in \mathcal{D}$.

**Martin's axiom**, $\mathrm{MA}$, is the statement that $\mathrm{MA}(\kappa)$ is true for each infinite cardinal $\kappa < 2^{\aleph_0}$.
:::

Recall that such a filter is called $\mathcal{D}$-generic (@def:fpos-generic). In analysis one asks for a point in many dense open sets. The two questions are related, and Chapter 4 compares them for countably many sets.

::: proposition prop:itma-bounds (The range of the axiom)
1. $\mathrm{MA}(\aleph_0)$ is true, even for posets without the ccc.
2. If $\kappa < \lambda$ are infinite cardinals, then $\mathrm{MA}(\lambda)$ implies $\mathrm{MA}(\kappa)$.
3. $\mathrm{MA}(2^{\aleph_0})$ is false. So $\mathrm{MA}(\kappa)$ implies $\kappa < 2^{\aleph_0}$.
4. CH implies $\mathrm{MA}$.
:::

::: proof
*Part 1* is @lem:fpos-rasiowa-sikorski.

*Part 2.* A set of at most $\kappa$ dense sets has at most $\lambda$ elements.

*Part 3.* Let $\mathbb{P} = \operatorname{Fn}(\omega, 2)$. It is countable, so each antichain in it is countable. For $n \in \omega$ let $E_n = \{p : n \in \operatorname{dom}(p)\}$. For $f: \omega \to 2$ let
$$ D_f = \{p : p(n) \ne f(n) \text{ for some } n \in \operatorname{dom}(p)\} . $$
These sets are dense: a finite function can be extended at a place where it is not defined, with any value that we want. There are $\aleph_0 + 2^{\aleph_0} = 2^{\aleph_0}$ of them. Suppose that a filter $G$ meets them all. Any two elements of $G$ have a common extension, so $g = \bigcup G$ is a function. It is defined on all of $\omega$ since $G$ meets each $E_n$. Since $G$ meets $D_f$, we have $g \ne f$. This holds for each $f: \omega \to 2$, also for $f = g$. This is a contradiction. If $\kappa \ge 2^{\aleph_0}$, then $\mathrm{MA}(\kappa)$ is false by part 2.

*Part 4.* If $2^{\aleph_0} = \aleph_1$, then $\aleph_0$ is the only infinite cardinal below $2^{\aleph_0}$. So MA is part 1.
:::

So MA by itself is weak: it is true in $\mathbf{L}$. The axiom that says something new is the pair "MA and not CH". It implies $\mathrm{MA}(\aleph_1)$, and most of the consequences below use only $\mathrm{MA}(\aleph_1)$. Conversely $\mathrm{MA}(\aleph_1)$ gives $2^{\aleph_0} > \aleph_1$ by part 3.

::: example ex:itma-atoms (A poset where nothing happens)
Let $\mathbb{P}$ have an *atom*: a condition $a$ whose extensions are pairwise compatible. Then $G = \{p : p \text{ is compatible with } a\}$ meets every dense set, since each dense set contains an extension of $a$. It is a filter. Let $p, q \in G$, let $p' \le p, a$ and $q' \le q, a$. Then $p'$ and $q'$ are compatible, and a common extension $r$ is below $p$ and $q$, and it is in $G$. So for such posets all of MA is true without an axiom. The axiom speaks about atomless posets, or about the atomless part of a poset.
:::

## Small posets are enough

A poset with the ccc can have any size. But only $\kappa$ dense sets matter, and a dense set asks only for one extension of each condition. So a part of the poset of size $\kappa$ contains all that we need. This will be important in Section 9.7: there are too many posets to treat them all, but not too many of size less than $2^{\aleph_0}$.

::: lemma lem:itma-small (Small posets are enough)
Let $\kappa$ be an infinite cardinal. Suppose that the statement in @def:itma-ma is true for all posets $\mathbb{P}$ with the ccc and $|\mathbb{P}| \le \kappa$. Then $\mathrm{MA}(\kappa)$ is true.
:::

::: proof
Let $\mathbb{P}$ have the ccc, and let $\mathcal{D}$ be a set of at most $\kappa$ dense subsets of $\mathbb{P}$. For each $D \in \mathcal{D}$ choose a function $e_D: \mathbb{P} \to D$ with $e_D(p) \le p$. Choose also a function $c: \mathbb{P} \times \mathbb{P} \to \mathbb{P}$ such that $c(p, q)$ is a common extension of $p$ and $q$ if they are compatible, and $c(p, q) = \mathbb{1}$ if not.

*Step 1: a small closed part.* Let $Q_0 = \{\mathbb{1}\}$. If $Q_n$ is given, let $Q_{n + 1}$ consist of $Q_n$, all $e_D(p)$ and all $c(p, q)$ with $D \in \mathcal{D}$ and $p, q \in Q_n$. By induction $|Q_n| \le \kappa$, since $\kappa \cdot \kappa = \kappa$. Let $\mathbb{Q} = \bigcup_n Q_n$, with the order of $\mathbb{P}$. Then $|\mathbb{Q}| \le \kappa$, and $\mathbb{Q}$ is closed under $c$ and all $e_D$.

*Step 2: $\mathbb{Q}$ has the ccc.* Let $p, q \in \mathbb{Q}$ be compatible in $\mathbb{P}$. Then $c(p, q) \in \mathbb{Q}$ is a common extension, so they are compatible in $\mathbb{Q}$. Hence an antichain in $\mathbb{Q}$ is an antichain in $\mathbb{P}$, and it is countable.

*Step 3: the filter.* For $D \in \mathcal{D}$ the set $D \cap \mathbb{Q}$ is dense in $\mathbb{Q}$, since $e_D(p) \in D \cap \mathbb{Q}$ for each $p \in \mathbb{Q}$. By hypothesis there is a filter $H$ on $\mathbb{Q}$ that meets each $D \cap \mathbb{Q}$. Let
$$ G = \{p \in \mathbb{P} : q \le p \text{ for some } q \in H\} . $$
It is closed upwards. If $p, p' \in G$ with $q \le p$ and $q' \le p'$ in $H$, then $H$ contains a common extension of $q$ and $q'$, and it is below $p$ and $p'$. So $G$ is a filter on $\mathbb{P}$, and $H \subseteq G$ gives $G \cap D \ne \emptyset$ for each $D \in \mathcal{D}$.
:::

Step 2 needs the function $c$. Without it, two conditions of $\mathbb{Q}$ can have all their common extensions outside $\mathbb{Q}$. Then $\mathbb{Q}$ could have a large antichain that is not an antichain in $\mathbb{P}$.

::: remark rem:itma-form (How the axiom is used)
Every proof with MA has the same form.

1. We want an object: an open set, a set of natural numbers, a branch of a tree.
2. A condition gives a finite or small part of the object, and it can also contain a promise about the rest.
3. We prove that the poset has the ccc. Here is the work.
4. For each demand on the object we find a dense set. There are less than $2^{\aleph_0}$ demands.
5. The filter gives the object.
:::

The third step has a pattern too. If the finite parts come from a countable set and two conditions with the same finite part are compatible, then the poset has the ccc. For among uncountably many conditions two have the same finite part. The promises can then be as large as we like. Two of the posets in the next sections are of this kind.

::: pitfall
MA is not a statement about generic filters over a model. The filter $G$ is a set in the universe in which we work. It meets the given $\kappa$ dense sets, and by part 3 of @prop:itma-bounds it cannot meet all dense sets if $\mathbb{P} = \operatorname{Fn}(\omega, 2)$.
:::

::: check chk:itma-axiom
1. Where does the proof of $\neg \mathrm{MA}(2^{\aleph_0})$ use that $G$ is a filter?
2. Assume $\mathrm{MA}(\aleph_5)$. What can you say about $2^{\aleph_0}$?
3. In the proof of @lem:itma-small let $\mathbb{P}$ be countable. What can you say about $\mathbb{Q}$?
4. A poset consists of $\mathbb{1}$ and uncountably many pairwise incompatible conditions below it. Is there a filter that meets all dense sets?
:::
