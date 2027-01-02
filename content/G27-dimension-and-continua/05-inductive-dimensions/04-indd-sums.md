---
title: Sums and decompositions
---

A space of dimension $n$ is a union of $n + 1$ zero-dimensional pieces, and a countable union of closed pieces of dimension at most $n$ has dimension at most $n$. This section proves both together.

## Separation by a partition that misses a set

All spaces are separable metric. Such a space is normal: two disjoint closed sets $A$ and $B$ lie in open sets $U_A \supseteq A$ and $U_B \supseteq B$ with $\overline{U_A} \cap \overline{U_B} = \varnothing$. We put $d(x, \varnothing) = 1$, so that $x \mapsto d(x, F)$ is continuous for each $F$, and it is $0$ exactly on $\overline{F}$.

::: lemma lem:indd-separation (Separation lemma) {lean="none: Mathlib has HasSmallInductiveDimensionLE; partitions are not yet tied"}
Let $X$ be a separable metric space, $Z \subseteq X$ with $\operatorname{ind} Z \le 0$, and $A, B$ disjoint closed sets of $X$. Then there is a partition $L$ between $A$ and $B$ with $L \cap Z = \varnothing$.
:::

::: proof
Choose open $U_A \supseteq A$ and $U_B \supseteq B$ with disjoint closures. The sets $Z \cap \overline{U_A}$ and $Z \cap \overline{U_B}$ are disjoint and closed in $Z$. By @prop:indd-zero, part 3, $\operatorname{Ind} Z \le 0$, so there is a clopen set $Z_A$ of $Z$ with $Z \cap \overline{U_A} \subseteq Z_A \subseteq Z \setminus \overline{U_B}$. Put $Z_B = Z \setminus Z_A$, so $Z_B \cap \overline{U_A} = \varnothing$. Let $P = A \cup Z_A$ and $Q = B \cup Z_B$.

We show $\overline{P} \cap Q = \varnothing$. First $A \cap B = \varnothing$, and $A \cap Z_B = \varnothing$ since $A \subseteq U_A$. The open set $U_B$ misses $Z_A$, so it misses $\overline{Z_A}$, and $\overline{Z_A} \cap B = \varnothing$. Since $Z_A$ is closed in $Z$, $\overline{Z_A} \cap Z = Z_A$, which misses $Z_B$. So $\overline{P} = A \cup \overline{Z_A}$ misses $Q$. In the same way $P \cap \overline{Q} = \varnothing$: the open set $U_A$ misses $Z_B$, so $\overline{Z_B} \cap A = \varnothing$; $Z_A \cap B = \varnothing$; and $\overline{Z_B} \cap Z = Z_B$.

Put $U = \{ x : d(x, P) < d(x, Q) \}$ and $W = \{ x : d(x, Q) < d(x, P) \}$. They are open and disjoint. If $x \in P$, then $d(x, P) = 0 < d(x, Q)$, since $x \notin \overline{Q}$; so $P \subseteq U$. In the same way $Q \subseteq W$. (If $P = \varnothing$, then $d(x, P) = 1$ and $U = \varnothing$ may be the case, but $P \subseteq U$ still holds.) So $L = X \setminus (U \cup W)$ is a partition between $A$ and $B$. Since $Z = Z_A \cup Z_B \subseteq P \cup Q \subseteq U \cup W$, it misses $Z$.
:::

::: lemma lem:indd-addition (Adding a zero-dimensional set) {lean="none: Mathlib has HasSmallInductiveDimensionLE; the addition lemma is not yet tied"}
Let $X$ be a separable metric space and $n \ge 0$. If $X = Y \cup Z$ with $\operatorname{ind} Y \le n - 1$ and $\operatorname{ind} Z \le 0$, then $\operatorname{ind} X \le n$.
:::

::: proof
Let $x \in V$ with $V$ open. The sets $\{ x \}$ and $X \setminus V$ are closed and disjoint. @lem:indd-separation gives a partition $L$ between them with $L \cap Z = \varnothing$, with $X \setminus L = U \cup W$, $x \in U$ and $X \setminus V \subseteq W$. Then $U \subseteq V$, and $\partial U \subseteq L \subseteq Y$ by @lem:indd-boundary. So $\operatorname{ind} \partial U \le \operatorname{ind} Y \le n - 1$ by @lem:indd-subspace.
:::

The definition of $\operatorname{ind}$ gives a base of open sets $U$ with $\operatorname{ind} \partial U \le n - 1$. By @lem:indd-countable-base, a separable metric space with $\operatorname{ind} X \le n$ has a countable base $\{ B_1, B_2, \dots \}$ of open sets with $\operatorname{ind} \partial B_i \le n - 1$.

## The sum theorem

::: theorem thm:indd-sum (The sum theorem) {lean="none: Mathlib has HasSmallInductiveDimensionLE; the sum theorem is not yet tied"}
Let $X$ be a separable metric space and $n \ge -1$. If $X = \bigcup_{i \ge 1} F_i$ with each $F_i$ closed and $\operatorname{ind} F_i \le n$, then $\operatorname{ind} X \le n$.
:::

::: theorem thm:indd-decomposition (The decomposition theorem) {lean="none: Mathlib has HasSmallInductiveDimensionLE; the decomposition theorem is not yet tied"}
Let $X$ be a separable metric space and $n \ge 0$.

1. If $\operatorname{ind} X \le n$, then $X = Y \cup Z$ with $\operatorname{ind} Y \le n - 1$ and $\operatorname{ind} Z \le 0$.
2. $\operatorname{ind} X \le n$ exactly when $X = Z_0 \cup Z_1 \cup \dots \cup Z_n$ with $\operatorname{ind} Z_k \le 0$ for each $k$.
:::

We prove the two theorems together, following Hurewicz and Wallman [@hurewicz1941, Chapter II, Theorem II 2; Chapter III, Theorems III 2 and III 3]. Write $S_n$ for @thm:indd-sum for the number $n$, and $D_n$ for part 1 of @thm:indd-decomposition.

::: proof
Step 1: $S_{-1}$ and $S_0$. For $n = -1$ each $F_i$ is empty, so $X$ is empty. Let $n = 0$. By @prop:indd-zero, part 3, $\operatorname{Ind} F_i \le 0$ for each $i$. Let $A$ and $B$ be disjoint closed sets of $X$. We build open sets $G_0 \subseteq G_1 \subseteq \dots$ and $H_0 \subseteq H_1 \subseteq \dots$ with $\overline{G_i} \cap \overline{H_i} = \varnothing$, $A \subseteq G_0$, $B \subseteq H_0$, and $F_i \subseteq G_i \cup H_i$ for $i \ge 1$.

Choose $G_0$ and $H_0$ by normality. Given $G_{i-1}$ and $H_{i-1}$, the sets $F_i \cap \overline{G_{i-1}}$ and $F_i \cap \overline{H_{i-1}}$ are disjoint and closed in $F_i$. So there is a clopen set $K$ of $F_i$ that contains the first and misses the second. The sets $A_i = \overline{G_{i-1}} \cup K$ and $B_i = \overline{H_{i-1}} \cup (F_i \setminus K)$ are closed in $X$, since $K$ and $F_i \setminus K$ are closed in the closed set $F_i$. They are disjoint: $\overline{G_{i-1}} \cap \overline{H_{i-1}} = \varnothing$, $\overline{G_{i-1}} \cap F_i \subseteq K$, and $K \cap \overline{H_{i-1}} = \varnothing$. By normality choose open $G_i \supseteq A_i$ and $H_i \supseteq B_i$ with disjoint closures.

Put $U = \bigcup_i G_i$ and $W = \bigcup_i H_i$. They are open. They are disjoint, since $G_i \cap H_j \subseteq G_k \cap H_k = \varnothing$ for $k = \max(i, j)$. They cover $X$, since each point lies in some $F_i$. So $U$ is clopen, $A \subseteq U$ and $U \cap B = \varnothing$. With $A = \{ x \}$ and $B = X \setminus V$ for an open $V \ni x$, this gives $\operatorname{ind} X \le 0$.

Step 2: $S_{n-1}$ implies $D_n$, for $n \ge 0$. Let $\operatorname{ind} X \le n$, and take a countable base $\{ B_i \}$ with $\operatorname{ind} \partial B_i \le n - 1$. Put $Y = \bigcup_i \partial B_i$ and $Z = X \setminus Y$. Each $\partial B_i$ is closed in $X$, so closed in $Y$, and $S_{n-1}$ gives $\operatorname{ind} Y \le n - 1$. Let $z \in Z$ and $V \ni z$ open. Choose $B_i$ with $z \in B_i \subseteq V$. By the argument of @lem:indd-subspace, $\partial_Z (B_i \cap Z) \subseteq \partial B_i \cap Z = \varnothing$. So $B_i \cap Z$ is clopen in $Z$, and $\operatorname{ind} Z \le 0$.

Step 3: $S_0$ and $S_{n-1}$ imply $S_n$, for $n \ge 1$. Let $X = \bigcup_i F_i$ as in $S_n$. By the construction of Step 2 applied to $F_i$, there are countably many sets $M_{ij}$, closed in $F_i$ and so in $X$, with $\operatorname{ind} M_{ij} \le n - 1$, such that $F_i \setminus \bigcup_j M_{ij}$ has $\operatorname{ind} \le 0$. Put $Y = \bigcup_{i, j} M_{ij}$ and $Z = X \setminus Y$. By $S_{n-1}$, $\operatorname{ind} Y \le n - 1$. The set $Z$ is the union of the sets $F_i \cap Z$, which are closed in $Z$. Each of them lies in $F_i \setminus \bigcup_j M_{ij}$, so it has $\operatorname{ind} \le 0$ by @lem:indd-subspace. By $S_0$ applied to the space $Z$, $\operatorname{ind} Z \le 0$. Then @lem:indd-addition gives $\operatorname{ind} X \le n$.

Step 1 and induction on $n$ with Steps 2 and 3 prove $S_n$ and $D_n$ for all $n$.

Part 2 of @thm:indd-decomposition. If $\operatorname{ind} X \le n$, apply $D_n$, then $D_{n-1}$ to $Y$, and so on, $n$ times. This gives $n + 1$ sets with $\operatorname{ind} \le 0$. Conversely, let $X = Z_0 \cup \dots \cup Z_n$. By @lem:indd-addition and induction on $k$, $\operatorname{ind} (Z_0 \cup \dots \cup Z_k) \le k$ for each $k \le n$.
:::

::: corollary cor:indd-union (Unions of two sets) {lean="none: Mathlib has HasSmallInductiveDimensionLE; not yet tied"}
Let $X = Y \cup Z$ be a separable metric space with $\operatorname{ind} Y$ and $\operatorname{ind} Z$ finite. Then $\operatorname{ind} X \le \operatorname{ind} Y + \operatorname{ind} Z + 1$.
:::

::: proof
If $Y$ or $Z$ is empty, this is @lem:indd-subspace. Otherwise, by @thm:indd-decomposition, $Y$ is a union of $\operatorname{ind} Y + 1$ sets with $\operatorname{ind} \le 0$, and $Z$ is a union of $\operatorname{ind} Z + 1$ such sets. So $X$ is a union of $\operatorname{ind} Y + \operatorname{ind} Z + 2$ of them, and part 2 of @thm:indd-decomposition gives the bound.
:::

## Cubes and the plane

::: example ex:indd-cubes (Cubes and Euclidean space)
We show $\operatorname{ind} I^n \le n$ by induction on $n$, with $I^0$ a point. Let $n \ge 1$, $x \in I^n$ and $\varepsilon > 0$. The set $U = I^n \cap \prod_k (x_k - \varepsilon, x_k + \varepsilon)$ is open in $I^n$, and its boundary lies in the union of the $2n$ sets $\{ y \in I^n : y_k = x_k \pm \varepsilon \}$. Each of them is closed, and it is empty or homeomorphic to $I^{n-1}$. By the induction hypothesis and @thm:indd-sum, their union has $\operatorname{ind} \le n - 1$, and so does $\partial U$, by @lem:indd-subspace. So $\operatorname{ind} I^n \le n$.

The space $\mathbb{R}^n$ is a union of countably many closed cubes $[-m, m]^n$, so $\operatorname{ind} \mathbb{R}^n \le n$ by @thm:indd-sum.
:::

The decomposition theorem gives a second view. For $0 \le k \le 2$ let $Z_k$ be the set of the points of the plane with exactly $k$ rational coordinates (@fig:indd-decomposition). Section 5.1 showed $\operatorname{ind} Z_0 \le 0$ and $\operatorname{ind} Z_2 \le 0$, and $\operatorname{ind} Z_1 \le 0$ is @exr:indd-exactly-one. So $\mathbb{R}^2 = Z_0 \cup Z_1 \cup Z_2$ is a union of three zero-dimensional pieces. The same holds for $\mathbb{R}^n$ with $n + 1$ pieces (@exr:indd-rn-pieces).

::: figure fig:indd-decomposition {fig=g27-indd-decomposition width=0.9}
A part of the plane. The dark points have two rational coordinates, the points on the thin lines have exactly one, and all other points have none. Each of the three sets is zero-dimensional. The square with irrational corners has no point of the first set on its boundary.
:::

The closedness of the $F_i$ in @thm:indd-sum cannot be dropped. The line $\mathbb{R}$ is the union of $\mathbb{Q}$ and the irrationals, two zero-dimensional sets, and $\operatorname{ind} \mathbb{R} = 1$ (@exr:indd-two-pieces).

::: check chk:indd-sums
1. Let $X = \{ 0 \} \cup \{ 1/n : n \ge 1 \}$. Write $X$ as a countable union of closed sets with $\operatorname{ind} \le 0$.
2. In Step 1 of the proof, why do the sets $U$ and $W$ cover $X$?
3. Use @cor:indd-union to bound $\operatorname{ind}$ of the union of the $x$-axis and the set $\mathbb{Q}^2$ in the plane.
:::
