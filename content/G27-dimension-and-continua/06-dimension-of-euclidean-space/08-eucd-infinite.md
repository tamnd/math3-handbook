---
title: Infinite dimension
---

The Hilbert cube $Q$ contains a copy of $I^n$ for each $n$, so no number $n$ is its dimension. Its infinite dimension is of a strong kind: $Q$ is not a countable union of finite-dimensional pieces.

## Faces of the Hilbert cube

Recall from Chapter 1 (@sec:pean-opening) that $Q = I^{\mathbb{N}}$, with the metric $d(s, t) = \sum_{n \ge 1} 2^{-n} \lvert s_n - t_n \rvert$. It is a compactum. The coordinate $s \mapsto s_i$ is continuous, since $\lvert s_i - t_i \rvert \le 2^i d(s, t)$. For $i \ge 1$ the *faces* of $Q$ are the closed sets
$$ A_i = \{ s \in Q : s_i = 0 \} , \qquad B_i = \{ s \in Q : s_i = 1 \} , $$
and $A_i \cap B_i = \varnothing$. For $n \ge 1$ let
$$ I_n = \{ s \in Q : s_j = 0 \text{ for } j > n \} , $$
a closed subset of $Q$. Let $\iota_n \colon I^n \to I_n$ send $x$ to $(x_1, \dots, x_n, 0, 0, \dots)$. It is a bijection, and
$$ d(\iota_n x, \iota_n y) = \sum_{j = 1}^{n} 2^{-j} \lvert x_j - y_j \rvert $$
lies between $2^{-n} \lVert x - y \rVert_\infty$ and $\lVert x - y \rVert_\infty$. So $\iota_n$ is a homeomorphism of $I^n$ onto $I_n$. For $i \le n$ it maps the faces $A_i$ and $B_i$ of $I^n$ (@sec:eucd-faces) onto $A_i \cap I_n$ and $B_i \cap I_n$. We use the same names for the faces of $I^n$ and of $Q$; the context tells which we mean.

So $\operatorname{ind} Q = \infty$. Indeed, if $\operatorname{ind} Q \le m$, then $\operatorname{ind} I_{m+1} \le m$ by @lem:indd-subspace, but $I_{m+1}$ is a copy of $I^{m+1}$, of dimension $m + 1$ by @thm:eucd-fundamental. In the same way $\dim Q = \infty$, by @prop:covd-closed, since $I_{m+1}$ is closed in $Q$.

## Countable dimension

::: definition def:eucd-countable-dimensional (Countable-dimensional space) {lean="none: Mathlib has no countable-dimensional spaces; not yet tied"}
A separable metric space $X$ is **countable-dimensional** when $X = \bigcup_{i \ge 1} X_i$, where each $X_i$ is a subspace with $\operatorname{ind} X_i < \infty$.
:::

The name is the one of [@engelking1978, Section 1.8], in the text after Example 1.8.21. Hurewicz and Wallman speak of a "countable sum of finite-dimensional spaces" [@hurewicz1941, Chapter IV, §6]. Each space of finite dimension is countable-dimensional, and so is each countable space, since a point has dimension $0$. The pieces $X_i$ need not be closed, and they may overlap.

::: lemma lem:eucd-zero-pieces (Zero-dimensional pieces) {lean="none: Mathlib has HasSmallInductiveDimensionLE but no countable-dimensional spaces; not yet tied"}
Let $X$ be a separable metric space.

1. $X$ is countable-dimensional exactly when $X = \bigcup_{i \ge 1} Z_i$ with $\operatorname{ind} Z_i \le 0$ for each $i$.
2. If $X$ is countable-dimensional, then so is each subspace $Y \subseteq X$.
:::

::: proof
1. Let $X = \bigcup_i X_i$ with $\operatorname{ind} X_i \le n_i$, where $n_i \ge 0$; we drop the empty pieces, and if $X = \varnothing$ we take $Z_i = \varnothing$. By @thm:indd-decomposition, part 2, each $X_i$ is a union of $n_i + 1$ sets with $\operatorname{ind} \le 0$. All these sets together form a countable family, and we list it as $Z_1, Z_2, \dots$, with empty sets added if the family is finite. The converse holds because $\operatorname{ind} Z_i \le 0 < \infty$.
2. If $X = \bigcup_i X_i$ as in @def:eucd-countable-dimensional, then $Y = \bigcup_i (Y \cap X_i)$, and $\operatorname{ind} (Y \cap X_i) \le \operatorname{ind} X_i$ by @lem:indd-subspace.
:::

::: example ex:eucd-countable-dimensional (Two countable-dimensional spaces)
1. Let $Q_f = \bigcup_{n \ge 1} I_n$, the set of the points of $Q$ with only finitely many nonzero coordinates. It is countable-dimensional, and $\operatorname{ind} Q_f = \infty$, since it contains each $I_n$. It is not compact. The point $u_n$ with $n$ coordinates $1$ and all others $0$ lies in $Q_f$, and $d(u_n, u) = \sum_{j > n} 2^{-j} = 2^{-n}$ for the point $u = (1, 1, 1, \dots)$. So $u_n \to u$, but $u \notin Q_f$, and $Q_f$ is not closed in $Q$.
2. A compact example follows Hurewicz and Wallman [@hurewicz1941, Chapter IV, §6]. Let $M_n = \{ s \in I_n : s_i \le \frac1n \text{ for } i \le n \}$, a copy of the cube $[0, \frac1n]^n$, and let $K = \bigcup_{n \ge 1} M_n$. Then $K$ is countable-dimensional and $\operatorname{ind} K = \infty$. We show that $K$ is closed in $Q$, so that it is compact. Let $s^{(k)} \in K$ converge to $s \in Q$. If one set $M_n$ contains infinitely many of the points $s^{(k)}$, then $s \in M_n$, since $M_n$ is closed. If not, a subsequence has $s^{(k)} \in M_{n_k}$ with $n_k \to \infty$. Each coordinate of $s^{(k)}$ is at most $\frac{1}{n_k}$, and the coordinates are continuous, so each coordinate of $s$ is $0$. Then $s \in M_1 \subseteq K$.
:::

## Strong infinite dimension

::: definition def:eucd-strongly-infinite (Strongly infinite-dimensional space) {lean="none: Mathlib has no strongly infinite-dimensional spaces; not yet tied"}
A separable metric space $X$ is **strongly infinite-dimensional** when it has a sequence $(A_1, B_1), (A_2, B_2), \dots$ of pairs of disjoint closed sets with this property. If $L_i$ is a partition between $A_i$ and $B_i$ for each $i \ge 1$ (@def:indd-partition), then $\bigcap_{i \ge 1} L_i \ne \varnothing$.
:::

Engelking uses the words "strongly infinite-dimensional" in a loose sense, for the spaces that are not countable-dimensional. He notes that the literature has several classifications of this kind [@engelking1978, Section 1.8]. We fix the definition above, because the proof of @thm:eucd-hilbert-cube gives it. Compare it with the finite case. By @prop:indd-partitions, if $\operatorname{ind} X \le n$, then any $n + 1$ pairs have partitions with an empty intersection.

::: proposition prop:eucd-strong-not-countable (Strong and countable dimension) {lean="none: Mathlib has no countable-dimensional spaces; not yet tied"}
A strongly infinite-dimensional space is not countable-dimensional.
:::

::: proof
Let $X$ be countable-dimensional, and let $(A_i, B_i)_{i \ge 1}$ be any sequence of pairs of disjoint closed sets of $X$. By @lem:eucd-zero-pieces, $X = \bigcup_{i \ge 1} Z_i$ with $\operatorname{ind} Z_i \le 0$. By @lem:indd-separation, for each $i$ there is a partition $L_i$ between $A_i$ and $B_i$ with $L_i \cap Z_i = \varnothing$. Then $\bigcap_i L_i \subseteq X \setminus \bigcup_i Z_i = \varnothing$. So no sequence of pairs has the property of @def:eucd-strongly-infinite.
:::

So the spaces $Q_f$ and $K$ of @ex:eucd-countable-dimensional are infinite-dimensional, but not strongly infinite-dimensional. For $Q_f$ we can see the partitions.

::: example ex:eucd-middle-partitions (The middle partitions)
For $i \ge 1$ let $L_i = \{ s \in Q : s_i = \frac12 \}$. It is a partition between $A_i$ and $B_i$ in $Q$, since $Q \setminus L_i$ is the union of the disjoint open sets where $s_i < \frac12$ and where $s_i > \frac12$. The intersection $\bigcap_i L_i$ is the single point $c = (\frac12, \frac12, \frac12, \dots)$.

In the subspace $Q_f$, the set $L_i \cap Q_f$ is a partition between $A_i \cap Q_f$ and $B_i \cap Q_f$, in the same way. Each coordinate of $c$ is nonzero, so $c \notin Q_f$, and these partitions have an empty intersection. But any finitely many of them meet in $Q_f$. The point $c_n$ with $n$ coordinates $\frac12$ and all others $0$ lies on $L_1, \dots, L_n$, so $L_{i_1}, \dots, L_{i_k}$ all contain $c_n$ for $n = \max_j i_j$. The points $c_n$ converge to $c$ (@fig:eucd-hilbert-cube).
:::

::: figure fig:eucd-hilbert-cube {fig=g27-eucd-hilbert-cube width=0.9}
Left: the cube $I_3$ inside $Q$, with four of its six faces named; $A_2$ and $B_2$ are the front and the back. The middle planes $s_i = \frac12$ meet at the centre $c_3$. Right: a point of $Q$ drawn by its coordinates. Column $i$ is a copy of $I$. The point lies in $A_i$ when its dot in column $i$ is on the bottom line, and in $B_i$ when it is on the top line. The hollow dots form the point $c$ of all the partitions $L_i = \{ s_i = \frac12 \}$, and the filled dots form $c_4$.
:::

## The Hilbert cube

::: proposition prop:eucd-q-strongly (The Hilbert cube is strongly infinite-dimensional) {lean="none: Mathlib has no Hilbert cube and no partitions between sets; not yet tied"}
The Hilbert cube $Q$ is strongly infinite-dimensional, with the pairs of faces $(A_i, B_i)$, $i \ge 1$.
:::

::: proof
For each $i \ge 1$ let $L_i$ be a partition between $A_i$ and $B_i$ in $Q$, with $Q \setminus L_i = U_i \cup W_i$ as in @def:indd-partition. Fix $n \ge 1$ and $i \le n$. The sets $\iota_n^{-1}(U_i)$ and $\iota_n^{-1}(W_i)$ are open in $I^n$ and disjoint, and their union is $I^n \setminus \iota_n^{-1}(L_i)$. The first contains the face $A_i$ of $I^n$, because $\iota_n$ maps it into $A_i \subseteq U_i$, and the second contains $B_i$ in the same way. So $\iota_n^{-1}(L_i)$ is a partition between $A_i$ and $B_i$ in $I^n$. By @thm:eucd-faces, some point $x \in I^n$ lies in $\iota_n^{-1}(L_i)$ for all $i \le n$. Then $\iota_n(x) \in L_1 \cap \dots \cap L_n$.

Each finite family of the sets $L_i$ lies among $L_1, \dots, L_n$ for some $n$. So the closed sets $L_i$ have the finite intersection property. The space $Q$ is compact, so $\bigcap_{i \ge 1} L_i \ne \varnothing$ by @thm:tcpt-fip.
:::

@ex:eucd-middle-partitions shows that the last step needs compactness: in $Q_f$ the first part of the proof still works, but the intersection of all the sets is empty.

::: theorem thm:eucd-hilbert-cube (The Hilbert cube is not countable-dimensional) {lean="none: Mathlib has no Hilbert cube and no countable-dimensional spaces; not yet tied"}
The Hilbert cube $Q$ is not a countable union of finite-dimensional subspaces.
:::

::: proof
By @prop:eucd-q-strongly, $Q$ is strongly infinite-dimensional. By @prop:eucd-strong-not-countable, it is not countable-dimensional, and this is the claim.
:::

This is [@engelking1978, Theorem 1.8.20] and [@hurewicz1941, Chapter IV, §6, A)]. Both books give the two steps above as one proof. They take zero-dimensional sets $Z_i$ that cover $Q$, partitions $L_i$ between the faces that miss them, and the theorem on partitions of the cube in each $I_n$.

By part 2 of @lem:eucd-zero-pieces, no separable metric space that contains a copy of $Q$ is countable-dimensional. An example is the Hilbert space $\ell^2$, which contains the cube of @def:cpt-hilbert-cube, a copy of $Q$ by Chapter 1. Hurewicz and Wallman state this consequence for $\ell^2$ and its relatives [@hurewicz1941, Chapter IV, §6].

Countable dimension is far from finite dimension. Engelking shows, with the continuum hypothesis, that some subspace of $Q$ has $\operatorname{ind} = \infty$, while each of its finite-dimensional subspaces is countable. His construction uses @thm:eucd-hilbert-cube. He shows also that the existence of such a space implies the continuum hypothesis [@engelking1978, Example 1.8.21]. We do not prove this here. A later chapter of this book studies the Hilbert cube as a space in its own right.

::: check chk:eucd-infinite
1. Is the set of the points of $Q$ with at most five nonzero coordinates countable-dimensional? What is its small inductive dimension?
2. In @ex:eucd-middle-partitions, any $n$ of the partitions $L_i \cap Q_f$ meet. Which step of the proof of @prop:eucd-q-strongly fails for $Q_f$?
3. Is the union $A_1 \cup B_1$ of two opposite faces of $Q$ countable-dimensional?
:::
