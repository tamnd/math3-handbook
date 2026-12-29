---
title: Maps, ideals and filters
---

A lattice homomorphism keeps joins and meets. A weaker condition is often easier to check: the map keeps the order. This section compares the two conditions. Then it studies the ideals of a lattice, the down-sets that are closed under joins. They play the part that ideals play in a ring.

## Order-preserving maps

Let $P$ and $Q$ be partially ordered sets. An **order-preserving map** is a map $f : P \to Q$ such that $a \le b$ gives $f(a) \le f(b)$ for all $a, b \in P$. Many books call such a map *monotone*, and this chapter uses both words. An order-preserving bijection whose inverse is also order-preserving is an [[order-isomorphism|order isomorphism]].

Each lattice homomorphism $f : L \to M$ is order-preserving. If $a \le b$, then $a \vee b = b$ by @thm:ltc-two-definitions, so $f(a) \vee f(b) = f(a \vee b) = f(b)$, and $f(a) \le f(b)$.

The converse is false. Let $2 \times 2$ be the lattice $\{0, a, b, 1\}$ in which $a$ and $b$ are not comparable, $0$ is the least element and $1$ is the largest element. Let $4$ be the chain $0 < 1 < 2 < 3$. Put
$$ f(0) = 0, \quad f(a) = 1, \quad f(b) = 2, \quad f(1) = 3 . $$ {#eq:ltc-bad-bijection}
Then $f$ is an order-preserving bijection. But $f(a \vee b) = f(1) = 3$, while $f(a) \vee f(b) = 1 \vee 2 = 2$. So $f$ is not a lattice homomorphism. Its inverse is not order-preserving: $1 \le 2$, but $f^{-1}(1) = a$ is not below $f^{-1}(2) = b$. The next proposition says that this is the only thing that can go wrong for a bijection [@burrissankappanavar1981, Theorem I.2.3].

::: proposition prop:ltc-order-iso (Order isomorphisms are lattice isomorphisms) {lean="none: planned for Math3/A14/Ch01Lattices.lean, which is not written yet"}
Let $L$ and $M$ be lattices, and let $f : L \to M$ be a bijection. Then $f$ is a lattice isomorphism exactly when $f$ and $f^{-1}$ are order-preserving.
:::

::: proof
Let $f$ be a lattice isomorphism. Then $f$ is order-preserving, as shown above. The inverse is a lattice homomorphism too. Let $x, y \in M$, and put $a = f^{-1}(x)$ and $b = f^{-1}(y)$. Then $f(a \vee b) = f(a) \vee f(b) = x \vee y$, so $f^{-1}(x \vee y) = a \vee b = f^{-1}(x) \vee f^{-1}(y)$. The same holds for meets. So $f^{-1}$ is order-preserving too.

Now let $f$ and $f^{-1}$ be order-preserving, and let $a, b \in L$. Since $a \le a \vee b$ and $b \le a \vee b$, we have $f(a) \le f(a \vee b)$ and $f(b) \le f(a \vee b)$. So $f(a \vee b)$ is an upper bound of $f(a)$ and $f(b)$. Let $u \in M$ be another upper bound. Then $a = f^{-1}(f(a)) \le f^{-1}(u)$, and in the same way $b \le f^{-1}(u)$. So $a \vee b \le f^{-1}(u)$, and $f(a \vee b) \le u$. So $f(a \vee b)$ is the least upper bound $f(a) \vee f(b)$. The proof for meets is the dual one.
:::

The proof shows more: an order isomorphism keeps each least upper bound that exists, of any subset. We use this for complete lattices in @sec:ltc-algebraic.

## Ideals and filters

In a ring, an ideal is closed under sums, and it absorbs products (@def:rng-ideal). In a lattice, the join takes the part of the sum, and the order takes the part of absorption.

::: definition def:ltc-ideal (Ideals and filters of a lattice) {lean="none: Mathlib has Order.Ideal and Order.PFilter at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Let $L$ be a lattice. An **ideal of a lattice** $L$ is a nonempty down-set $I \subseteq L$ such that $a \vee b \in I$ for all $a, b \in I$. A **filter of a lattice** $L$ is a nonempty up-set $F \subseteq L$ such that $a \wedge b \in F$ for all $a, b \in F$. An ideal or a filter is *proper* when it is not all of $L$.
:::

A filter of $L$ is an ideal of the dual lattice. So each statement about ideals gives a statement about filters by duality. For a Boolean algebra, the filters of this definition are the filters of F2 (@def:bool-filter): a nonempty up-set contains $1$, and F2 asks for $1 \in F$ in place of "nonempty".

For each $a \in L$ the set $\mathord{\downarrow} a$ is an ideal. It is nonempty, it is a down-set, and $x, y \le a$ give $x \vee y \le a$. We call it the *principal ideal* of $a$. In the same way $\mathord{\uparrow} a$ is the principal filter of $a$. In a finite lattice each ideal $I$ is principal. Let $m$ be the join of all elements of $I$, formed one pair at a time. Then $m \in I$, since $I$ is closed under joins, and each element of $I$ is below $m$. So $I = \mathord{\downarrow} m$.

::: example ex:ltc-finite-sets (An ideal that is not principal)
Let $L = \mathcal{P}(\mathbb{N})$ be the set of all subsets of $\mathbb{N}$, ordered by inclusion (@def:power-set). The join is the union and the meet is the intersection. The finite subsets of $\mathbb{N}$ form an ideal $I$: a subset of a finite set is finite, and the union of two finite sets is finite. The ideal is not principal. If $I = \mathord{\downarrow} A$, then $A$ is finite, since $A \in I$. Then $A \cup \{n\}$ is a finite set that is not inside $A$ for each $n \notin A$, which is a contradiction. In the same way, the sets with a finite complement form a filter that is not principal.
:::

## The lattice of ideals

Let $\mathcal{I}(L)$ be the set of the ideals of $L$, ordered by inclusion. It is a lattice. The meet of two ideals $I$ and $J$ is $I \cap J$, and the join is
$$ I \vee J = \{x \in L : x \le i \vee j \text{ for some } i \in I, j \in J\} . $$ {#eq:ltc-ideal-join}

Here is the proof. The set $I \cap J$ is a down-set and closed under joins, since $I$ and $J$ are. It is nonempty: for $i \in I$ and $j \in J$ the element $i \wedge j$ lies in both. So $I \cap J$ is an ideal, and it is the greatest ideal inside $I$ and $J$.

Let $K$ be the set on the right side of @eq:ltc-ideal-join. It is nonempty and a down-set. It is closed under joins: if $x \le i \vee j$ and $x' \le i' \vee j'$, then
$$ x \vee x' \le (i \vee i') \vee (j \vee j') , $$ {#eq:ltc-ideal-join-closed}
with $i \vee i' \in I$ and $j \vee j' \in J$. It contains $I$: for $i \in I$, take any $j \in J$, and then $i \le i \vee j$. In the same way it contains $J$. If an ideal contains $I$ and $J$, it contains each $i \vee j$ and each element below it, so it contains $K$. So $K$ is the least ideal that contains $I$ and $J$.

The map $a \mapsto \mathord{\downarrow} a$ is an injective lattice homomorphism of $L$ into $\mathcal{I}(L)$. It is injective, since $a$ is the largest element of $\mathord{\downarrow} a$. We have $\mathord{\downarrow} a \cap \mathord{\downarrow} b = \mathord{\downarrow}(a \wedge b)$, since $x \le a$ and $x \le b$ hold exactly when $x \le a \wedge b$. By @eq:ltc-ideal-join, $\mathord{\downarrow} a \vee \mathord{\downarrow} b$ is the set of the $x$ below some $i \vee j$ with $i \le a$ and $j \le b$. Each such $i \vee j$ is below $a \vee b$, and $a \vee b$ is one of them. So $\mathord{\downarrow} a \vee \mathord{\downarrow} b = \mathord{\downarrow}(a \vee b)$.

So each lattice lies inside its lattice of ideals. For a finite lattice the two are isomorphic, since each ideal is principal. In @ex:ltc-finite-sets they are not.

::: check chk:ltc-maps-ideals

1. Find all order-preserving maps of the chain $2$ to itself. Which of them are lattice homomorphisms?
2. In the divisors of $60$, list the elements of the ideal $\mathord{\downarrow} 12$ and of the filter $\mathord{\uparrow} 12$.
3. Show that the union of two ideals of a lattice is an ideal when one of them contains the other. Give two ideals of the divisors of $60$ whose union is not an ideal.
:::
