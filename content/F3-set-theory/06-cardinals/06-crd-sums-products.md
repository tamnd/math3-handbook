---
title: Unions and products of families
---

The sum and the product of two cardinals extend to any family of cardinals. A sum of a family is the size of a disjoint union, and a product is the size of a product of sets. This section uses them to bound the size of a union, and it shows where the axiom of choice enters.

## Sums and products of families

Let $(\kappa_i)_{i \in I}$ be a family of cardinals, indexed by a set $I$, as in Chapter 2.

::: definition def:crd-family-sum (Sum and product of a family)
The sum and the product of a family $(\kappa_i)_{i \in I}$ of cardinals are

$$
\sum_{i \in I} \kappa_i = \Bigl|\bigcup_{i \in I} \kappa_i \times \{i\}\Bigr|, \qquad \prod_{i \in I} \kappa_i = \Bigl|\prod_{i \in I} \kappa_i\Bigr|.
$$

In the product on the right, $\prod_{i \in I} \kappa_i$ is the set of the functions $f$ on $I$ with $f(i) \in \kappa_i$ for each $i$.
:::

::: lean def:crd-family-sum
:::

For $I = \{0, 1\}$ these are $\kappa_0 + \kappa_1$ and $\kappa_0 \cdot \kappa_1$. If each $\kappa_i$ is the same cardinal $\kappa$, then the sum is $|I \times \kappa| = |I| \cdot \kappa$, and the product is $\kappa^{|I|}$. The product of a family of nonempty sets is nonempty by the axiom of choice, @def:zfc-choice. So a product of nonzero cardinals is nonzero.

::: proposition prop:crd-sum-sup (The size of a sum)
Let $(\kappa_i)_{i \in I}$ be a family of nonzero cardinals, with $I$ or some $\kappa_i$ infinite. Let $\kappa = \sup_{i \in I} \kappa_i$. Then

$$
\sum_{i \in I} \kappa_i = |I| \cdot \kappa = \max(|I|, \kappa).
$$
:::

::: proof
Each $\kappa_i \times \{i\}$ is a subset of $\kappa \times I$, so the sum is at most $|I| \cdot \kappa$. In the other direction, the sum is at least $|I|$, by the injection $i \mapsto (0, i)$, and at least each $\kappa_i$. So it is at least $\max(|I|, \kappa_i)$ for each $i$. A supremum of a set of cardinals is a cardinal. It is the largest element of the set, or else a supremum of infinitely many alephs, which is an aleph by @prop:crd-alephs. So the sum is at least $\max(|I|, \kappa)$. By @prop:crd-max, $\max(|I|, \kappa) = |I| \cdot \kappa$.
:::

::: lean prop:crd-sum-sup
:::

## The size of a union

A union need not be disjoint, and it can only be smaller than a disjoint union. The proof of this needs the axiom of choice.

::: theorem thm:crd-union-bound (The union bound)
Let $(A_i)_{i \in I}$ be a family of sets, with $|A_i| \le \kappa$ for each $i \in I$. Then

$$
\Bigl|\bigcup_{i \in I} A_i\Bigr| \le |I| \cdot \kappa.
$$
:::

::: proof
Drop the empty sets $A_i$, which add nothing. For each $i$, the set $S_i$ of the maps from $\kappa$ onto $A_i$ is nonempty, as $0 < |A_i| \le \kappa$. By the axiom of choice there is a function $i \mapsto f_i$ with $f_i \in S_i$ for each $i$.

The map $F(i, \xi) = f_i(\xi)$ sends $I \times \kappa$ onto the union $U$. With a well-order on $I \times \kappa$, send each $u \in U$ to the least pair $p$ with $F(p) = u$. This map from $U$ to $I \times \kappa$ is injective, so $|U| \le |I \times \kappa| = |I| \cdot \kappa$.
:::

::: lean thm:crd-union-bound
:::

@fig:crd-union-bound draws the proof for countably many countable sets. The choice is in the first step. Each $A_i$ has many enumerations, and the theorem needs one for each $i$ at once. F1 made the same choice in @prop:card-countable-union, and @rem:card-axiom-of-choice noted it. Without choice, ZF does not prove the countable case [@jech2003]. Chapter 7 proves the theorem again, with Zorn's lemma.

::: figure fig:crd-union-bound {fig=f3-crd-union-bound width=0.6}
A union of countably many countable sets as a grid. Row $n$ lists the set $A_n$ by an enumeration $f_n$, and the dot in row $n$ and column $k$ is $f_n(k)$. The rings mark the step that needs choice: one enumeration $f_n$ is fixed for each row at once.
:::

## The cardinal $\aleph_\omega$

The alephs $\aleph_0 < \aleph_1 < \aleph_2 < \dots$ have the supremum $\aleph_\omega$, by case 3 of @def:crd-aleph. As a set, $\omega_\omega$ is the union of the sets $\omega_n$ for $n < \omega$. So a set of size $\aleph_\omega$ is a union of countably many smaller sets.

By @prop:crd-sum-sup, $\sum_{n < \omega} \aleph_n = \aleph_0 \cdot \aleph_\omega = \aleph_\omega$. No $\aleph_n$ with finite $n \ge 1$ has this property. If $\aleph_{n + 1}$ is a union of countably many sets of size at most $\aleph_n$, then the union bound gives the size at most $\aleph_0 \cdot \aleph_n = \aleph_n$, which is false. Chapter 8 names this difference. The cardinals $\aleph_{n + 1}$ are regular, and $\aleph_\omega$ is singular, with cofinality $\aleph_0$.

::: example ex:crd-product-naturals (A product of natural numbers)
The product $\prod_{n \ge 1} n = 1 \cdot 2 \cdot 3 \cdots$ is the size of the set of sequences $(a_1, a_2, \dots)$ with $a_n < n$. Each factor from $n = 2$ on is at least $2$, so the product is at least $\prod_{n \ge 2} 2 = 2^{\aleph_0}$. Each factor is at most $\aleph_0$, so the product is at most $\aleph_0^{\aleph_0} = 2^{\aleph_0}$. Hence it is $\mathfrak{c}$.
:::

::: check chk:crd-sums-products
1. Compute $\sum_{n < \omega} n$ and $\sum_{n < \omega} \aleph_1$.
2. Where does the proof of @thm:crd-union-bound use the axiom of choice?
3. Show that $\prod_{n < \omega} 2 = 2^{\aleph_0}$.
:::
