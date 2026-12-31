---
title: Summary
---

- A normal space $X$ has $\dim X \le n$ when each finite open cover has a finite open refinement of order at most $n$, that is, with no point in $n + 2$ members (@def:covd-order, @def:covd-dim).
- In a space with $\dim X \le n$, finite open covers have open and closed shrinkings of order at most $n$, and a closed subspace has dimension at most $\dim X$ (@lem:covd-shrink-order, @prop:covd-closed).
- A normal space that is a countable union of closed sets of dimension at most $n$ has dimension at most $n$, and the same holds for a locally finite closed cover (@thm:covd-countable-sum, @cor:covd-locfin-sum).
- For a normal space, $\dim \beta X = \dim X$ (@prop:covd-beta).
- A normal space has $\dim X \le n$ exactly when $n + 1$ pairs of disjoint closed sets always have partitions with empty intersection, and exactly when each map from a closed subspace to $S^n$ extends (@thm:covd-partitions, @thm:covd-spheres).
- In a paracompact Hausdorff space with $\dim X \le n$, each open cover, finite or not, has a locally finite open refinement of order at most $n$ (@thm:covd-dowker).
- For compact Hausdorff spaces, $\dim (X \times Y) \le \dim X + \dim Y$, so $\dim [0, 1]^m \le m$ (@prop:covd-product, @cor:covd-cube). The chapter on Euclidean spaces proves equality.
- A compactum has $\dim X \le n$ exactly when it has an ε-map into a polyhedron of dimension at most $n$ for each $\varepsilon > 0$ (@thm:covd-epsilon-maps).

## Symbols

| Symbol | Meaning | Section |
|---|---|---|
| $\operatorname{ord}(\mathcal{A})$ | the order of a family: the largest $n$ such that $n + 1$ members meet | @sec:covd-definition |
| $\dim X$ | the covering dimension of a normal space $X$ | @sec:covd-definition |
| $\operatorname{Fr} V$ | the boundary $\overline{V} \setminus V$ of an open set $V$ | @sec:covd-partitions |
| $S^n$ | the sphere $\{ y \in I^{n+1} : \lVert y \rVert_\infty = 1 \}$, the boundary of the cube | @sec:covd-partitions |
| $\rho_c$ | the radial map from $\mathbb{R}^{n+1} \setminus \{ c \}$ onto $S^n$ | @sec:covd-partitions |
| $\operatorname{diam} f^{-1}(y)$ | the diameter of a fibre, less than $\varepsilon$ for an ε-map | @sec:covd-epsilon-maps |
