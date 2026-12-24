---
title: Solutions
---

## Check yourself

::: answer chk:cnch-opening
1. Exactly one: add the pair $((1, 1), 1)$. In column $0$ both rows are decided and agree. In column $2$ both places are empty, and one new pair does not show a difference there.
2. Let $s$ be a finite sequence. The set of the conditions $p$ for which some $\alpha < \kappa$ satisfies $p(\alpha, i) = s(i)$ for all $i < |s|$ is in $M$. It is dense, since we can write $s$ into a row that is empty in the given condition. So $G$ meets it.
3. For example, "what is the pair $(g(0, 0), g(0, 1))$?" The four conditions are $\{((0, 0), i), ((0, 1), j)\}$ with $i, j \in \{0, 1\}$.
4. The first and the third are true. For the first, an ordinal that is countable in $M$ is countable in $M[G]$, so $\omega_1^{M[G]}$ is not smaller. For the third, $\omega_2^M$ is a subset of the countable set $M$. The second is false for $\operatorname{Fn}(\omega, \omega_1^M)$.
:::

::: answer chk:cnch-delta-system
1. The sets $\{1, 2, 3\}, \{1, 5, 6\}, \{1, 7, 8\}$ form a Δ-system with the root $\{1\}$. In place of $\{1, 2, 3\}$ we can also take $\{1, 2, 4\}$ or $\{1, 3, 4\}$.
2. Take the $\alpha = \omega^2 \cdot \gamma$ with $\gamma < \omega_1$. If $\alpha < \beta$ are two of them, then $\alpha + \omega < \beta$, so $B_\alpha \cap B_\beta = \emptyset$. The root is empty. No uncountable Δ-system in this family has a nonempty root, since each point is in only countably many of the sets.
3. In the sentence "there are only countably many functions from $R$ to $J$".
4. The first one has it, since $J = \omega$ is countable. The second one does not have it, by part 2 of the proposition. That $I = 3$ is finite does not help.
:::

::: answer chk:cnch-cardinals
1. $F(2) = \{1\}$, since $p$ decides the first two entries of row $2$. $F(5) = \{0, 1, 2, 3\}$, since the first $1$ is in column $3$ or before it.
2. In the choice of the conditions $q_b$. In the theorem we also use that a countable union of countable sets is countable.
3. The set $F(a)$ has at most $\aleph_1$ elements in $M$. For $\kappa = \omega_1^M$ step 1 fails, since a subset of $\omega_1$ of size $\aleph_1$ can be unbounded. For $\kappa = \omega_2^M$ it works: a set of size $\aleph_1$ is bounded in the regular cardinal $\omega_2$. So this poset preserves $\omega_2^M$ and all larger cardinals.
4. No. Let $X \in M[G]$ be the range of a function $f: \omega \to \beta$ for an ordinal $\beta \in M$. By the lemma, $X \subseteq \bigcup_n F(n)$. This set is in $M$, and it is countable in $M$.
:::

::: answer chk:cnch-theorem
1. $M[G]$ is a model of ZFC with the same cardinals as $M$, and $2^{\aleph_0} \ge \aleph_2$ is true in it. Even $2^{\aleph_0} \ge \aleph_7$ is true, since the $\aleph_7$ reals of $M$ are still there. So CH is false in $M[G]$, as it was in $M$.
2. It needs relativization and absoluteness (Sections 1.2 to 1.5), countable transitive models (Section 1.7), and posets and generic filters (Chapter 4). It also needs names, the forcing theorem and the step to consistency (Chapter 5), and Sections 6.1 to 6.3. It does not need Chapters 2 and 3. The model $\mathbf{L}$ is only used for the other half.
3. The reals of $M[G]$ are countable for us, because we have a list of them outside of $M[G]$. The sentence $2^{\aleph_0} \ge \aleph_2$ says that $M[G]$ itself contains no list of its reals of length $\omega_1$.
4. They are not the same. The second one is true, since "CH or $\neg$CH" is a logical truth. The first one is false if ZF is consistent, by @thm:cnch-independence.
:::

::: answer chk:cnch-value
1. We take $\kappa = \omega_9^M$ rows. In $M$ we have $\aleph_5^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = \aleph_5$. Hausdorff's formula gives $\aleph_6^{\aleph_0} = \aleph_6 \cdot \aleph_5 = \aleph_6$, and after three more steps $\aleph_9^{\aleph_0} = \aleph_9$.
2. The poset is countable, so it has at most $2^{\aleph_0} = \aleph_1$ antichains, and there are at most $\aleph_1^{\aleph_0} = \aleph_1$ nice names. There are exactly $\aleph_1$, since the names $\check{x}$ for $x \subseteq \omega$ in $M$ are nice. So $2^{\aleph_0} = \aleph_1$ in the extension.
3. $\aleph_{\omega_1}$ has cofinality $\omega_1$, and $\aleph_{\omega_1 + 1}$ is regular. Both are possible. $\aleph_{\omega + \omega}$ and $\aleph_{\omega_1 + \omega}$ have cofinality $\omega$, and they are impossible.
4. In the count of the antichains: a countable subset of $\mathbb{P}$ is the range of a function $\omega \to \mathbb{P}$. Without the ccc we know only that there are at most $2^\kappa$ antichains, and we get the bound $2^\kappa$ for the continuum. This is larger than $\kappa$.
:::

::: answer chk:cnch-force-ch
1. The function $g_\alpha$ is a real of $M[G]$, so it is in $M$ by part 1. Directly: the set of the conditions that decide all places $\omega \cdot \alpha + n$ with $n \in \omega$ is dense, and $G$ meets it. The part of such a condition at these places is in $M$.
2. Let $p_\beta$ be the function on $\beta$ with the constant value $0$, for $\beta < \omega_1$. A common extension would have the domain $\omega_1$, which is not countable in $M$.
3. A condition is a function from a countable subset of $\omega_1$ to $2$. It is a countable subset of $\omega_1 \times 2$. So there are at most $\aleph_1^{\aleph_0} = \aleph_1$ conditions, and exactly $\aleph_1$.
4. We can choose the sequence $(p_n)$ and the values $a_n$. But the union $\bigcup_n p_n$ can have an infinite domain, and then it is not a condition.
:::

::: answer chk:cnch-cohen-reals
1. The first and the third are thin trees: from $s$ go to $s1111$, or to $s11$. The second is a tree, but it is not thin, since it contains all extensions of $0$.
2. Yes for $c'$. Let $T \in M$ be thin. A condition decides finitely many entries of $c'$. We extend these entries to a sequence $t \notin T$ and write $t$ on the even places. So by density $c' \notin [T]$. No for $c''$: the sequences with $0$ at all odd places form a thin tree in $M$, and $c''$ is a branch of it.
3. The measure is $2^{-6}$. There are $0 + 1 + 2 + 3 + 4 + 5 = 15$ places before $I_5$, so the proof uses $2^{15} = 32768$ sets $N_s$ with $|s| = 21$.
4. Let $h(n) = \max(h_1(n), h_2(n))$. This function is in $M[c]$. By part 2 of @prop:cnch-no-dominating it does not dominate all functions of $M$. So some $f \in M$ satisfies $f(n) > h(n)$ for infinitely many $n$.
:::

::: answer chk:cnch-symmetric
1. $\pi(q) = \{((1, 0), 1), ((0, 0), 0), ((2, 5), 1)\}$. The two conditions are incompatible, since they differ at the place $(0, 0)$. The proof exchanges $n$ only with a row $n'$ that is *empty* in $q$.
2. $\{2, 7\}$ and $\{0, 1, 2\}$. For the second name: a permutation that keeps $\{0, 1, 2\}$ as a set moves the name to itself, and a permutation that sends $0$ to $3$ does not. A support $E$ must be such that each $\pi \in \operatorname{fix}(E)$ keeps the set $\{0, 1, 2\}$. Let $i \in \{0, 1, 2\}$ be a number that is not in $E$, and take a $k \ge 3$ that is not in $E$. The exchange of $i$ and $k$ is in $\operatorname{fix}(E)$, and it moves the name. So $E$ contains all three.
3. The value is this set. The name has no support: for each finite $E$ there are an even and an odd number outside $E$, and their exchange moves the name.
4. No. The names $\dot{a}_n \in \operatorname{dom}(\dot{A})$ do not have the support $\emptyset$. So $\dot{A}$ has a support, but it is not *hereditarily* symmetric.
:::

::: answer chk:cnch-computing
1. At the first pair $\{1, 2\}, \{1, 3\}$. The root is $\{1\}$, and the list $F_R$ contains $\{1, 2\}, \{1, 3\}, \{1, 4\}$. Their rests are disjoint.
2. The triples $035, 045, 125, 145, 235$ have the rests $03, 04, 12, 14, 23$. They form the cycle $0 - 3 - 2 - 1 - 4 - 0$.
3. $(9^2 - 7^2) \cdot 3^2 = 32 \cdot 9 = 288$.
4. $2^m$. Such a condition decides both entries in each column, and the two entries are equal. If one entry of a column is missing, then we can choose it so that the rows differ.
:::

## Exercises

::: solution exr:cnch-chain
The sets $\{1, 2\}, \{3, 4\}, \{5, 6\}$ are pairwise disjoint. So they form a Δ-system with the empty root.

The root of a system with three members cannot be nonempty: a point of the root lies in all members, and each point lies in at most two of the seven sets. So the members of such a system are pairwise disjoint, and $k$ members need $2k$ points. There are $8$ points, so $k \le 4$. The sets $\{1, 2\}, \{3, 4\}, \{5, 6\}, \{7, 8\}$ show that $4$ is possible.
:::

::: solution exr:cnch-countable-family
1. Let $B_n = \{0, \dots, n\}$, and let $i < j < k$. Then $B_i \cap B_j = B_i$ and $B_j \cap B_k = B_j$. These sets are different, so the three sets are no Δ-system.
2. We go through the proof of @lem:cnch-delta-system with "infinite" in place of "uncountable", and with "finite" in place of "countable". There are only $n + 1$ possible sizes. So infinitely many of the sets have the same size, and we can suppose that all have the size $n$. We use induction on $n$. For $n = 0$ take $J = I$.

   Let $n > 0$. If some point $x$ lies in infinitely many $A_i$, then take $x$ away from these sets, use the induction hypothesis, and put $x$ into the root. If each point lies in only finitely many $A_i$, then choose $i_0, i_1, i_2, \dots$ one after the other. The set $A_{i_0} \cup \dots \cup A_{i_{k - 1}}$ is finite, so only finitely many $A_i$ meet it. So there is an $i_k$ such that $A_{i_k}$ is disjoint from it. The sets $A_{i_k}$ are pairwise disjoint and nonempty, and $J = \{i_k : k \in \omega\}$ is infinite.

   The bound is used in the first step. A finite union of finite sets is finite. If all sizes are possible, then each size can occur only once, as in part 1.
:::

::: solution exr:cnch-collapse-antichain
The conditions $\{(0, \alpha)\}$ with $\alpha < \omega_1$ are pairwise incompatible, and there are $\aleph_1$ of them.

For the second antichain take all functions from $\{0, 1\}$ to $\omega_1$, that is the conditions $\{(0, \alpha), (1, \beta)\}$ with $\alpha, \beta < \omega_1$. Two different ones differ at $0$ or at $1$, so they are incompatible. There are $\aleph_1 \cdot \aleph_1 = \aleph_1$ of them. The antichain is maximal: each condition $p$ can be extended to a condition $q$ with $\{0, 1\} \subseteq \operatorname{dom}(q)$, and $q$ extends $q \restriction \{0, 1\}$. So $p$ is compatible with a member.

A condition is a finite subset of $\omega \times \omega_1$. This set has size $\aleph_1$, and it has $\aleph_1$ finite subsets. So the whole poset has size $\aleph_1$.
:::

::: solution exr:cnch-aleph-three
The cardinal $\omega_3^M$ is regular in $M$, so its cofinality is uncountable, and GCH gives $\aleph_3^{\aleph_0} = \aleph_3$ in $M$ (part 3 of @prop:cof-gch-powers). By @thm:cnch-continuum, $2^{\aleph_0} = \aleph_3$ in $M[G]$.

In $M$ there is a bijection between $\omega_1$ and the set of the reals of $M$. It is in $M[G]$, and $\omega_1$ is the same there. So exactly $\aleph_1$ reals of $M[G]$ are in $M$. If only $\aleph_2$ or fewer were not in $M$, then $M[G]$ would have at most $\aleph_1 + \aleph_2 = \aleph_2$ reals. So $\aleph_3$ reals are not in $M$.
:::

::: solution exr:cnch-power-omega-one
The cardinals of $M$ and $M[G]$ are the same. By @thm:cnch-continuum we have $2^{\aleph_0} = \aleph_2$ in $M[G]$, so $2^{\aleph_1} \ge \aleph_2$.

For the other direction we count nice names for subsets of $\omega_1$ in $M$. There are $\aleph_2$ conditions, and each antichain is countable. So there are at most $\aleph_2^{\aleph_0} = \aleph_2$ antichains. A nice name for a subset of $\omega_1$ is a sequence of antichains of length $\omega_1$. So there are at most $\aleph_2^{\aleph_1}$ nice names, and this is $\aleph_2$ by part 3 of @prop:cof-gch-powers, since $\aleph_1 < \operatorname{cf} \aleph_2$. By @prop:fnam-nice-names each subset of $\omega_1$ in $M[G]$ is the value of one of these names. The list of the names is in $M$, so in $M[G]$ there is a map from $\omega_2$ onto $\mathcal{P}(\omega_1)$.

*The value of $2^{\aleph_2}$.* In the same way there are at most $\aleph_2^{\aleph_2} = \aleph_3$ nice names for subsets of $\omega_2$, by GCH in $M$. So $2^{\aleph_2} \le \aleph_3$ in $M[G]$, and by Cantor's theorem $2^{\aleph_2} = \aleph_3$.
:::

::: hint exr:cnch-aleph-omega-rows
In $M[G]$ we have $2^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} \ge \kappa^{\aleph_0}$.
:::

::: solution exr:cnch-aleph-omega-rows
1. Let $\mu$ be the cardinal that $M$ calls $\kappa^{\aleph_0}$. Cardinals are the same in $M$ and $M[G]$.

   *At most $\mu$.* In $M$ there are $\kappa$ conditions, at most $\mu$ antichains, and at most $\mu^{\aleph_0} = \mu$ nice names for subsets of $\omega$. As in the proof of @thm:cnch-continuum, $2^{\aleph_0} \le \mu$ in $M[G]$.

   *At least $\mu$.* We work in $M[G]$. By @thm:cnch-not-ch, $2^{\aleph_0} \ge \kappa$. So $2^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} \ge \kappa^{\aleph_0}$, where the last power is the one of $M[G]$. The set of all functions from $\omega$ to $\kappa$ contains the functions that are in $M$, and these are $\mu$ many. So $\kappa^{\aleph_0} \ge \mu$.
2. By part 1 we compute $\aleph_\omega^{\aleph_0}$ in $M$. It is at least $2^{\aleph_0} = \aleph_{\omega + 5}$. It is at most $\aleph_{\omega + 5}^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = \aleph_{\omega + 5}$. So $2^{\aleph_0} = \aleph_{\omega + 5}$ in $M[G]$: the new rows do not change the continuum.
:::

::: hint exr:cnch-perfect-set
The conditions $\operatorname{Fn}(2^{< \omega}, 2^{< \omega})$ give a function $d$ that writes a finite word at each node of the tree $2^{< \omega}$. Read the words along a branch $y$, and write the digits of $y$ between them.
:::

::: solution exr:cnch-perfect-set
*A generic function $d$.* Let $\mathbb{Q} = \operatorname{Fn}(2^{< \omega}, 2^{< \omega})$. This poset and $\operatorname{Fn}(\omega, 2)$ are countable in $M$, and in both each condition has two incompatible extensions. By @thm:fpos-countable-atomless, applied in $M$, there are dense embeddings of $\omega^{< \omega}$ into both posets. By @prop:fnam-dense-embedding, used twice, there is a filter $H$ on $\mathbb{Q}$ that is generic over $M$ with $M[H] = M[c]$. Let $d = \bigcup H$. It is a function from $2^{< \omega}$ to $2^{< \omega}$.

*The tree.* For $s \in 2^n$ let $w(s)$ be the finite word
$$ w(s) = d(\emptyset)\; s(0)\; d(s \restriction 1)\; s(1)\; d(s \restriction 2) \dots s(n - 1)\; d(s) . $$
If $s \subseteq s'$, then $w(s) \subseteq w(s')$. The words $w(s0)$ and $w(s1)$ start with $w(s)0$ and $w(s)1$, so they are incompatible. Let $T \in M[c]$ be the set of all initial pieces of the words $w(s)$. It is a tree, and each element of it is an initial piece of some $w(s)$, so it has the incompatible extensions $w(s0)$ and $w(s1)$ in $T$. So $T$ is perfect.

*The branches.* Let $x \in [T]$. For each $n$ the word $w(s)$ for one $s \in 2^n$ is an initial piece of $x$. To see this, use induction on $n$. The case $n = 0$ is true, since each long element of $T$ starts with $d(\emptyset)$. If $w(s) \subseteq x$ with $s \in 2^n$, then the next digit $i$ of $x$ gives $w(si) \subseteq x$, as each long element of $T$ that starts with $w(s)i$ starts with $w(si)$.

*Each branch is a Cohen real.* Let $S \in M$ be a thin tree. Let $D$ be the set of the conditions $p \in \mathbb{Q}$ for which there is an $n$ with two properties. The condition $p$ decides $d$ on all sequences of length at most $n$, and the words $w(s)$ that $p$ gives for $s \in 2^n$ are all outside $S$. The set $D$ is in $M$. We show that it is dense. Let $p$ be a condition. Choose $n$ larger than the length of each sequence in $\operatorname{dom}(p)$. Extend $p$ with the value $\emptyset$ to all sequences of length less than $n$ where it is not defined. Now for each of the $2^n$ sequences $s \in 2^n$ the word $w(s)$ is known up to its last part $d(s)$. As $S$ is thin, we can choose $d(s)$ such that $w(s) \notin S$. The new condition is in $D$.

So $H$ meets $D$. Let $n$ be the number for this condition. Each $x \in [T]$ starts with $w(s)$ for some $s \in 2^n$, and $w(s) \notin S$. So $x \notin [S]$. This is true for each thin $S \in M$, and by @thm:cnch-cohen-real $x$ is a Cohen real over $M$.
:::

::: solution exr:cnch-null-sets
1. We show that $T$ is thin. If not, then all extensions of some $s$ are in $T$, and $N_s \subseteq [T]$ by the proof of @lem:cnch-nowhere-dense. Then $N_s$ has measure zero. The map $x \mapsto \sum_n x(n) 2^{-n-1}$ sends $N_s$ onto a closed interval of length $2^{-|s|}$, and it sends sets of measure zero to sets of measure zero. This contradicts @thm:leb-interval-not-null. So $T$ is thin, and $c \notin [T]$ by @thm:cnch-cohen-real.
2. Let $I_n$ be the blocks in the proof of @prop:cnch-ground-null. Let $Z_n$ be the set of the $x \in 2^\omega$ with $x(k) = 0$ for all $k \in I_n$, and let
   $$ H = \bigcap_m \bigcup_{n \ge m} Z_n . $$
   The set $Z_n$ is a finite union of sets $N_s$, and their measures have the sum $2^{-(n + 1)}$. So $\bigcup_{n \ge m} Z_n$ is covered by sets $N_s$ with the sum $2^{-m}$, and $H$ has measure zero. The sequence whose member $m$ is a list of these finite words $s$ is in $M$, since it is defined there. This is the code. Now $c \in H$: for each $m$ the set of the conditions $p$ with $p(k) = 0$ for all $k \in I_n$, for some $n \ge m$, is dense and in $M$.

   So "in no null set with a code in $M$" is false for Cohen reals. Reals with this other property are called *random reals* over $M$. They come from another poset.
:::

::: solution exr:cnch-ch-stays
A bijection $\omega \times \omega \to \omega$ in $M$ gives an isomorphism between $\operatorname{Fn}(\omega \times \omega, 2)$ and $\operatorname{Fn}(\omega, 2)$ in $M$. So $M[c]$ is an extension as in @exr:cnch-aleph-omega-rows with $\kappa = \omega$. By part 1 of that exercise, $2^{\aleph_0}$ of $M[c]$ is the cardinal that $M$ calls $\aleph_0^{\aleph_0}$, and this is $2^{\aleph_0}$ of $M$.

If CH is true in $M$, then $2^{\aleph_0} = \aleph_1$ in $M$ and in $M[c]$, and $\aleph_1$ is the same cardinal in both. The set $2^\omega \cap M$ has the size $\aleph_1 = 2^{\aleph_0}$ in $M[c]$, by a bijection in $M$. It has measure zero by @prop:cnch-ground-null. So the old reals are as many as all reals, and they are a set of measure zero.
:::

::: hint exr:cnch-stationary
Approximate the function that sends $\alpha$ to the least element of $C$ above $\alpha$.
:::

::: solution exr:cnch-stationary
By @thm:cnch-ccc-cardinals, $\omega_1$ is the same ordinal in $M$ and in $M[G]$.

1. In $M[G]$ let $f(\alpha)$ be the least element of $C$ above $\alpha$, for $\alpha < \omega_1$. By @lem:cnch-approximation there is an $F \in M$ such that $f(\alpha) \in F(\alpha) \subseteq \omega_1$ and $F(\alpha)$ is countable in $M$. We work in $M$. A countable subset of $\omega_1$ is bounded, so there is an $h(\alpha) < \omega_1$ above all elements of $F(\alpha)$. Let
   $$ D = \{\delta < \omega_1 : \delta > 0 \text{ is a limit ordinal, and } h(\alpha) < \delta \text{ for each } \alpha < \delta\} . $$
   A supremum of elements of $D$ that is less than $\omega_1$ is in $D$. So $D$ is closed. To see that $D$ is unbounded, let $\delta_0 < \omega_1$. Choose $\delta_{n + 1} > \delta_n$ above all $h(\alpha)$ with $\alpha \le \delta_n$. This is possible, since these are countably many ordinals. Then $\sup_n \delta_n \in D$. So $D$ is a club in $M$. It is a club in $M[G]$ too, since being closed and unbounded in $\omega_1$ is a $\Delta_0$ property of $D$ and $\omega_1$.

   Let $\delta \in D$. For $\alpha < \delta$ we have $\alpha < f(\alpha) < h(\alpha) < \delta$, and $f(\alpha) \in C$. So $C$ is unbounded in $\delta$, and $\delta \in C$ since $C$ is closed. Hence $D \subseteq C$.
2. Let $C \in M[G]$ be a club in $\omega_1$. Take $D$ from part 1. As $S$ is stationary in $M$, the set $S \cap D$ is not empty. So $S \cap C$ is not empty.
:::

::: hint exr:cnch-diamond
Given names for a set $A \subseteq \omega_1$ and a club $C$, build $p_0 \ge p_1 \ge \dots$ so that $q = \bigcup_n p_n$ knows $A \cap \delta$ and forces $\delta \in C$, where $\delta$ is a limit ordinal with $\operatorname{dom}(q) \subseteq \delta$. What can you still add to $q$?
:::

::: solution exr:cnch-diamond
By part 1 of @thm:cnch-force-ch, $\omega_1$ is the same in $M$ and $M[G]$. The sequence $(A_\alpha)$ is defined from $g$, so it is in $M[G]$, and $A_\alpha \subseteq \alpha$. Let $A \subseteq \omega_1$ and let $C$ be a club in $\omega_1$, both in $M[G]$. We look for a $\delta \in C$ with $A \cap \delta = A_\delta$.

Let $\dot{A}$ and $\dot{C}$ be names for the two sets, and let $p \in G$ force that $\dot{A} \subseteq \check{\omega}_1$ and that $\dot{C}$ is a club in $\check{\omega}_1$. Let $r \le p$. We build a condition below $r$.

*Two small steps.* We work in $M$. Let $q \le p$ and $\beta < \omega_1$.

- There are $q' \le q$ and $a \in M$ with $q' \Vdash \dot{A} \cap \check{\beta} = \check{a}$. Let $H$ be generic with $q \in H$. The set $\dot{A}_H \cap \beta$ is a subset of a countable ordinal. So a bijection in $M$ turns it into a function from $\omega$ or from a natural number to $2$, and by part 1 of the theorem it is in $M$. So some condition $q' \in H$ forces $\dot{A} \cap \check{\beta} = \check{a}$ for some $a \in M$, and we can take it below $q$.
- There are $q' \le q$ and $\gamma$ with $\beta < \gamma < \omega_1$ and $q' \Vdash \check{\gamma} \in \dot{C}$. This is true because $p$ forces that $\dot{C}$ is unbounded.

*The sequence.* Let $p_0 = r$, and let $\delta_0 < \omega_1$ be such that $\operatorname{dom}(r) \subseteq \delta_0$. If $p_n$ and $\delta_n$ are given, then use the two steps. We get $p_{n + 1} \le p_n$, a set $a_n$ and an ordinal $\gamma_n > \delta_n$ with
$$ p_{n + 1} \Vdash \dot{A} \cap \check{\delta}_n = \check{a}_n \wedge \check{\gamma}_n \in \dot{C} . $$
Let $\delta_{n + 1} < \omega_1$ be larger than $\gamma_n$ and all elements of $\operatorname{dom}(p_{n + 1})$. With choice in $M$ the whole sequence is in $M$.

Let $q = \bigcup_n p_n$, let $\delta = \sup_n \delta_n = \sup_n \gamma_n$, and let $a = \bigcup_n a_n$. By @lem:cnch-union-condition, $q$ is a condition below all $p_n$. It forces $\dot{A} \cap \check{\delta} = \check{a}$. It forces that $\dot{C}$ is unbounded in $\check{\delta}$, so $q \Vdash \check{\delta} \in \dot{C}$. And $\operatorname{dom}(q) \subseteq \delta$, so $q$ decides nothing at the places $\delta + \xi$ with $\xi < \delta$. There we write $a$: let
$$ q^* = q \cup \{(\delta + \xi, 1) : \xi \in a\} \cup \{(\delta + \xi, 0) : \xi \in \delta \setminus a\} . $$
This is a condition, since $\delta$ is countable. If $q^* \in G$, then $A_\delta = a = A \cap \delta$ and $\delta \in C$.

We have shown that below each $r \le p$ there is such a $q^*$. So the set of these conditions is dense below $p$. It is in $M$ by @thm:fnam-definability, and $G$ meets it by @prop:fpos-dense-below. So $\{\alpha < \omega_1 : A \cap \alpha = A_\alpha\}$ meets each club $C$ of $M[G]$, and it is stationary there. This is true for each $A \subseteq \omega_1$ in $M[G]$, so $(A_\alpha)$ is a diamond sequence.
:::

::: solution exr:cnch-no-list
1. Let $E \subseteq \omega$ be finite. Take different $n, n' \notin E$, and let $\pi$ exchange them. Then $\pi \in \operatorname{fix}(E)$. The name $\pi \dot{\ell}$ has the entry $(\operatorname{op}(\check{n}, \dot{a}_{n'}), \mathbb{1})$. The name $\dot{\ell}$ has only one entry with a first part $\check{n}$, and this is $(\operatorname{op}(\check{n}, \dot{a}_n), \mathbb{1})$. So $\pi \dot{\ell} \ne \dot{\ell}$, and $E$ is not a support.

   This shows that *one name* of the list is not in $\mathrm{HS}$. The list has many other names, and one of them could be symmetric. The proof of @thm:cnch-no-choice excludes all of them at once.
2. $A \in N$ by @lem:cnch-hs. Suppose that $f: \omega \to A$ is in $N$ and has an infinite range. In $N$ we define $h(k)$ to be the value $f(m)$ for the least $m$ with $f(m) \notin \{h(0), \dots, h(k - 1)\}$. Then $h$ is a one-to-one function from $\omega$ into $A$, and it is in $N$, since $N$ is a model of ZF. This contradicts @thm:cnch-no-choice.
3. Suppose that such a sequence is in $N$. Two different subsets $a, b$ of $\omega$ can be compared: let $a < b$ if the least number in which they differ belongs to $b$. This is a linear order of $\mathcal{P}(\omega)$ that is defined without choice. So $N$ can write the elements of the finite set $F_0$ in increasing order, then those of $F_1$, and so on. The result is a function from a subset of $\omega$ onto $A$. As $A$ is infinite, we get a function from $\omega$ with an infinite range in $A$. This contradicts part 2.
:::

::: hint exr:cnch-continuity
Send $a \subseteq \omega$ to the number $\sum_{n \in a} 2 \cdot 3^{-n-1}$. The image of $A$ is an infinite bounded set of real numbers without a one-to-one sequence.
:::

::: solution exr:cnch-continuity
We work in $N$. For $a \subseteq \omega$ let $r(a) = \sum_{n \in a} 2 \cdot 3^{-n-1}$. This is a point of $[0, 1]$, and the function $r$ is one-to-one: if $n$ is the least number in which $a$ and $a'$ differ, then $r(a)$ and $r(a')$ differ by at least $2 \cdot 3^{-n-1} - \sum_{k > n} 2 \cdot 3^{-k-1} = 3^{-n-1}$. So $B = r[A]$ is an infinite subset of $[0, 1]$, and there is no one-to-one function from $\omega$ into $B$.

*A point of accumulation.* Let $J_0 = [0, 1]$. If $J_n$ is a closed interval with infinitely many points of $B$, then cut it into two halves. At least one half contains infinitely many points of $B$. Let $J_{n + 1}$ be the left half if it does, and the right half otherwise. This needs no choice. Let $b$ be the common point of all $J_n$. Then each open interval around $b$ contains some $J_n$, so it contains infinitely many points of $B$.

*The function.* Let $B' = B \setminus \{b\}$. Let $f(x) = 1$ for $x \in B'$ and $f(x) = 0$ for all other $x$. Then $f(b) = 0$, and in each neighborhood of $b$ there is an $x$ with $f(x) = 1$. So $f$ is not continuous at $b$.

*Sequences.* Let $x_n \to b$. Suppose that $x_n \in B'$ for infinitely many $n$. These $x_n$ form a sequence in $B'$ with the limit $b \notin B'$. If it had only finitely many values, then one value would occur infinitely often, and this value would be the limit. So it has infinitely many values. Without the repetitions it is a one-to-one function from $\omega$ into $B$, which does not exist. So $x_n \notin B'$ for almost all $n$, and $f(x_n) \to 0 = f(b)$.

*The use of choice.* The usual proof takes a function that is not continuous at $b$. So for some $\varepsilon > 0$ and for each $n$ the set of the points $x$ with $|x - b| < 1 / (n + 1)$ and $|f(x) - f(b)| \ge \varepsilon$ is nonempty. It then *chooses* one $x_n$ from each of these sets. This is countable choice for sets of reals. In $N$ our function shows that it fails.
:::

::: hint exr:cnch-one-real
How many rows does a nice name for $x$ use?
:::

::: solution exr:cnch-one-real
Let $\mathbb{P} = \operatorname{Fn}(\kappa \times \omega, 2)$, and let $\nu = \bigcup_n \{\check{n}\} \times C_n$ be a nice name with $\nu_G = x$ (@prop:fnam-nice-names). We work in $M$. Each $C_n$ is an antichain, so it is countable. Each condition is finite. So only countably many rows occur in the conditions of $\bigcup_n C_n$. Let $S \subseteq \kappa$ be a countably infinite set in $M$ that contains all these rows.

*The part of $G$ in $S$.* Let $\mathbb{P}_S = \operatorname{Fn}(S \times \omega, 2)$ and $G_S = G \cap \mathbb{P}_S$. This is a filter on $\mathbb{P}_S$, since the union of two members is finite and contained in $\bigcup G$. It is generic over $M$: let $D \in M$ be dense in $\mathbb{P}_S$, and let $D'$ be the set of the $p \in \mathbb{P}$ whose part in $S \times \omega$ is in $D$. Then $D' \in M$. For $p \in \mathbb{P}$ take $q \in D$ below the part of $p$ in $S \times \omega$. Then $p \cup q$ is a function, and it is in $D'$. So $D'$ is dense, and there is a $p \in G \cap D'$. Its part in $S \times \omega$ is weaker than $p$, so it is in $G$, and it is in $G_S \cap D$.

*The real.* We have $n \in x$ if and only if $C_n \cap G \ne \emptyset$, and this is equivalent to $C_n \cap G_S \ne \emptyset$, since $C_n \subseteq \mathbb{P}_S$. So $x \in M[G_S]$.

*One Cohen real.* Let $e: \omega \to S \times \omega$ be a bijection in $M$. It gives an isomorphism between $\operatorname{Fn}(\omega, 2)$ and $\mathbb{P}_S$ in $M$. So $c = (\bigcup G_S) \circ e$ is a Cohen real over $M$, and $M[c] = M[G_S]$. Hence $x \in M[c]$.
:::

::: solution exr:cnch-aleph-omega-one
1. We work in $M$. Let $f: \omega \to \kappa$. For each $n$ take the least $\alpha_n < \omega_1$ with $f(n) < \omega_{\alpha_n}$. The supremum of countably many countable ordinals is countable. So it is some $\alpha < \omega_1$, and $f$ is a function from $\omega$ to $\omega_\alpha$. So each function from $\omega$ to $\kappa$ is in one of the $\aleph_1$ sets of all functions $\omega \to \omega_\alpha$ with $\alpha < \omega_1$. By GCH each of these sets has at most $\aleph_\alpha^{\aleph_\alpha} = 2^{\aleph_\alpha} = \aleph_{\alpha + 1} < \kappa$ elements. By the union bound (@thm:crd-union-bound), $\kappa^{\aleph_0} \le \aleph_1 \cdot \kappa = \kappa$.
2. By @thm:cnch-continuum, $2^{\aleph_0} = \kappa$ in $M[G]$, for $G$ generic on $\operatorname{Fn}(\kappa \times \omega, 2)$ over $M$. The cardinals and $\omega_1$ are the same in both models, so $\kappa = \omega_{\omega_1}$ in $M[G]$. Now we go from models to consistency as in the proof of @cor:cnch-values: by @thm:gchl-consistency, ZFC with GCH is consistent, and we use the form of @thm:fnam-consistency for this base theory. The cardinal $\aleph_{\omega_1}$ is singular, since its cofinality is $\omega_1$.
3. *At least.* In $M[G]$ we have $2^{\aleph_1} \ge 2^{\aleph_0} = \aleph_{\omega_1}$. By @cor:cof-cof-power, $\operatorname{cf} 2^{\aleph_1} > \aleph_1$, and $\operatorname{cf} \aleph_{\omega_1} = \omega_1$. So $2^{\aleph_1} \ne \aleph_{\omega_1}$, and $2^{\aleph_1} \ge \aleph_{\omega_1 + 1}$.

   *At most.* We count nice names for subsets of $\omega_1$ in $M$. There are at most $\kappa^{\aleph_0} = \kappa$ antichains, and so at most $\kappa^{\aleph_1} \le \kappa^\kappa = 2^\kappa$ nice names. By GCH this is $\kappa^+ = \aleph_{\omega_1 + 1}$.
:::

::: hint exr:cnch-linear-order
For part 2 let $p$ force that the two names are equal, and use only the rows of $E_1 \cup E_2$. Suppose that $\pi, \pi' \in \operatorname{fix}(E_1 \cap E_2)$ and $\pi(p), \pi'(p) \in G$. Show that $\pi \sigma_1$ and $\pi' \sigma_1$ have the same value: move $E_2 \setminus E_1$ to fresh rows. For part 3 number the orbits of the pairs $(\sigma, t)$, where $t$ is a finite sequence of numbers whose range supports $\sigma$.
:::

::: solution exr:cnch-linear-order
1. Suppose that $p \restriction E$ does not force $\varphi(\bar{\tau})$. Then there is a $q \le p \restriction E$ with $q \Vdash_N \neg \varphi(\bar{\tau})$, by part 1 of @lem:cnch-truth-n for $\neg \varphi$. Let $F$ be the finite set of the rows outside $E$ that occur in $p$. Choose as many numbers outside $E \cup F$ whose rows are empty in $q$. Let $\pi \in \operatorname{fix}(E)$ exchange $F$ with the set of these numbers. By part 3 of the lemma, $\pi(p) \Vdash_N \varphi(\bar{\tau})$. The conditions $\pi(p)$ and $q$ are compatible: in the rows of $E$ the condition $\pi(p)$ is $p \restriction E \subseteq q$, and in its other rows $q$ is empty. A common extension forces $\varphi(\bar{\tau})$ and $\neg \varphi(\bar{\tau})$, which is impossible.
2. Let $\sigma_1, \sigma_2 \in \mathrm{HS}$ have the supports $E_1$ and $E_2$, and let both have the value $x$. Let $E = E_1 \cap E_2$, $F_1 = E_1 \setminus E$ and $F_2 = E_2 \setminus E$. Some $p \in G$ forces $\sigma_1 = \sigma_2$. By part 1 we can suppose that only rows of $E_1 \cup E_2$ occur in $p$.

   *Claim.* If $\pi, \pi' \in \operatorname{fix}(E)$ and $\pi(p), \pi'(p) \in G$, then $(\pi \sigma_1)_G = (\pi' \sigma_1)_G$. To prove it, we look for an injective function $h$ from $F_2$ into $\omega \setminus (E \cup \pi[F_1] \cup \pi'[F_1])$ such that row $n$ of $p$ is a part of row $h(n)$ of $g$, for each $n \in F_2$. Such an $h$ exists, since the conditions that have this pattern in some rows outside of the given finite set are dense. Let $\rho \in \mathcal{G}$ be the identity on $E$, equal to $\pi$ on $F_1$ and to $h$ on $F_2$. Let $\eta \in \mathcal{G}$ be the identity on $E$, equal to $\pi'$ on $F_1$ and to $h$ on $F_2$. An injective function on a finite set extends to an element of $\mathcal{G}$, so $\rho$ and $\eta$ exist. Now $\rho(p) \in G$: in the rows of $E$ and of $\pi[F_1]$ it is equal to $\pi(p)$, and the rows $h(n)$ were chosen in this way. In the same way $\eta(p) \in G$.

   By part 3 of @lem:cnch-truth-n, $\rho(p) \Vdash_N \rho \sigma_1 = \rho \sigma_2$ and $\eta(p) \Vdash_N \eta \sigma_1 = \eta \sigma_2$. The permutations $\pi$ and $\rho$ agree on $E_1$. So $\rho^{-1} \pi \in \operatorname{fix}(E_1)$, and $\pi \sigma_1 = \rho \sigma_1$. In the same way $\pi' \sigma_1 = \eta \sigma_1$, and $\rho \sigma_2 = \eta \sigma_2$, since $\rho$ and $\eta$ agree on $E_2$. Together
   $$ (\pi \sigma_1)_G = (\rho \sigma_1)_G = (\rho \sigma_2)_G = (\eta \sigma_2)_G = (\eta \sigma_1)_G = (\pi' \sigma_1)_G . $$
   This proves the claim. With $\pi'$ the identity we see that $(\pi \sigma_1)_G = x$ for each $\pi \in \operatorname{fix}(E)$ with $\pi(p) \in G$.

   *The name.* Let $\mu$ be the set of all pairs $(\theta, r)$ for which there are $\pi \in \operatorname{fix}(E)$ and $t \in \mathbb{P}$ with $(\theta, t) \in \pi \sigma_1$, $r \le t$ and $r \le \pi(p)$. This is a name in $M$, and its domain is contained in $\mathrm{HS}$. If $\rho \in \operatorname{fix}(E)$, then $\rho \mu = \mu$, since with $\pi$ also $\rho \pi$ is in $\operatorname{fix}(E)$. So $E$ is a support of $\mu$, and $\mu \in \mathrm{HS}$. The value $\mu_G$ is the union of the sets $(\pi \sigma_1)_G$ for the $\pi \in \operatorname{fix}(E)$ with $\pi(p) \in G$. All of them are $x$, and $\pi$ can be the identity. So $\mu_G = x$.

   *The least support.* Let $e(x)$ be a support of a name of $x$ with the least possible number of elements. If $E'$ supports a name of $x$, then so does $e(x) \cap E'$. This set does not have fewer elements than $e(x)$. So $e(x) \subseteq E'$.
3. Let $X = \tau_G$ with $\tau \in \mathrm{HS}$. By replacement in $M$ there is a set $S_0 \in M$ of names in $\mathrm{HS}$ with this property. Let $\sigma \in \operatorname{dom}(\tau)$ and $p \in \mathbb{P}$, and let $E \subseteq \omega$ be finite. If $p \Vdash_N \sigma = \mu$ for some $\mu \in \mathrm{HS}$ with the support $E$, then this is true for some $\mu \in S_0$ with the support $E$. Let $S = \{\pi \mu : \pi \in \mathcal{G},\ \mu \in S_0\}$. Then each $x \in X$ has for each support $E$ of a name of $x$ also a name in $S$ with the support $E$, by part 1 of @lem:cnch-truth-n.

   Let $Q \in M$ be the set of the pairs $(\sigma, t)$ such that $\sigma \in S$ and $t$ is a finite sequence of different numbers whose range is a support of $\sigma$. The group $\mathcal{G}$ acts on $Q$ by $\pi(\sigma, t) = (\pi \sigma, \pi \circ t)$, by part 1 of @lem:cnch-hs. In $M$ we number the orbits by the ordinals $\xi$ below some $\alpha$. Let $O_\xi$ be the orbit with the number $\xi$.

   *An orbit is a function of $t$.* Let $(\sigma, t)$ and $(\sigma', t)$ be in the same orbit. Then $\sigma' = \pi \sigma$ and $\pi \circ t = t$ for some $\pi$. So $\pi$ fixes the range of $t$, which is a support of $\sigma$, and $\sigma' = \sigma$.

   For $t$ of length $k$ let $a_t = (a_{t(0)}, \dots, a_{t(k - 1)})$, and let $\dot{a}_t = \{(\operatorname{op}(\check{\imath}, \dot{a}_{t(i)}), \mathbb{1}) : i < k\}$. This is a name of $a_t$ in $\mathrm{HS}$, and $\pi \dot{a}_t = \dot{a}_{\pi \circ t}$. Let
   $$ \dot{K} = \{(\operatorname{op}(\operatorname{op}(\dot{a}_t, \check{\xi}), \sigma), \mathbb{1}) : \xi < \alpha,\ (\sigma, t) \in O_\xi\} . $$
   Each $\pi \in \mathcal{G}$ maps $\dot{K}$ onto itself, since it maps each orbit onto itself. So $\dot{K} \in \mathrm{HS}$. Let $K = \dot{K}_G \in N$. Then $K(a_t, \xi) = \sigma_G$ for $(\sigma, t) \in O_\xi$. This is a function: the rows are pairwise different, so $a_t$ determines $t$, and $t$ and $\xi$ determine $\sigma$. If $E$ is a support of a name of $x \in X$, then take $\sigma \in S$ with this support and with the value $x$, and let $t$ be a list of $E$. The pair $(\sigma, t)$ is in some orbit $O_\xi$, and $K(a_t, \xi) = x$.
4. We work in $N$. For $x \in X$ consider the pairs $(s, \xi)$ with $K(s, \xi) = x$. The set of the terms of $s$ is $\{a_n : n \in E\}$ for a support $E$ of a name of $x$. By part 2 there is a least one among these finite sets, namely $u(x) = \{a_n : n \in e(x)\}$, and by part 3 it occurs. Let $\xi(x)$ be the least $\xi$ such that $K(s, \xi) = x$ for some list $s$ of $u(x)$. The set $u(x)$ has only finitely many lists without repetition. The set $A$ has the linear order from the solution of @exr:cnch-no-list. So the lists of the finite set $u(x)$ have a lexicographic order. Let $s(x)$ be the first list $s$ with $K(s, \xi(x)) = x$.

   The function $x \mapsto (s(x), \xi(x))$ is defined in $N$ from $K$ and $X$, so it is in $N$. It is one-to-one, since $x = K(s(x), \xi(x))$.

   The set $A^{< \omega} \times \alpha$ has a linear order: compare first the ordinals, then the lengths of the sequences, then the sequences by the first term in which they differ. So $X$ has a linear order in $N$.
5. A linear order is less than a well-order. The set $A$ has a linear order as a set of reals, and it has no well-order in $N$. The least elements that we used exist, since they are taken in finite sets and in sets of ordinals. To choose an element of an arbitrary nonempty subset of $A$, a linear order gives no rule.
:::

::: solution exr:cnch-largest
1. The function `Largest` gives these sizes.

   | points | 3 | 4 | 5 | 6 | 7 |
   |---|---:|---:|---:|---:|---:|
   | pairs | 3 | 4 | 5 | 6 | 6 |
   | triples | | 4 | 6 | 10 | |

   For $3$ and for $6$ points the largest families of pairs are one triangle and two triangles. More than $6$ pairs are not possible on any number of points, by the start of @sec:cnch-delta-system.
2. A family on few points has fewer sets to choose from. The $20$ triples need two copies on different points: with only $6$ points there is no room for the second copy. The value $10$ for $6$ points is reached by the ten triples in @eq:cnch-ten.

   For the check, `Delta(Twenty(), 3)` gives the answer "none". There are $\binom{12}{3} = 220$ triples of points, and $200$ of them are not in the family. For each of these, `Delta` finds three members in the family with the new triple. We can also see this by hand. The new triple has three points in two copies, so two of them are in the same copy. Each pair of points in a copy is in exactly two members. These two members and the new triple form a Δ-system, and its root is the pair.

   So no triple can be added. This does not show that $20$ is the largest number: a family that cannot be extended need not be a largest one. The bound is the theorem of Abbott and Gardner.
:::

::: solution exr:cnch-lean
```lean
import Mathlib.Data.Finset.Card

example (F : Finset (Finset ℕ)) (h2 : ∀ A ∈ F, A.card = 2) (h7 : 7 ≤ F.card) :
    ∃ A ∈ F, ∃ B ∈ F, ∃ C ∈ F, A ≠ B ∧ A ≠ C ∧ B ≠ C ∧
      A ∩ B = A ∩ C ∧ A ∩ B = B ∩ C := by
  by_cases h : ∃ x, 2 < (F.filter (x ∈ ·)).card
  · -- three pairs with a common point
    obtain ⟨x, hx⟩ := h
    have key : ∀ A ∈ F, ∀ B ∈ F, x ∈ A → x ∈ B → A ≠ B → A ∩ B = {x} := by
      intro A hA B hB hxA hxB hne
      refine (Finset.eq_of_subset_of_card_le (by simp [hxA, hxB]) ?_).symm
      by_contra hc
      rw [Finset.card_singleton, not_le] at hc
      have hAB := Finset.eq_of_subset_of_card_le
        (Finset.inter_subset_left (s₁ := A) (s₂ := B)) (by rw [h2 A hA]; omega)
      have hBA := Finset.eq_of_subset_of_card_le
        (Finset.inter_subset_right (s₁ := A) (s₂ := B)) (by rw [h2 B hB]; omega)
      exact hne (hAB.symm.trans hBA)
    obtain ⟨A, B, C, hA, hB, hC, hAB, hAC, hBC⟩ := Finset.two_lt_card_iff.mp hx
    rw [Finset.mem_filter] at hA hB hC
    have e1 := key A hA.1 B hB.1 hA.2 hB.2 hAB
    have e2 := key A hA.1 C hC.1 hA.2 hC.2 hAC
    have e3 := key B hB.1 C hC.1 hB.2 hC.2 hBC
    exact ⟨A, hA.1, B, hB.1, C, hC.1, hAB, hAC, hBC, e1.trans e2.symm, e1.trans e3.symm⟩
  · -- each pair meets at most three pairs, with itself
    simp only [not_exists, not_lt] at h
    have meet : ∀ A ∈ F, (F.filter (fun B => ¬ Disjoint A B)).card ≤ 3 := by
      intro A hA
      obtain ⟨a, b, -, hab⟩ := Finset.card_eq_two.mp (h2 A hA)
      have ha : a ∈ A := by simp [hab]
      have hb : b ∈ A := by simp [hab]
      have hsub : F.filter (fun B => ¬ Disjoint A B) ⊆
          F.filter (a ∈ ·) ∪ F.filter (b ∈ ·) := by
        intro B hB
        simp only [hab, Finset.mem_filter, Finset.mem_union, Finset.disjoint_insert_left,
          Finset.disjoint_singleton_left] at hB ⊢
        tauto
      have hboth : 0 < (F.filter (a ∈ ·) ∩ F.filter (b ∈ ·)).card :=
        Finset.card_pos.mpr ⟨A, by simp [hA, ha, hb]⟩
      have := Finset.card_le_card hsub
      have := Finset.card_union_add_card_inter (F.filter (a ∈ ·)) (F.filter (b ∈ ·))
      have := h a
      have := h b
      omega
    have ne : ∀ A ∈ F, ∀ B, Disjoint A B → A ≠ B := by
      rintro A hA B hAB rfl
      have := h2 A hA
      simp_all
    obtain ⟨A, hA⟩ := Finset.card_pos.mp (show 0 < F.card by omega)
    obtain ⟨B, hB, hB'⟩ := Finset.exists_mem_notMem_of_card_lt_card
      ((meet A hA).trans_lt (show 3 < F.card by omega))
    have hAB : Disjoint A B := by simpa [hB] using hB'
    obtain ⟨C, hC, hC'⟩ := Finset.exists_mem_notMem_of_card_lt_card
      (((Finset.card_union_le _ _).trans (Nat.add_le_add (meet A hA) (meet B hB))).trans_lt
        (show 3 + 3 < F.card by omega))
    have hABC : Disjoint A C ∧ Disjoint B C := by simpa [hC] using hC'
    refine ⟨A, hA, B, hB, C, hC, ne A hA B hAB, ne A hA C hABC.1, ne B hB C hABC.2, ?_, ?_⟩
    · rw [Finset.disjoint_iff_inter_eq_empty.mp hAB, Finset.disjoint_iff_inter_eq_empty.mp hABC.1]
    · rw [Finset.disjoint_iff_inter_eq_empty.mp hAB, Finset.disjoint_iff_inter_eq_empty.mp hABC.2]
```

The proof has the two cases of the text. If some point $x$ is in more than two members, take three of them. By `key`, any two of them have the intersection $\{x\}$: if it had two elements, it would be equal to both sets. If each point is in at most two members, then `meet` shows that at most three members of `F` meet a member `A`, with `A` itself among them. For $A = \{a, b\}$ these members contain $a$ or $b$, and `A` is counted in both lists. So $2 + 2 - 1 = 3$. There is a `B` outside this list, since $3 < 7$. There is a `C` outside the lists of `A` and `B`, since $3 + 3 < 7$. The three sets are pairwise disjoint, and all intersections are empty.
:::
