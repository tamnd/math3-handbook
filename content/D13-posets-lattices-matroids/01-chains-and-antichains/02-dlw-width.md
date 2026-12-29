---
title: Width, height and covers
---

This section gives names to the two numbers of @sec:dlw-opening and to the two kinds of covers. It then proves the easy half of both theorems: each cover gives a bound, since a chain and an antichain share at most one element.

Let $P$ be a poset. Recall from D2 that a [[poset-chain|chain]] of $P$ is a subset in which any two elements are comparable (@def:mob-chain). An [[antichain|antichain]] is a subset in which no two different elements are comparable (@def:mob-antichain). The empty set and each set with one element are both a chain and an antichain. A subset of a chain is a chain, and a subset of an antichain is an antichain. We write $x < y$ when $x \le y$ and $x \ne y$.

::: definition def:dlw-width (Width and height) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Let $P$ be a finite poset. The **width** $w(P)$ is the largest number of elements of an antichain of $P$. The **height** $h(P)$ is the largest number of elements of a chain of $P$. An antichain with $w(P)$ elements is a *maximum antichain*, and a chain with $h(P)$ elements is a *longest chain*.
:::

The empty poset has $w = h = 0$, and each nonempty poset has $w \ge 1$ and $h \ge 1$. A chain with $n$ elements has width $1$ and height $n$. An antichain with $n$ elements has width $n$ and height $1$. For the numbers 1 to 10, @sec:dlw-opening found an antichain with five elements and a chain with four elements. The covers there, with @prop:dlw-easy below, show that no larger ones exist. So $w = 5$ and $h = 4$.

The height counts elements, not steps. D2 gives a chain with $k + 1$ elements the length $k$, the number of steps from its least to its greatest element. So a nonempty poset of height $h$ has a longest chain of length $h - 1$. Other books call the length of a longest chain the height. In this volume, $h(P)$ always counts elements.

If $P$ is the disjoint union of two posets $Q$ and $R$, with no element of $Q$ comparable with an element of $R$, then $w(P) = w(Q) + w(R)$ and $h(P) = \max(h(Q), h(R))$. An antichain of $P$ is an antichain of $Q$ together with an antichain of $R$, and a chain of $P$ lies in $Q$ or in $R$.

::: definition def:dlw-cover (Covers by chains and by antichains) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Let $P$ be a finite poset. A *chain cover* of $P$ is a family of chains $C_1, \dots, C_k$ of $P$ with $C_1 \cup \dots \cup C_k = P$. It is a **chain partition** if, in addition, its members are nonempty and pairwise disjoint. An *antichain cover* and an *antichain partition* are defined in the same way, with antichains in place of chains. The number $k$ is the size of the cover.
:::

In a cover, one element can lie in two members. The chains $\{1, 2, 4, 8\}$, $\{1, 3, 6\}$, $\{1, 5, 10\}$, $\{7\}$, $\{9\}$ cover the numbers 1 to 10, and the number $1$ lies in three of them. Some proofs need a partition. The next proposition turns a cover into a partition with no more members.

::: proposition prop:dlw-partition (From a cover to a partition) {lean="none: planned for Math3/D13/Ch01Dilworth.lean, which is not written yet"}
Let $C_1, \dots, C_k$ be a chain cover of a finite poset $P$. Put $D_i = C_i \setminus (C_1 \cup \dots \cup C_{i-1})$ for $i = 1, \dots, k$. Then the nonempty sets $D_i$ form a chain partition of $P$ with at most $k$ members. The same holds for antichain covers.
:::

::: proof
Each $D_i$ is a subset of the chain $C_i$, so it is a chain. Let $x \in P$, and let $i$ be the least index with $x \in C_i$. Then $x \in D_i$, and $x \notin D_j$ for $j \ne i$: for $j < i$ since $x \notin C_j$, and for $j > i$ since $x \in C_i$ is removed from $D_j$. So each element lies in exactly one set $D_i$. We drop the empty sets $D_i$, and at most $k$ sets remain. For antichains the proof is the same, since a subset of an antichain is an antichain.
:::

So the least size of a chain cover is the least size of a chain partition, and the same holds for antichains. The rule turns the cover above into the partition @eq:dlw-five-chains.

::: pitfall pit:dlw-two-covers (Two meanings of the word cover)
The word *cover* has two meanings in this volume. An element $y$ covers $x$, written $x \lessdot y$, when $x < y$ and no element $z$ has $x < z < y$; the lines of a Hasse diagram, as in @fig:dlw-ten, show this relation. A cover of $P$ is a family of subsets with the union $P$, as in @def:dlw-cover. The chain $\{1, 2, 4, 8\}$ goes along lines of the diagram, but the chain $\{1, 8\}$ is also a chain, and $8$ does not cover $1$. A chain of a chain cover need not follow the lines.
:::

::: proposition prop:dlw-easy (A chain meets an antichain at most once) {lean="none: planned for Math3/D13/Ch01Dilworth.lean; see @exr:dlw-lean-easy"}
Let $C$ be a chain and $A$ an antichain of a poset $P$. Then $\lvert C \cap A \rvert \le 1$. So for a finite poset $P$:

1. if $P$ has a chain cover of size $k$, then $w(P) \le k$;
2. if $P$ has an antichain cover of size $k$, then $h(P) \le k$.
:::

::: proof
If $C \cap A$ held two different elements $x$ and $y$, then $x$ and $y$ would be comparable, since both are in $C$, and incomparable, since both are in $A$. So $\lvert C \cap A \rvert \le 1$.

For the first claim, let $C_1, \dots, C_k$ be a chain cover and $A$ an antichain. Each element of $A$ lies in some $C_i$, so
$$ \lvert A \rvert \le \lvert A \cap C_1 \rvert + \dots + \lvert A \cap C_k \rvert \le k . $$
This holds for each antichain, also when the $C_i$ overlap, so $w(P) \le k$. The second claim has the same proof, with the roles of chains and antichains exchanged.
:::

So a chain cover of size $k$ and an antichain with $k$ elements prove together that $w(P) = k$ and that no chain cover has fewer than $k$ members. In the same way, an antichain cover of size $k$ and a chain with $k$ elements prove that $h(P) = k$. @sec:dlw-opening used exactly these two arguments. The empty poset fits too: the empty family is a cover of size $0$, and $w = h = 0$.

::: example ex:dlw-chain-of-four (Two extreme cases)
Let $P$ be a chain with four elements. One chain covers $P$, and each nonempty antichain has one element, so $w(P) = 1$. An antichain cover needs four antichains, one for each element, and $P$ itself is a chain with four elements, so $h(P) = 4$. For an antichain with four elements, the roles change: $w = 4$ and $h = 1$.
:::

::: check chk:dlw-width

1. Let $P$ be the disjoint union of a chain with three elements and two single points. Find $w(P)$ and $h(P)$, with a cover and a chain or an antichain for each value.
2. A poset has a chain cover of size 6. Which statement follows: $w(P) \le 6$ or $w(P) \ge 6$?
3. Apply the rule of @prop:dlw-partition to the cover $\{1, 5, 10\}$, $\{1, 2, 4, 8\}$, $\{1, 3, 6\}$, $\{7\}$, $\{9\}$, in this order.
:::
