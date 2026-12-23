---
title: Dimension
---

A Besicovitch set in the plane has area $0$. Is it as small as a curve? The dimension measures this, and the maximal function decides it.

If $E_\delta$ is the neighborhood of a set with a unit segment in every direction, then $|E_\delta| \ge c / \log \frac1\delta$ in the plane. This shows at once that the box-counting dimension is $2$. The Hausdorff dimension is harder, because a cover can use sets of many sizes. A segment then meets the sets of each size only in a part of its length. So we need a bound for sets that contain a part $\lambda$ of a tube.

::: lemma lem:hkk-dimension (From the maximal function to the dimension) {lean="none: new; Mathlib has Hausdorff dimension but no maximal function over tubes"}
Let $0 < s_0 \le n$ and $M > 0$. For each $\varepsilon > 0$ let there be $c_\varepsilon > 0$ and $\delta_\varepsilon > 0$ with
$$ |E| \ge c_\varepsilon \, \delta^{n - s_0 + \varepsilon} \, \lambda^M \, \sigma(S)^M , \qquad S = \{ e \in S^{n-1} : K_\delta 1_E(e) \ge \lambda \} , $$ {#eq:hkk-dimension}
for all Borel sets $E \subseteq \mathbb{R}^n$, $0 < \delta < \delta_\varepsilon$ and $0 < \lambda \le 1$. Then each set in $\mathbb{R}^n$ with a unit segment in every direction has a Hausdorff dimension of at least $s_0$.
:::

@exr:hkk-dimension has the proof. We cover the set $B$ by balls and collect in $E_k$ the balls whose radius is between $2^{-k}$ and $2^{-k+1}$. For each direction, the segment in $B$ meets some $E_k$ in a length of at least $\frac{1}{2k^2}$, because $\sum \frac{1}{2k^2} < 1$. Then one $k$ is good for a set $S_k$ of directions with $\sigma(S_k) \ge \frac{c}{k^2}$. For this $k$ the hypothesis gives a lower bound for $|E_k|$, and so for the number of its balls. The factors $k^{-2}$ do no harm, because $2^{\varepsilon k}$ is larger than each power of $k$.

::: theorem thm:hkk-davies (Davies) {lean="none: new; Mathlib has no Besicovitch sets"}
Each set in $\mathbb{R}^2$ with a unit segment in every direction has Hausdorff dimension $2$. In particular this holds for each Besicovitch set in the plane.
:::

::: proof
Let $E$ be a Borel set with $|E| < \infty$, $0 < \delta \le \frac12$, and let $S$ be as in @eq:hkk-dimension. Markov's inequality and @thm:hkk-cordoba for $f = 1_E$ give
$$ \lambda^2 \sigma(S) \le \int_{S^1} (K_\delta 1_E)^2 \, d\sigma \le C \log \frac1\delta \, |E| . $$ {#eq:hkk-restricted}
Since $\sigma(S) \ge \frac{1}{2\pi} \sigma(S)^2$ and $\log \frac1\delta \le C_\varepsilon \delta^{-\varepsilon}$, this is @eq:hkk-dimension with $n = 2$, $s_0 = 2$ and $M = 2$. So the dimension is at least $2$ by @lem:hkk-dimension, and it is at most $2$ for each set in the plane (@prop:haus-countable-stability, @thm:haus-box-compare).
:::

The second half of the last line uses that the plane is a countable union of bounded sets. So a Besicovitch set in the plane is small for the area, but not for the dimension. The logarithm in @eq:hkk-cordoba allows area $0$, and only a power of $\frac1\delta$ would lower the dimension.

::: example ex:hkk-scales (A small area and a full dimension)
Let $T$ have the area $\frac12$ and the base $1$, and take again the tree with the ratios of @exr:hkk-best-ratio. Its natural scale is the base $\delta = 2^{-k}$ of a thin triangle. Write the area of the tree as $\delta^\kappa$. A set whose neighborhoods $E_\delta$ have the area $\delta^\kappa$ at all small scales has the box-counting dimension $2 - \kappa$. So $\kappa$ measures how much dimension the tree saves at the scale $\delta$.

The area is at most $\frac{1}{k+2}$, so $\kappa \ge \frac{\log_2(k+2)}{k}$. This is $0.358$ for $k = 10$, $0.067$ for $k = 100$ and $0.010$ for $k = 1000$. By @exr:hkk-tubes the area is at least $\frac{c}{k}$, so also $\kappa \le \frac{\log_2 (k/c)}{k}$. Both bounds tend to $0$. The area falls to $0$, but more slowly than each power of $\delta$, and in the limit no dimension is saved.
:::

::: check chk:hkk-dimension
1. Why is it not enough for @lem:hkk-dimension to know @eq:hkk-dimension for $\lambda = 1$?
2. Which dimension does the lemma give for $n = 2$ from the bound $\lVert K_\delta f \rVert_2 \le C \delta^{-1/4} \lVert f \rVert_2$?
3. Let $B$ be a Besicovitch set in the plane. What is the Hausdorff dimension of $B \times [0, 1]$? Use @thm:hkk-davies and the fact that $\dim_H (B \times [0, 1]) \ge \dim_H B + 1$.
:::
