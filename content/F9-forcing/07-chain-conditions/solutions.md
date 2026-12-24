---
title: Solutions
---

## Check yourself

::: answer chk:pcar-opening
1. The condition $\{(3, 1), (5, 0)\}$ forces $\dot{g}(3) = 1$ and $\dot{g}(5) = 0$.
2. Take all functions from $\omega$ to $2$. Each of them is a countable partial function from $\omega_1$ to $2$, and two different ones have different values at some $n$.
3. If $\alpha$ is not a cardinal in $M$, then $M$ has a function from some $\beta < \alpha$ onto $\alpha$. This function is also in $M[G]$.
:::

::: answer chk:pcar-chain-condition
1. The poset has the $\aleph_6$-cc by @prop:pcar-small. So $\omega$ and all cardinals from $\omega_6^M$ on are safe. For $\omega_1^M, \dots, \omega_5^M$ the size says nothing.
2. Only in part 3, for $\kappa = \theta$. If $\theta$ is singular, then it is a supremum of smaller cardinals, and this proof does not show that they stay cardinals. All regular cardinals $\mu \ge \theta$ are larger than $\theta$ then, and the proof for them does not change. In fact $\theta$ is safe too: by @exr:pcar-least-theta such a poset has the $\theta'$-cc for a regular $\theta' < \theta$.
3. They are $\omega$, $\omega_3^M$ and $\omega_4^M$. The poset has size $\aleph_2$ in $M$, so it has the $\omega_3$-cc, and it makes $\omega_2^M$ countable.
4. The poset is countable, so it has the ccc, and the cardinals are the same in both models. By @prop:pcar-power-bound with $\kappa = \omega_3$ we have $2^{\aleph_3} \le \aleph_0^{\aleph_3} = \aleph_4$ in $M[G]$. So $2^{\aleph_3} = \aleph_4$.
:::

::: answer chk:pcar-delta-system
1. The root is empty. If all $A_\delta$ are the same set $A$, then $S'$ has a stationary part above all elements of $A$, and there $A_\delta \cap \delta = A = R$. The upper parts are empty.
2. The set $A_\delta \cap \delta$ can have $\mu$ elements. It must be bounded in $\delta$, and for this the cofinality of $\delta$ must be larger than $\mu$. An infinite subset of a $\delta$ of cofinality $\omega$ can be cofinal in $\delta$.
3. Here $2^{<\omega_3} = 2^{\aleph_2} = \aleph_3$. So the corollary gives the $\omega_4$-cc, and with it the $\theta$-cc for all $\theta \ge \omega_4$.
4. No. For $\alpha < \beta < \gamma$ we have $A_\alpha \cap A_\beta = \alpha$ and $A_\beta \cap A_\gamma = \beta$. So not even three of these sets form a Δ-system. For $\kappa = \omega_1$ and $\theta = \omega_1$ the lemma is false.
:::

::: answer chk:pcar-closed
1. The cardinal $\aleph_\omega$ is singular. Take conditions $p_0 \subseteq p_1 \subseteq \dots$ with $|p_n| = \aleph_n$. A lower bound contains $\bigcup_n p_n$. This set has $\aleph_\omega$ elements, so there is no lower bound. The length $\omega$ of the sequence is less than $\aleph_\omega$.
2. No. If the poset were atomless below some condition, then the exercise would give an uncountable antichain there. So the conditions $q$ whose extensions are pairwise compatible are dense. Then each generic filter is in $M$, as in @exr:pcar-finite.
3. The hypothesis is $\lambda^{\aleph_2} = \lambda$. By @prop:cof-gch-powers it is true exactly if $\operatorname{cf} \lambda > \omega_2$. So $\aleph_3$, $\aleph_{\omega + 1}$ and $\aleph_{\omega_3}$ satisfy it. For $\aleph_\omega$ and $\aleph_{\omega_1}$ it fails.
4. It adds subsets of $\omega_1$. Each of their countable initial parts is in $M$.
:::

::: answer chk:pcar-product
1. The only generic filter on $\mathbb{Q}$ is $H = \{\mathbb{1}\}$, and $M[H] = M$. The theorem says nothing new: $G \times \{\mathbb{1}\}$ is generic if and only if $G$ is.
2. If $d \in M[c_0]$, then $c_1(n) = d(n) - c_0(n)$ modulo $2$, so $c_1 \in M[c_0]$. But $c_1$ is a Cohen real over $M[c_0]$, so it is not in $M[c_0]$.
3. Yes. A decreasing sequence of pairs gives two decreasing sequences. Lower bounds $p$ and $q$ of them give the lower bound $(p, q)$.
4. Exchange the values $0$ and $1$ in each condition. This is an automorphism of $\operatorname{Fn}(\omega, 2)$ in $M$, so $c'$ is a Cohen real over $M$. It is in $M[c]$, so it is not one over $M[c]$.
:::

::: answer chk:pcar-knaster
1. A countable poset has no uncountable subset, so there is nothing to show.
2. The node $t_1$ is not below or equal to $u = t_0$, so $i = 1$. The node $u_1$ is above $t_0$, and $t_0$ and $t_1$ are incomparable nodes of the same level. So $t_1$ and $u_1$ are incomparable, and the pairs are incompatible at the second place.
3. Yes. The poset $\operatorname{Fn}(\omega, 2)$ is countable, so it has the Knaster property, and $\mathbb{P}_T$ has the ccc. Use part 1 of @prop:pcar-knaster.
4. Yes. The poset has the ccc, so all cardinals stay the same.
:::

::: answer chk:pcar-collapse
1. Here $\kappa = \omega_2$, and $\operatorname{cf} \omega_{\omega_1} = \omega_1 < \omega_2$. So $\rho = \omega_{\omega_1 + 1}$. The poset removes all cardinals from $\omega_3$ to $\omega_{\omega_1 + 1}$.
2. The poset $\operatorname{Fn}(\omega, \omega_4)^M$. It has size $\aleph_4$, so all cardinals from $\omega_5^M$ on survive, and $\omega_4^M$ becomes countable.
3. Row $0$ is empty in each condition, since there is no ordinal below $0$. In row $1$ the only possible entry is $0$.
4. $\omega_1^{M[G]} = \theta$, and $\omega_2^{M[G]}$ is the successor cardinal of $\theta$ in $M$.
:::

::: answer chk:pcar-proper
1. A countable element of $X$ is a subset of $X$. So $D \cap X = D$ for each dense set $D \in X$, and each condition is a master condition.
2. No. By @exr:pcar-closed-antichain there is an uncountable antichain below $p$. We can take a maximal antichain $A \in X$ of $\mathbb{P}$ with uncountably many elements below $p$. Let $D$ be the set of the conditions below an element of $A$. It is dense and in $X$. Take $a \in A \setminus X$ with $a \le p$. An element $d \in D \cap X$ is below some $a' \in A \cap X$, and $a' \perp a$. So $a$ is not compatible with any element of $D \cap X$.
3. In part 1, to get a submodel $X$ with $\delta_X \in S$. The set of the $\delta_X$ contains a club, and an unbounded set can miss a club.
4. Yes. $S$ is a club, so the union of a decreasing sequence of conditions gets a lower bound by adding its supremum. So $\mathbb{C}_S$ is $\sigma$-closed, and it is proper by @thm:pcar-proper.
:::

::: answer chk:pcar-computing
1. The choice $\gamma = 1$. The group of $R = \{0\}$ has $\{0, 1\}$, $\{0, 2\}$ and $\{0, 3\}$ with the upper parts $\{1\}$, $\{2\}$ and $\{3\}$. The set $\{1, 2\}$ is in the group of $R = \emptyset$.
2. All three sets form a Δ-system with the root $\{9\}$, and the finder misses it. For $\gamma = 0$ all sets are in one group and share the point $9$. For $\gamma \ge 1$ two of the sets are in one group only if both have no element below $\gamma$, and then they share $9$ again. So the finder gives a system with one member.
3. Here $\operatorname{cf} \omega_{\omega + 1} = \omega_{\omega + 1}$, so $\rho = \aleph_{\omega + 1}$. The names of $\aleph_0$, $\aleph_1$ and $\aleph_2$ do not change. The cardinals $\aleph_3$, $\aleph_4$, $\aleph_\omega$ and $\aleph_{\omega + 1}$ are lost, and $\aleph_{\omega + 2}$ becomes $\aleph_3$.
:::

## Exercises

::: solution exr:pcar-finite
1. The largest antichain has size $8$. The eight sequences of length $3$ are pairwise incompatible. In any antichain replace each sequence by an extension of length $3$. Different members get different extensions, so there are at most $8$. The poset is finite, so it has the $\theta$-cc for all infinite $\theta$.
2. Suppose that some $p$ has no such extension. Then $p$ has two incompatible extensions $r_0$ and $p_1$. The condition $p_1$ has two incompatible extensions $r_1$ and $p_2$, and so on. For $m < n$ we have $r_n \le p_{m + 1} \perp r_m$. So $\{r_0, r_1, \dots\}$ is an infinite antichain, and $\mathbb{Q}$ does not have the $\omega$-cc.
3. The set of the conditions $q$ of part 2 is in $M$ and dense. Let $q \in G$ be one of them. We claim $G = \{s : s \text{ is compatible with } q\}$, and this set is in $M$. If $s \in G$, then $s$ and $q$ have a common extension. Conversely let $r \le s$ and $r \le q$. The set of all $t$ with $t \le r$ or $t \perp r$ is dense, so $G$ has such a $t$. Take $t' \in G$ below $t$ and $q$. Then $t'$ and $r$ are both extensions of $q$, so they are compatible. Hence $t \perp r$ is false, and $t \le r \le s$. So $s \in G$.
:::

::: solution exr:pcar-closed-antichain
Let $p_\emptyset$ be any condition. If $p_s$ is given, let $p_{s0}$ and $p_{s1}$ be two incompatible extensions of $p_s$. They exist, since $\mathbb{P}$ is atomless. For $x \in 2^\omega$ the sequence $(p_{x \restriction n})_{n \in \omega}$ is decreasing, so it has a lower bound $p_x$.

Let $x \ne y$, and let $n$ be the first place with $x(n) \ne y(n)$. Then $p_x$ and $p_y$ are below the two incompatible extensions of $p_{x \restriction n}$. So $p_x \perp p_y$. The set $\{p_x : x \in 2^\omega\}$ is an antichain of size $2^{\aleph_0}$. This is uncountable, so $\mathbb{P}$ does not have the ccc.
:::

::: solution exr:pcar-powers
The poset $\mathbb{P}$ has size $\aleph_3$ in $M$, it has the $\omega_2$-cc, and all cardinals are preserved. In @ex:pcar-aleph-three we saw $2^{\aleph_0} = \aleph_1$ and $2^{\aleph_1} = \aleph_3$.

- For $\kappa = \omega_2$ the poset has the $\kappa^+$-cc, and $|\mathbb{P}|^{\aleph_2} = \aleph_3^{\aleph_2} = \aleph_3$ under GCH. By @prop:pcar-power-bound $2^{\aleph_2} \le \aleph_3$. So $2^{\aleph_2} = \aleph_3$.
- For $\kappa = \omega_3$ we get $\aleph_3^{\aleph_3} = \aleph_4$. So $2^{\aleph_3} = \aleph_4$.
- For $\kappa = \omega_4$ we get $\aleph_3^{\aleph_4} = \aleph_5$. So $2^{\aleph_4} = \aleph_5$.

So $2^\mu = \mu^+$ for $\mu = \aleph_0, \aleph_2, \aleph_3, \aleph_4$, and it is false only for $\mu = \aleph_1$.
:::

::: solution exr:pcar-countable-product
The set $\mathbb{P} \times \mathbb{Q}$ is countable in $M$, so all antichains in it are countable. It is atomless: if $p_0 \perp p_1$ are extensions of $p$, then $(p_0, q)$ and $(p_1, q)$ are incompatible extensions of $(p, q)$.

By @thm:fpos-countable-atomless there is a dense embedding of $\omega^{<\omega}$ into $\mathbb{P} \times \mathbb{Q}$. The poset $\operatorname{Fn}(\omega, 2)$ is countable and atomless too, so there is a dense embedding of $\omega^{<\omega}$ into it as well. By @prop:fnam-dense-embedding all three posets have the same generic extensions. By @thm:pcar-product, $M[G][H] = M[G \times H]$. This is an extension by a generic filter on $\operatorname{Fn}(\omega, 2)$, so it is $M[c]$ for a Cohen real $c$.
:::

::: solution exr:pcar-theta-necessary
Let $x, y, z$ be different, and suppose that $A_x, A_y, A_z$ form a Δ-system with the root $R$. For $x \ne y$ let $k$ be the first place with $x(k) \ne y(k)$. Then $A_x \cap A_y = \{x \restriction n : n \le k\}$. So the root determines $k$, and $k$ is the same for all three pairs. Then $x(k)$, $y(k)$ and $z(k)$ are three different elements of $\{0, 1\}$, a contradiction.

There are at least $\aleph_2$ sets $A_x$, and each is countable. So the conclusion of the lemma fails for $\kappa = \omega_1$ and $\theta = \omega_2$. The hypothesis that fails is $|\omega_1|^{\aleph_0} < \aleph_2$.
:::

::: solution exr:pcar-suslin-branch
Suppose that $\dot{b}$ is a name and that $p$ forces that $\dot{b}$ is a cofinal branch of $\check{T}$. We work in $M$.

*Two different nodes.* Let $q \le p$. Suppose that for each $\alpha < \omega_1$ all extensions of $q$ that decide the node of $\dot{b}$ on level $\alpha$ give the same node $b_\alpha$. For $\alpha < \beta$ some extension of $q$ decides both nodes, so $b_\alpha <_T b_\beta$. Then $\{b_\alpha : \alpha < \omega_1\}$ is a cofinal branch in $M$, a contradiction. So $q$ has two extensions that force different nodes of the same level into $\dot{b}$.

*A tree of conditions.* We build conditions $p_s \le p$ for $s \in 2^{<\omega}$, countable ordinals $\alpha_0 < \alpha_1 < \dots$ and nodes $t_s$. The condition $p_s$ forces that $t_s$ is the node of $\dot{b}$ on the level $\alpha_n$, where $n$ is the length of $s$. Suppose that this is done for length $n$. Each of the $2^n$ conditions $p_s$ has two extensions that force different nodes on some level $\beta_s$. Let $\alpha_{n + 1}$ be larger than $\alpha_n$ and all $\beta_s$. Extend all these conditions such that they decide the node on level $\alpha_{n + 1}$, and call them $p_{s0}$ and $p_{s1}$. Then $t_{s0} \ne t_{s1}$, since these nodes are above different nodes of level $\beta_s$.

*Too many nodes.* Let $\alpha = \sup_n \alpha_n < \omega_1$. For $x \in 2^\omega$ let $q_x$ be a lower bound of the $p_{x \restriction n}$ that also decides the node $u_x$ of $\dot{b}$ on level $\alpha$. Then $u_x$ is above all $t_{x \restriction n}$. For $x \ne y$ we get $u_x \ne u_y$. So level $\alpha$ has at least $2^{\aleph_0}$ nodes. But it is countable, a contradiction.

A Suslin tree has no uncountable chain, so it has no cofinal branch in $M$. An uncountable branch of a tree with countable levels is cofinal.
:::

::: solution exr:pcar-sigma-stationary
We work in $M$. Let $p$ force that $\dot{C}$ is a club in $\check{\omega}_1$. Let $p_0 = p$ and $\gamma_0 = 0$. Given $p_\alpha$ and $\gamma_\alpha$, choose $p_{\alpha + 1} \le p_\alpha$ and $\gamma_{\alpha + 1} > \gamma_\alpha$ with $p_{\alpha + 1} \Vdash \check{\gamma}_{\alpha + 1} \in \dot{C}$. This is possible, since $p_\alpha$ forces that $\dot{C}$ is unbounded. For a limit ordinal $\alpha < \omega_1$ let $p_\alpha$ be a lower bound of $(p_\xi)_{\xi < \alpha}$, and let $\gamma_\alpha = \sup_{\xi < \alpha} \gamma_\xi$. The condition $p_\alpha$ forces that $\gamma_\alpha$ is a limit of elements of $\dot{C}$. So $p_\alpha \Vdash \check{\gamma}_\alpha \in \dot{C}$.

The set $\{\gamma_\alpha : 0 < \alpha < \omega_1 \text{ a limit ordinal}\}$ is a club in $M$. So it has an element $\gamma_\alpha \in S$. Then $p_\alpha \le p$ forces $\dot{C} \cap \check{S} \ne \emptyset$. Below each extension of $p$ there is such a condition as well, by the same construction. So $S$ meets each club of $M[G]$. By @thm:pcar-closed, $\omega_1$ is the same in both models.
:::

::: solution exr:pcar-chain-union
Suppose that $M[H]$ contains all $M_n$, where $H$ is generic on $\mathbb{P} \in M$ over $M$. Let $\mu$ be an uncountable regular cardinal of $M$ with $|\mathbb{P}| < \mu$. Then $\mathbb{P}$ has the $\mu$-cc in $M$. By @thm:pcar-cc the ordinal $\mu$ is a cardinal of $M[H]$, and it is uncountable there.

There is an $n$ with $\delta_n \ge \mu$. The union of $G_n$ is a function from $\omega$ onto $\delta_n$, and it is in $M_{n + 1} \subseteq M[H]$. So $\mu$ is countable in $M[H]$, a contradiction.

Each $M_n$ is a countable transitive model of ZFC with the ordinals of $M$. So the sequence is a chain of models of ZFC, and nothing in one step shows that the limit is out of reach.
:::

::: solution exr:pcar-no-amalgam
Let $D_0, D_1, \dots$ be a list of all open dense subsets of $\operatorname{Fn}(\omega, 2)$ in $M$. The list exists, since $M$ is countable. We define $c$ and $d$ on larger and larger finite sets. Let $k_0 = 0$. Suppose that $c$ and $d$ are defined below $k = k_n$.

- Extend $c \restriction k$ to a condition in $D_n$ whose domain is an ordinal $l \ge k$. This defines $c$ below $l$. Let $d(i) = 0$ for $k \le i < l$, let $d(l) = 1$, and let $c(l) = z(n)$, where $z$ is read as a function to $2$.
- Extend $d \restriction (l + 1)$ to a condition in $D_n$ whose domain is an ordinal $m \ge l + 1$. This defines $d$ below $m$. Let $c(i) = 0$ for $l + 1 \le i < m$, let $c(m) = 1$ and $d(m) = 0$. Let $k_{n + 1} = m + 1$.

Finite parts of $c$ and of $d$ are in each $D_n$. So both are Cohen reals over $M$.

Suppose that a transitive model $N$ of ZFC contains $c$ and $d$. In $N$ we find $z$ again. If $k = k_n$ is known, then $l$ is the first place from $k$ on with $d(l) = 1$, and $z(n) = c(l)$. Next, $m$ is the first place after $l$ with $c(m) = 1$, and $k_{n + 1} = m + 1$. So $z \in N$. It codes a well-order of $\omega$, and by @thm:absm-recursion the type of this well-order is in $N$. This type is the least ordinal that is not in $M$. So $N$ has more ordinals than $M$. In particular $N$ is not a generic extension of $M$.
:::

::: solution exr:pcar-cohen-knaster
1. Let $\mathbb{P} = \bigcup_{n < \omega} C_n$ with centered sets $C_n$, and let $X \subseteq \mathbb{P}$ be uncountable. Some $X \cap C_n$ is uncountable, and any two of its elements are compatible.
2. The poset $\operatorname{Fn}(\omega, 2)$ is countable, and each set $\{p\}$ is centered.
3. Let $(s_0, e_0), \dots, (s_{k - 1}, e_{k - 1})$ be a finite list of pairs with $s_i \in 2^{<\omega}$ and $e_i \in 2$, such that the neighbourhoods $N_{s_i}$ are pairwise disjoint. Let $C$ be the set of all conditions $p$ such that each $x \in \operatorname{dom}(p)$ is in some $N_{s_i}$, and then $p(x) = e_i$. All conditions in $C$ are parts of one function on $\bigcup_i N_{s_i}$. So the union of finitely many of them is a condition, and $C$ is centered.

   Let $p$ be any condition. Its domain is a finite subset of $2^\omega$, so its points have pairwise disjoint neighbourhoods $N_s$. With the values of $p$ we get a list whose set $C$ contains $p$. There are only countably many such lists. So $\operatorname{Fn}(2^\omega, 2)$ is a union of countably many centered sets.
:::

::: solution exr:pcar-collapse-cohen
For $\alpha = \omega \cdot \xi + k$ let $e(\alpha) \in \{0, 1\}$ be the parity of $k$. For a condition $p$ of $\operatorname{Fn}(\omega, \omega_1)$ let $\bar{p} = e \circ p$. This is a condition of $\operatorname{Fn}(\omega, 2)$.

Let $D \in M$ be dense in $\operatorname{Fn}(\omega, 2)$, and let $D'$ be the set of the $p$ with $\bar{p} \in D$. It is in $M$, and it is dense: given $p$, take $d \in D$ with $d \supseteq \bar{p}$. Let $p'$ extend $p$ by $p'(n) = d(n)$ for $n \in \operatorname{dom}(d) \setminus \operatorname{dom}(p)$. Since $e(0) = 0$ and $e(1) = 1$, we have $\bar{p}' = d$. So $G$ has an element $p$ with $\bar{p} \in D$, and $\bar{p}$ is a finite part of $c$. So $c$ is a Cohen real over $M$.

The models are different. By the ccc, $\omega_1^M$ is uncountable in $M[c]$, and it is countable in $M[G]$.
:::

::: solution exr:pcar-levy-homogeneous
Let $p$ and $q$ be conditions. For a permutation $\pi$ of $\kappa$ let
$$ i_\pi(p) = \{((\alpha, \pi(\xi)), \eta) : ((\alpha, \xi), \eta) \in p\} . $$
The values in row $\alpha$ stay in row $\alpha$, so $i_\pi(p)$ is a condition. The map $i_\pi$ preserves $\subseteq$ in both directions and has the inverse $i_{\pi^{-1}}$. So it is an automorphism.

Let $a$ be the set of the second coordinates in $\operatorname{dom}(p)$, and $b$ the same for $q$. Both have size less than $\kappa$. So there is a permutation $\pi$ of $\kappa$ with $\pi[a] \cap b = \emptyset$: choose $b' \subseteq \kappa \setminus (a \cup b)$ of size $|a|$, exchange $a$ and $b'$, and fix all other points. Then $\operatorname{dom}(i_\pi(p))$ and $\operatorname{dom}(q)$ are disjoint. So $i_\pi(p) \cup q$ is a condition, and $i_\pi(p)$ and $q$ are compatible.
:::

::: solution exr:pcar-least-theta
Write $s = s(\mathbb{P})$. Each antichain has size less than $s$, and for each cardinal $\mu < s$ there is an antichain of size $\mu$. The same is true for $s(p)$ and the conditions below $p$. If $q \le p$, then $s(q) \le s(p)$.

1. Let $p$ be given. Among the $q \le p$ take one with the least $s(q)$. Then all extensions of $q$ have the same number, so $q$ is stable. The antichain $W$ is then a maximal antichain of $\mathbb{P}$, and $|W| < s$.
2. *Let $s = \omega$.* By stability $s(q) = \omega$ for all $q \le p$, so each $q \le p$ has two incompatible extensions. As in @exr:pcar-finite we get an infinite antichain below $p$. This contradicts $s = \omega$.

   *Let $s$ be singular.* Let $\lambda = \operatorname{cf} s < s$, and let $(s_i)_{i < \lambda}$ be cardinals below $s$ with the supremum $s$. Since $\lambda < s(p)$, there is an antichain $\{q_i : i < \lambda\}$ below $p$. By stability $s(q_i) = s > s_i$. So there is an antichain $A_i$ of size $s_i$ below $q_i$. For $i \ne j$ each element of $A_i$ is incompatible with each element of $A_j$. So $\bigcup_i A_i$ is an antichain of size $s$. This is a contradiction.
3. Let $\nu$ be the supremum of the $s(p)$ with $p \in W$. Let $A$ be any antichain. Each $a \in A$ is compatible with some $p \in W$, and we choose a common extension $a'$ of $a$ and this $p$. For different $a$ the $a'$ are incompatible. So fewer than $s(p)$ elements of $A$ belong to $p$, and $|A| \le |W| \cdot \nu$.

   *Let $s = \omega$.* Then $W$ is finite and all $s(p)$ are finite. So all antichains have size at most $|W| \cdot \nu < \omega$, and this contradicts $s = \omega$.

   *Let $s$ be singular.* If $\nu < s$, then $|W| \cdot \nu < s$. The cardinal $s$ is a limit cardinal, so some $\mu < s$ is larger than this product, and there is no antichain of size $\mu$. This is a contradiction. So $\nu = s$. Let $\lambda$ and $(s_i)_{i < \lambda}$ be as in part 2. By recursion choose different $p_i \in W$ with $s(p_i) > s_i$. This is possible: the numbers $s(p_j)$ for $j < i$ are fewer than $\lambda = \operatorname{cf} s$ numbers below $s$, so they have a bound below $s$. Take an antichain of size $s_i$ below each $p_i$. The union is an antichain of size $s$, a contradiction.
:::

::: solution exr:pcar-shooting-complement
1. Let $\delta = \delta_X \notin S$, and suppose that $q$ is a master condition for $X$. Take $r \le q$ with $\max r > \delta$. Let $\beta < \delta$. The set $E_\beta = \{c : \max c > \beta\}$ is dense and in $X$. So there is a $d \in E_\beta \cap X$ that is compatible with $r$. One of $d$ and $r$ is an initial part of the other. Since $d \in X$, we have $\max d \in X \cap \omega_1 = \delta$. So $d$ is an initial part of $r$, and $\max d$ is an element of $r$ with $\beta < \max d < \delta$. This is so for each $\beta < \delta$. So $\delta$ is a limit point of the closed set $r$, and $\delta \in r \subseteq S$. This is a contradiction.
2. Let $S' \subseteq S$ be stationary in $M$, and let $p$ force that $\dot{C}'$ is a club. Take $E$ as in part 3 of the proof of @thm:pcar-proper, now for $\mathbb{C}_S$ and $\dot{C}'$. Since $S'$ is stationary, there is a countable $X \preccurlyeq H(\theta)$ with $S, \mathbb{C}_S, p, E \in X$ and $\delta_X \in S'$. Let $D_0, D_1, \dots$ be a list of the dense sets in $X$. As in the proof of @thm:pcar-club-shooting there is a decreasing sequence $p = p_0 \ge p_1 \ge \dots$ in $X$ with $p_{n + 1} \in D_n$ whose maxima converge to $\delta_X$. Its union together with $\delta_X \in S$ is a condition $q$. It is below an element of $D_n \cap X$ for each $n$, so it is a master condition. The end of the proof of @thm:pcar-proper shows $q \Vdash \check{\delta}_X \in \dot{C}'$. So $q$ forces that $\dot{C}'$ meets $S'$.
3. If $S' \cap S$ is stationary in $M$, then by part 2 it is stationary in $M[G]$, and so is $S'$. If not, then some club $E \in M$ does not meet $S' \cap S$. In $M[G]$ the set $E \cap C$ is a club, and $C \subseteq S$. So $E \cap C$ does not meet $S'$, and $S'$ is not stationary.
:::

::: solution exr:pcar-sigma-size
*Large antichains.* Let $r \in \mathbb{P}$. The conditions below $r$ form an atomless $\sigma$-closed poset. By @exr:pcar-closed-antichain and CH there is an antichain of size $\aleph_1$ below $r$.

*The embedding.* Let $i(\emptyset) = \mathbb{1}$. Let $\alpha < \omega_1$, let $s: \alpha \to \omega_1$, and let $i$ be defined on all $s \restriction \beta \in \mathbb{T}$ with $\beta \le \alpha$, such that longer functions have stronger values. Let $L_s$ be the set of the conditions that are below all these values. It is not empty, since $\mathbb{P}$ is $\sigma$-closed. It is open. Let $D_s$ be the set of the $q \in L_s$ with $q \le p_\alpha$ or $q \perp p_\alpha$. Each element of $L_s$ has an extension in $D_s$, and $D_s$ is open. So $D_s$ contains an antichain of size $\aleph_1$, and we extend it to a maximal antichain $A_s \subseteq D_s$ of $L_s$. It has size $\aleph_1$, since $|\mathbb{P}| = \aleph_1$. Let $\xi \mapsto i(s \cup \{(\alpha, \xi)\})$ be a one-to-one map from $\omega_1$ onto $A_s$. This defines $i$ on all of $\mathbb{T}$ by recursion.

*Order and incompatibility.* If $t \supseteq s$, then $i(t) \le i(s)$. If $t$ and $t'$ are incompatible, let $\alpha$ be the first place where they differ, and $s = t \restriction \alpha$. Then $i(t)$ and $i(t')$ are below two different elements of $A_s$. So $i(t) \perp i(t')$.

*Density.* Let $r \in \mathbb{P}$, and let $\alpha < \omega_1$ with $p_\alpha = r$. We build a function $t: \alpha + 1 \to \omega_1$ and a decreasing sequence $(r_\beta)_{\beta \le \alpha}$ below $r$ with $r_\beta \le i(t \restriction (\beta + 1))$. Suppose that this is done below $\beta$. Let $r'$ be a lower bound of $r$ and all $r_\eta$ with $\eta < \beta$. Then $r' \in L_{t \restriction \beta}$. Since $A_{t \restriction \beta}$ is maximal, $r'$ is compatible with one of its elements. This element gives $t(\beta)$, and $r_\beta$ is a common extension. At the end $r_\alpha$ is below $i(t)$ and below $p_\alpha$. By the choice of $D_{t \restriction \alpha}$ the condition $i(t)$ is below $p_\alpha$ or incompatible with it. So $i(t) \le p_\alpha = r$.

*The end.* So $i$ is a dense embedding. The poset $\operatorname{Fn}(\omega_1, 2, \omega_1)$ is atomless and $\sigma$-closed, and its size is $\aleph_1^{\aleph_0} = 2^{\aleph_0} = \aleph_1$. So there is a dense embedding of $\mathbb{T}$ into it as well. By @thm:fpos-completion the three completions are isomorphic.

CH gives that $\operatorname{Fn}(\omega_1, 2, \omega_1)$ has size $\aleph_1$ and that the antichains have the right size. In fact CH follows from the other hypotheses: $\mathbb{P}$ has an antichain of size $2^{\aleph_0}$ and only $\aleph_1$ elements.
:::

::: solution exr:pcar-not-proper
1. The set $T$ is stationary in $\omega_2$, so it is unbounded. Given $c$, take an $s \in T$ with $s > \beta$ and $s > \max c$. Then $c \cup \{s\}$ is an extension of $c$ in the set.
2. Build a continuous increasing chain $(N_\xi)_{\xi < \omega_2}$ of elementary submodels of $H(\theta)$ of size $\aleph_1$, with $T, \mathbb{P} \in N_0$, $\omega_1 \subseteq N_0$ and $\xi \in N_{\xi + 1}$. For $\alpha \in N_\xi \cap \omega_2$ there is a function from $\omega_1$ onto $\alpha + 1$ in $N_\xi$. So $\alpha \subseteq N_\xi$, and $\delta_\xi = N_\xi \cap \omega_2$ is an ordinal below $\omega_2$. The set of all $\delta_\xi$ is a club in $\omega_2$. So some $\delta_\xi$ is in $T'$, and we take $N = N_\xi$ and $\delta = \delta_\xi$.

   We have $\operatorname{cf} \delta = \omega$. So there is a countable set $a \subseteq \delta$ that is cofinal in $\delta$. By @thm:lsk-downward there is a countable $X \preccurlyeq N$ with $T, \mathbb{P} \in X$ and $a \subseteq X$. Then $\sup(X \cap \omega_2) = \delta$, and $X \preccurlyeq H(\theta)$.

   Suppose that $q$ is a master condition for $X$. Take $r \le q$ with $\max r > \delta$. For $\beta \in X \cap \omega_2$ the set of part 1 is in $X$. So it has an element $d \in X$ that is compatible with $r$, and $\beta < \max d < \delta$. So $d$ is an initial part of $r$, and $\max d \in r$. This is so for all $\beta$ in a cofinal subset of $\delta$. Since $r$ is closed, $\delta \in r \subseteq T$. But $\delta \in T'$, and $T \cap T' = \emptyset$. This is a contradiction.
3. Let $E = \{(r, \beta, \gamma) : r \le p, \ \beta < \gamma < \omega_1, \ r \Vdash \check{\gamma} \in \dot{C}\}$. As in part 2 there is an $N \preccurlyeq H(\theta)$ of size $\aleph_1$ with $T, \mathbb{P}, p, E \in N$, $\omega_1 \subseteq N$ and $\delta = N \cap \omega_2 \in T$. Let $(X_\xi)_{\xi < \omega_1}$ be a chain as in the exercise with the union $N$, such that $X_0$ contains $T, \mathbb{P}, p, E$ and a cofinal subset of $\delta$. The ordinals $X_\xi \cap \omega_1$ form a continuous increasing sequence, and its supremum is $\omega_1$. So $X_\xi \cap \omega_1 = \xi$ for all $\xi$ in a club, and we can take $\xi \in S$. Let $X = X_\xi$.

   Let $D_0, D_1, \dots$ be a list of the dense sets of $\mathbb{P}$ in $X$. Choose $p = p_0 \ge p_1 \ge \dots$ in $X$ with $p_{n + 1} \in D_n$. The sets of part 1 with $\beta \in X \cap \omega_2$ are in the list. So the maxima $\max p_n$ converge to $\sup(X \cap \omega_2) = \delta$. Let $q = \bigcup_n p_n \cup \{\delta\}$. Since $\delta \in T$, this is a countable closed subset of $T$ with the largest element $\delta$. So $q$ is a condition below $p$, and it is a master condition for $X$. As in part 3 of the proof of @thm:pcar-proper, $q \Vdash \check{\xi} \in \dot{C}$. So $q$ forces that $\dot{C}$ meets $S$.
4. By part 2 the poset is not proper. By part 3 it preserves stationary subsets of $\omega_1$. It also preserves $\omega_1$. For this let $p$ force that $\dot{f}$ is a function from $\check{\omega}$ to $\check{\omega}_1$. Do part 3 with $E' = \{(r, n, \gamma) : r \le p, \ r \Vdash \dot{f}(\check{n}) = \check{\gamma}\}$. The condition $q$ forces that all values of $\dot{f}$ are in $X \cap \omega_1$, so $\dot{f}$ is not onto. The paper [@fengjech1998] studies when a poset of this kind preserves stationary sets.
:::

::: solution exr:pcar-seven
If the root has two elements, then the other elements of the members are different points of the remaining five. So there are at most $5$ members, and $\{0, 1, 2\}, \{0, 1, 3\}, \dots, \{0, 1, 6\}$ is an example. If the root has one element, then the members use disjoint pairs from the remaining six points. So there are at most $3$ members, for example $\{0, 1, 2\}, \{0, 3, 4\}, \{0, 5, 6\}$. If the root is empty, then the members are disjoint triples from seven points, so there are at most $2$.

The function `WithRoot` of `examples/F9/chains` confirms the three numbers, and `Largest` gives $5$. @alg:pcar-delta finds five members as well: for $\gamma = 2$ the group of $R = \{0, 1\}$ has five sets with different upper parts.
:::

::: solution exr:pcar-lean
```lean
import Mathlib.SetTheory.Cardinal.Regular

open Ordinal

example (F : ℕ → Set Ordinal) (hF : ∀ n, (F n).Countable)
    (h : ∀ n, ∀ β ∈ F n, β < ω_ 1) :
    ∃ γ < ω_ 1, ∀ β ∈ ⋃ n, F n, β ≤ γ := by
  have hU : Countable (⋃ n, F n) := (Set.countable_iUnion hF).to_subtype
  have hlt : ∀ x : ⋃ n, F n, (x : Ordinal) < ω_ 1 := by
    rintro ⟨β, hβ⟩
    obtain ⟨n, hn⟩ := Set.mem_iUnion.1 hβ
    exact h n β hn
  refine ⟨⨆ x : ⋃ n, F n, (x : Ordinal), Ordinal.iSup_lt_omega_one hlt, ?_⟩
  intro β hβ
  exact Ordinal.le_iSup (fun x : ⋃ n, F n ↦ (x : Ordinal)) ⟨β, hβ⟩
```

The sets $F_n$ are the countable sets of the exercise, and the hypothesis `h` says that they are subsets of $\omega_1$. The union is countable by `Set.countable_iUnion`. The bound $\gamma$ is the supremum of its elements. The lemma `Ordinal.iSup_lt_omega_one` says that a countable supremum of countable ordinals is countable, so $\gamma < \omega_1$. This lemma is the place where the proof uses that $\omega_1$ is regular. The lemma `Ordinal.le_iSup` gives the last claim.
:::
