---
title: Exercises
---

In these exercises $M$ is a countable transitive model of ZFC.

::: exercise exr:pcar-finite {level=1}
Let $\mathbb{P}$ be the poset of all sequences of zeros and ones of length at most $3$, with the longer sequences stronger.

1. What is the size of the largest antichain? For which infinite cardinals $\theta$ does $\mathbb{P}$ have the $\theta$-cc?
2. Let $\mathbb{Q}$ be any poset with the $\omega$-cc. Show that each condition has an extension $q$ such that all extensions of $q$ are pairwise compatible.
3. Show that each generic filter on $\mathbb{Q}$ over $M$ is in $M$, if $\mathbb{Q} \in M$ has the $\omega$-cc in $M$.
:::

::: exercise exr:pcar-closed-antichain {level=1}
Let $\mathbb{P}$ be an atomless $\sigma$-closed poset. Show that $\mathbb{P}$ has an antichain of size $2^{\aleph_0}$. (Build conditions $p_s$ for the finite sequences $s$ of zeros and ones.) Conclude that no atomless $\sigma$-closed poset has the ccc.
:::

::: exercise exr:pcar-powers {level=1}
Let $M[G]$ be the extension of @ex:pcar-aleph-three, over a model $M$ of GCH. Find $2^{\aleph_1}$, $2^{\aleph_2}$ and $2^{\aleph_3}$ in $M[G]$. Which infinite cardinals $\mu$ with $\mu \le \aleph_4$ satisfy $2^\mu = \mu^+$ in $M[G]$?
:::

::: exercise exr:pcar-countable-product {level=1}
Let $\mathbb{P}, \mathbb{Q} \in M$ be countable atomless posets, and let $G \times H$ be generic on $\mathbb{P} \times \mathbb{Q}$ over $M$. Show that $\mathbb{P} \times \mathbb{Q}$ has the ccc, and that $M[G][H] = M[c]$ for some Cohen real $c$ over $M$.
:::

::: exercise exr:pcar-theta-necessary {level=2}
Let $2^{\aleph_0} \ge \aleph_2$. For $x \in 2^\omega$ let $A_x = \{x \restriction n : n < \omega\}$. Show that no three of these countable sets form a Δ-system. So the condition $|\alpha|^{<\kappa} < \theta$ in @thm:pcar-delta-system cannot be omitted for $\kappa = \omega_1$ and $\theta = \omega_2$.
:::

::: exercise exr:pcar-suslin-branch {level=2}
Let $\mathbb{P} \in M$ be $\sigma$-closed in $M$, let $T \in M$ be a tree of height $\omega_1$ with countable levels in $M$, and let $T$ have no cofinal branch in $M$. Show that $T$ has no cofinal branch in $M[G]$, for $G$ generic on $\mathbb{P}$ over $M$. So a Suslin tree of $M$ gets no uncountable branch in $M[G]$. (Suppose that $p$ forces that $\dot{b}$ is a cofinal branch. Show that each $q \le p$ has two extensions that force different nodes of the same level into $\dot{b}$. Then use the idea of @exr:pcar-closed-antichain.)
:::

::: exercise exr:pcar-sigma-stationary {level=2}
Let $\mathbb{P}$ be $\sigma$-closed in $M$, and let $S \in M$ be a stationary subset of $\omega_1$ in $M$. Show without elementary submodels that $S$ is stationary in $M[G]$. For this let $p$ force that $\dot{C}$ is a club in $\check{\omega}_1$. Build a decreasing sequence $(p_\alpha)_{\alpha < \omega_1}$ below $p$ and an increasing continuous sequence $(\gamma_\alpha)_{\alpha < \omega_1}$ of ordinals, such that $p_\alpha \Vdash \check{\gamma}_\alpha \in \dot{C}$ for each limit $\alpha > 0$.
:::

::: exercise exr:pcar-chain-union {level=2}
The set of the ordinals of $M$ is a countable limit ordinal. Choose cardinals $\delta_0 < \delta_1 < \dots$ of $M$ that are cofinal in it. Let $M_0 = M$, and let $M_{n + 1} = M_n[G_n]$, where $G_n$ is generic on $\operatorname{Fn}(\omega, \delta_n)$ over $M_n$. Show that no generic extension $M[H]$ of $M$ contains the union of all $M_n$.
:::

::: exercise exr:pcar-no-amalgam {level=2}
Build Cohen reals $c$ and $d$ over $M$ such that no transitive model $N$ of ZFC with the same ordinals as $M$ contains both. (Let $z \subseteq \omega$ code a well-order of $\omega$ whose type is the least ordinal not in $M$. Let $c$ meet a dense set in one block of places while $d$ is zero there, then exchange the roles. Mark the end of each block, and write the next digit of $z$ there.)
:::

::: exercise exr:pcar-cohen-knaster {level=2}
1. A set $C$ of conditions is *centered* if each finite subset of $C$ has a common extension. Show that a poset that is a union of countably many centered sets has the Knaster property.
2. Show in this way that $\operatorname{Fn}(\omega, 2)$ has the Knaster property.
3. Show in the same way, without the Δ-system lemma, that $\operatorname{Fn}(2^\omega, 2)$ has it. (Finitely many different points of $2^\omega$ have pairwise disjoint neighbourhoods $N_s$, where $N_s$ is the set of the $x$ that begin with $s$.)
:::

::: exercise exr:pcar-collapse-cohen {level=2}
Let $G$ be generic on $\operatorname{Fn}(\omega, \omega_1)^M$ over $M$, and let $g = \bigcup G$. Each ordinal $\alpha < \omega_1^M$ is $\omega \cdot \xi + k$ with $k < \omega$. Let $c(n) = 0$ if this $k$ is even for $\alpha = g(n)$, and $c(n) = 1$ if it is odd. Show that $c$ is a Cohen real over $M$. Is $M[c] = M[G]$?
:::

::: exercise exr:pcar-levy-homogeneous {level=2}
Let $\kappa$ be a regular infinite cardinal and $\theta > \kappa$. Show that $\operatorname{Col}(\kappa, {<}\theta)$ is weakly homogeneous (@def:fpos-homogeneous). (Move the columns.)
:::

::: exercise exr:pcar-least-theta {level=3 source=erdostarski1943}
Let $\mathbb{P}$ be a poset, and let $s(\mathbb{P})$ be the least cardinal $\theta$ such that no antichain has size $\theta$. Suppose that $s(\mathbb{P})$ is infinite. We show that it is regular and uncountable. For $p \in \mathbb{P}$ let $s(p)$ be the same number for the poset of all $q \le p$. Call $p$ *stable* if $s(q) = s(p)$ for all $q \le p$.

1. Show that the stable conditions are dense. Let $W$ be a maximal antichain of stable conditions.
2. Let $s = s(\mathbb{P})$ be singular or $\omega$. Suppose that $s(p) = s$ for some $p \in W$. Build an antichain of size $s$ below $p$.
3. Suppose that $s(p) < s$ for all $p \in W$. If $s = \omega$, find a contradiction. If $s$ is singular, show that the supremum of these numbers is $s$, and build an antichain of size $s$ again.
:::

::: exercise exr:pcar-shooting-complement {level=3}
Let $S \in M$ be such that $S$ and $\omega_1 \setminus S$ are stationary in $M$, and let $G$ be generic on $\mathbb{C}_S^M$ over $M$.

1. Let $X$ be as in @def:pcar-proper for $\mathbb{P} = \mathbb{C}_S$, with $\delta_X \notin S$. Show directly that $X$ has no master condition.
2. Show that each stationary set $S' \subseteq S$ of $M$ is stationary in $M[G]$.
3. Conclude that a set $S' \in M$, $S' \subseteq \omega_1$, is stationary in $M[G]$ if and only if $S' \cap S$ is stationary in $M$.
:::

::: exercise exr:pcar-sigma-size {level=3}
Assume CH. Let $\mathbb{P}$ be an atomless $\sigma$-closed poset of size $\aleph_1$. Show that $\operatorname{RO}(\mathbb{P})$ is isomorphic to $\operatorname{RO}(\operatorname{Fn}(\omega_1, 2, \omega_1))$. (Let $\mathbb{T}$ be the set of all functions from $\beta$ to $\omega_1$, where $\beta < \omega_1$ is $0$ or a successor ordinal, with longer functions stronger. Build a dense embedding $i: \mathbb{T} \to \mathbb{P}$. Let $\mathbb{P} = \{p_\alpha : \alpha < \omega_1\}$, and take care that each $i(s)$ with $\operatorname{dom}(s) = \alpha + 1$ is below $p_\alpha$ or incompatible with it.) Where is CH needed?
:::

::: exercise exr:pcar-not-proper {level=4 source=fengjech1998}
This exercise gives a poset that destroys no stationary subset of $\omega_1$ and is not proper. Let $T$ and $T'$ be disjoint stationary subsets of $\{\delta < \omega_2 : \operatorname{cf} \delta = \omega\}$; such sets exist by [@jech2003, Chapter 8]. Let $\mathbb{P}$ be the set of all countable closed sets $c \subseteq T$ with a largest element, together with $\emptyset$, ordered by end extension.

1. Show that $\{c : \max c > \beta\}$ is dense for each $\beta < \omega_2$.
2. Let $\theta$ be large. Show that there is an $N \preccurlyeq H(\theta)$ of size $\aleph_1$ with $T, \mathbb{P} \in N$, $\omega_1 \subseteq N$ and $\delta = N \cap \omega_2 \in T'$. Take a countable $X \preccurlyeq N$ with $T, \mathbb{P} \in X$ and $\sup(X \cap \omega_2) = \delta$. Show that $X$ has no master condition.
3. Let $S \subseteq \omega_1$ be stationary, and let $p$ force that $\dot{C}$ is a club in $\check{\omega}_1$. Take $N$ as in part 2, but with $\delta \in T$ and with $p$ and enough of $\dot{C}$ in $N$. Write $N$ as the union of a continuous increasing chain of countable $X_\xi \preccurlyeq N$ with $\xi < \omega_1$ and $\sup(X_0 \cap \omega_2) = \delta$. Find a $\xi \in S$ with $X_\xi \cap \omega_1 = \xi$, and build a master condition for this $X_\xi$.
4. Conclude that $\mathbb{P}$ preserves $\omega_1$ and all stationary subsets of $\omega_1$, and that it is not proper.
:::

::: exercise exr:pcar-seven {level=2 compute=true}
Let $\mathcal{F}$ be the family of all 35 subsets of $\{0, \dots, 6\}$ with three elements. For each possible size of the root find the largest Δ-system in $\mathcal{F}$, first by hand and then with a program. Does @alg:pcar-delta find the largest one?
:::

::: exercise exr:pcar-lean {level=2 lean=true}
For $\theta = \omega_1$ and a countable ordinal $\alpha$, the set $U$ in the proof of @thm:pcar-cc is a union of countably many countable sets. Prove in Lean with Mathlib that such a set $U \subseteq \omega_1$ has an upper bound in $\omega_1$. Mathlib writes `Ordinal.omega 1` for the ordinal $\omega_1$.
:::

## Talk about it

- Two friends disagree. One says: "After the collapse $\omega_2^M$ is the true $\omega_1$." The other says that $\omega_1^M$ was never uncountable, since $M$ is countable. What would you tell them?
- *Teach it.* Explain with the two rows of @fig:pcar-spectrum why chain conditions protect large cardinals and closure protects small ones.
- Why is a chain condition a statement about the pair of a model and a poset, and not about the poset only?
- Project: choose three posets of partial functions, and draw for each of them the row of the cardinals of $M$, the gap, and the names in $M[G]$, first under GCH and then for $2^{\aleph_0} = \aleph_5$.
