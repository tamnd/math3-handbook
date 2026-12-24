---
title: Summary
---

- Completeness depends on the metric: $(0, 1)$ and $\mathbb{R}$ are homeomorphic, and only $\mathbb{R}$ is complete (@prop:cplt-not-topological). A space is completely metrizable when some compatible metric is complete (@def:cplt-completely-metrizable), and then it is a Baire space (@cor:cplt-baire).
- An open subset of a complete metric space is completely metrizable by the metric $d(x, y) + |1/d(x, F) - 1/d(y, F)|$ (@thm:cplt-open-subset). The completely metrizable subspaces of a completely metrizable space are its $G_\delta$ sets (@thm:cplt-alexandrov, @thm:cplt-gdelta-converse). So the irrationals are completely metrizable and $\mathbb{Q}$ is not (@thm:cplt-irrationals, @prop:cplt-rationals).
- A Polish space is a separable completely metrizable space (@def:cplt-polish). The space $\mathcal{N} = \mathbb{N}^{\mathbb{N}}$ has the cylinders $N_s$ as a basis of open and closed sets (@def:cplt-baire-sequence-space). Continued fractions make it homeomorphic to the irrationals (@thm:cplt-nn-irrationals), and it maps continuously onto each nonempty Polish space (@thm:cplt-polish-image).
- A locally compact Hausdorff space is a Baire space (@thm:cplt-baire-lch), by nested compact closures (@lem:cplt-lch-closures). So a nonempty countable locally compact Hausdorff space has an isolated point (@prop:cplt-countable-lch).
- A uniform structure is a filter of entourages around the diagonal, closed under inverses and with halves under composition (@def:cplt-uniform-space, @def:cplt-entourage). Metrics and topological groups give uniform structures (@prop:cplt-metric-uniform, @prop:cplt-group-uniform). A Cauchy filter has small sets for each entourage, and for a metric space completeness by Cauchy filters is completeness by Cauchy sequences (@def:cplt-cauchy-filter, @prop:cplt-metric-complete).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{N}$ | the Baire space of sequences, the product of countably many copies of the discrete space $\mathbb{N}$ | @sec:cplt-polish |
| $U[x]$ | the set of the points $y$ with $(x, y)$ in the entourage $U$ | @sec:cplt-uniform |
