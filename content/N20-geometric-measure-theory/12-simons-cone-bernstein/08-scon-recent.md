---
title: Newer results
---

This section states results without proof. For each we name the state of publication on December 24, 2026. A result in a preprint is a claim that has not been refereed, and nothing in this book depends on it.

## Stable hypersurfaces that are complete

The theorem of Bernstein speaks of graphs, and graphs are stable (@exr:scon-graphs-stable). Can we replace "graph" by "stable"? Let $M$ be a complete, connected minimal hypersurface of $\mathbb{R}^n$ with a unit normal field, not necessarily embedded. *Complete* means that every geodesic of $M$ can be continued for all times. Suppose that $M$ satisfies the stability inequality @eq:scon-stability. Must $M$ be a hyperplane?

- For $n = 3$ the answer is yes. Do Carmo and Peng and, independently, Fischer-Colbrie and Schoen proved it [@docarmopeng1979; @fischercolbrieschoen1980].
- For $n = 4$ it is yes by Chodosh and Li [@chodoshli2024]. They gave a second proof [@chodoshli2023], and Catino, Mastrolia and Roncoroni gave one with a conformal change of the metric [@catinomastroliaroncoroni2024].
- For $n = 5$ it is yes by Chodosh, Li, Minter and Stryker, published in 2026 [@chodoshlimintstryker2026].
- For $n = 6$ a preprint of Mazet of May 2024 claims the answer yes [@mazet2024]. We found no journal reference for it.
- For $n = 7$ a preprint of Hong, Li and Wang of September 2026, with a fourth version of December 24, 2026, claims the answer yes [@hongliwang2026].
- For $n \ge 8$ the answer is no. The solution of @rem:scon-nonaffine gives a counterexample for $n = 9$, and the smooth surfaces of @fig:scon-foliation give one for $n = 8$. They are boundaries of perimeter minimizers [@bombieri1969; @hardtsimon1985], so they are stable. Products with lines give one for each larger $n$.

The difficulty is the area. If the part of $M$ in a ball of radius $R$ has an area of at most $C R^{n-1}$ for all $R$, then curvature estimates of Schoen, Simon and Yau give the answer for $n \le 6$ [@schoensimonyau1975]. @exr:scon-ssy treats a simple case. A minimizer has such a bound for the area by comparison with the ball. A complete stable hypersurface comes without one.

## Singular points and small changes

For $n = 8$ singular points of minimizers exist, but they are rare. Hardt and Simon showed for minimizers in $\mathbb{R}^8$ that a small change of the boundary data removes the singular points [@hardtsimon1985]. Smale proved the corresponding result for homology classes in manifolds of dimension $8$, with a small change of the metric [@smale1993]. Chodosh, Mantoulidis and Schulze extended both to the dimensions $9$ and $10$, published in 2026 [@chodoshmantoulidisschulze2026]. A preprint of these authors with Wang of June 2025 claims the dimension $11$ [@chodoshmantoulidisschulzewang2025]. As of December 2026, it is open, as far as we know, whether small changes can remove the singular points in every dimension.

## The shape of the singular set

@thm:scon-regularity bounds the dimension of $\operatorname{sing} E$ by $n - 8$. Simon proved in 1993 that singular sets of minimal submanifolds in certain classes are rectifiable [@simon1993]. Naber and Valtorta showed that for a minimizing hypersurface the singular set is $(n-8)$-rectifiable, with a bound for its measure $\mathcal{H}^{n-8}$ [@nabervaltorta2020]. The notion of a rectifiable set is that of Chapter 4.

A tangent cone at an isolated singular point can still have a line of singular points. Székelyhidi constructed minimal hypersurfaces with an isolated singular point whose tangent cone is a product $C \times \mathbb{R}$ with a singular cone $C$ [@szekelyhidi2026]. So the tangent cone does not show the shape of the singular set.

::: check chk:scon-recent
1. Why does the cone over $S^3 \times S^3$ not count as a counterexample for complete hypersurfaces?
2. Give a complete stable minimal hypersurface in $\mathbb{R}^{10}$ that is not a hyperplane, if one in $\mathbb{R}^8$ is known.
3. Which of the results in this section are preprints?
:::
