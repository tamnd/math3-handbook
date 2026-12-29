---
title: Recovering both sides
---

The lattice and the space each determine the other. One lemma carries the compactness arguments for both directions, and @fig:prd-compactness shows its two steps.

::: lemma lem:prd-separate (Separating closed sets) {lean="none: Mathlib has exists_isClopen_upper_of_not_le at commit fc4f59e577f and no form of this lemma; the tie waits for Math3/A14/Ch04Priestley.lean"}
Let $X$ be a Priestley space. Let $\mathcal{U}$ be a set of clopen up-sets of $X$ that contains $\varnothing$ and $X$ and is closed under finite unions and intersections. Suppose that for all $x \not\le y$ some $U \in \mathcal{U}$ contains $x$ and not $y$. Let $A$ and $B$ be closed subsets of $X$ with $a \not\le b$ for all $a \in A$ and $b \in B$. Then some $U \in \mathcal{U}$ has $A \subseteq U$ and $U \cap B = \varnothing$.
:::

::: proof
If $A = \varnothing$, take $U = \varnothing$. If $B = \varnothing$, take $U = X$. Let both be nonempty. The sets $A$ and $B$ are compact by @thm:tcpt-closed-subset.

Fix $b \in B$. For each $a \in A$ we have $a \not\le b$, so some $U_a \in \mathcal{U}$ contains $a$ and not $b$. These open sets cover $A$, so finitely many of them cover $A$. Their union $V_b$ lies in $\mathcal{U}$, contains $A$, and misses $b$.

The open sets $X \setminus V_b$ with $b \in B$ cover $B$. So finitely many of them, for $b_1, \dots, b_m$, cover $B$. Then $U = V_{b_1} \cap \dots \cap V_{b_m}$ lies in $\mathcal{U}$ and contains $A$. A point $b \in B$ lies outside some $V_{b_i}$, so $U \cap B = \varnothing$.
:::

::: figure fig:prd-compactness {fig=a14-prd-compactness width=0.85}
The two uses of compactness. Left: for one point $b \in B$, finitely many clopen up-sets cover $A$ and miss $b$, and their union is $V_b$. Right: finitely many sets $V_{b_i}$ have an intersection $U$ that contains $A$ and misses $B$.
:::

::: corollary cor:prd-clopen-basis (Closed and open up-sets) {lean="none: Mathlib has exists_isClopen_upper_of_not_le at commit fc4f59e577f and no form of this result; the tie waits for Math3/A14/Ch04Priestley.lean"}
Let $X$ be a Priestley space.

1. Each closed up-set of $X$ is the intersection of the clopen up-sets that contain it.
2. Each open up-set of $X$ is the union of the clopen up-sets inside it.
:::

::: proof
The set $\operatorname{ClopUp} X$ contains $\varnothing$ and $X$, and it is closed under finite unions and intersections. By @def:prd-priestley-space it satisfies the separation hypothesis of @lem:prd-separate. Points are closed, since $X$ is Hausdorff (@prop:prd-hausdorff).

(1) Let $Z$ be a closed up-set and $y \notin Z$. If $z \in Z$ and $z \le y$, then $y \in Z$, since $Z$ is an up-set. So $z \not\le y$ for all $z \in Z$. The lemma with $A = Z$ and $B = \{y\}$ gives a clopen up-set that contains $Z$ and misses $y$.

(2) Let $O$ be an open up-set and $x \in O$. If $x \le b$, then $b \in O$. So $x \not\le b$ for all $b$ in the closed set $X \setminus O$. The lemma with $A = \{x\}$ and $B = X \setminus O$ gives a clopen up-set $U$ with $x \in U \subseteq O$.
:::

For a Priestley space $X$ and $x \in X$, put
$$ \varepsilon(x) = \{U \in \operatorname{ClopUp} X : x \in U\} . $$ {#eq:prd-epsilon}

::: theorem thm:prd-recover (Recovering both sides) {lean="none: Mathlib has PriestleySpace and Order.PFilter at commit fc4f59e577f and no form of this theorem; the tie waits for Math3/A14/Ch04Priestley.lean"}
1. Let $L$ be a bounded distributive lattice. The map $a \mapsto \widehat{a}$ is an isomorphism of $L$ onto $\operatorname{ClopUp} X(L)$.
2. Let $X$ be a Priestley space. For each $x \in X$ the set $\varepsilon(x)$ is a prime filter of $\operatorname{ClopUp} X$. The map $\varepsilon$ is a homeomorphism and an order isomorphism of $X$ onto $X(\operatorname{ClopUp} X)$. For each $U \in \operatorname{ClopUp} X$ the image $\varepsilon(U)$ is $\widehat{U}$.
:::

Part 1 needs that each clopen up-set of $X(L)$ is a set $\widehat{a}$, and @lem:prd-separate gives this. Part 2 needs that each prime filter of $\operatorname{ClopUp} X$ comes from a point, and compactness by closed sets gives this.

::: proof
(1) By @thm:prd-dual-space (2) the map is a bounded homomorphism into $\operatorname{ClopUp} X(L)$. Let $a \ne b$, say $a \not\le b$. By the remark after @thm:mdi-prime-ideal, some prime filter contains $a$ and not $b$, so $\widehat{a} \ne \widehat{b}$. Thus the map is injective.

It is onto. Let $U$ be a clopen up-set of $X(L)$, and let $\mathcal{U}$ be the set of the sets $\widehat{a}$. By @thm:prd-dual-space and its proof, $\mathcal{U}$ satisfies the hypotheses of @lem:prd-separate. Put $A = U$ and $B = X(L) \setminus U$, which are closed. If $F \in A$ and $G \in B$, then $F \not\subseteq G$, since $U$ is an up-set. So the lemma gives an $a$ with $U \subseteq \widehat{a}$ and $\widehat{a} \cap B = \varnothing$, that is, $\widehat{a} = U$.

(2) The set $\varepsilon(x)$ contains $X$, and it is an up-set closed under intersections. It does not contain $\varnothing$. If $x \in U \cup V$, then $x \in U$ or $x \in V$. So $\varepsilon(x)$ is a prime filter.

If $x \le y$, then each up-set that contains $x$ contains $y$, so $\varepsilon(x) \subseteq \varepsilon(y)$. If $x \not\le y$, the definition of a Priestley space gives a $U \in \varepsilon(x) \setminus \varepsilon(y)$. So $x \le y$ exactly when $\varepsilon(x) \subseteq \varepsilon(y)$, and $\varepsilon$ is injective by antisymmetry.

For $U \in \operatorname{ClopUp} X$ we have $\varepsilon^{-1}(\widehat{U}) = U$, and the inverse image of the complement of $\widehat{U}$ is $X \setminus U$. These sets are open, so $\varepsilon$ is continuous by @prop:tmap-subbasis-test.

Let $H$ be a prime filter of $\operatorname{ClopUp} X$. Let $\mathcal{K}$ be the family of the closed sets $U$ with $U \in H$ and $X \setminus V$ with $V \notin H$. Take $U_1, \dots, U_m \in H$ and $V_1, \dots, V_n \notin H$. Then $U = U_1 \cap \dots \cap U_m$ lies in $H$, with $U = X$ when $m = 0$. Since $H$ is prime, $V = V_1 \cup \dots \cup V_n$ is not in $H$, with $V = \varnothing$ when $n = 0$. If $U \setminus V$ were empty, then $U \subseteq V$ would put $V$ in $H$. So $\mathcal{K}$ has the finite intersection property. By @thm:tcpt-fip some $x$ lies in each member of $\mathcal{K}$. Then $H \subseteq \varepsilon(x)$, and no $V \notin H$ contains $x$. So $\varepsilon(x) = H$, and $\varepsilon$ is onto.

The space $X$ is compact, and $X(\operatorname{ClopUp} X)$ is Hausdorff by @thm:prd-dual-space and @prop:prd-hausdorff. So the continuous bijection $\varepsilon$ is a homeomorphism by @thm:tcpt-homeomorphism. Finally, $\varepsilon(x) \in \widehat{U}$ exactly when $x \in U$, and $\varepsilon$ is onto, so $\varepsilon(U) = \widehat{U}$.
:::

So, up to isomorphism, the bounded distributive lattices are the lattices $\operatorname{ClopUp} X$ of the Priestley spaces. The Priestley spaces are the dual spaces $X(L)$.

The proofs use choice in two ways. The prime ideal theorem (@thm:mdi-prime-ideal) gives prime filters in part 1, in @thm:prd-maps (4), @prop:prd-filters and @thm:prd-esakia. Tychonoff's theorem makes $2^L$ and $2^S$ compact in @thm:prd-dual-space and @ex:prd-cube. For Hausdorff factors its proof uses only the ultrafilter lemma (@sec:tych-proof), and G1 notes that this lemma is weaker than the axiom of choice (@sec:tych-choice). Cornish remarks that his proof of the isomorphism of categories, his Theorem 2.3, rests on two applications of the axiom of choice [@cornish1975, p. 331].

::: check chk:prd-recover

1. Let $X = \{x, y\}$ with the discrete topology and $x < y$. Find $\varepsilon(x)$ and $\varepsilon(y)$.
2. In @ex:prd-omega-dual, show without @thm:prd-recover that the set $N$ is no set $\widehat{c}$.
:::
