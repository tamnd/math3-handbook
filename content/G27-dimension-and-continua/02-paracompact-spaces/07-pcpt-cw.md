---
title: Metric spaces, manifolds and CW complexes
---

Three large classes of spaces are paracompact and Hausdorff. For each, we name the result that proves it.

1. Metric spaces. Each metrizable space is paracompact, by Stone's theorem (@thm:metz-stone). Section 2.3 showed how Michael's theorem shortens that proof.
2. Manifolds. A topological manifold in the sense of G1 is Hausdorff and second countable (@def:ury-manifold). It is Lindelöf, since a countable base gives countable subcovers. Each point has a neighbourhood homeomorphic to an open ball, so the manifold is locally compact and Hausdorff, and therefore regular. By Section 2.3, a Lindelöf regular space is paracompact.
3. CW complexes. Each CW complex (@def:cw-complex) is paracompact and Hausdorff [@hatcher2017, Proposition 1.20]. Hatcher builds a partition of unity cell by cell, and his word "paracompact" includes the Hausdorff condition.

The second countable condition matters. The long line of G1 (@prop:metz-long-line) is Hausdorff, and each point has a neighbourhood homeomorphic to an open interval. @prop:pcpt-omega-one shows that it is not paracompact, and @exr:pcpt-long-line shows more: it has no injective continuous map into a metric space.

By item 3, the space $|N(\mathcal{U})|_w$ of Section 2.6 is paracompact.

::: check chk:pcpt-cw
1. Why is a second countable space Lindelöf?
2. Is the open set $(0, 1)^2 \setminus \{ (\tfrac12, \tfrac12) \}$ of the plane paracompact?
:::
