---
title: Two theorems beyond this book
---

The order of a group often decides whether the group is solvable. Groups of order $p^n$ are nilpotent, and groups of order $pq$ and $p^2 q$ are solvable (@cor:solv-pq). The smallest group that is not solvable is $A_5$, of order $60 = 2^2 \cdot 3 \cdot 5$, with three prime factors. Two theorems explain this pattern. We state them with their sources, and we do not prove them: both proofs need the theory of group representations or much more.

## A solvable simple group

First a small fact that connects solvable and simple groups.

::: lemma lem:solv-simple (Solvable simple groups)
A solvable simple group is cyclic of prime order.
:::

::: proof
Let $G$ be simple and solvable. If $G' = G$, then $G^{(i)} = G$ for all $i$, and $G \neq \{e\}$, against @prop:solv-derived-criterion. So $G'$ is a normal subgroup other than $G$, and simplicity gives $G' = \{e\}$. Then $G$ is abelian, and an abelian simple group is cyclic of prime order (@sec:alt-simplicity).
:::

::: lean lem:solv-simple
:::

So to show that a group of some order is solvable, you need to know that no nonabelian simple group has an order that divides it. By @prop:solv-composition, a finite group is solvable exactly when none of its composition factors is a nonabelian simple group.

## Burnside's theorem

::: theorem thm:solv-burnside (Burnside's theorem)
Let $p$ and $q$ be primes, and let $G$ be a group of order $p^a q^b$. Then $G$ is solvable.
:::

Burnside proved this in 1904 [@burnside1904] with the characters of group representations. Volume A8 develops these characters and proves the theorem. Groups of order $p^a q^b$ have no obvious normal subgroup in general, and the Sylow counts of Chapter 5 do not suffice. With @lem:solv-simple and @thm:solv-closure, the theorem says that the order of a nonabelian finite simple group has at least three distinct prime factors. The order 60 of $A_5$ has the three prime factors 2, 3 and 5.

## The Feit-Thompson theorem

::: theorem thm:solv-feit-thompson (Feit-Thompson theorem)
Every finite group of odd order is solvable.
:::

Feit and Thompson proved this in 1963 [@feitthompson1963]. Their paper has 255 pages. With @lem:solv-simple, the theorem says that every nonabelian finite simple group has even order, and so it contains an element of order 2. Burnside had conjectured this. The classification of the finite simple groups (@sec:jh-simple) studies a simple group through the centralizers of its elements of order 2, and the theorem guarantees that such elements exist.

The two theorems give a quick test for many orders. A group of order $3^4 \cdot 5^3$ is solvable by either theorem. A group of order $3 \cdot 5 \cdot 7 \cdot 11$ is solvable by Feit-Thompson. A group of order $2^{10} \cdot 3^5$ is solvable by Burnside. For orders below 60 the exercises (@exr:solv-below-sixty) finish the count with Sylow's theorems.

::: check chk:solv-outlook
1. Which of the orders 100, 105, 120 and 225 must belong to a solvable group, by the two theorems?
2. Show that a nonabelian simple group of order less than 200 has an order divisible by 2 and by two other primes.
3. Why does a simple group of order 60 not contradict either theorem?
:::
