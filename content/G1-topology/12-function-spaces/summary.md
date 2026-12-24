---
title: Summary
---

- The topology of pointwise convergence on $Y^X$ is the product topology, and a net converges in it exactly when it converges at each point (@def:fsp-pointwise, @prop:fsp-pointwise-product). Pointwise limits of continuous maps need not be continuous, and $C([0, 1], \mathbb{R})$ is dense in $\mathbb{R}^{[0, 1]}$.
- For a metric target, the uniform metric and the topology of compact convergence measure maps on all of $X$ and on each compact set (@def:fsp-compact-convergence). The pointwise topology is the coarsest of the three and the uniform one the finest (@prop:fsp-comparison).
- The compact-open topology on $C(X, Y)$ has the sets $V(K, U)$ as a subbasis (@def:fsp-compact-open). For a metric target it is the topology of compact convergence (@thm:fsp-compact-open-metric), and it is Hausdorff when $Y$ is (@prop:fsp-hausdorff).
- For a locally compact Hausdorff $X$, evaluation $C(X, Y) \times X \to Y$ is continuous (@def:fsp-evaluation, @thm:fsp-evaluation). A continuous map $f$ of two variables gives a continuous map $\hat{f}$ into a space of maps, and the converse holds when the second factor is locally compact Hausdorff (@thm:fsp-exponential-law).
- A homotopy deforms one map into another (@def:fsp-homotopy). For a locally compact Hausdorff $X$ two maps are homotopic exactly when a path in $C(X, Y)$ joins them (@prop:fsp-homotopy-paths).
- On an equicontinuous family the pointwise and compact-open topologies agree (@lem:fsp-equicontinuous-topologies). For a locally compact Hausdorff $X$, a family in $C(X, \mathbb{R}^n)$ has a compact closure exactly when it is equicontinuous and pointwise bounded (@thm:fsp-ascoli).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $C(X, Y)$ | the space of the continuous maps from $X$ to $Y$, with the compact-open topology | @sec:fsp-compact-open |
| $V(K, U)$ | the set of the continuous maps $f$ with $f(K)$ in $U$, a subbasic set of the compact-open topology | @sec:fsp-compact-open |
| $B_K(f, \varepsilon)$ | the maps $g$ with sup over $K$ of $d(f, g)$ less than $\varepsilon$, a basic set of the topology of compact convergence | @sec:fsp-uniform |
| $\operatorname{ev}$ | the evaluation map, $\operatorname{ev}(f, x) = f(x)$ | @sec:fsp-evaluation |
| $\hat{f}$ | the map of the exponential law that sends $x$ to the map $y \mapsto f(x, y)$ | @sec:fsp-evaluation |
