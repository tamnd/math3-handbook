---
title: Separation theorems
---

In a space of dimension $n$, two disjoint closed sets have a partition of dimension at most $n - 1$, and $n + 1$ pairs have partitions with empty intersection. This section proves both.

## The first separation theorem

All spaces are separable metric. The definition of $\operatorname{ind}$ asks for small boundaries around points. The decomposition theorem gives small partitions between any two disjoint closed sets.

::: theorem thm:indd-first-separation (First separation theorem) {lean="none: Mathlib has HasSmallInductiveDimensionLE; partitions are not yet tied"}
Let $X$ be a separable metric space with $\operatorname{ind} X \le n$, where $n \ge 0$. Then for each two disjoint closed sets $A$ and $B$ there is a partition $L$ between $A$ and $B$ with $\operatorname{ind} L \le n - 1$.
:::

::: proof
By @thm:indd-decomposition, part 1, $X = Y \cup Z$ with $\operatorname{ind} Y \le n - 1$ and $\operatorname{ind} Z \le 0$. By @lem:indd-separation there is a partition $L$ between $A$ and $B$ with $L \cap Z = \varnothing$. Then $L \subseteq Y$, and $\operatorname{ind} L \le n - 1$ by @lem:indd-subspace.
:::

Conversely, if each point $x$ and each closed set $B \not\ni x$ have a partition $L$ with $\operatorname{ind} L \le n - 1$, then $\operatorname{ind} X \le n$. Indeed, for $x \in V$ take a partition $L$ between $\{ x \}$ and $X \setminus V$ with $X \setminus L = U \cup W$. Then $x \in U \subseteq V$, and $\partial U \subseteq L$ by @lem:indd-boundary, so $\operatorname{ind} \partial U \le n - 1$ by @lem:indd-subspace.

## Several pairs

::: proposition prop:indd-partitions (Partitions for several pairs) {lean="none: Mathlib has HasSmallInductiveDimensionLE; partitions are not yet tied"}
Let $X$ be a separable metric space with $\operatorname{ind} X \le n$, where $n \ge 0$. Let $1 \le k \le n + 1$, and let $(A_1, B_1), \dots, (A_k, B_k)$ be pairs of disjoint closed sets. Then there are partitions $L_i$ between $A_i$ and $B_i$ with $\operatorname{ind} (L_1 \cap \dots \cap L_k) \le n - k$. For $k = n + 1$, this says that $L_1 \cap \dots \cap L_{n+1} = \varnothing$.
:::

::: proof
By @thm:indd-decomposition, part 2, $X = Z_1 \cup \dots \cup Z_{n+1}$ with $\operatorname{ind} Z_i \le 0$. For $i \le k$, @lem:indd-separation gives a partition $L_i$ between $A_i$ and $B_i$ with $L_i \cap Z_i = \varnothing$. Then
$$ L_1 \cap \dots \cap L_k \subseteq X \setminus (Z_1 \cup \dots \cup Z_k) \subseteq Z_{k+1} \cup \dots \cup Z_{n+1} . $$
The right side is a union of $n + 1 - k$ sets with $\operatorname{ind} \le 0$. If $k \le n$, it has $\operatorname{ind} \le n - k$ by @thm:indd-decomposition, part 2. If $k = n + 1$, it is empty. In both cases @lem:indd-subspace gives the bound.
:::

The case $k = n + 1$ is the condition of @thm:covd-partitions for $\dim X \le n$. The converse of @prop:indd-partitions for $k = n + 1$ holds too, but its proof goes through the covering dimension; it is @cor:indd-partitions-converse in the next section.

::: example ex:indd-square-partitions (Partitions in the square)
Let $X = I^2$, with $\operatorname{ind} I^2 \le 2$ by @ex:indd-cubes. Let $A_1$ and $B_1$ be the left and right sides, and $A_2$ and $B_2$ the bottom and top sides. The vertical segment $L_1 = \{ \frac12 \} \times I$ is a partition between $A_1$ and $B_1$, and $L_2 = I \times \{ \frac12 \}$ is one between $A_2$ and $B_2$. Their intersection is the point $(\frac12, \frac12)$, with $\operatorname{ind} = 0$, as @prop:indd-partitions with $n = 2$ and $k = 2$ allows. A third pair, say $\{ (0, 0) \}$ and $\{ (1, 1) \}$, has a partition that misses this point. A later chapter proves that two partitions between the opposite sides of $I^2$ always meet.
:::

::: check chk:indd-separation
1. Let $X = \mathbb{Q}$, $A = \{ 0 \}$ and $B = \{ 1 \}$. Find a partition between $A$ and $B$ with $\operatorname{ind} = -1$.
2. In the proof of @prop:indd-partitions, why is $L_1 \cap \dots \cap L_k$ inside $Z_{k+1} \cup \dots \cup Z_{n+1}$?
3. Find two partitions in $\mathbb{R}$, between $\{ 0 \}$ and $\{ 2 \}$ and between $\{ 1 \}$ and $\{ 3 \}$, with empty intersection.
:::
