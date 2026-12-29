---
title: Michael's selection theorem
---

A partition of unity glues local choices into one continuous function. Michael's selection theorem applies this to maps whose values are sets.

Let $X$ be a space and $Y$ a normed space. Let $\Phi$ assign to each $x \in X$ a nonempty set $\Phi(x) \subseteq Y$. The map $\Phi$ is *lower semicontinuous* when, for each open set $V \subseteq Y$, the set $\{ x \in X : \Phi(x) \cap V \neq \emptyset \}$ is open in $X$. A *continuous selection* of $\Phi$ is a continuous map $f \colon X \to Y$ with $f(x) \in \Phi(x)$ for each $x$.

::: theorem thm:pcpt-selection (Michael's selection theorem, stated) {lean="none: Mathlib has it as LowerHemicontinuous.exists_continuous_selection for normal paracompact spaces and Fréchet spaces; the tie waits for Math3/G27/Ch02Paracompact.lean"}
Let $X$ be a paracompact Hausdorff space and $Y$ a Banach space. Let $\Phi$ be a lower semicontinuous map from $X$ to the nonempty closed convex subsets of $Y$. Then $\Phi$ has a continuous selection.
:::

Michael proved the theorem in 1956 [@michael1956]. We do not prove it here in full, but outline the proof. Mathlib proves it for a normal paracompact space $X$ and a Fréchet space $Y$ [@wilson2026]. This includes the statement above, by @thm:metz-paracompact-normal.

The proof starts as for a partition of unity. Fix $\varepsilon > 0$. For each $x$, choose a point $y_x \in \Phi(x)$ and put $W_x = \{ z : \Phi(z) \cap B(y_x, \varepsilon) \neq \emptyset \}$. This set is open because $\Phi$ is lower semicontinuous, and it contains $x$. Let $(\varphi_x)$ be a partition of unity dominated by $(W_x)$ (@thm:metz-partition), and put $f(z) = \sum_x \varphi_x(z) y_x$. Near each point this sum is finite, so $f$ is continuous. If $\varphi_x(z) > 0$, then $z \in W_x$, so $y_x$ lies in $\Phi(z) + B(0, \varepsilon)$. That set is convex, since $\Phi(z)$ and the ball are, so it contains the convex combination $f(z)$. Thus $f(z)$ lies within $\varepsilon$ of $\Phi(z)$.

Michael takes $f_1$ from this step with $\varepsilon = \tfrac12$, and then applies it with $\varepsilon = 2^{-n-1}$ to $\Phi_{n+1}(z) = \Phi(z) \cap B(f_n(z), 2^{-n})$. Its values are convex, and they are nonempty because $f_n(z)$ lies within $2^{-n}$ of $\Phi(z)$. It is again lower semicontinuous. Let $V$ be open and $p \in \Phi_{n+1}(z_0) \cap V$, and choose $r > 0$ with $B(p, r) \subseteq V$ and $\| p - f_n(z_0) \| < 2^{-n} - r$. For $z$ near $z_0$, the set $\Phi(z)$ meets $B(p, r/2)$ and $\| f_n(z) - f_n(z_0) \| < r/2$, and a point of $\Phi(z) \cap B(p, r/2)$ then lies in $\Phi_{n+1}(z) \cap V$. The step gives $f_{n+1}$ within $2^{-n-1}$ of $\Phi$, with $\| f_{n+1} - f_n \| < 2^{-n} + 2^{-n-1}$. So the $f_n$ converge uniformly, since $Y$ is complete, to a continuous $f$. Its values lie in $\Phi(z)$ because $\Phi(z)$ is closed.

For $Y = \mathbb{R}$ and values that are bounded closed intervals $[a(x), b(x)]$, @exr:pcpt-selection-line proves the theorem.

::: check chk:pcpt-selection
1. Let $\Phi(x) = [0, 1]$ for each $x$. Is $\Phi$ lower semicontinuous, and what are its continuous selections?
2. On $X = \mathbb{R}$, let $\Phi(x) = \{ 0 \}$ for $x \le 0$ and $\Phi(x) = [-1, 1]$ for $x > 0$. Is $\Phi$ lower semicontinuous?
:::
