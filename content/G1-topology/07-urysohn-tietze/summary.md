---
title: Summary
---

- In a metric space the sets $\{ g < r \}$ of the function $d(x, A)/(d(x, A) + d(x, B))$ are nested open sets. Any family of open sets with $\overline{U_r} \subseteq U_s$ for $r < s$, indexed by a dense set of $[0, 1]$, defines a continuous function (@lem:ury-family).
- The Urysohn lemma: two disjoint closed sets of a normal space have a continuous function $X \to [0, 1]$ that is $0$ on one and $1$ on the other (@thm:ury-urysohn). The proof chooses open sets for the dyadic rationals with normality. A $T_1$ space with such functions is normal (@prop:ury-converse).
- On a grid of pixels the dyadic construction runs as a program, up to a depth fixed by the gap between the sets (@alg:ury-dyadic).
- The Tietze theorem: a continuous function from a closed set of a normal space to $[-1, 1]$ extends to the space, with the same bounds (@thm:ury-tietze). The proof sums Urysohn functions with bounds that shrink by $\tfrac23$. Functions into $\mathbb{R}$ and into $(-1, 1)$ also extend (@thm:ury-tietze-unbounded).
- The support of a function is the closure of the set where it is not $0$ (@def:ury-support). A finite open cover of a normal space can be shrunk (@lem:ury-shrinking), and it has a partition of unity dominated by it (@def:ury-partition-of-unity, @thm:ury-partition).
- A topological manifold is a Hausdorff second countable space with charts onto open sets of $\mathbb{R}^n$ (@def:ury-manifold). A compact manifold embeds in some $\mathbb{R}^N$ (@thm:ury-manifold-embedding).
- A completely regular space separates points from closed sets by functions (@def:ury-completely-regular). Normal implies completely regular, which implies regular, and complete regularity passes to subspaces and products (@prop:ury-hierarchy). The completely regular spaces are the subspaces of cubes $[0, 1]^J$ (@thm:ury-cube-embedding).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{supp} f$ | the support of a function $f$ | @sec:ury-partitions |
