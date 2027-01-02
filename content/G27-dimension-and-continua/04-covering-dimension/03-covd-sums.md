---
title: Sum theorems
---

A normal space that is a countable union of closed sets of dimension at most $n$ has dimension at most $n$. The proof changes a cover on one closed set at a time.

## One closed set

::: lemma lem:covd-step (Changing a cover on one closed set) {lean="none: Mathlib has no covering dimension; not yet tied"}
Let $X$ be a normal space, let $F \subseteq X$ be closed with $\dim F \le n$, and let $(U_s)_{s \in S}$ be an open cover of $X$ of which only finitely many members meet $F$. Then there is an open cover $(W_s)_{s \in S}$ of $X$ with $W_s \subseteq U_s$, $W_s \setminus F = U_s \setminus F$ for each $s$, and $\operatorname{ord}(F \cap W_s)_{s \in S} \le n$.
:::

::: proof
Let $S_0$ be the finite set of the $s$ with $U_s \cap F \ne \varnothing$. The sets $F \cap U_s$ with $s \in S_0$ form a finite open cover of the normal space $F$. By part 3 of @lem:covd-shrink-order it has an open shrinking $(V_s)_{s \in S_0}$ in $F$ of order at most $n$. Put $V_s = \varnothing$ for $s \notin S_0$. Each $V_s$ is open in $F$, so $V_s = F \cap O_s$ for an open set $O_s$ of $X$, and we may replace $O_s$ by $O_s \cap U_s$, since $V_s \subseteq U_s$. Put
$$ W_s = (U_s \setminus F) \cup V_s = U_s \cap \big( (X \setminus F) \cup O_s \big) . $$
The two sides agree: the right side is $(U_s \setminus F) \cup O_s$, and $O_s$ is the union of $V_s = O_s \cap F$ and $O_s \setminus F \subseteq U_s \setminus F$. So $W_s$ is open, $W_s \subseteq U_s$, $W_s \setminus F = U_s \setminus F$ and $F \cap W_s = V_s$. A point outside $F$ lies in some $U_s \setminus F$, and a point of $F$ lies in some $V_s$, so the $W_s$ cover $X$. Finally $\operatorname{ord}(F \cap W_s) = \operatorname{ord}(V_s) \le n$, because empty members do not change the order.
:::

## Countable unions

::: theorem thm:covd-countable-sum (The countable sum theorem) {lean="none: Mathlib has no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
Let $X$ be a normal space with $X = \bigcup_{m \ge 1} F_m$, where each $F_m$ is closed and $\dim F_m \le n$. Then $\dim X \le n$.
:::

The plan of the proof: apply @lem:covd-step to $F_1, F_2, \dots$ in turn, and shrink a little at each step. On $F_m$ the order is fixed at step $m$. The intersections of the closures over all steps form a closed refinement of order at most $n$.

::: proof
Let $(U_1, \dots, U_k)$ be a finite open cover of $X$, and put $U^0_i = U_i$. Suppose that the open cover $(U^{m-1}_i)_{i \le k}$ is defined. Apply @lem:covd-step to $F_m$ and this cover, which has only finitely many members. It gives an open cover $(W_i)$ with $W_i \subseteq U^{m-1}_i$ and $\operatorname{ord}(F_m \cap W_i) \le n$. By @lem:ury-shrinking there is an open cover $(U^m_i)$ with $\overline{U^m_i} \subseteq W_i$. Then for each $m \ge 1$:

1. $\overline{U^m_i} \subseteq U^{m-1}_i$ for each $i$;
2. $\operatorname{ord}(F_m \cap \overline{U^m_i})_{i \le k} \le n$, since $F_m \cap \overline{U^m_i} \subseteq F_m \cap W_i$.

Put $K_i = \bigcap_{m \ge 1} \overline{U^m_i}$. It is closed, and $K_i \subseteq \overline{U^1_i} \subseteq U_i$.

The sets $K_i$ cover $X$. Let $x \in X$ and $J_m = \{ i : x \in \overline{U^m_i} \}$. Each $J_m$ is nonempty, because the sets $U^m_i$ cover $X$. By condition 1, $\overline{U^{m+1}_i} \subseteq U^m_i \subseteq \overline{U^m_i}$, so $J_{m+1} \subseteq J_m$. A decreasing sequence of nonempty subsets of the finite set $\{ 1, \dots, k \}$ is constant from some point on, so some $i$ lies in all $J_m$, and $x \in K_i$.

The order of $(K_i)$ is at most $n$. Let $x \in X$, and choose $m$ with $x \in F_m$. If $x \in K_i$, then $x \in F_m \cap \overline{U^m_i}$. By condition 2 this holds for at most $n + 1$ indices $i$.

So $(K_i)$ is a finite closed refinement of $(U_i)$ of order at most $n$, and part 5 of @lem:covd-shrink-order gives $\dim X \le n$.
:::

A finite union is a countable union in which the last set repeats. So $\dim (F_1 \cup \dots \cup F_r) \le n$ when the $F_j$ are closed with $\dim F_j \le n$.

::: example ex:covd-line (The real line)
The line $\mathbb{R}$ is a metric space, so it is normal. It is the union of the closed intervals $[k, k + 1]$ with $k \in \mathbb{Z}$, and each has dimension $1$ (@ex:covd-interval). So $\dim \mathbb{R} \le 1$. The closed subspace $[0, 1]$ has dimension $1$, so $\dim \mathbb{R} \ge 1$ by @prop:covd-closed. So $\dim \mathbb{R} = 1$.
:::

The sets must be closed. The line is the union of $\mathbb{Q}$ and $\mathbb{R} \setminus \mathbb{Q}$, and both have dimension $0$ (@exr:covd-rationals). By the theorem, $\mathbb{R} \setminus \mathbb{Q}$ is not a countable union of closed sets of $\mathbb{R}$. Such sets would be closed in $\mathbb{R} \setminus \mathbb{Q}$, so of dimension at most $0$ by @prop:covd-closed. With the points of $\mathbb{Q}$ they would write $\mathbb{R}$ as a countable union of closed sets of dimension at most $0$, and $\dim \mathbb{R} \le 0$.

## Locally finite unions

For an infinite union we need local finiteness, and we change the cover along a well-ordering of the closed sets.

::: lemma lem:covd-locfin-shrink (Shrinking along a locally finite closed cover) {lean="none: Mathlib has no covering dimension; not yet tied"}
Let $X$ be a normal space, and let $(F_t)_{t \in T}$ be a locally finite closed cover of $X$ with $\dim F_t \le n$ for each $t$. Let $(U_s)_{s \in S}$ be an open cover of $X$ such that each $F_t$ meets only finitely many $U_s$. Then there is an open cover $(V_s)_{s \in S}$ of $X$ with $V_s \subseteq U_s$ for each $s$ and $\operatorname{ord}(V_s) \le n$.
:::

The plan of the proof: well-order the closed sets and apply @lem:covd-step to them in turn, by transfinite recursion. Local finiteness keeps the sets open and the family a cover at the limit steps.

::: proof
By the well-ordering theorem (@thm:cho-well-ordering) we write the closed sets as $F_\alpha$ for the ordinals $\alpha < \xi$. We build open covers $(U_{\alpha, s})_{s \in S}$ for $\alpha < \xi$ such that, with $U_{-1, s} = U_s$ and for all $-1 \le \beta < \alpha$:

1. $U_{\alpha, s} \subseteq U_{\beta, s}$;
2. $\operatorname{ord}(F_\alpha \cap U_{\alpha, s})_{s \in S} \le n$;
3. $U_{\beta, s} \setminus U_{\alpha, s} \subseteq \bigcup_{\beta < \gamma \le \alpha} F_\gamma$.

Here $-1$ is a symbol placed below all ordinals. Let $\alpha_0 \le \xi$, and suppose that the covers with $\alpha < \alpha_0$ are built. Put $U'_s = \bigcap_{-1 \le \alpha < \alpha_0} U_{\alpha, s}$.

Claim: the sets $U'_s$ are open and cover $X$. Let $x \in X$, and let $O$ be an open neighbourhood of $x$ that meets $F_\gamma$ only for $\gamma$ in a finite set $\Gamma$. If no $\gamma \in \Gamma$ is less than $\alpha_0$, put $\alpha_1 = -1$; otherwise let $\alpha_1$ be the largest $\gamma \in \Gamma$ below $\alpha_0$. For $\alpha_1 < \alpha < \alpha_0$, condition 3 gives $U_{\alpha_1, s} \setminus U_{\alpha, s} \subseteq \bigcup_{\alpha_1 < \gamma \le \alpha} F_\gamma$, and this set misses $O$. With condition 1 this gives $O \cap U'_s = O \cap U_{\alpha_1, s}$ for each $s$. So near $x$ the set $U'_s$ agrees with an open set, and $x$ lies in some $U_{\alpha_1, s}$, so in some $U'_s$. As $x$ was arbitrary, the claim holds.

If $\alpha_0 < \xi$, then $F_{\alpha_0}$ meets only finitely many $U'_s \subseteq U_s$. @lem:covd-step applied to $F_{\alpha_0}$ and $(U'_s)$ gives an open cover $(U_{\alpha_0, s})$ with $U_{\alpha_0, s} \subseteq U'_s$, with $U'_s \setminus U_{\alpha_0, s} \subseteq F_{\alpha_0}$, and with condition 2 for $\alpha_0$. Condition 1 holds since $U'_s \subseteq U_{\beta, s}$. For condition 3, let $\beta < \alpha_0$. A point of $U_{\beta, s} \setminus U'_s$ lies outside some $U_{\alpha, s}$ with $\beta < \alpha < \alpha_0$, so it lies in some $F_\gamma$ with $\beta < \gamma \le \alpha$, by condition 3 for $\alpha$. A point of $U'_s \setminus U_{\alpha_0, s}$ lies in $F_{\alpha_0}$.

For $\alpha_0 = \xi$ the claim says that the sets $V_s = \bigcap_{-1 \le \alpha < \xi} U_{\alpha, s}$ form an open cover of $X$, and $V_s \subseteq U_s$. Let $x \in X$, and choose $\alpha$ with $x \in F_\alpha$. If $x \in V_s$, then $x \in F_\alpha \cap U_{\alpha, s}$, and by condition 2 this holds for at most $n + 1$ indices $s$. So $\operatorname{ord}(V_s) \le n$.
:::

::: corollary cor:covd-locfin-sum (The locally finite sum theorem) {lean="none: Mathlib has no covering dimension; not yet tied"}
Let $X$ be a normal space with a locally finite closed cover $(F_t)_{t \in T}$ such that $\dim F_t \le n$ for each $t$. Then $\dim X \le n$.
:::

::: proof
A finite open cover has finitely many members, so each $F_t$ meets only finitely many of them. @lem:covd-locfin-shrink gives an open refinement with the same finite index set and of order at most $n$.
:::

For example, a metric space with a locally finite closed cover by sets homeomorphic to $[0, 1]$ has dimension at most $1$.

::: check chk:covd-sums
1. In the proof of @thm:covd-countable-sum, why do we take the closures $\overline{U^m_i}$ and not the open sets $U^m_i$ to form $K_i$?
2. Where does the proof of @lem:covd-locfin-shrink use that the cover $(F_t)$ is locally finite?
3. Let $X = \{ 0 \} \cup \{ 1/m : m \ge 1 \}$. Write $X$ as a countable union of closed sets of dimension $0$. Is the family of these sets locally finite?
:::
