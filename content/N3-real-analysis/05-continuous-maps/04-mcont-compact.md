---
title: Continuous maps on compact spaces
---

On a closed bounded interval, N1 proved three theorems for continuous functions: the extreme value theorem, the theorem of Heine and Cantor, and the continuity of the inverse of a continuous bijection. Each proof took a subsequence that converges. Chapter 4 showed that compact sets are exactly the sets where this works, so all three theorems hold on compact metric spaces. This section proves the first and the third, and @sec:mcont-uniform proves the second.

::: theorem thm:mcont-compact-image (Continuous images of compact sets)
Let $f \colon X \to Y$ be continuous, and let $K \subseteq X$ be compact. Then $f(K)$ is compact.
:::

::: proof
Let $\mathcal{V}$ be an open cover of $f(K)$. For each $V \in \mathcal{V}$, the preimage $f^{-1}(V)$ is open by @thm:mcont-open-preimage, and these preimages cover $K$. Since $K$ is compact, finitely many of them, $f^{-1}(V_1), \dots, f^{-1}(V_m)$, cover $K$. Then $V_1, \dots, V_m$ cover $f(K)$.
:::

::: lean thm:mcont-compact-image
:::

A proof with sequences is as short. A sequence of $f(K)$ has the form $f(x_n)$ with $x_n \in K$. Some subsequence $x_{n_k}$ converges to a point $x \in K$, and then $f(x_{n_k}) \to f(x)$ by @prop:mcont-sequential.

The theorem gives new compact sets. The circle $S$ is the image of the compact interval $[0, 2\pi]$ under $t \mapsto (\cos t, \sin t)$. The graph of a continuous function $g \colon [a, b] \to \mathbb{R}$ is the image of $[a, b]$ under $t \mapsto (t, g(t))$. Both are compact, with no need for the theorem of Heine and Borel. A continuous image of $[0, 1]$ can also be large: @exr:mcont-hilbert-curve builds a continuous map from $[0, 1]$ onto the square $[0, 1]^2$.

## Largest and least values

::: theorem thm:mcont-extreme-value (Extreme value theorem)
Let $K$ be a nonempty compact metric space and let $f \colon K \to \mathbb{R}$ be continuous. Then $f$ is bounded, and there are points $p, q \in K$ with
$$ f(p) \le f(x) \le f(q) \quad \text{for all } x \in K . $$
:::

::: proof
By @thm:mcont-compact-image, the set $f(K)$ is a compact subset of $\mathbb{R}$. It is bounded and closed by @prop:cpt-closed-bounded, and it is not empty. Its supremum $M$ is a limit of points of $f(K)$, so it lies in $f(K)$ by @thm:mtop-closed-sequential. So $M = f(q)$ for some $q \in K$. The infimum works in the same way.
:::

::: lean thm:mcont-extreme-value
:::

For $K = [a, b]$ this is the extreme value theorem of N1 (@thm:extreme-value). @fig:mcont-extreme-value shows it for a linear function on a compact set of the plane. The largest value is where the last level line of the function meets the set.

::: figure fig:mcont-extreme-value {fig=n3-mcont-extreme-value width=0.55}
A compact set $K$ of the plane, bounded by the curve $r = 1 + 0.25 \cos 3\theta$, and the function $f(x, y) = x + y$. The dashed lines are level lines $x + y = c$. The two solid lines are the last ones that meet $K$, and they touch $K$ at the points where $f$ is largest and least.
:::

The theorem needs compactness. On $(0, 1]$ the function $1/x$ is not bounded, and on $(0, 1)$ the function $x$ is bounded but has no largest value. The theorem has many uses, and here are three.

::: corollary cor:mcont-nearest-point (Nearest points and distances)
1. Let $K$ be a nonempty compact set of $X$ and let $p \in X$. Then some point $k \in K$ has $d(p, k) = d(p, K)$.
2. A nonempty compact set $K$ has two points $x$ and $y$ with $d(x, y) = \operatorname{diam} K$.
3. Let $K$ be compact and $F$ closed in $X$, both nonempty, with $K \cap F = \emptyset$. Then there is an $r > 0$ with $d(x, y) \ge r$ for all $x \in K$ and $y \in F$.
:::

::: proof
1. The function $x \mapsto d(p, x)$ is continuous on $K$ by @ex:mcont-distance, so it has a least value.
2. The product $K \times K$ is compact by @prop:cpt-product-two, and the distance $d \colon K \times K \to \mathbb{R}$ is continuous by @exr:mcont-distance-continuous. So it has a largest value.
3. The function $x \mapsto d(x, F)$ is continuous on $K$, and it is positive there: $d(x, F) = 0$ would put $x$ in the closure of $F$, which is $F$. Its least value $r$ on $K$ is positive, and $d(x, y) \ge d(x, F) \ge r$.
:::

::: lean cor:mcont-nearest-point
:::

Part 3 fails for two closed sets. In $\mathbb{R}^2$ the $x$-axis and the hyperbola $xy = 1$ are closed and disjoint, and the points $(n, 0)$ and $(n, 1/n)$ are at distance $1/n$.

## Inverse maps

The map of @ex:mcont-circle-bijection is a continuous bijection whose inverse is not continuous. Its domain $[0, 2\pi)$ is not compact, and this is what goes wrong.

::: theorem thm:mcont-compact-bijection (Continuous bijections from compact spaces)
Let $K$ be a compact metric space and let $f \colon K \to Y$ be a continuous bijection onto a metric space $Y$. Then $f$ is a homeomorphism.
:::

::: proof
We show that $g = f^{-1}$ is continuous with (3) of @thm:mcont-open-preimage. Let $F$ be closed in $K$. Then $F$ is compact by @prop:cpt-closed-subset, so $f(F)$ is compact by @thm:mcont-compact-image, and it is closed in $Y$ by @prop:cpt-closed-bounded. But $f(F)$ is the preimage $g^{-1}(F)$. So the preimage of each closed set under $g$ is closed, and $g$ is continuous.
:::

::: lean thm:mcont-compact-bijection
:::

The proof shows more: a continuous map from a compact space sends closed sets to closed sets (@exr:mcont-closed-map). For $K = [a, b]$ the theorem gives a second proof of @thm:continuous-inverse on closed intervals. It also shows that the parametrization $t \mapsto (\cos t, \sin t)$ of the circle becomes a homeomorphism when we glue the ends of $[0, 2\pi]$ together. The next check makes this precise.

::: check chk:mcont-compact
1. Find the largest and the least value of $f(x, y) = x + y$ on the closed unit disc, and the points where they occur.
2. Let $f \colon [0, 1] \to \mathbb{R}$ be continuous with $f(x) > 0$ for all $x$. Show that there is a $c > 0$ with $f(x) \ge c$ for all $x$. Does this hold on $(0, 1]$?
3. On $[0, 2\pi)$ put the metric $d(s, t) = \min(|s - t|, 2\pi - |s - t|)$, for which the points near $2\pi$ are close to $0$. Show that this space is compact, and that $t \mapsto (\cos t, \sin t)$ is a homeomorphism from it onto $S$.
:::
