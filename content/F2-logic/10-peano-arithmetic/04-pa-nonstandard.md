---
title: Nonstandard models
---

Chapter 8 built a model of $\operatorname{Th}(\mathfrak{N})$ that is not isomorphic to $\mathfrak{N}$. This section finds the order of each countable model of this kind, using only the axioms of $\mathsf{PA}$.

## Standard and nonstandard elements

::: definition def:pa-standard-element (Standard element)
Let $\mathfrak{M}$ be a model of $\mathsf{PA}$. An element of $M$ is *standard* when it is the value $\bar{n}^{\mathfrak{M}}$ of a numeral, and *nonstandard* otherwise. The set of standard elements is the *standard part* of $\mathfrak{M}$. The model is *nonstandard* when it has a nonstandard element.
:::

::: lean def:pa-standard-element
:::

::: proposition prop:pa-standard-initial (The standard part is an initial segment)
Let $\mathfrak{M} \models \mathsf{PA}$.

1. The map $n \mapsto \bar{n}^{\mathfrak{M}}$ is injective and keeps $0$, $S$, $+$, $\cdot$ and $<$.
2. If $b < \bar{n}^{\mathfrak{M}}$, then $b$ is standard. Each nonstandard element lies above each standard element.
3. $\mathfrak{M} \cong \mathfrak{N}$ if and only if $\mathfrak{M}$ is not nonstandard.
:::

::: proof
Part 1 is @prop:pa-numerals. In part 2, $b$ is one of the values of $\bar{0}, \dots, \overline{n - 1}$, by part 3 of @prop:pa-numerals. If $c$ is nonstandard and $n \in \mathbb{N}$, then $c \neq \bar{n}^{\mathfrak{M}}$, and $c < \bar{n}^{\mathfrak{M}}$ would make $c$ standard. So $\bar{n}^{\mathfrak{M}} < c$ by part 2 of @prop:pa-order. For part 3: if each element is standard, the map of part 1 is onto, so it is an isomorphism. If $h \colon \mathfrak{N} \to \mathfrak{M}$ is an isomorphism, then $h(n) = \bar{n}^{\mathfrak{M}}$ by induction on $n$, so each element is standard.
:::

So a model of $\mathsf{PA}$ starts with a copy of $\mathbb{N}$, and its nonstandard elements, if any, lie above this copy. They exist by compactness.

::: theorem thm:pa-nonstandard-exists (Nonstandard models exist)
Let $T$ be a set of sentences of $\mathcal{L}_A$ that are true in $\mathfrak{N}$, for instance $\mathsf{PA}$ or $\operatorname{Th}(\mathfrak{N})$. Then $T$ has a countable nonstandard model.
:::

::: proof
This is the proof of @prop:lsk-nonstandard-n with $T$ in place of $\operatorname{Th}(\mathfrak{N})$. Add a constant $c$, and let $T' = T \cup \{ \bar{n} < c : n \in \mathbb{N} \}$. A finite part of $T'$ mentions $\bar{n} < c$ only for $n \leq m$, and $\mathfrak{N}$ with $c = m + 1$ is a model of it. By @thm:lsk-compactness and @cor:henk-countable-model, $T'$ has a countable model. In it, $c$ lies above each standard element, so it is nonstandard.
:::

::: lean thm:pa-nonstandard-exists
:::

## Blocks

Fix a nonstandard model $\mathfrak{M}$ of $\mathsf{PA}$. A nonstandard element $c$ is above $\bar{n}$, so by Q8 and @prop:pa-add-commutative, $c = d + \bar{n}$ for an element $d$, which is unique by cancellation. We write $c - \bar{n}$ for $d$. Write $a \sim b$ when $b = a + \bar{n}$ or $a = b + \bar{n}$ for some $n \in \mathbb{N}$: the two elements are a finite distance apart. The classes of $\sim$ are the *blocks* of $\mathfrak{M}$.

::: lemma lem:pa-blocks (Blocks)
Let $\mathfrak{M}$ be a nonstandard model of $\mathsf{PA}$.

1. $\sim$ is an equivalence relation, and the standard part is one of its classes.
2. Let $c$ be nonstandard. The map $k \mapsto c + \bar{k}$ for $k \geq 0$ and $k \mapsto c - \overline{(-k)}$ for $k < 0$ is an isomorphism of orders from $(\mathbb{Z}, <)$ onto the block of $c$.
3. If $a < b$ and $a \not\sim b$, then $a' < b'$ for each $a' \sim a$ and each $b' \sim b$.
:::

::: proof
1. $a = a + \bar{0}$, the definition is symmetric, and $(a + \bar{m}) + \bar{n} = a + \overline{m + n}$ by associativity and @prop:pa-numerals. The standard elements are $0 + \bar{n}$.
2. The map keeps the order by part 5 of @prop:pa-order. Each $b \sim c$ is $c + \bar{n}$ or $c - \bar{n}$, so the map is onto. No element lies strictly between $c + \bar{k}$ and $c + \overline{k + 1} = S(c + \bar{k})$, by part 3 of @prop:pa-order.
3. First, $a + \bar{n} < b$ for each $n$. Otherwise $a < b \leq a + \bar{n}$, so $b = a + S(z)$ with $S(z) \leq \bar{n}$. Then $S(z)$ is standard by @prop:pa-standard-initial, and $a \sim b$. Now $a' \leq a + \bar{m}$ and $b' \geq b - \bar{n}$ for some $m$ and $n$, where $b$ is nonstandard because it lies above $a$ in another block. If $b - \bar{n} \leq a + \bar{m}$, then $b \leq a + \overline{m + n}$, which was excluded. So $a' \leq a + \bar{m} < b - \bar{n} \leq b'$.
:::

By part 3 the blocks are ordered: one block lies below another when all its elements do. The standard part is the least block. @fig:pa-z-blocks shows a nonstandard element and two blocks around it.

::: figure fig:pa-z-blocks {fig=f2-pa-z-blocks width=0.95}
Three blocks of a nonstandard model. The block of $c$ contains $\dots, c - 1, c, c + 1, \dots$, a copy of $\mathbb{Z}$. Below it lies the block of $d$, where $c = d + d$ or $c = d + d + 1$, and above it the block of $c + c$. Infinitely many blocks lie between any two of them.
:::

## The order type

Let $\mathbb{Q} \times \mathbb{Z}$ have the order in which $(p, k) < (p', k')$ when $p < p'$, or $p = p'$ and $k < k'$. This is a copy of $\mathbb{Z}$ for each rational number, with the copies in the order of $\mathbb{Q}$. Let $\mathbb{N} + \mathbb{Q} \times \mathbb{Z}$ be the order with $\mathbb{N}$ first and $\mathbb{Q} \times \mathbb{Z}$ above it.

::: theorem thm:pa-order-type (Order type of a countable nonstandard model)
Let $\mathfrak{M}$ be a countable nonstandard model of $\mathsf{PA}$. Then $(M, <^{\mathfrak{M}})$ is isomorphic to $\mathbb{N} + \mathbb{Q} \times \mathbb{Z}$.
:::

::: proof
Let $B$ be the set of the blocks other than the standard part, ordered as above. It is countable and not empty. We show that it is a dense order without endpoints.

*No least block.* Let $c$ be nonstandard. By @prop:pa-division, $c = d + d$ or $c = d + d + \bar{1}$ for some $d$. Then $d$ is nonstandard, since a sum of standard elements is standard. If $d \sim c$, then $c = d + \bar{n}$ for some $n$, and cancellation gives $d = \bar{n}$ or $d + \bar{1} = \bar{n}$. Both make $d$ standard. So the block of $d$ lies below the block of $c$.

*No greatest block.* If $c + c = c + \bar{n}$, then $c = \bar{n}$ by cancellation. So $c + c \not\sim c$, and the block of $c + c$ lies above that of $c$.

*Density.* Let $a < b$ lie in different nonstandard blocks, and let $b = a + e$. Then $e$ is nonstandard, since $a \not\sim b$. Write $e = f + f$ or $e = f + f + \bar{1}$, and let $d = a + f$. As in the first step, $f$ is nonstandard. Now $d = a + f$, and $b = d + f$ or $b = d + f + \bar{1}$. So $d$ lies a nonstandard distance above $a$ and a nonstandard distance below $b$, and its block lies strictly between theirs.

By Cantor's theorem (@thm:dfn-cantor) there is an isomorphism $g \colon (\mathbb{Q}, <) \to B$. Choose an element $c_p$ in the block $g(p)$ for each $p \in \mathbb{Q}$. Send $n \in \mathbb{N}$ to $\bar{n}^{\mathfrak{M}}$ and $(p, k)$ to the element of $g(p)$ given by part 2 of @lem:pa-blocks with $c = c_p$. This map is a bijection, since each element lies in exactly one block. It keeps the order inside each block by @lem:pa-blocks, and between blocks by the choice of $g$.
:::

The proof uses $\mathsf{PA}$ only through the laws of addition, the order and division by $\bar{2}$. For uncountable models the blocks still form a dense order without endpoints, but it is no longer a copy of $\mathbb{Q}$.

::: check chk:pa-nonstandard
1. Let $c$ be nonstandard. Show that $c - \bar{1}$ is nonstandard. Is there a least nonstandard element?
2. In the proof of @thm:pa-order-type, why is a sum of two standard elements standard?
3. Let $c$ be nonstandard. Do $c$ and $c \cdot c$ lie in the same block?
:::
