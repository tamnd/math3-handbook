---
title: Trees, products and codes
---

Three more consequences of the axiom belong to set theory itself. The first two say that $\mathrm{MA}(\aleph_1)$ removes the objects that $\mathbf{V} = \mathbf{L}$ builds. The third computes powers of cardinals.

## No Suslin line

In Section 3.7 the principle ◊ gave a Suslin tree, and so a Suslin line. Such a tree is itself a poset with the ccc, and this is its end.

::: theorem thm:itma-suslin (MA and Suslin's hypothesis)
If $\mathrm{MA}(\aleph_1)$ is true, then there is no Suslin line. So Suslin's hypothesis is true.
:::

::: proof
Suppose that there is a Suslin line. By @thm:gchl-suslin-line there is a Suslin tree, and by @lem:gchl-normal-tree there is a normal Suslin tree $T$. Turn it upside down: let $\mathbb{P}_T$ be the set $T$ with the order $s \le t$ if and only if $s = t$ or $s$ is above $t$ in the tree. The root is the largest condition. Two nodes have a common extension if and only if they are comparable in the tree. For the nodes below a given node form a chain. So an antichain of the poset is an antichain of the tree, and $\mathbb{P}_T$ has the ccc.

For $\alpha < \omega_1$ let $D_\alpha$ be the set of the nodes of height at least $\alpha$. Since $T$ is normal, each node has a node above it on each higher level (@def:gchl-normal-tree). So $D_\alpha$ is dense. By $\mathrm{MA}(\aleph_1)$ there is a filter $G$ that meets all these $\aleph_1$ sets. Any two elements of $G$ are compatible, so $G$ is a chain in $T$. It has nodes of arbitrarily large countable height, so it is uncountable. But a Suslin tree has no uncountable chain. This is a contradiction.
:::

## Many compatible conditions

An uncountable set in a ccc poset contains two compatible conditions. Under $\mathrm{MA}(\aleph_1)$ it contains uncountably many conditions that are pairwise compatible. We want a filter that contains uncountably many of the given conditions. For this we have to start in the right place: below some condition that never loses contact with the family.

::: lemma lem:itma-often (A condition that stays compatible)
Let $\mathbb{P}$ have the ccc, and let $(p_\alpha)_{\alpha < \omega_1}$ be a family of conditions. Then there is a $\beta < \omega_1$ such that each $q \le p_\beta$ is compatible with $p_\alpha$ for uncountably many $\alpha$.
:::

::: proof
Suppose that there is no such $\beta$. Then for each $\beta < \omega_1$ there is a $q_\beta \le p_\beta$ that is compatible with $p_\alpha$ for only countably many $\alpha$. So there is an $h(\beta) < \omega_1$ such that
$$ q_\beta \perp p_\alpha \quad \text{for all } \alpha \ge h(\beta) . $$ {#eq:itma-lost}
Choose $\beta_\xi$ for $\xi < \omega_1$ by recursion: let $\beta_\xi$ be the least ordinal that is at least $h(\beta_\eta)$ for each $\eta < \xi$. This is a countable ordinal. Let $\eta < \xi$. By @eq:itma-lost, $q_{\beta_\eta}$ is incompatible with $p_{\beta_\xi}$, and so with the stronger condition $q_{\beta_\xi}$. Hence the conditions $q_{\beta_\xi}$ with $\xi < \omega_1$ are pairwise incompatible. They are also pairwise different, since a condition is compatible with itself. So they form an uncountable antichain. This contradicts the ccc.
:::

::: lemma lem:itma-knaster (Uncountably many compatible conditions)
Assume $\mathrm{MA}(\aleph_1)$. Let $\mathbb{P}$ have the ccc, and let $(p_\alpha)_{\alpha < \omega_1}$ be a family of conditions. Then there are a filter $G$ on $\mathbb{P}$ and an uncountable $K \subseteq \omega_1$ with $p_\alpha \in G$ for all $\alpha \in K$. In particular the $p_\alpha$ with $\alpha \in K$ are pairwise compatible.
:::

::: proof
Take $\beta$ as in @lem:itma-often, and let $\mathbb{Q} = \{q \in \mathbb{P} : q \le p_\beta\}$, with the largest condition $p_\beta$. A common extension of two elements of $\mathbb{Q}$ is in $\mathbb{Q}$. So $\mathbb{Q}$ has the ccc. For $\gamma < \omega_1$ let
$$ D_\gamma = \{q \in \mathbb{Q} : q \le p_\alpha \text{ for some } \alpha \ge \gamma\} . $$
Each $q \in \mathbb{Q}$ is compatible with $p_\alpha$ for some $\alpha \ge \gamma$, and a common extension is in $D_\gamma$. So $D_\gamma$ is dense in $\mathbb{Q}$. By $\mathrm{MA}(\aleph_1)$ there is a filter $H$ on $\mathbb{Q}$ that meets each $D_\gamma$. Let $G$ be the set of all conditions of $\mathbb{P}$ that are above some element of $H$. This is a filter on $\mathbb{P}$. The set $K = \{\alpha : p_\alpha \in G\}$ contains an ordinal $\alpha \ge \gamma$ for each $\gamma < \omega_1$, so it is uncountable.
:::

This keeps a promise of Section 7.6: under $\mathrm{MA}(\aleph_1)$ each poset with the ccc has the Knaster property (@def:pcar-knaster). So products are safe.

::: theorem thm:itma-product (MA and products)
Assume $\mathrm{MA}(\aleph_1)$. If $\mathbb{P}$ and $\mathbb{Q}$ have the ccc, then $\mathbb{P} \times \mathbb{Q}$ has the ccc.
:::

::: proof
Let $(p_\alpha, q_\alpha)$ with $\alpha < \omega_1$ be conditions of the product. We show that two of them are compatible. By @lem:itma-knaster there is an uncountable $K \subseteq \omega_1$ such that the $p_\alpha$ with $\alpha \in K$ are pairwise compatible. Since $\mathbb{Q}$ has the ccc, there are $\alpha \ne \beta$ in $K$ such that $q_\alpha$ and $q_\beta$ are compatible. (If $q_\alpha = q_\beta$, this is true as well.) So $(p_\alpha, q_\alpha)$ and $(p_\beta, q_\beta)$ are compatible.
:::

Without MA this can fail. If $T$ is a normal Suslin tree, then $\mathbb{P}_T \times \mathbb{P}_T$ does not have the ccc (@prop:pcar-suslin-square). So the theorem gives a second proof of @thm:itma-suslin.

## Almost disjoint sets

How many subsets does a set of size $\aleph_1$ have? There are $2^{\aleph_1}$, and this is at least $2^{\aleph_0}$. We show that under $\mathrm{MA}(\aleph_1)$ the two numbers are equal. For this we code each subset of $\omega_1$ by *one* subset of $\omega$. The code uses a family of infinite sets of natural numbers that hardly meet each other.

::: definition def:itma-almost-disjoint (Almost disjoint family)
Let $C$ be a countable set. An **almost disjoint family** on $C$ is a set $\mathcal{A}$ of infinite subsets of $C$ such that $A \cap B$ is finite for all $A \ne B$ in $\mathcal{A}$.
:::

A family of pairwise *disjoint* nonempty subsets of a countable set is countable. An almost disjoint family can be much larger.

::: lemma lem:itma-branches (Branches of the binary tree)
There is an almost disjoint family of size $2^{\aleph_0}$ on $\omega$.
:::

::: proof
Let $C = 2^{<\omega}$ be the set of all finite sequences of zeros and ones. For $x \in 2^\omega$ let
$$ A_x = \{x \restriction n : n \in \omega\} , $$
the branch that $x$ makes in the binary tree. It is infinite. Let $x \ne y$, and let $k$ be the first place with $x(k) \ne y(k)$. Then $x \restriction n = y \restriction n$ if and only if $n \le k$. So $A_x \cap A_y$ has exactly $k + 1$ elements. The set $C$ is countable, and a one-to-one map from $C$ onto $\omega$ carries the family to $\omega$.
:::

::: figure fig:itma-almost-disjoint {fig=f9-itma-almost-disjoint width=0.9}
Two branches of the binary tree. They have the three nodes $\emptyset$, $0$ and $01$ in common. After the first place where the two sequences differ, they have no common node.
:::

@fig:itma-almost-disjoint shows two members. Now let $\mathcal{A}$ be an almost disjoint family on $C$, and let $X \subseteq C$. The set $X$ divides the family into two parts: the members that $X$ meets in a finite set, and the others. So $X$ is a code for the subset
$$ \mathcal{A}_X = \{A \in \mathcal{A} : A \cap X \text{ is finite}\} $$ {#eq:itma-code}
of $\mathcal{A}$.

::: example ex:itma-ones (A code by hand)
Let $\mathcal{A}$ be the family of all branches $A_x$, and let $X$ be the set of the finite sequences whose last entry is $1$. A node $x \restriction (n + 1)$ is in $X$ if and only if $x(n) = 1$. So $A_x \cap X$ is finite if and only if $x$ has only finitely many ones. The one set $X$ codes a countable set of branches, among $2^{\aleph_0}$ of them. In @fig:itma-coding the leftmost branch meets $X$ nowhere, and the rightmost branch lies in $X$ from the second node on.
:::

::: figure fig:itma-coding {fig=f9-itma-coding width=0.95}
The set $X$ of the nodes that end in $1$, drawn as filled squares. The branch of $000\dots$ does not meet $X$, and the branch of $1000\dots$ meets it once. The branches of $0101\dots$ and $111\dots$ meet $X$ infinitely many times.
:::

Which subsets of $\mathcal{A}$ have a code? If $\mathcal{A}$ has $2^{\aleph_0}$ members, then not all: there are only $2^{\aleph_0}$ sets $X$, and $\mathcal{A}$ has more subsets. For smaller families MA gives a code for each subset.

::: theorem thm:itma-almost-disjoint (Almost disjoint coding)
Assume $\mathrm{MA}(\kappa)$ for an infinite cardinal $\kappa$.

1. Let $\mathcal{A}$ be an almost disjoint family on $\omega$ with $|\mathcal{A}| \le \kappa$, and let $\mathcal{B} \subseteq \mathcal{A}$. Then there is a set $X \subseteq \omega$ such that $X \cap A$ is finite for each $A \in \mathcal{B}$, and $X \cap A$ is infinite for each $A \in \mathcal{A} \setminus \mathcal{B}$.
2. $2^\kappa = 2^{\aleph_0}$.
:::

::: proof
*Part 1.* A condition is a pair $(s, F)$, where $s$ is a finite subset of $\omega$ and $F$ is a finite subset of $\mathcal{B}$. The set $s$ is a part of $X$. The set $F$ is a promise: no new element of $X$ will be in a member of $F$. So let $(s', F') \le (s, F)$ if
$$ s \subseteq s', \qquad F \subseteq F', \qquad (s' \setminus s) \cap B = \emptyset \text{ for each } B \in F . $$
This is a reflexive and transitive relation, and $(\emptyset, \emptyset)$ is the largest condition.

*The ccc.* The condition $(s, F \cup F')$ extends $(s, F)$ and $(s, F')$. There are only countably many finite sets $s$. So the poset has the ccc.

*Dense sets.* For $B \in \mathcal{B}$ let $D_B$ be the set of the conditions $(s, F)$ with $B \in F$. It is dense, since $(s, F \cup \{B\}) \le (s, F)$. For $A \in \mathcal{A} \setminus \mathcal{B}$ and $n \in \omega$ let $E_{A, n}$ be the set of the conditions $(s, F)$ for which $s \cap A$ has an element larger than $n$. It is dense too. Given $(s, F)$, the set $A \cap B$ is finite for each of the finitely many $B \in F$, since $A \ne B$. So the infinite set $A$ has an element $k > n$ that is in no $B \in F$ and not in $s$. Then $(s \cup \{k\}, F) \le (s, F)$ is in $E_{A, n}$.

*The code.* These are at most $\kappa$ dense sets. Let $G$ be a filter that meets them all, and let $X$ be the union of all $s$ with $(s, F) \in G$. If $A \in \mathcal{A} \setminus \mathcal{B}$, then $X \cap A$ is infinite because of the sets $E_{A, n}$. Let $B \in \mathcal{B}$. There is an $(s, F) \in G$ with $B \in F$. We claim $X \cap B \subseteq s$. Let $k \in X \cap B$, say $k \in s'$ with $(s', F') \in G$. Let $(s'', F'') \in G$ be a common extension of $(s, F)$ and $(s', F')$. Then $k \in s''$. Since $B \in F$, no element of $s'' \setminus s$ is in $B$. So $k \in s$.

*Part 2.* We have $\kappa < 2^{\aleph_0}$ by @prop:itma-bounds. So by @lem:itma-branches there is an almost disjoint family $\mathcal{A}$ on $\omega$ with exactly $\kappa$ members. By part 1 the map $X \mapsto \mathcal{A}_X$ of @eq:itma-code goes from $\mathcal{P}(\omega)$ *onto* $\mathcal{P}(\mathcal{A})$. So $2^\kappa \le 2^{\aleph_0}$. The other direction is $\aleph_0 \le \kappa$.
:::

::: corollary cor:itma-regular (The continuum under MA)
Assume $\mathrm{MA}$. Then $2^\kappa = 2^{\aleph_0}$ for each infinite cardinal $\kappa < 2^{\aleph_0}$, and $2^{\aleph_0}$ is a regular cardinal.
:::

::: proof
The first part is the theorem. Let $\kappa = \operatorname{cf}(2^{\aleph_0})$, and suppose $\kappa < 2^{\aleph_0}$. Then $2^\kappa = 2^{\aleph_0}$, so $\operatorname{cf}(2^\kappa) = \operatorname{cf}(2^{\aleph_0}) = \kappa$. But $\operatorname{cf}(2^\kappa) > \kappa$ by @cor:cof-cof-power. This is a contradiction.
:::

So MA excludes the value $2^{\aleph_0} = \aleph_{\omega_1}$, which the method of Section 6.5 allows. And under MA and not CH we have $2^{\aleph_0} = 2^{\aleph_1}$, which contradicts GCH in a second place.

::: pitfall
In the theorem the *order* of the quantifiers is important. For each subset $\mathcal{B}$ of $\mathcal{A}$ there is one poset, and one use of MA gives one code. We never ask for a filter that works for all $\mathcal{B}$ at the same time.
:::

::: check chk:itma-consequences
1. In the poset of @thm:itma-almost-disjoint let $B_0 \in \mathcal{B}$ be the set of the even numbers. Are $(\{1\}, \{B_0\})$ and $(\{1, 4\}, \emptyset)$ compatible? And $(\{1, 3\}, \emptyset)$ in place of the second one?
2. How many elements does $A_x \cap A_y$ have for $x = 0011000\dots$ and $y = 0010111\dots$?
3. Where does the proof of @thm:itma-suslin use that $T$ is normal?
4. Assume $\mathrm{MA}(\aleph_1)$. Does each family of $\aleph_1$ conditions in $\operatorname{Fn}(\omega_1, \omega_1)$ contain uncountably many pairwise compatible ones?
:::
