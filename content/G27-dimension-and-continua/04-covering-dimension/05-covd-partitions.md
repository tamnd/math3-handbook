---
title: Partitions and spheres
---

Two tests of dimension avoid covers. One cuts the space between pairs of closed sets, and the other extends maps into spheres. Both rest on maps into cubes that we push off a point (@fig:covd-partitions, @fig:covd-spheres).

Let $A$ and $B$ be disjoint closed sets of a space $X$. A closed set $L \subseteq X$ is a *partition* between $A$ and $B$ when $X \setminus L = U \cup W$ with $U$ and $W$ open and disjoint, $A \subseteq U$ and $B \subseteq W$. The next chapter studies partitions in detail. For an open set $V$, the boundary is $\operatorname{Fr} V = \overline{V} \setminus V$. If $A \subseteq V$ and $\overline{V} \cap B = \varnothing$, then $\operatorname{Fr} V$ is a partition between $A$ and $B$, with $U = V$ and $W = X \setminus \overline{V}$.

::: figure fig:covd-partitions {fig=g27-covd-partitions width=0.9}
(a) In the square, a partition $L_1$ between the left and right sides and a partition $L_2$ between the bottom and top sides. Each such pair of partitions meets. (b) In $[0, 1]$, the point $L = \{ \tfrac12 \}$ is a partition between $A = \{ 0 \}$ and $B = \{ 1 \}$.
:::

In the square each two such partitions meet, as the chapter on Euclidean spaces proves. The theorem on partitions below says that this is the reason why the square has dimension $2$ and not $1$.

## Pushing maps off a point

::: lemma lem:covd-avoid (Affine subspaces do not fill an open set) {lean="none: Mathlib has affine subspaces but this lemma is not yet tied"}
Let $k \ge 1$, let $P_1, \dots, P_r$ be affine subspaces of $\mathbb{R}^k$ of dimension less than $k$, and let $O \subseteq \mathbb{R}^k$ be open and nonempty. Then $O \not\subseteq P_1 \cup \dots \cup P_r$.
:::

::: proof
Write $P_j = p_j + L_j$ with $L_j$ a linear subspace of dimension less than $k$. Choose $a_j \ne 0$ orthogonal to $L_j$, and put $b_j = a_j \cdot p_j$. Then $P_j$ lies in the hyperplane $H_j = \{ y : a_j \cdot y = b_j \}$. For $t \in \mathbb{R}$ put $v(t) = (1, t, t^2, \dots, t^{k-1})$. Each $q_j(t) = a_j \cdot v(t)$ is a nonzero polynomial, because its coefficients are the coordinates of $a_j$, so the product $q_1 \cdots q_r$ has finitely many roots. Choose $t$ that is not a root, and put $v = v(t)$. Then $a_j \cdot v \ne 0$ for each $j$.

Choose $y_0 \in O$. The point $y_0 + s v$ lies in $H_j$ only when $a_j \cdot y_0 + s \, a_j \cdot v = b_j$, which holds for one value of $s$. So only finitely many $s$ put $y_0 + s v$ in $H_1 \cup \dots \cup H_r$. As $O$ is open, it contains $y_0 + s v$ for all small $\lvert s \rvert$, and one of these points lies outside all $H_j$, so outside all $P_j$.
:::

We use the sup norm $\lVert y \rVert_\infty = \max_i \lvert y_i \rvert$ on $\mathbb{R}^m$.

::: lemma lem:covd-approx (Approximation by maps into flats) {lean="none: Mathlib has PartitionOfUnity but no covering dimension; not yet tied"}
Let $X$ be a normal space with $\dim X \le n$, let $G \colon X \to \mathbb{R}^m$ be continuous and bounded, and let $\delta > 0$. Then there are a continuous $g \colon X \to \mathbb{R}^m$ with $\lVert g(x) - G(x) \rVert_\infty < \delta$ for all $x$, and finitely many affine subspaces $P_1, \dots, P_r$ of $\mathbb{R}^m$ of dimension at most $n$ with $g(X) \subseteq P_1 \cup \dots \cup P_r$.
:::

::: proof
The image $G(X)$ lies in a cube $[-M, M]^m$, which is compact. So finitely many open sup norm balls $B(y_1, \delta/2), \dots, B(y_p, \delta/2)$ cover the cube, and their preimages under $G$ form a finite open cover of $X$. Let $(V_1, \dots, V_r)$ be a finite open refinement of order at most $n$, with each $V_j$ nonempty, and let $(t_1, \dots, t_r)$ be a partition of unity dominated by it (@thm:ury-partition). Choose $x_j \in V_j$ and put
$$ g(x) = \sum_{j=1}^r t_j(x) \, G(x_j) . $$
This map is continuous. If $t_j(x) > 0$, then $x$ and $x_j$ lie in $V_j$, so in one preimage $G^{-1}(B(y_l, \delta/2))$, and $\lVert G(x_j) - G(x) \rVert_\infty < \delta$. As the $t_j(x)$ are nonnegative with sum $1$,
$$ \lVert g(x) - G(x) \rVert_\infty \le \sum_j t_j(x) \lVert G(x_j) - G(x) \rVert_\infty < \delta . $$
Let $J(x) = \{ j : t_j(x) > 0 \}$. It is nonempty, and $x \in V_j$ for each $j \in J(x)$, so $\lvert J(x) \rvert \le n + 1$. The point $g(x)$ lies in the affine hull $P_{J(x)}$ of the points $G(x_j)$ with $j \in J(x)$, and $\dim P_{J(x)} \le \lvert J(x) \rvert - 1 \le n$. There are finitely many sets $J(x)$.
:::

The next lemma gives shrinkings whose boundaries have order one less than the dimension. Morita's theorem gives a stronger form for locally finite families [@engelking1978, Theorem 3.2.5].

::: lemma lem:covd-boundaries (Shrinkings with thin boundaries) {lean="none: Mathlib has no covering dimension; not yet tied"}
Let $X$ be a normal space with $\dim X \le n$, where $n \ge 0$. Let $E_1, \dots, E_k$ be closed and $U_1, \dots, U_k$ open with $E_i \subseteq U_i$. Then there are open sets $V_i$ with $E_i \subseteq V_i \subseteq \overline{V_i} \subseteq U_i$ and $\operatorname{ord}(\operatorname{Fr} V_1, \dots, \operatorname{Fr} V_k) \le n - 1$.
:::

::: proof
By @thm:ury-urysohn there are continuous $G_i \colon X \to [0, 1]$ with $G_i = 1$ on $E_i$ and $G_i = 0$ on $X \setminus U_i$ (a constant if one of the two sets is empty). Apply @lem:covd-approx to $G = (G_1, \dots, G_k)$ with $\delta = \tfrac13$. It gives $g$ and affine subspaces $P_1, \dots, P_r$ of $\mathbb{R}^k$ of dimension at most $n$ with $g(X) \subseteq \bigcup_j P_j$.

For $T \subseteq \{ 1, \dots, k \}$ with $\lvert T \rvert = n + 1$, let $\pi_T \colon \mathbb{R}^k \to \mathbb{R}^T$ be the projection. The image $\pi_T(P_j)$ is an affine subspace of dimension at most $n < \lvert T \rvert$, so $Q_{T, j} = \pi_T^{-1}(\pi_T(P_j))$ is an affine subspace of $\mathbb{R}^k$ of dimension at most $n + (k - n - 1) = k - 1$. By @lem:covd-avoid there is $c \in (\tfrac13, \tfrac23)^k$ outside all $Q_{T, j}$. If $k < n + 1$ there are no sets $T$, and any $c$ will do.

Put $V_i = \{ x : g_i(x) > c_i \}$, an open set. On $E_i$ we have $g_i > \tfrac23 > c_i$, so $E_i \subseteq V_i$. Off $U_i$ we have $g_i < \tfrac13 < c_i$, so $\overline{V_i} \subseteq \{ g_i \ge c_i \} \subseteq U_i$. Hence $\operatorname{Fr} V_i \subseteq \{ g_i \ge c_i \} \setminus \{ g_i > c_i \} = \{ g_i = c_i \}$. Suppose that $x \in \operatorname{Fr} V_i$ for each $i$ in a set $T$ with $\lvert T \rvert = n + 1$. Then $\pi_T(g(x)) = \pi_T(c)$. As $g(x) \in P_j$ for some $j$, we get $c \in Q_{T, j}$, which is false. So no point lies in $n + 1$ boundaries.
:::

## The theorem on partitions

::: lemma lem:covd-n-plus-two (Covers by $n + 2$ sets) {lean="none: Mathlib has no covering dimension; not yet tied"}
Let $X$ be a normal space and $n \ge -1$. Then $\dim X \le n$ exactly when each open cover $(U_1, \dots, U_{n+2})$ of $X$ by $n + 2$ sets has an open refinement $(V_1, \dots, V_{n+2})$ with $V_i \subseteq U_i$ and $V_1 \cap \dots \cap V_{n+2} = \varnothing$.
:::

::: proof
If $\dim X \le n$, part 3 of @lem:covd-shrink-order gives an open shrinking of order at most $n$, and its $n + 2$ sets have empty intersection.

Conversely, let $(U_1, \dots, U_k)$ be a finite open cover. For each open cover $\mathcal{V} = (V_1, \dots, V_k)$ with $V_i \subseteq U_i$, let $N(\mathcal{V})$ be the number of sets $T \subseteq \{ 1, \dots, k \}$ with $\lvert T \rvert \ge n + 2$ and $\bigcap_{i \in T} V_i \ne \varnothing$. Choose $\mathcal{V}$ with $N(\mathcal{V})$ least. We show $N(\mathcal{V}) = 0$, so that $\operatorname{ord}(\mathcal{V}) \le n$.

Suppose that $T = \{ i_1, \dots, i_{n+2} \}$ has $\bigcap_{i \in T} V_i \ne \varnothing$. The $n + 2$ open sets $O_l = V_{i_l}$ for $l \le n + 1$ and $O_{n+2} = V_{i_{n+2}} \cup \bigcup_{j \notin T} V_j$ cover $X$. By the condition there is an open cover $(O'_l)$ with $O'_l \subseteq O_l$ and $O'_1 \cap \dots \cap O'_{n+2} = \varnothing$. Put $V'_{i_l} = O'_l$ for $l \le n + 1$, and $V'_j = V_j \cap O'_{n+2}$ for $j = i_{n+2}$ and for $j \notin T$. The sets $V'_i$ are open and $V'_i \subseteq V_i \subseteq U_i$. They cover $X$: a point of $O'_l$ with $l \le n + 1$ lies in $V'_{i_l}$, and a point of $O'_{n+2}$ lies in $V_{i_{n+2}}$ or in some $V_j$ with $j \notin T$. As $V'_i \subseteq V_i$, each intersection that is empty for $\mathcal{V}$ is empty for $\mathcal{V}'$. Moreover $\bigcap_{i \in T} V'_i \subseteq O'_1 \cap \dots \cap O'_{n+2} = \varnothing$. So $N(\mathcal{V}') < N(\mathcal{V})$, which contradicts the choice of $\mathcal{V}$. If a set $T$ with more than $n + 2$ elements has a nonempty intersection, so does each of its subsets with $n + 2$ elements. So $N(\mathcal{V}) = 0$.
:::

::: theorem thm:covd-partitions (The theorem on partitions) {lean="none: Mathlib has no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
Let $X$ be a normal space and $n \ge 0$. Then $\dim X \le n$ exactly when for each $n + 1$ pairs $(A_1, B_1), \dots, (A_{n+1}, B_{n+1})$ of disjoint closed sets of $X$ there are partitions $L_i$ between $A_i$ and $B_i$ with $L_1 \cap \dots \cap L_{n+1} = \varnothing$.
:::

The plan of the proof: if $\dim X \le n$, we choose open sets $V_i \supseteq A_i$ with $\overline{V_i} \cap B_i = \varnothing$ whose boundaries have no common point (@lem:covd-boundaries). They come from a map into a cube that avoids a point. Conversely, $n + 1$ partitions for a cover by $n + 2$ open sets give closed sets with empty intersection, and @lem:covd-n-plus-two finishes the proof.

::: proof
Let $\dim X \le n$. Apply @lem:covd-boundaries to $E_i = A_i$ and $U_i = X \setminus B_i$ for $i \le n + 1$. It gives open sets $V_i$ with $A_i \subseteq V_i$ and $\overline{V_i} \cap B_i = \varnothing$, such that no point lies in all $n + 1$ boundaries. So $L_i = \operatorname{Fr} V_i$ are partitions with empty intersection.

Conversely, assume the condition, and let $(U_1, \dots, U_{n+2})$ be an open cover. We use @lem:covd-n-plus-two. By @lem:ury-shrinking there is an open cover $(V'_i)$ with $\overline{V'_i} \subseteq U_i$, and the closed sets $F_i = \overline{V'_i}$ cover $X$. For $i \le n + 1$ the sets $F_i$ and $X \setminus U_i$ are disjoint and closed. Take partitions $L_i$ between them with empty intersection, and write $X \setminus L_i = V_i \cup W_i$ with $V_i, W_i$ open and disjoint, $F_i \subseteq V_i$ and $X \setminus U_i \subseteq W_i$. Put
$$ C_i = X \setminus W_i \ (i \le n + 1), \qquad C_{n+2} = X \setminus (V_1 \cup \dots \cup V_{n+1}) . $$
These sets are closed. For $i \le n + 1$, $C_i \subseteq U_i$. A point of $C_{n+2}$ lies in no $V_i$, so in no $F_i$ with $i \le n + 1$, so in $F_{n+2} \subseteq U_{n+2}$. The sets $C_i$ cover $X$, since a point outside $C_{n+2}$ lies in some $V_i \subseteq C_i$. A point of all $C_i$ lies in no $W_i$ and in no $V_i$, so in all $L_i$; there is no such point. By @lem:covd-swelling there are open sets $G_i$ with $C_i \subseteq G_i \subseteq U_i$ and $\bigcap_i \overline{G_i} = \varnothing$. They cover $X$ and have empty intersection, so @lem:covd-n-plus-two gives $\dim X \le n$.
:::

For $n = 0$ the theorem says that $\dim X \le 0$ exactly when for disjoint closed $A$ and $B$ the empty set is a partition. That is, $A$ and $B$ lie in disjoint open sets that cover $X$ (@exr:covd-zero-dim).

## Maps into spheres

In this section only, $I = [-1, 1]$. We take as the $n$-sphere the boundary of the cube $I^{n+1}$,
$$ S^n = \{ y \in I^{n+1} : \lVert y \rVert_\infty = 1 \} . $$
The map $y \mapsto y / \lvert y \rvert$ is a homeomorphism from this set onto the round sphere of $\mathbb{R}^{n+1}$, with inverse $z \mapsto z / \lVert z \rVert_\infty$. A map into $S^n$ is $n + 1$ coordinates in $I$, and at each point one of them is $\pm 1$.

For $c \in \mathbb{R}^{n+1}$ with $\lVert c \rVert_\infty < 1$ and $z \ne 0$ put
$$ \mu_c(z) = \max_{i} \max \Big( \frac{z_i}{1 - c_i}, \frac{-z_i}{1 + c_i} \Big), \qquad \rho_c(y) = c + \frac{y - c}{\mu_c(y - c)} \quad (y \ne c) . $$
Some $z_i \ne 0$, so $\mu_c(z) > 0$, and $\mu_c$ is continuous. Each coordinate of $\rho_c(y)$ lies in $I$, and the index where the maximum is reached gives a coordinate $\pm 1$. So $\rho_c \colon \mathbb{R}^{n+1} \setminus \{ c \} \to S^n$ is continuous: it projects from $c$ onto the boundary of the cube. If $y \in S^n$, then $\mu_c(y - c) = 1$ and $\rho_c(y) = y$.

::: theorem thm:covd-spheres (Extension of maps into spheres) {lean="none: Mathlib has no covering dimension; the tie waits for Math3/G27/Ch04Covering.lean"}
Let $X$ be a normal space and $n \ge 0$. Then $\dim X \le n$ exactly when for each closed set $A \subseteq X$ each continuous map $f \colon A \to S^n$ extends to a continuous map $F \colon X \to S^n$.
:::

The plan of the proof: extend $f$ into the cube by Tietze, push the extension off a point $c$ near the centre with @lem:covd-approx and @lem:covd-avoid, and project from $c$. Conversely, an extension gives partitions as the zero sets of its coordinates.

::: proof
Let $\dim X \le n$ and $f \colon A \to S^n$. By @thm:ury-tietze, applied to each coordinate, there is a continuous $G \colon X \to I^{n+1}$ that extends $f$. @lem:covd-approx with $\delta = \tfrac14$ gives $g$ with $\lVert g - G \rVert_\infty < \tfrac14$ and $g(X)$ inside finitely many affine subspaces of dimension at most $n < n + 1$. By @lem:covd-avoid there is $c$ with $\lVert c \rVert_\infty < \tfrac14$ and $c \notin g(X)$. The closed set $A' = \{ x : \lVert G(x) \rVert_\infty \le \tfrac12 \}$ misses $A$, where $\lVert G \rVert_\infty = 1$. By @thm:ury-urysohn there is a continuous $\lambda \colon X \to [0, 1]$ with $\lambda = 1$ on $A$ and $\lambda = 0$ on $A'$. Put $h = \lambda G + (1 - \lambda) g$.

The map $h$ misses $c$. On $A'$, $h = g \ne c$. Off $A'$, $\lVert G(x) \rVert_\infty > \tfrac12$ and $\lVert h(x) - G(x) \rVert_\infty = (1 - \lambda(x)) \lVert g(x) - G(x) \rVert_\infty < \tfrac14$, so $\lVert h(x) \rVert_\infty > \tfrac14 > \lVert c \rVert_\infty$. On $A$, $h = G = f$. So $F = \rho_c \circ h$ is continuous, $F(X) \subseteq S^n$, and $F = \rho_c \circ f = f$ on $A$.

Conversely, assume the extension property, and let $(A_1, B_1), \dots, (A_{n+1}, B_{n+1})$ be pairs of disjoint closed sets. By @thm:ury-urysohn there are continuous $v_i \colon X \to [0, 1]$ with $v_i = 0$ on $A_i$ and $v_i = 1$ on $B_i$. Put $u_i = 2 v_i - 1$, a continuous map into $I$ with $u_i = -1$ on $A_i$ and $u_i = 1$ on $B_i$. On the closed set $A = \bigcup_i (A_i \cup B_i)$ the map $f = (u_1, \dots, u_{n+1})$ takes values in $S^n$, since each point of $A$ lies in some $A_i \cup B_i$, where $u_i = \pm 1$. Let $F$ extend $f$, and put $L_i = F_i^{-1}(0)$. Then $X \setminus L_i$ is the union of the disjoint open sets $\{ F_i < 0 \} \supseteq A_i$ and $\{ F_i > 0 \} \supseteq B_i$, so $L_i$ is a partition between $A_i$ and $B_i$. A point of all $L_i$ would have $F(x) = 0 \notin S^n$. So the partitions have empty intersection, and @thm:covd-partitions gives $\dim X \le n$.
:::

::: figure fig:covd-spheres {fig=g27-covd-spheres width=0.9}
(a) A disc $X$ and a closed set $A$ made of two arcs of its boundary. The map $A \to S^0$ that is $-1$ on one arc and $1$ on the other does not extend to $X$, since $X$ is connected. (b) The sphere $S^1$, drawn as the boundary of the square $[-1, 1]^2$, and the radial map $\rho_c$. It sends each point $y \ne c$ along the ray from $c$ through $y$ to the boundary.
:::

::: example ex:covd-s0 (A map into S⁰ that does not extend)
The sphere $S^0$ is the two-point set $\{ -1, 1 \}$. Let $X = I = [-1, 1]$, $A = \{ -1, 1 \}$ and $f(\pm 1) = \pm 1$. An extension $F \colon I \to \{ -1, 1 \}$ would be a continuous map of the connected space $I$ onto a discrete space with two points, which does not exist (@prop:tcon-clopen). So $\dim [-1, 1] \ne 0$. @ex:covd-interval showed this by covers for the homeomorphic space $[0, 1]$. The same argument works for the disc of @fig:covd-spheres (a) and its two arcs. The disc has dimension $2$, as the chapter on Euclidean spaces proves, so by the theorem not every map into $S^1$ extends to it. The identity map of the whole boundary circle is one such map: an extension would be a retraction of the disc onto its boundary circle, and there is none (@cor:fgrp-no-retraction).
:::

::: check chk:covd-partitions
1. Let $X = [0, 1]$, $A = \{ 0 \}$ and $B = \{ 1 \}$. Name three different partitions between $A$ and $B$, one of them not a single point.
2. Why does $\rho_c$ fix each point of $S^n$?
3. In the proof of @thm:covd-spheres, why do we not take $F = \rho_c \circ g$?
:::
