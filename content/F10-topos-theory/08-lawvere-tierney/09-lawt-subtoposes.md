---
title: Open and closed subtoposes
---

A space $X$ has two kinds of subspaces that each open set $U$ gives: $U$ itself and its closed complement $X \setminus U$. A topos has the same two kinds of subtoposes for each subobject $u$ of $1$. They come from the two operators of @ex:lawt-u-or. This section shows that they meet in the trivial subtopos and join to the whole topos, and it lists all subtoposes of a finite presheaf topos.

::: definition def:lawt-open-closed (Open and closed subtoposes) {lean="none: this chapter has no Lean ties"}
Let $u$ be a subobject of $1$ in a topos $\mathcal{E}$. The **open subtopos** of $u$ is $\mathsf{Sh}_{u \Rightarrow -}(\mathcal{E})$, and the **closed subtopos** of $u$ is $\mathsf{Sh}_{u \vee -}(\mathcal{E})$.
:::

For a space $X$ and an open set $U$, item 1 of @prop:lawt-open-closed gives the slice of $\mathsf{Sh}(X)$ over $\mathsf{y}(U)$ as the open subtopos. @exr:lawt-point treats the closed subtopos of the complement of a closed point.

## Meets and joins of operators

::: lemma lem:lawt-meet (The meet of two operators) {lean="none: this chapter has no Lean ties"}
For operators $j$ and $k$, the map $j \wedge k = \wedge (j, k) \colon \Omega \to \Omega$ is an operator, with the closure $\overline{A}^j \wedge \overline{A}^k$. It is the greatest operator below $j$ and $k$, and $\mathsf{Sh}_{j \wedge k}(\mathcal{E})$ is the smallest subtopos that contains $\mathsf{Sh}_j(\mathcal{E})$ and $\mathsf{Sh}_k(\mathcal{E})$.
:::

::: proof
Let $c(A) = \overline{A}^j \wedge \overline{A}^k$. Then $A \le c(A)$, and $c$ keeps meets and commutes with $f^{-1}$, since each closure and $\wedge$ do. Since closures keep meets and are idempotent,
$$ \overline{c(A)}^j \wedge \overline{c(A)}^k = \overline{A}^j \wedge \overline{\overline{A}^k}^j \wedge \overline{\overline{A}^j}^k \wedge \overline{A}^k = c(A) , $$
because $\overline{A}^k \le \overline{\overline{A}^k}^j$ and $\overline{A}^j \le \overline{\overline{A}^j}^k$. So $c$ is a universal closure operator. By @prop:etop-internal-heyting, $\chi_{c(A)} = \wedge (j \chi_A, k \chi_A)$, so its operator is $j \wedge k$ (@thm:lawt-closure). The order of operators compares closures, so $j \wedge k$ is the greatest lower bound. The last claim follows from @lem:lawt-order.
:::

::: proposition prop:lawt-open-closed (Open and closed parts) {lean="none: this chapter has no Lean ties"}
Let $u$ be a subobject of $1$ in $\mathcal{E}$.

1. The geometric morphism $(u^\ast, \Pi_u) \colon \mathcal{E}/u \to \mathcal{E}$ is an embedding with the operator $u \Rightarrow {-}$. So $\mathcal{E}/u$ is equivalent to the open subtopos of $u$.
2. An object that is a sheaf for $u \Rightarrow {-}$ and for $u \vee {-}$ is terminal.
3. $(u \Rightarrow {-}) \wedge (u \vee {-}) = 1_\Omega$, so the two subtoposes join to $\mathcal{E}$.
:::

::: proof
Write $u_T = T \times u$, as in @ex:lawt-u-or. Since $u \rightarrowtail 1$ is a mono, a map $T \to u$ is unique if it exists, and then the projection $u_T \to T$ is an isomorphism. So $\mathcal{E}/u$ is the full subcategory of the objects with a map to $u$.

1. Let $Y$ be an object over $u$. Maps $T \to u^\ast \Pi_u Y$ over $u$ correspond to maps $T \to \Pi_u Y$ for $T$ over $u$, so to maps $u_T \cong T \to Y$ over $u$. By the Yoneda lemma the counit $u^\ast \Pi_u Y \to Y$ is an isomorphism, and $\Pi_u$ is full and faithful (@thm:adj-reflective). For the operator, let $A \le X$. In the same way, maps $T \to \Pi_u u^\ast X$ correspond to maps $u_T \to X$, so $\Pi_u u^\ast X \cong X^u$, and $\eta_X \colon X \to X^u$ is the transpose of the projection $u_X \to X$. A subobject $B \le X$ lies in $\overline{A} = \eta_X^{-1}(\Pi_u u^\ast A)$ exactly when the projection $u_B \to X$ factors through $A$, that is, when $B \wedge u_X \le A$. So $\overline{A} = (u_X \Rightarrow A)$, and the operator is $u \Rightarrow {-}$ by @prop:etop-internal-heyting. The second claim follows from @thm:lawt-embedding.
2. Let $F$ be a sheaf for both operators, and let $T$ be an object. The closure of $u_T$ in $T$ for $u \Rightarrow {-}$ is $u_T \Rightarrow u_T = T$, so $u_T$ is dense. The closure of $0$ in $u_T$ for $u \vee {-}$ is $u_{u_T} \vee 0 = u_T$, so $0$ is dense in $u_T$. By the sheaf condition, maps $T \to F$ correspond to maps $u_T \to F$, and these correspond to maps $0 \to F$. There is exactly one, so $F$ is terminal.
3. In a Heyting algebra, $p \le (u \Rightarrow p) \wedge (u \vee p)$. By distributivity,
$$ (u \Rightarrow p) \wedge (u \vee p) = \bigl( (u \Rightarrow p) \wedge u \bigr) \vee \bigl( (u \Rightarrow p) \wedge p \bigr) \le p \vee p = p . $$
So the closure of @lem:lawt-meet is the identity, and the meet operator is $1_\Omega$.
:::

Item 2 says that the two subtoposes meet in the trivial subtopos: a subtopos inside both has only terminal objects. For $u = 1$, the open subtopos is $\mathcal{E}$ and the closed one is trivial. For $u = 0$ it is the other way. In the trivial topos both are the whole topos. @exr:lawt-glue shows how each object is glued from its two parts. @fig:lawt-open-closed computes both operators on a chain.

::: figure fig:lawt-open-closed {fig=f10-lawt-open-closed width=0.9}
The operators $u \Rightarrow {-}$ and $u \vee {-}$ for the chain $0 < 1 < 2$ and $u = \{0\}$, as maps of the four sieves on $2$. The open subtopos is $\mathsf{PSh}(\{0\})$ and the closed one is $\mathsf{PSh}(\{1, 2\})$. The program computes both operators, checks the table of @ex:lawt-chain, and checks that their meet is the identity operator.
:::

## Finite posets

::: corollary cor:lawt-finite-poset (Subtoposes of a finite presheaf topos) {lean="none: this chapter has no Lean ties"}
Let $P$ be a finite poset. The subtoposes of $\mathsf{PSh}(P)$ correspond to the subsets $X$ of $P$, by $X \mapsto \mathsf{Sh}(P, J_X) \simeq \mathsf{PSh}(X)$, and $X \subseteq Y$ exactly when the first subtopos lies in the second. For a down-set $U$, the open subtopos is the one of $X = U$, and the closed subtopos is the one of $X = P \setminus U$.
:::

::: proof
By @cor:lawt-subtoposes-presheaves, the subtoposes correspond to the topologies on $P$. By @thm:gtop-finite-poset these are the $J_X$, and $X \subseteq Y$ exactly when $J_Y \le J_X$. By @lem:lawt-order and @prop:lawt-sheaves-presheaves, this says that the subtopos of $J_X$ lies in the subtopos of $J_Y$. The equivalence with $\mathsf{PSh}(X)$ is @ex:shfs-poset-dense.

The subterminal presheaves are the down-sets $U$. Let $S$ be a sieve on $p$, that is, a down-set of ${\downarrow} p$, and let $u_p = U \cap {\downarrow} p$. By @thm:lawt-grothendieck, $S$ covers $p$ for an operator when its closure in $\mathsf{y}(p)$ is maximal. For $u \Rightarrow {-}$ this closure is $u_p \Rightarrow S$, which is maximal exactly when $U \cap {\downarrow} p \subseteq S$. So the topology is $J_U$. For $u \vee {-}$ the closure is $u_p \cup S$, which is maximal exactly when $(P \setminus U) \cap {\downarrow} p \subseteq S$. So the topology is $J_{P \setminus U}$.
:::

The finiteness is needed. On $P = \mathbb{N}$ with the reversed order, ${\downarrow} p = \{ n \ge p \}$, and each nonempty sieve on $p$ is dense below $p$. If the dense topology were $J_X$, then $X \cap {\downarrow} p$ would lie in each set $\{ n \ge k \}$, so $X = \varnothing$. But the empty sieve covers for $J_\varnothing$ and not for the dense topology.

@fig:lawt-lattice draws the eight subtoposes for the chain with three elements.

::: figure fig:lawt-lattice {fig=f10-lawt-lattice width=0.85}
The eight subtoposes of the presheaves on the chain $0 < 1 < 2$, as the subsets $X$ ordered by inclusion. Open subtoposes have the form $X = U$ for a down-set $U$, and closed ones the form $X = P \setminus U$. The subsets $\{1\}$ and $\{0, 2\}$ are neither. The program finds the eight operators by search, matches each with one $J_X$, and checks which are open and which are closed.
:::

::: example ex:lawt-chain (The chain and the V poset)
On the chain $0 < 1 < 2$ the down-sets are $\varnothing$, $\{0\}$, $\{0, 1\}$ and $P$. The open subtoposes are these four sets, and the closed ones are $P$, $\{1, 2\}$, $\{2\}$ and $\varnothing$. So six subtoposes are open or closed, and $\{1\}$ and $\{0, 2\}$ are neither. For $u = \{0\}$, at the stage $2$, the two operators act on the four sieves as follows.

| sieve $S$ | $\varnothing$ | $\{0\}$ | $\{0, 1\}$ | $\{0, 1, 2\}$ |
|---|---|---|---|---|
| $u \Rightarrow S$ | $\varnothing$ | $\{0, 1, 2\}$ | $\{0, 1, 2\}$ | $\{0, 1, 2\}$ |
| $u \vee S$ | $\{0\}$ | $\{0\}$ | $\{0, 1\}$ | $\{0, 1, 2\}$ |

On the poset $V$ with $0 < 2$ and $1 < 2$, the down-sets are $\varnothing$, $\{0\}$, $\{1\}$, $\{0, 1\}$ and $P$. The open subtoposes give five subsets and the closed ones give $P$, $\{1, 2\}$, $\{0, 2\}$, $\{2\}$ and $\varnothing$. So all eight subtoposes are open or closed.
:::

The functions `Implies` and `Or` of the Go package compute both operators on any finite category, and the test `TestOpenOrClosed` confirms both counts.

## A subtopos with no point

::: example ex:lawt-no-point (Double negation on the line)
Let $\mathcal{E} = \mathsf{Sh}_{\neg\neg}(\mathsf{Sh}(\mathbb{R}))$ with the inclusion $i$. It is the smallest dense subtopos (@prop:lawt-dense), so $0$ and $1$ are sheaves, and they differ. So $\mathcal{E}$ is not trivial. Suppose that $p \colon \mathsf{Set} \to \mathcal{E}$ is a point. Then $q = i p$ is a point of $\mathsf{Sh}(\mathbb{R})$. By @thm:gmor-points-space it has an irreducible closed set $C$, with $q^\ast \mathsf{y}(W) \cong \mathsf{y}(1)$ exactly when $W$ meets $C$. If $C$ had two points $x \neq y$, then disjoint open sets $W \ni x$ and $W' \ni y$ would give $C = (C \setminus W) \cup (C \setminus W')$, with two smaller closed parts. An irreducible set is not empty, so $C = \{x\}$ for some $x$. Let $W = \mathbb{R} \setminus \{x\}$. Then $\neg\neg W = \mathbb{R}$, so $\mathsf{y}(W) \rightarrowtail 1$ is dense, and $\mathbf{a}$ sends it to an isomorphism by item 2 of @lem:lawt-operator-of-morphism, since $i$ has the operator $\neg\neg$ (@thm:lawt-embedding). So $q^\ast \mathsf{y}(W) = p^\ast \mathbf{a} \mathsf{y}(W) \cong 1$, but $W$ misses $C$. This is a contradiction, so $\mathcal{E}$ has no point. A space $Y$ gives $\mathsf{Sh}(Y)$ with a point for each $y \in Y$, and $\mathsf{Sh}(\varnothing)$ is trivial. So $\mathcal{E}$ is not equivalent to $\mathsf{Sh}(Y)$ for any space $Y$. @exr:lawt-no-map gives a second proof through the regular open sets.
:::

::: check chk:lawt-subtoposes
On the chain $0 < 1 < 2$, let $u = \{0, 1\}$. Write $u \Rightarrow S$ and $u \vee S$ for the four sieves $S$ on $2$, and find the subsets $X$ of the open and the closed subtopos.
:::
