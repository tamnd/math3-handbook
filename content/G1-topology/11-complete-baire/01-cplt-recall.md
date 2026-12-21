---
title: Completeness is not a topological property
---

A metric space is [[complete-metric-space|complete]] when each [[cauchy-sequence-metric|Cauchy sequence]] converges (@def:cmpl-complete). By @thm:baire-category, in a complete metric space a countable intersection of dense open sets is dense, so each complete metric space is a [[baire-space|Baire space]]. Both statements use the metric. The next example shows that the metric matters.

::: proposition prop:cplt-not-topological (Completeness is not a topological property)
The interval $(0, 1)$ and the line $\mathbb{R}$, with the usual metrics, are homeomorphic. The line is complete, and the interval is not.
:::

::: proof
The map $h(x) = \tan(\pi x - \pi/2)$ is continuous and strictly increasing from $(0, 1)$ onto $\mathbb{R}$, and its inverse $y \mapsto 1/2 + \arctan(y)/\pi$ is continuous. So $h$ is a homeomorphism. The sequence $1/n$ for $n \ge 2$ is a Cauchy sequence in $(0, 1)$, and it has no limit in $(0, 1)$.
:::

The homeomorphism carries the metric of $\mathbb{R}$ to the metric $\rho(x, y) = |h(x) - h(y)|$ on $(0, 1)$. This metric is complete, since $h$ is an isometry from $((0, 1), \rho)$ onto $\mathbb{R}$, and it gives the usual topology of $(0, 1)$, since $h$ is a homeomorphism. In the other direction, $d(x, y) = |\arctan x - \arctan y|$ is a compatible metric on $\mathbb{R}$ that is not complete: the sequence $n$ is Cauchy for $d$ and has no limit. So one topology can have complete and incomplete compatible metrics.

There is a second way to find a complete metric on $(0, 1)$. Let $f(x) = 1/(x (1 - x))$, and let $\Gamma \subseteq \mathbb{R}^2$ be the graph of $f$. The set $\Gamma$ is closed in $\mathbb{R}^2$. Its points satisfy $y \, x (1 - x) = 1$, and a limit of such points also satisfies it, with $0 < x < 1$. So $\Gamma$ is complete, and the projection $(x, y) \mapsto x$ is a homeomorphism from $\Gamma$ onto $(0, 1)$. The metric of $\Gamma$ gives the complete metric $|x - x'| + |f(x) - f(x')|$ on $(0, 1)$ (@fig:cplt-graph-metric). Section 2 uses the same method for each open set.

::: figure fig:cplt-graph-metric {fig=g1-cplt-graph-metric width=0.8}
The interval $(0, 1)$ as the graph $\Gamma$ of $f(x) = 1/(x (1 - x))$, a closed subset of the plane. The points $x_n = 2^{-n}$ come close together on the axis, but their points on $\Gamma$ climb away from one another. So $(x_n)$ is not a Cauchy sequence for the metric of $\Gamma$.
:::

::: definition def:cplt-completely-metrizable (Completely metrizable space)
A topological space $X$ is **completely metrizable** when it has a compatible metric that is complete.
:::

::: lean def:cplt-completely-metrizable
:::

A space homeomorphic to a completely metrizable space is completely metrizable, so this is a topological property. Each complete metric space is completely metrizable, and so is $(0, 1)$. A closed subspace of a completely metrizable space is completely metrizable, by @thm:cmpl-closed-subspace. The space $\mathbb{Q}$ is metrizable and not completely metrizable (@prop:cplt-rationals).

The Baire property is topological. A set is open and dense in $X$ independently of the choice of compatible metric. So @thm:baire-category gives the following.

::: corollary cor:cplt-baire (Completely metrizable spaces are Baire spaces)
In a completely metrizable space each countable intersection of dense open sets is dense.
:::

::: lean cor:cplt-baire
:::

::: check chk:cplt-recall
1. Is the metric $|x - y|$ on $(0, \infty)$ complete? Is the space completely metrizable?
2. A metric space has a compatible metric that is not complete. Can it still be completely metrizable?
3. Why is the graph $\Gamma$ closed, and why is the graph of $1/x$ on $(0, 1)$ not enough to make $(0, 1)$ complete at both ends?
:::
