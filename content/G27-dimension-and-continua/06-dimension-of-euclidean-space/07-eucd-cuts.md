---
title: "Cuts in $\\mathbb{R}^n$"
---

A closed set of dimension $n - 2$ cannot separate $\mathbb{R}^n$. Mazurkiewicz proved more: a set of dimension $n - 2$, closed or not, cannot even block the continua between two points.

## Cuts

::: definition def:eucd-cut (Cut) {lean="none: Mathlib has no such notion; not yet tied"}
Let $X$ be a space, $T \subseteq X$, and $x, y \in X \setminus T$. The set $T$ **cuts** $X$ between $x$ and $y$ when each continuum $C \subseteq X$ with $x, y \in C$ meets $T$. The set $T$ cuts $X$ when it cuts $X$ between some two points of $X \setminus T$.
:::

This is the notion of [@engelking1978, Section 1.8], just before Theorem 1.8.15. Recall from Chapter 1 that a continuum is a nonempty compact connected metric space. If a set $L$ separates $X$, with $X \setminus L = U \cup W$, then $L$ cuts $X$ between each point of $U$ and each point of $W$. Indeed, a continuum $C$ through both points that missed $L$ would be the union of the disjoint nonempty open sets $C \cap U$ and $C \cap W$, against its connectedness.

A set can cut without separating. Let $W \subseteq \mathbb{R}^2$ be the graph of $\sin(1/s)$ over $s > 0$ together with the origin $o$, and let $T = \mathbb{R}^2 \setminus W$. The graph is connected and has $o$ in its closure, so $W$ is connected, and $T$ does not separate $\mathbb{R}^2$. But $T$ cuts $\mathbb{R}^2$ between $o$ and $w = (\frac1\pi, 0)$. Suppose that a continuum $C \subseteq W$ contains $o$ and $w$. Its projection to the first axis is connected and contains $0$ and $\frac1\pi$, so $C$ contains the whole graph over $(0, \frac1\pi]$. Then the closed set $C$ contains the points $(0, t)$ with $\lvert t \rvert \le 1$, which do not lie in $W$. So no such continuum exists.

::: remark rem:eucd-mazurkiewicz (Mazurkiewicz's theorem)
Let $n \ge 2$, let $G \subseteq \mathbb{R}^n$ be a region, that is, a connected open set, and let $M \subseteq G$ with $\operatorname{ind} M \le n - 2$. Then $M$ does not cut $G$: for each two points $x, y \in G \setminus M$ there is a continuum $C \subseteq G \setminus M$ with $x, y \in C$.
:::

This is [@engelking1978, Theorem 1.8.19]; Engelking's notes to Section 1.8 attribute it to Mazurkiewicz [1929]. We do not prove it in general here. We prove the case $n = 2$ in full below, and @exr:eucd-mazurkiewicz-three carries the proof to $n = 3$. The set $M$ need not be closed. For example, the set $\mathbb{Q}^2$ has dimension $0$, so each two points of $\mathbb{R}^2 \setminus \mathbb{Q}^2$ lie on a continuum that contains no point with two rational coordinates.

The bound $n - 2$ cannot be raised. A hyperplane of $\mathbb{R}^n$ has dimension $n - 1$, and it separates $\mathbb{R}^n$.

## Splitting a compactum

The proof needs a fact about components of compacta. Recall the component $C(x)$ and the quasi-component $Q(x)$ of a point $x$ (@def:tcon-component, @def:tcon-quasi-component). Here $Q(x)$ is the intersection of all sets that are open and closed and contain $x$, and $C(x) \subseteq Q(x)$ (@prop:tcon-quasi).

::: lemma lem:eucd-components (Splitting a compactum) {lean="none: Mathlib has connectedComponent but not this splitting; not yet tied"}
Let $K$ be a compactum, and let $P, Q \subseteq K$ be disjoint closed sets such that no component of $K$ meets both $P$ and $Q$. Then $K = K_P \cup K_Q$, where $K_P$ and $K_Q$ are disjoint, open and closed, $P \subseteq K_P$ and $Q \subseteq K_Q$.
:::

::: proof
*Step 1: in $K$, quasi-components are components.* Fix $x \in K$. Suppose that $Q(x) = F_1 \cup F_2$ with $F_1$ and $F_2$ disjoint and closed in $Q(x)$, and $x \in F_1$. The set $Q(x)$ is closed, so $F_1$ and $F_2$ are closed in $K$. The compactum $K$ is normal, so there are disjoint open sets $V_1 \supseteq F_1$ and $V_2 \supseteq F_2$. The closed set $K \setminus (V_1 \cup V_2)$ misses $Q(x)$, so the complements of the open and closed sets that contain $x$ cover it. It is compact, so finitely many of them cover it. The intersection $G$ of the corresponding finitely many open and closed sets contains $x$, it is open and closed, and $G \subseteq V_1 \cup V_2$. Then $G \cap V_1 = G \setminus V_2$ is open and closed, and it contains $x$. So $Q(x) \subseteq G \cap V_1$, and $F_2 \subseteq V_1 \cap V_2 = \varnothing$. Hence $Q(x)$ is connected. The component $C(x)$ is the largest connected set that contains $x$, so $Q(x) \subseteq C(x)$, and $C(x) = Q(x)$.

*Step 2: the splitting.* If $P = \varnothing$, take $K_P = \varnothing$. Let $p \in P$. By Step 1, $Q(p) = C(p)$, and $C(p) \cap Q = \varnothing$ by the hypothesis. So the complements of the open and closed sets that contain $p$ cover the compact set $Q$, and finitely many of them do. Their intersection $G_p$ is open and closed, $p \in G_p$ and $G_p \cap Q = \varnothing$. The open sets $G_p$, $p \in P$, cover the compact set $P$, so finitely many of them cover it. Their union $K_P$ is open and closed, it contains $P$, and it misses $Q$. Put $K_Q = K \setminus K_P$.
:::

## The plane

We start in the square, with the faces $A_1, B_1, A_2, B_2$ of @sec:eucd-faces.

::: lemma lem:eucd-square-continuum (A continuum across the square) {lean="none: Mathlib has no partitions between sets; not yet tied"}
Let $Z \subseteq I^2$ with $\operatorname{ind} Z \le 0$. Then some continuum $C \subseteq I^2 \setminus Z$ meets both $A_1$ and $B_1$.
:::

::: proof
The square is a separable metric space, and $A_2$ and $B_2$ are disjoint closed sets. By @lem:indd-separation there is a partition $L$ between $A_2$ and $B_2$ with $L \cap Z = \varnothing$. The set $L$ is closed in $I^2$, so it is a compactum. We claim that some component of $L$ meets both $A_1$ and $B_1$. That component is closed in $L$, so it is compact. It is connected and nonempty, so it is the continuum we want.

Suppose that no component of $L$ meets both $A_1 \cap L$ and $B_1 \cap L$. By @lem:eucd-components, $L = L_A \cup L_B$ with $L_A$ and $L_B$ disjoint and closed, $A_1 \cap L \subseteq L_A$ and $B_1 \cap L \subseteq L_B$. The sets $A' = A_1 \cup L_A$ and $B' = B_1 \cup L_B$ are closed in $I^2$. They are disjoint: $A_1 \cap B_1 = \varnothing$, $L_A \cap L_B = \varnothing$, $A_1 \cap L_B \subseteq L_A \cap L_B = \varnothing$, and in the same way $L_A \cap B_1 = \varnothing$. Let
$$ L' = \{ z \in I^2 : d(z, A') = d(z, B') \} . $$
The distance functions are continuous (@prop:ms-distance-to-set-lipschitz), so $I^2 \setminus L'$ is the union of the disjoint open sets where $d(z, A') < d(z, B')$ and where $d(z, A') > d(z, B')$. The first contains $A'$ and the second contains $B'$. So $L'$ is a partition between $A_1$ and $B_1$, and $L' \cap (A' \cup B') = \varnothing$. Since $L \subseteq A' \cup B'$, we get $L \cap L' = \varnothing$. This contradicts @thm:eucd-faces for $n = 2$.
:::

This is [@engelking1978, Lemma 1.8.18] for $n = 2$, in a different form; Engelking proves it with small covers. We move the square onto a thin lens between two points.

::: proposition prop:eucd-plane-cuts (Mazurkiewicz's theorem in the plane) {lean="none: Mathlib has no inductive dimension theorems for the plane; not yet tied"}
Let $G \subseteq \mathbb{R}^2$ be a region, and let $M \subseteq G$ with $\operatorname{ind} M \le 0$. Then $M$ does not cut $G$.
:::

The plan of the proof: two points of an open disc are joined by a thin lens inside the disc. The lens is the image of the square, with the two sides $A_1$ and $B_1$ pressed to the two points. @lem:eucd-square-continuum gives a continuum in the lens. A chain of discs then joins any two points of $G$.

::: proof
*Step 1: two points in a disc.* Let $B \subseteq \mathbb{R}^2$ be an open disc, and let $x \ne y$ be points of $B \setminus M$. We find a continuum $C \subseteq B \setminus M$ through $x$ and $y$. Let $e = y - x$, and let $e^\perp$ be $e$ turned by a right angle. For $\delta > 0$ define $\lambda \colon I^2 \to \mathbb{R}^2$ by
$$ \lambda(s, t) = x + s \, e + \delta \, s (1 - s)(2t - 1) \, e^\perp . $$
It is continuous, $\lambda(A_1) = \{ x \}$ and $\lambda(B_1) = \{ y \}$. Each point $\lambda(s, t)$ lies within $\frac{\delta}{4} \lvert e \rvert$ of the point $x + s e$ of the segment $[x, y]$. The segment is compact and lies in the open disc $B$, so it has a positive distance from $\mathbb{R}^2 \setminus B$. We choose $\delta$ so small that $\lambda(I^2) \subseteq B$.

On $J = (0, 1) \times I$ the map $\lambda$ is injective. The coordinates of $\lambda(s, t) - x$ along $e$ and $e^\perp$ are $s \lvert e \rvert^2$ and $\delta s (1 - s)(2t - 1) \lvert e \rvert^2$, and from them we read $s$ and then $t$, since $s (1 - s) > 0$. The same formulas show that the inverse is continuous on $\lambda(J)$. So $\lambda$ is a homeomorphism of $J$ onto $\lambda(J)$.

Let $Z = \lambda^{-1}(M)$. Since $x, y \notin M$, the set $Z$ lies in $J$, and $\lambda$ maps it homeomorphically onto a subset of $M$. By @lem:indd-subspace, $\operatorname{ind} Z \le 0$. By @lem:eucd-square-continuum, a continuum $C_0 \subseteq I^2 \setminus Z$ meets $A_1$ and $B_1$. Its image $C = \lambda(C_0)$ is compact and connected (@thm:tcon-image), so it is a continuum. It contains $x$ and $y$, it lies in $B$, and it misses $M$.

*Step 2: a chain of discs.* Let $x, y \in G \setminus M$. Call a point $z \in G$ reachable if there are open discs $B_1, \dots, B_k \subseteq G$ with $x \in B_1$, $z \in B_k$ and $B_i \cap B_{i+1} \ne \varnothing$ for $i < k$. The set of the reachable points is open in $G$: it contains with $z$ the whole disc $B_k$. Its complement in $G$ is open too: if a disc $B \subseteq G$ about $z$ contains a reachable point, then $z$ is reachable, by adding $B$ to the chain. The region $G$ is connected and $x$ is reachable, so $y$ is reachable. Take such a chain $B_1, \dots, B_k$ for $z = y$.

By @prop:eucd-interior, $M$ has empty interior, since $\operatorname{ind} M \le 0 < 2$. So for $i < k$ we can choose $z_i \in (B_i \cap B_{i+1}) \setminus M$. Put $z_0 = x$ and $z_k = y$. Then $z_{i-1}, z_i \in B_i \setminus M$ for $i = 1, \dots, k$. By Step 1 there is a continuum $C_i \subseteq B_i \setminus M$ that contains $z_{i-1}$ and $z_i$, or we take $C_i = \{ z_i \}$ when $z_{i-1} = z_i$. The union $C = C_1 \cup \dots \cup C_k$ is compact. It is connected, because each $C_i$ is connected and meets $C_{i+1}$ at $z_i$. So $C$ is a continuum in $G \setminus M$ that contains $x$ and $y$.
:::

Step 2 follows the reduction in Engelking's proof of Theorem 1.8.19. For a closed set $L$, @prop:eucd-plane-cuts contains the statement that no closed set of dimension $0$ separates a region of the plane. It says more for sets that are not closed, such as $\mathbb{Q}^2$, or the union of a Cantor set on each rational horizontal line.

::: check chk:eucd-cuts
1. Does the $x$-axis cut $\mathbb{R}^2$? Does the set $\mathbb{Z}^2$ of the points with integer coordinates cut $\mathbb{R}^2$?
2. In Step 2 of the proof of @prop:eucd-plane-cuts, why do we need points $z_i$ outside $M$, and why do they exist?
3. Let $M \subseteq \mathbb{R}^2$ be the union of the circles about $0$ of radius $r \in \mathbb{Q}$, $r > 0$. Does $M$ cut $\mathbb{R}^2$? Compare with @prop:eucd-plane-cuts.
:::
