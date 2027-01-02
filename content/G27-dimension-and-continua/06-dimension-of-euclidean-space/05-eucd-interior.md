---
title: Interiors
---

Which subsets of $\mathbb{R}^n$ have dimension $n$? Exactly those that contain a ball. The hard half moves a set with no interior off all rational points.

## Points with an irrational coordinate

Let $\mathbb{P} = \mathbb{R} \setminus \mathbb{Q}$ be the set of the irrational numbers, and let $\mathbb{Q}^n \subseteq \mathbb{R}^n$ be the set of the points with all coordinates rational. Chapter 5 cut the plane into the sets of the points with $0$, $1$ and $2$ rational coordinates, each of dimension $0$ (@sec:indd-sums). We use the same cut in $\mathbb{R}^n$.

::: lemma lem:eucd-irrational-points (Points with an irrational coordinate) {lean="none: Mathlib has HasSmallInductiveDimensionLE but no decomposition theorem; not yet tied"}
Let $n \ge 1$. Then $\operatorname{ind} (\mathbb{R}^n \setminus \mathbb{Q}^n) \le n - 1$.
:::

::: proof
For $k = 0, 1, \dots, n - 1$ let $Z_k$ be the set of the points of $\mathbb{R}^n$ with exactly $k$ rational coordinates. Then $\mathbb{R}^n \setminus \mathbb{Q}^n = Z_0 \cup Z_1 \cup \dots \cup Z_{n-1}$, a union of $n$ sets. By part 2 of @thm:indd-decomposition, it suffices to prove $\operatorname{ind} Z_k \le 0$ for each $k$.

First, $\operatorname{ind} \mathbb{P}^m \le 0$ for $m \ge 1$. Let $V = \prod_j (a_j, b_j)$ be an open box with rational $a_j < b_j$. The boundary of $V$ in $\mathbb{R}^m$ lies in the union of the hyperplanes $x_j = a_j$ and $x_j = b_j$, and these hyperplanes miss $\mathbb{P}^m$. So $V \cap \mathbb{P}^m$ is open and closed in $\mathbb{P}^m$, and its boundary in $\mathbb{P}^m$ is empty. These sets form a base of $\mathbb{P}^m$, so $\operatorname{ind} \mathbb{P}^m \le 0$ (@def:indd-ind).

Now fix $k$. For a set $S \subseteq \{ 1, \dots, n \}$ with $k$ elements and a point $r \in \mathbb{Q}^S$, let
$$ H_{S, r} = \{ x \in \mathbb{R}^n : x_i = r_i \text{ for } i \in S, \ x_j \notin \mathbb{Q} \text{ for } j \notin S \} . $$
There are countably many such pairs $(S, r)$, and the sets $H_{S, r}$ cover $Z_k$. A point of $Z_k$ whose coordinates in $S$ are rational has its other coordinates irrational. So $H_{S, r}$ is the intersection of $Z_k$ with the closed set $\{ x : x_i = r_i \text{ for } i \in S \}$, and it is closed in $Z_k$. The map that deletes the coordinates in $S$ is a homeomorphism of $H_{S, r}$ onto $\mathbb{P}^{n-k}$, so $\operatorname{ind} H_{S, r} \le 0$. The space $Z_k$ is a separable metric space. By the sum theorem (@thm:indd-sum), $\operatorname{ind} Z_k \le 0$.
:::

## Pushing a set off a point

The next map moves each point away from a centre $a$ by the same distance $r$. It opens a hole of radius $r$ about $a$, and it moves no two points closer together.

::: lemma lem:eucd-push (A push away from a point) {lean="none: Mathlib has no such map; not yet tied"}
Let $a \in \mathbb{R}^n$ and $r > 0$, and define $f \colon \mathbb{R}^n \setminus \{ a \} \to \mathbb{R}^n$ by
$$ f(x) = x + r \, \frac{x - a}{\lvert x - a \rvert} . $$
Then $\lvert f(x) - x \rvert = r$ and $\lvert f(x) - f(y) \rvert \ge \lvert x - y \rvert$ for all $x, y \ne a$. The map $f$ is a homeomorphism of $\mathbb{R}^n \setminus \{ a \}$ onto the open set $\{ y : \lvert y - a \rvert > r \}$.
:::

::: proof
We may take $a = 0$. The first claim is clear. Write $x = s u$ and $y = t v$ with $s, t > 0$ and unit vectors $u, v$, and let $c = \langle u, v \rangle \le 1$. Then $f(x) = (s + r) u$ and $f(y) = (t + r) v$. We expand the squares:
$$ \begin{aligned} \lvert f(x) - f(y) \rvert^2 - \lvert x - y \rvert^2 &= (s + r)^2 + (t + r)^2 - 2 (s + r)(t + r) c - s^2 - t^2 + 2 s t c \\ &= 2 r (s + t + r)(1 - c) \ge 0 . \end{aligned} $$
The map $y \mapsto (\lvert y \rvert - r) \, y / \lvert y \rvert$ is continuous on $\{ \lvert y \rvert > r \}$, and it is inverse to $f$. So $f$ is a homeomorphism onto this set.
:::

## The theorem

::: proposition prop:eucd-interior (Subsets of full dimension) {lean="none: Mathlib has HasSmallInductiveDimensionLE but no theorem on subsets of Euclidean space; not yet tied"}
Let $n \ge 1$ and $M \subseteq \mathbb{R}^n$. Then $\dim M = n$ exactly when the interior of $M$ in $\mathbb{R}^n$ is not empty. The same holds for $\operatorname{ind}$ and $\operatorname{Ind}$.
:::

This is [@engelking1978, Theorem 1.8.10]. We follow Engelking's proof of his Theorem 1.8.8, which uses the same push [@engelking1978, Lemma 1.8.7]. Engelking needs a further lemma to keep the interior empty at each step; we use instead that the push is a homeomorphism between open sets. The plan: list the rational points as $q_1, q_2, \dots$. At step $k$ we push the set off a point near $q_k$, with a radius $3^{-k}$. The pushes never bring points closer, so their limit $h$ is an embedding, and $h(M)$ misses each $q_k$.

::: proof
The set $M$ is a separable metric space, so $\dim M = \operatorname{ind} M = \operatorname{Ind} M$ (@thm:indd-coincidence). We work with $\operatorname{ind}$. By @lem:indd-subspace and @thm:eucd-fundamental, $\operatorname{ind} M \le \operatorname{ind} \mathbb{R}^n = n$.

*Interior gives dimension $n$.* Suppose that $M$ contains a ball $B(x, \rho)$. Then it contains the cube $C = \prod_i [x_i - \delta, x_i + \delta]$ with $\delta = \rho / (2 \sqrt{n})$, and $C$ is homeomorphic to $I^n$. By @lem:indd-subspace and @thm:eucd-fundamental, $\operatorname{ind} M \ge \operatorname{ind} C = n$.

*No interior gives dimension at most $n - 1$.* Suppose that the interior of $M$ is empty. List $\mathbb{Q}^n$ as $q_1, q_2, q_3, \dots$, and put $r_k = 3^{-k}$. We build maps $h_k \colon M \to \mathbb{R}^n$, starting with the inclusion $h_0$. We keep two properties: $h_k$ is a homeomorphism of $M$ onto $M_k = h_k(M)$, and $M_k$ has empty interior. Both hold for $k = 0$.

Let $k \ge 1$. The ball $B(q_k, r_k / 4)$ does not lie in $M_{k-1}$, so we can choose a point $a_k$ in this ball with $a_k \notin M_{k-1}$. Let $f_k$ be the push of @lem:eucd-push with centre $a_k$ and radius $r_k$. It is defined on $M_{k-1}$. Put $h_k = f_k \circ h_{k-1}$ and $M_k = f_k(M_{k-1})$. Then $h_k$ is a homeomorphism onto $M_k$. Suppose that $M_k$ contains a nonempty open set $W$. Then $W$ lies in the open set $\{ \lvert y - a_k \rvert > r_k \}$, and $f_k^{-1}(W)$ is open in $\mathbb{R}^n \setminus \{ a_k \}$ by @lem:eucd-push. So it is a nonempty open set of $\mathbb{R}^n$ that lies in $M_{k-1}$. This is impossible, so $M_k$ has empty interior. For all $x, y \in M$ we have
$$ \lvert h_k(x) - h_{k-1}(x) \rvert = r_k , \qquad \lvert h_k(x) - h_k(y) \rvert \ge \lvert h_{k-1}(x) - h_{k-1}(y) \rvert , \qquad \lvert h_k(x) - a_k \rvert > r_k . $$

For $j < k$ we get $\lvert h_k(x) - h_j(x) \rvert \le r_{j+1} + \dots + r_k < \frac12 r_j$, because $\sum_{i > j} 3^{-i} = \frac12 \, 3^{-j}$. So $(h_k)$ is uniformly Cauchy, and it converges uniformly to a map $h \colon M \to \mathbb{R}^n$. The limit is continuous (@thm:nsp-uniform-limit), and $\lvert h(x) - h_j(x) \rvert \le \frac12 r_j$ for each $j$. From the second property, $\lvert h_k(x) - h_k(y) \rvert \ge \lvert x - y \rvert$ for all $k$, so $\lvert h(x) - h(y) \rvert \ge \lvert x - y \rvert$. Hence $h$ is injective, and its inverse on $h(M)$ is continuous, since it does not increase distances. So $h$ is a homeomorphism of $M$ onto $h(M)$.

Fix $k$ and $x \in M$. Then
$$ \lvert h(x) - q_k \rvert \ge \lvert h_k(x) - a_k \rvert - \lvert h(x) - h_k(x) \rvert - \lvert a_k - q_k \rvert > r_k - \tfrac12 r_k - \tfrac14 r_k = \tfrac14 r_k . $$
So $h(x) \ne q_k$ for all $k$, and $h(M) \subseteq \mathbb{R}^n \setminus \mathbb{Q}^n$. By @lem:indd-subspace and @lem:eucd-irrational-points, $\operatorname{ind} M = \operatorname{ind} h(M) \le n - 1$.
:::

For example, the plane minus a line has dimension $2$, because it is open. The set $\mathbb{Q} \times \mathbb{R}$ has empty interior, so its dimension is at most $1$. It contains lines, so its dimension is $1$. The set of the points of $\mathbb{R}^2$ with at least one irrational coordinate is dense, and it is a union of lines, yet its dimension is $1$.

::: corollary cor:eucd-interior-sphere (Subsets of the cube and of the sphere) {lean="none: Mathlib has no theorem on subsets of Euclidean space; not yet tied"}
Let $n \ge 1$. A subset $M$ of $I^n$ has $\dim M = n$ exactly when its interior in $I^n$ is not empty. The same holds for subsets of $S^n$.
:::

::: proof
In both cases $\operatorname{ind} M \le n$ by @lem:indd-subspace and @thm:eucd-fundamental, and $\dim M = \operatorname{ind} M$ by @thm:indd-coincidence.

*The cube.* If the interior of $M$ in $I^n$ is not empty, it contains a small cube, and $\operatorname{ind} M = n$ as in the proof of @prop:eucd-interior. Suppose that the interior of $M$ in $I^n$ is empty. An open set of $\mathbb{R}^n$ inside $M \cap (0, 1)^n$ would be open in $I^n$, so $M \cap (0, 1)^n$ has empty interior in $\mathbb{R}^n$. By @prop:eucd-interior, its dimension is at most $n - 1$. For $m \ge 3$ the set $M_m = M \cap [\frac1m, 1 - \frac1m]^n$ is closed in $M$ and lies in $M \cap (0, 1)^n$, so $\operatorname{ind} M_m \le n - 1$ by @lem:indd-subspace. For each of the $2n$ faces $F$ of $I^n$, the set $M \cap F$ is closed in $M$. The face $F$ is homeomorphic to $I^{n-1}$, or it is a point when $n = 1$, so $\operatorname{ind} (M \cap F) \le n - 1$. The sets $M_m$ and $M \cap F$ are countably many closed sets that cover $M$. By the sum theorem (@thm:indd-sum), $\operatorname{ind} M \le n - 1$.

*The sphere.* The stereographic projection $x \mapsto (x_1, \dots, x_n) / (1 - x_{n+1})$ is a homeomorphism of $U_+ = S^n \setminus \{ e_{n+1} \}$ onto $\mathbb{R}^n$. A similar map does the same for $U_- = S^n \setminus \{ -e_{n+1} \}$. If the interior of $M$ in $S^n$ is not empty, its image in $\mathbb{R}^n$ contains a ball, so $M$ contains a copy of $I^n$, and $\operatorname{ind} M = n$. Suppose that the interior of $M$ in $S^n$ is empty. An open set of $\mathbb{R}^n$ inside the image of $M \cap U_+$ would come from an open set of $S^n$ inside $M$. So the image has empty interior, and $\operatorname{ind} (M \cap U_+) \le n - 1$ by @prop:eucd-interior. The same holds for $U_-$. The closed sets $M \cap \{ x_{n+1} \le 0 \} \subseteq U_+$ and $M \cap \{ x_{n+1} \ge 0 \} \subseteq U_-$ cover $M$, so @lem:indd-subspace and @thm:indd-sum give $\operatorname{ind} M \le n - 1$.
:::

[@engelking1978, Corollary 1.8.11] states this corollary.

## Invariance of domain

Let $U \subseteq \mathbb{R}^n$ be open and nonempty, and let $f \colon U \to \mathbb{R}^n$ be continuous and injective. Invariance of domain says that $f(U)$ is open (@thm:exc-invariance-domain, @thm:pean-domain). What does @prop:eucd-interior give? Take a closed ball $D \subseteq U$. It is compact, so $f$ maps $D$ homeomorphically onto $f(D)$ (@thm:tcpt-homeomorphism), and $\dim f(D) = n$. So $f(D)$ has interior. Each point $f(x)$ is a limit of interior points of $f(U)$, since we can take $D$ as small as we wish around $x$.

This is weaker than invariance of domain. It shows that the interior of $f(U)$ is dense in $f(U)$, but not that each point of $f(U)$ is an interior point. To reach the full theorem we need a fact about one point: a small sphere about $x$ goes to a set that separates $f(x)$ from the points far away. G5 proves this with homology, and Chapter 1 with Sperner's lemma. Dimension sees the size of $f(U)$, but not the position of $f(x)$ in it. We do not give a third proof.

::: check chk:eucd-interior
1. What is the dimension of the set of the points of $\mathbb{R}^3$ with exactly one rational coordinate?
2. In the proof of @prop:eucd-interior, why must the centre $a_k$ lie outside $M_{k-1}$?
3. Let $M = \{ (x, y) \in \mathbb{R}^2 : y > 0 \} \cup \{ (x, 0) : x \in \mathbb{Q} \}$. What is $\dim M$?
:::
