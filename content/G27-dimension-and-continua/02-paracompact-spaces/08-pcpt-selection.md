---
title: Michael's selection theorem
---

A partition of unity glues local choices into one continuous function. Michael's selection theorem applies this to maps whose values are sets.

Let $X$ be a space and $Y$ a normed space. Let $\Phi$ assign to each $x \in X$ a nonempty set $\Phi(x) \subseteq Y$. The map $\Phi$ is *lower semicontinuous* when, for each open set $V \subseteq Y$, the set $\{ x \in X : \Phi(x) \cap V \neq \emptyset \}$ is open in $X$. A *continuous selection* of $\Phi$ is a continuous map $f \colon X \to Y$ with $f(x) \in \Phi(x)$ for each $x$.

::: theorem thm:pcpt-selection (Michael's selection theorem, stated) {lean="none: Mathlib has it as LowerHemicontinuous.exists_continuous_selection for normal paracompact spaces and Fréchet spaces; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Let $X$ be a paracompact Hausdorff space and $Y$ a Banach space. Let $\Phi$ be a lower semicontinuous map from $X$ to the nonempty closed convex subsets of $Y$. Then $\Phi$ has a continuous selection.
:::

Michael proved the theorem in 1956 [@michael1956]. We do not prove it here. Mathlib proves it for a normal paracompact space $X$ and a Fréchet space $Y$ [@wilson2026]. This includes the statement above, by @thm:metz-paracompact-normal.

The proof starts as for a partition of unity. For each $x$, choose a point $y_x \in \Phi(x)$ and the open set $W_x = \{ z : \Phi(z) \cap B(y_x, \varepsilon) \neq \emptyset \}$. A partition of unity dominated by $(W_x)$ glues the constants $y_x$ into a continuous map within $\varepsilon$ of $\Phi$, because the values are convex. Michael repeats this with $\varepsilon = 2^{-n}$, and keeps each new map close to the one before. The maps converge uniformly, and the limit lies in $\Phi(x)$ because the values are closed.

For $Y = \mathbb{R}$, the convex closed sets are closed intervals, and @exr:pcpt-selection-line proves the theorem in that case.

::: check chk:pcpt-selection
1. Let $\Phi(x) = [0, 1]$ for each $x$. Is $\Phi$ lower semicontinuous, and what are its continuous selections?
2. On $X = \mathbb{R}$, let $\Phi(x) = \{ 0 \}$ for $x \le 0$ and $\Phi(x) = [-1, 1]$ for $x > 0$. Is $\Phi$ lower semicontinuous?
:::
