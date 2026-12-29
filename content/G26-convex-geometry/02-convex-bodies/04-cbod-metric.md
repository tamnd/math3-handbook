---
title: The Hausdorff metric
---

## Distance as a maximum of support functions

N3 measures the distance of two nonempty compact sets $A$ and $C$ by @def:cmap-hausdorff-distance. With $A_\varepsilon = \{ x : d(x, A) \le \varepsilon \}$ we have $d_H(A, C) \le \varepsilon$ exactly when $A \subseteq C_\varepsilon$ and $C \subseteq A_\varepsilon$ (@fig:cbod-hausdorff). N3 writes $\mathcal{K}(X)$ for the space of all nonempty compact subsets of $X$, so $\mathcal{K}^n$ is a subset of $\mathcal{K}(\mathbb{R}^n)$. For a compact set $A$ each point has a nearest point in $A$, so $A_\varepsilon = A + \varepsilon B$.

::: figure fig:cbod-hausdorff {fig=g26-cbod-hausdorff width=0.9}
A disc $K$ and a triangle $L$ with $\varepsilon = d_H(K, L)$. Left: $L$ lies in the parallel body $K + \varepsilon B$, which it touches at one corner. Right: $K$ lies in $L + \varepsilon B$.
:::

::: proposition prop:cbod-metric (Distance from support functions) {lean="none: Mathlib has the Hausdorff distance of convex bodies as ConvexBody.hausdorffDist_coe, but no support function"}
For convex bodies $K$ and $L$,
$$ d_H(K, L) = \max_{u \in S^{n-1}} |h_K(u) - h_L(u)| . $$ {#eq:cbod-metric}
:::

::: proof
Let $\varepsilon \ge 0$. By @prop:cbod-support-rules the inclusion $K \subseteq L + \varepsilon B$ holds if and only if $h_K(x) \le h_L(x) + \varepsilon |x|$ for all $x$. Both sides are positively homogeneous, so this holds if and only if $h_K(u) - h_L(u) \le \varepsilon$ for all unit vectors $u$. The same holds with $K$ and $L$ exchanged. So $d_H(K, L) \le \varepsilon$ if and only if the right side of @eq:cbod-metric is at most $\varepsilon$, and the two numbers are equal.
:::

So the map $K \mapsto h_K$ restricted to the sphere is an isometry from $\mathcal{K}^n$ into the space of continuous functions on $S^{n-1}$ with the maximum norm. By @prop:cbod-support-rules it keeps sums and products with $\lambda \ge 0$.

::: pitfall pit:cbod-metric-convex
The formula fails for sets that are not convex. In $\mathbb{R}$ the sets $A = \{-1, 1\}$ and $C = \{-1, 0, 1\}$ both have the support function $|x|$, but $d_H(A, C) = d(0, A) = 1$.
:::

## Completeness and continuous operations

::: proposition prop:cbod-complete (The space of bodies is complete) {lean="none: Mathlib has the metric on ConvexBody but not its completeness"}
The space $\mathcal{K}^n$ with $d_H$ is a complete metric space. A limit of convex bodies in $\mathcal{K}(\mathbb{R}^n)$ is a convex body.
:::

::: proof
By @prop:cmap-hausdorff-metric and @thm:cmap-hausdorff-complete, $\mathcal{K}(\mathbb{R}^n)$ is a complete metric space. So it suffices to prove the second statement. Let $K_j \to K$ with $K_j \in \mathcal{K}^n$, and let $x, y \in K$ and $0 \le t \le 1$. There are points $x_j, y_j \in K_j$ with $|x - x_j|$ and $|y - y_j|$ at most $d_H(K, K_j)$. The point $z_j = (1 - t)x_j + t y_j$ lies in $K_j$, so $z = (1 - t)x + ty$ satisfies
$$ d(z, K) \le |z - z_j| + d(z_j, K) \le 2 \, d_H(K_j, K) \to 0 . $$
The set $K$ is closed, so $z \in K$, and $K$ is convex.
:::

::: proposition prop:cbod-operations (Continuous operations) {lean="none: Mathlib does not have these estimates for convex bodies"}
For convex bodies $K, K', L, L'$, a number $\lambda \ge 0$ and a real $m \times n$ matrix $A$ with operator norm $\|A\|$:

1. $d_H(K + L, K' + L') \le d_H(K, K') + d_H(L, L')$ and $d_H(\lambda K, \lambda K') = \lambda \, d_H(K, K')$.
2. $d_H(\operatorname{conv}(K \cup L), \operatorname{conv}(K' \cup L')) \le \max(d_H(K, K'), d_H(L, L'))$.
3. $d_H(AK, AK') \le \|A\| \, d_H(K, K')$. In particular projections onto subspaces do not increase $d_H$.
:::

::: proof
Part 1 follows from @eq:cbod-metric, since support functions add and $h_{\lambda K} = \lambda h_K$. For part 2 let $\varepsilon$ be the right side. Then $K \cup L \subseteq (K' \cup L') + \varepsilon B \subseteq \operatorname{conv}(K' \cup L') + \varepsilon B$. The last set is convex, so it holds $\operatorname{conv}(K \cup L)$. The other inclusion is the same. For part 3 let $\varepsilon = d_H(K, K')$. Then $AK \subseteq A(K' + \varepsilon B) = AK' + \varepsilon AB \subseteq AK' + \varepsilon \|A\| B$, and the same holds with $K$ and $K'$ exchanged. An orthogonal projection has norm at most $1$.
:::

## Intersections

Intersection is not continuous on $\mathcal{K}^n$. The intersection of two bodies can be empty, and it can jump.

::: example ex:cbod-crossing-segments (Two crossing segments)
In $\mathbb{R}^2$ let $K = [-1, 1] \times \{0\}$ and let $L_t$ be the segment from $(-1, -t)$ to $(1, t)$. Each point $(s, st)$ of $L_t$ has the distance $|st| \le |t|$ from $K$, and $(s, 0)$ has the distance at most $|t|$ from $L_t$. So $d_H(L_t, K) \le |t|$, and $L_t \to K$ as $t \to 0$. For $t \ne 0$ we have $K \cap L_t = \{0\}$, while $K \cap K = K$. So $K \cap L_t$ does not tend to $K \cap K$.
:::

::: proposition prop:cbod-intersection (Intersection with interior points) {lean="none: Mathlib does not have this statement"}
Let $K_j \to K$ and $L_j \to L$ in $\mathcal{K}^n$, and let $K \cap L$ have an interior point. Then $K_j \cap L_j$ is a convex body for all large $j$, and $K_j \cap L_j \to K \cap L$.
:::

::: proof
After a translation $2\rho B \subseteq K \cap L$ for some $\rho > 0$. The sequences are bounded, so all the sets lie in a ball $RB$. Let $\delta_j = \max(d_H(K_j, K), d_H(L_j, L))$, and let $j$ be so large that $\delta = \delta_j < \rho$.

Step 1. By @eq:cbod-metric, $h_{K_j}(u) \ge h_K(u) - \delta \ge 2\rho - \delta \ge \rho$ for unit $u$. By @prop:cbod-support-rules, $\rho B \subseteq K_j$. In the same way $\rho B \subseteq L_j$. So $K_j \cap L_j$ is a convex body.

Step 2. If $\delta = 0$, then $K_j = K$ and $L_j = L$, and the inclusion at the end of this step holds with the radius $0$. Let $\delta > 0$, $x \in K \cap L$ and $\lambda = \delta / (\rho + \delta)$. Since $K \subseteq K_j + \delta B$, we can write $x = a + b$ with $a \in K_j$ and $|b| \le \delta$. Then
$$ y = (1 - \lambda)x = (1 - \lambda) a + \lambda \Big( \frac{1 - \lambda}{\lambda} \, b \Big) , $$
and the last vector has the length at most $(\rho/\delta) \, \delta = \rho$. So $y$ is a convex combination of two points of $K_j$, and $y \in K_j$. In the same way $y \in L_j$. Since $|x - y| = \lambda |x| \le R\delta / \rho$, we get $K \cap L \subseteq (K_j \cap L_j) + (R \delta_j / \rho) B$.

Step 3. Let $\varepsilon > 0$. If $K_j \cap L_j \subseteq (K \cap L) + \varepsilon B$ fails for infinitely many $j$, then there are points $y_j \in K_j \cap L_j$ with $d(y_j, K \cap L) > \varepsilon$ for these $j$. By @thm:bolzano-weierstrass-rn a subsequence converges to a point $y$. From $d(y_j, K) \le \delta_j$ we get $y \in K$, and in the same way $y \in L$. This contradicts $d(y_j, K \cap L) > \varepsilon$ for $y_j$ near $y$. So Steps 2 and 3 give $d_H(K_j \cap L_j, K \cap L) \to 0$.
:::

::: check chk:cbod-metric

1. Find $d_H([0, 1], [0, 2])$ in $\mathbb{R}$ from the support functions.
2. Show that $d_H(K + M, L + M) = d_H(K, L)$ for convex bodies $K$, $L$ and $M$.
3. In @ex:cbod-crossing-segments, is $d_H(L_t, K)$ equal to $|t|$?
:::
