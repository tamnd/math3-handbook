---
title: Maps between posets and homomorphisms between lattices
---

Birkhoff's theorem matches posets and distributive lattices. This section matches the maps between them. A map $f : P \to Q$ between posets is *order-preserving* when $x \le y$ implies $f(x) \le f(y)$. It is an *order embedding* when $x \le y$ holds exactly when $f(x) \le f(y)$, as in Chapter 3. An order embedding is injective, since $f(x) = f(y)$ gives $x \le y$ and $y \le x$. A homomorphism of lattices $h : L \to M$ is *bounded* when it also keeps the least and the greatest elements: $h(\hat{0}) = \hat{0}$ and $h(\hat{1}) = \hat{1}$.

For an order-preserving map $f : P \to Q$ and a down-set $D$ of $Q$, put
$$ f^*(D) = f^{-1}(D) = \{ p \in P : f(p) \in D \} . $$
By Part 1 of the next theorem, $f^*(D)$ is a down-set of $P$. So $f^*$ goes from $J(Q)$ to $J(P)$, in the other direction. @fig:brk-maps shows one example.

::: figure fig:brk-maps {fig=d13-brk-maps width=0.95}
Left: an order-preserving map $f$ from the antichain $\{1, 2, 3, 4\}$ onto the poset $2 + 1$, with $a < b$ and $c$ apart. Right: the lattice $J(2 + 1)$ in the shape of @fig:brk-down-sets. Each down-set $D$ carries the set $f^*(D)$ of the elements that $f$ sends into $D$.
:::

::: theorem thm:brk-maps (Maps and homomorphisms) {lean="none: planned for Math3/D13/Ch05Birkhoff.lean, which is not written yet"}
Let $P$ and $Q$ be finite posets.

1. For each order-preserving map $f : P \to Q$, the map $f^*$ is a bounded homomorphism from $J(Q)$ to $J(P)$. Each bounded homomorphism from $J(Q)$ to $J(P)$ is $f^*$ for exactly one order-preserving map $f : P \to Q$.
2. If $f : P \to Q$ and $g : Q \to R$ are order-preserving, then $(g \circ f)^* = f^* \circ g^*$. The identity map of $P$ gives the identity map of $J(P)$.
3. The map $f$ is surjective if and only if $f^*$ is injective.
4. The map $f$ is an order embedding if and only if $f^*$ is surjective.
:::

::: proof
Part 1, first claim. Let $D \in J(Q)$, let $p' \le p$ and let $p \in f^{-1}(D)$. Then $f(p') \le f(p) \in D$, so $f(p') \in D$, and $p' \in f^{-1}(D)$. So $f^*(D)$ is a down-set. Preimages keep unions and intersections, $f^{-1}(\varnothing) = \varnothing$ and $f^{-1}(Q) = P$. So $f^*$ is a bounded homomorphism.

Part 1, uniqueness. Let $f$ and $g$ be order-preserving with $f^* = g^*$, and let $p \in P$. The down-set $\mathord{\downarrow} f(p)$ contains $f(p)$, so $p \in f^*(\mathord{\downarrow} f(p)) = g^*(\mathord{\downarrow} f(p))$, and $g(p) \le f(p)$. In the same way $f(p) \le g(p)$. So $f = g$.

Part 1, existence. Let $h : J(Q) \to J(P)$ be a bounded homomorphism, and fix $p \in P$. Let $S_p$ be the set of the down-sets $D$ of $Q$ with $p \in h(D)$. It contains $Q$, since $h(Q) = P$. Let $D_p$ be the intersection of all members of $S_p$. A homomorphism keeps the meets of finitely many elements, so $h(D_p)$ is the intersection of the sets $h(D)$ with $D \in S_p$, and it contains $p$. So $D_p \in S_p$, and $D_p$ is the least member of $S_p$.

Now $D_p$ is join-irreducible in $J(Q)$. It is not $\varnothing$, since $h(\varnothing) = \varnothing$ does not contain $p$. Let $D_p = D \cup E$ with down-sets $D$ and $E$. Then $p \in h(D_p) = h(D) \cup h(E)$, say $p \in h(D)$. So $D \in S_p$, and $D_p \subseteq D \subseteq D_p$. By @prop:brk-principal, $D_p = \mathord{\downarrow} q$ for exactly one $q \in Q$. Put $f(p) = q$.

For each down-set $D$ of $Q$ we get
$$ p \in h(D) \iff D_p \subseteq D \iff \mathord{\downarrow} f(p) \subseteq D \iff f(p) \in D . $$
In the first equivalence, $p \in h(D)$ gives $D \in S_p$, and so $D_p \subseteq D$. Conversely, $h$ keeps the order (@sec:dml-operations), so $D_p \subseteq D$ gives $p \in h(D_p) \subseteq h(D)$. So $h(D) = f^{-1}(D)$. The map $f$ is order-preserving. Indeed, let $p' \le p$. The set $h(\mathord{\downarrow} f(p))$ is a down-set of $P$ that contains $p$, so it contains $p'$. Hence $f(p') \in \mathord{\downarrow} f(p)$. So $h = f^*$.

Part 2. A point $p$ lies in $(g \circ f)^{-1}(D)$ exactly when $g(f(p)) \in D$, so exactly when $p \in f^{-1}(g^{-1}(D))$. The preimage under the identity map is the set itself.

Part 3. Let $f$ be surjective, and let $f^{-1}(D) = f^{-1}(E)$. Since $f$ is surjective, $f(f^{-1}(D)) = D$. So $D = f(f^{-1}(D)) = f(f^{-1}(E)) = E$. Conversely, let $q \in Q$ be a point that is not in the image of $f$. The sets $\mathord{\downarrow} q$ and $\mathord{\downarrow} q \setminus \{q\}$ are different down-sets of $Q$. They differ only in $q$, and no point of $P$ goes to $q$, so they have the same preimage. So $f^*$ is not injective.

Part 4. Let $f$ be an order embedding, and let $A$ be a down-set of $P$. Let $D$ be the set of the $q \in Q$ with $q \le f(a)$ for some $a \in A$. It is a down-set, and $A \subseteq f^{-1}(D)$. Let $f(p) \in D$, so $f(p) \le f(a)$ for some $a \in A$. Then $p \le a$, since $f$ is an order embedding, and $p \in A$. So $f^*(D) = A$. Conversely, let $f^*$ be surjective, and let $f(x) \le f(y)$. The down-set $\mathord{\downarrow} y$ is $f^{-1}(D)$ for some down-set $D$ of $Q$. From $y \in \mathord{\downarrow} y$ we get $f(y) \in D$, so $f(x) \in D$. Hence $x \in \mathord{\downarrow} y$, that is, $x \le y$. So $f$ is an order embedding.
:::

The theorem includes the empty posets. If $P = \varnothing$, then there is exactly one map $P \to Q$, the empty map. The lattice $J(\varnothing) = \{\varnothing\}$ has one element, and there is exactly one homomorphism into it. It is bounded, since $\hat{0} = \hat{1}$ in $\{\varnothing\}$. If $Q = \varnothing$ and $P \ne \varnothing$, then there is no map $P \to Q$. There is also no bounded homomorphism $h : \{\varnothing\} \to J(P)$, since $h(\varnothing)$ would be both $\varnothing$ and $P$.

The proof of Part 1 uses both conditions of the word "bounded". Let $P$ be nonempty. The constant map $h(D) = \varnothing$ keeps unions and intersections, but not $\hat{1}$, and each set $S_p$ is empty. The constant map $h(D) = P$ keeps unions and intersections, but not $\hat{0}$, and each $D_p$ is $\varnothing$. Neither map is $f^*$ for a map $f$.

::: pitfall pit:brk-injective (Injective does not mean embedding)
An injective order-preserving map need not be an order embedding. Let $P$ be the antichain on $x$ and $y$, and let $Q$ be the chain $x < y$. The identity map $f : P \to Q$ is a bijection, and it keeps the order, since $P$ has no relations to keep. It is not an order embedding, since $f(x) \le f(y)$ but $x \not\le y$. By the theorem, $f^*$ is injective and not surjective. Indeed, $f^*$ sends the three down-sets $\varnothing$, $\{x\}$, $\{x, y\}$ of $Q$ to themselves, and the down-set $\{y\}$ of $P$ is missed.
:::

## Sublattices from surjective maps

The image of a homomorphism is a sublattice (@sec:dml-operations). So each order-preserving map $f$ from $P$ onto a poset $Q$ gives a sublattice $f^*(J(Q))$ of $J(P)$. It contains $\varnothing$ and $P$, and by Part 3 it is a copy of $J(Q)$. Each such sublattice arises in this way. Let $K$ be a sublattice of $J(P)$ that contains $\varnothing$ and $P$. It is distributive, since $J(P)$ is distributive (@exr:dml-sublattice). By @thm:brk-birkhoff there is a finite poset $Q$ and an isomorphism $\psi : J(Q) \to K$. Then $\psi$, followed by the inclusion of $K$ in $J(P)$, is an injective bounded homomorphism from $J(Q)$ to $J(P)$. By Part 1 it is $f^*$ for some order-preserving $f : P \to Q$, and by Part 3 the map $f$ is surjective.

So the sublattices of $J(P)$ that contain $\varnothing$ and $P$ are exactly the images $f^*(J(Q))$ for the order-preserving maps $f$ from $P$ onto finite posets $Q$. For an antichain $P$ with $n$ elements, $J(P) = B_n$, and each map from $P$ is order-preserving.

::: example ex:brk-sublattice (A sublattice of $B_4$ from a surjective map)
Take the map $f$ of @fig:brk-maps: $f(1) = a$, $f(2) = b$ and $f(3) = f(4) = c$. The six down-sets of $2 + 1$ give the six sets
$$ \varnothing, \ \{1\}, \ \{3, 4\}, \ \{1, 2\}, \ \{1, 3, 4\}, \ \{1, 2, 3, 4\} . $$
They form a sublattice of $B_4$: for example, $\{1, 2\} \cap \{3, 4\} = \varnothing$ and $\{1, 2\} \cup \{1, 3, 4\} = \{1, 2, 3, 4\}$. The map $f$ is onto, so $f^*$ is injective, and the sublattice is a copy of $J(2 + 1)$. The map $f$ is not an order embedding, since $f(1) < f(2)$, but $1$ and $2$ are incomparable. So $f^*$ is not onto $B_4$, and the set $\{2\}$, for example, is missed. The sublattice shows what $f$ does: $2$ never comes without $1$, and $3$ and $4$ always come together. The tests of `examples/D13/downsets` compute these six sets.
:::

The tests also check @thm:brk-maps for all pairs of posets with at most $3$ elements. For each pair they compare the number of order-preserving maps $P \to Q$ with the number of bounded homomorphisms $J(Q) \to J(P)$, and they check Parts 3 and 4 for each map.

::: check chk:brk-maps

1. Let $P$ be a poset with one element. Describe the bounded homomorphisms from $J(Q)$ to $J(P)$, and match them with the points of $Q$.
2. Let $f$ be the map from the chain $1 < 2 < 3$ onto the chain $1 < 2$ with $f(1) = f(2) = 1$ and $f(3) = 2$. Compute $f^*$ on the three down-sets of the chain $1 < 2$.
3. In @ex:brk-sublattice, which map $f$ gives the sublattice $\{\varnothing, \{1, 2\}, \{1, 2, 3, 4\}\}$ of $B_4$?
:::
