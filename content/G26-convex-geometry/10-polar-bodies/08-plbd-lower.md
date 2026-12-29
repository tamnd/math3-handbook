---
title: Lower bounds
---

The cases of @sec:plbd-mahler and @sec:plbd-cases use symmetry or a special form of the body. In general dimension only weaker bounds are proved. The results of this section are stated and not proved here.

::: theorem thm:plbd-bourgain-milman (Bourgain and Milman, after Kuperberg) {lean="none: Mathlib has no volume product"}
For each convex body $K = -K$ in $\mathbb{R}^n$ with interior points,
$$ \operatorname{vol}(K) \operatorname{vol}(K^\circ) \ge \frac{2^n}{\binom{2n}{n}} \, \kappa_n^2 > 2^{-n} \kappa_n^2 . $$
:::

This is not proved here. Bourgain and Milman [@bourgainmilman1987] proved a bound $c^n \kappa_n^2$ with a constant $c > 0$ that does not depend on $n$. The constant of the theorem is Corollary 1.6 of Kuperberg [@kuperberg2008], on page 2 of the open copy arXiv math/0610904v3. The last inequality holds since $\binom{2n}{n} < 4^n$. For $n = 2$ the bound is $\frac46 \pi^2 = 6.58$, below the true value $8$.

::: theorem thm:plbd-dimension-three (The symmetric conjecture in space) {lean="none: Mathlib has no volume product"}
For each convex body $K = -K$ in $\mathbb{R}^3$ with interior points, $\operatorname{vol}(K) \operatorname{vol}(K^\circ) \ge 32/3$, with equality if and only if $K$ or $K^\circ$ is a parallelepiped.
:::

This is not proved here. It is Theorem 1.1 of Iriyeh and Shibata [@iriyehshibata2020], in the open copy arXiv 1706.01749v3. A shorter proof is Theorem 1 of Fradelizi, Hubard, Meyer, Roldán-Pensado and Zvavitch [@fradelizi2022], in arXiv 1904.10765v4. Both use three planes through $0$ that cut $K$ into eight parts of equal volume (Theorem 2 of the second paper, which says that it is formula (15) of the first).

The survey of Fradelizi, Meyer and Zvavitch [@fradelizimeyerzvavitch2023] collects these results in its Section 4. Its formula (19) with $c = \pi e/2$ gives $\mathcal{P}(K)^{1/n} \ge \pi e/(2n)$ for all convex bodies with interior points.

A preprint of 22 September 2026 [@openai2026mahlersym] claims the symmetric conjecture in all dimensions, with equality exactly for the linear images of Hanner polytopes. A second preprint of the same day [@openai2026mahlergen] claims the conjecture for all convex bodies, with equality exactly for simplices, and a third [@openai2026cd] gives a route through symplectic geometry. These preprints are not refereed, and in this book the two statements stay conjectures.

::: check chk:plbd-lower

1. Compute the bound of @thm:plbd-bourgain-milman for $n = 3$ and compare it with $32/3$.
2. Which bodies in $\mathbb{R}^3$ reach the bound of @thm:plbd-dimension-three? Give two that are not images of each other under a linear map.
:::
