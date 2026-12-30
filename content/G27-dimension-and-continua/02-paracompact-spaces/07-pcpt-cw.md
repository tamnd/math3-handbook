---
title: Metric spaces, manifolds and CW complexes
---

Three large classes of spaces are paracompact and Hausdorff. For each, we name the result that proves it.

1. Metric spaces. Each metrizable space is paracompact, by Stone's theorem (@thm:metz-stone). Section 2.3 showed how Michael's theorem shortens that proof.
2. Manifolds. A topological manifold in the sense of G1 is Hausdorff and second countable (@def:ury-manifold). It is Lindelöf, since a countable base gives countable subcovers. It is regular. Let $x \in U$ with $U$ open, and let $(V, h)$ be a chart at $x$ (@def:ury-manifold). Choose $r > 0$ such that the closed ball $D = \overline{B}(h(x), r)$ lies in $h(U \cap V)$, and put $K = h^{-1}(D)$ and $W = h^{-1}(B(h(x), r))$. Then $W$ is open in $X$ and contains $x$. The set $K$ is compact, so it is closed in the Hausdorff space $X$ (@thm:tcpt-compact-closed), and $\overline{W} \subseteq K \subseteq U$. A Hausdorff space is $T_1$, so $X$ is regular by @prop:sax-regular-nbhd. By Section 2.3, a Lindelöf regular space is paracompact.
3. CW complexes. Each CW complex (@def:cw-complex) is paracompact and Hausdorff [@hatcher2017, Proposition 1.20]. Hatcher builds a partition of unity cell by cell, and his word "paracompact" includes the Hausdorff condition.

The second countable condition matters. The long line of G1 (@prop:metz-long-line) is Hausdorff, and each point other than its first point $(0, 0)$ has a neighbourhood homeomorphic to an open interval. @prop:pcpt-omega-one shows that it is not paracompact, and @exr:pcpt-long-line shows more: it has no injective continuous map into a metric space.

The nerve spaces of Section 2.6 are paracompact. The space $|N(\mathcal{U})|_m$ is a metric space, so item 1 applies. The space $|N(\mathcal{U})|_w$ is a CW complex whose cells are the open simplices, so by item 3 it is paracompact and Hausdorff.

::: check chk:pcpt-cw
1. Why is a second countable space Lindelöf?
2. Is the open set $(0, 1)^2 \setminus \{ (\tfrac12, \tfrac12) \}$ of the plane paracompact?
:::
