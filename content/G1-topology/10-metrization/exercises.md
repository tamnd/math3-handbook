---
title: Exercises
---

::: exercise exr:metz-which {level=1}
Which of these spaces are metrizable? Give a compatible metric or a property of @prop:metz-necessary that fails.

1. $\mathbb{R}$ with the cofinite topology.
2. An uncountable set with the discrete topology.
3. The subspace $\{ 0 \} \cup \{ 1/n : n \ge 1 \}$ of $\mathbb{R}$.
4. The space $[0, \omega_1]$ of ordinals.
5. The Cantor cube $\{ 0, 1 \}^{\mathbb{N}}$.
:::

::: exercise exr:metz-intervals {level=1}
Which of these families are locally finite?

1. The intervals $[n, n + 1]$ with $n \in \mathbb{Z}$, in $\mathbb{R}$.
2. The intervals $(-n, n)$ with $n \ge 1$, in $\mathbb{R}$.
3. The points $1/n$ with $n \ge 1$, in $\mathbb{R}$ and in $\mathbb{R} \setminus \{ 0 \}$.
:::

::: exercise exr:metz-cantor-metric {level=1}
On $\{ 0, 1 \}^{\mathbb{N}}$ let $D(x, y) = \sum_{n \ge 0} 2^{-n} |x_n - y_n|$. Show that $D(x, y) \le 2^{-k}$ when $x$ and $y$ agree at the coordinates $0, \dots, k + 1$, and that $x$ and $y$ agree at the coordinates $0, \dots, k$ when $D(x, y) < 2^{-k}$. Describe the ball $B_D(x, 2^{-k})$ between two basic open sets.
:::

::: exercise exr:metz-compact {level=2}
Show that a compact Hausdorff space is metrizable exactly when it is second countable.
:::

::: exercise exr:metz-manifold {level=2}
Show that each topological manifold (@def:ury-manifold) is metrizable. (Show first that it is regular, with closed balls in charts.)
:::

::: exercise exr:metz-two-origins {level=2}
The line with two origins is the quotient of $\mathbb{R} \times \{ 0, 1 \}$ that glues $(x, 0)$ to $(x, 1)$ for each $x \ne 0$. Show that it is second countable and locally metrizable, and that it is not metrizable. Which condition of @thm:metz-urysohn fails?
:::

::: exercise exr:metz-sup-metric {level=2}
Let $(X_n, d_n)$ be metric spaces for $n \ge 0$. Show that
$$ D'(x, y) = \sup_{n \ge 0} \frac{\min(d_n(x_n, y_n), 1)}{n + 1} $$
is a metric on $\prod_n X_n$ that is compatible with the product topology.
:::

::: exercise exr:metz-closed-paracompact {level=2}
Show that a closed subspace of a paracompact space is paracompact.
:::

::: exercise exr:metz-lean {level=2 lean=true}
In Lean with Mathlib, state and prove three theorems of this chapter: the Urysohn metrization theorem, Stone's theorem for metric spaces and Dieudonné's theorem. Mathlib's `T3Space` is a regular space in the sense of @def:sax-regular. Print the axioms that the proofs use.
:::

::: lean exr:metz-lean
:::

::: exercise exr:metz-partition {level=3}
Prove @thm:metz-partition. Let $X$ be paracompact Hausdorff and $(U_i)_{i \in I}$ an open cover.

1. Show that there is a locally finite open cover $(V_i)_{i \in I}$ with $\overline{V_i} \subseteq U_i$ for each $i$. (Refine a cover by open sets whose closures lie in sets $U_i$, and collect the sets of the refinement by index.)
2. Apply step 1 twice and the Urysohn lemma, and complete the proof as in @thm:ury-partition.
:::

::: exercise exr:metz-sigma-compact {level=3}
Let $X$ be a locally compact Hausdorff space that is a countable union of compact sets. Show that there are compact sets $K_1 \subseteq K_2 \subseteq \dots$ with union $X$ and $K_n$ inside the interior of $K_{n + 1}$. Use them, as in @ex:metz-real-line, to show that $X$ is paracompact.
:::

::: exercise exr:metz-long-line {level=3}
Let $\alpha$ be a countable ordinal, and let $L_\alpha$ be the set of points of the long line below $(\alpha + 1, 0)$. Show that $L_\alpha$ is open in $L$ and homeomorphic to $[0, 1)$. (Show that $L_\alpha$ is a dense order with a least element, no largest element, a countable dense set and least upper bounds, and compare it with $[0, 1)$ by @thm:dfn-cantor.)
:::

::: exercise exr:metz-urysohn-paper {level=4 source=urysohn1925a}
Read Urysohn's paper on the metrization problem. Find the countable family of functions that his embedding uses, and compare it with the good pairs of @thm:metz-urysohn. Which hypothesis does Urysohn put on the space, and which step of the proof in Section 2 lets a weaker hypothesis do the same work?
:::

::: exercise exr:metz-rudin-paper {level=4 source=rudin1969}
Read M. E. Rudin's note, which gives the proof of @thm:metz-stone in Section 4. Prove from its construction that for each fixed $n$ the family $\{ V_{\alpha, n} \}_\alpha$ is discrete. Deduce that each metrizable space has a basis that is a countable union of discrete families, the easy half of @thm:metz-bing.
:::

::: exercise exr:metz-bing-paper {level=4 source=bing1951}
Bing's paper calls a $T_1$ space collectionwise normal when for each discrete family $(F_s)_{s \in S}$ of closed sets there are disjoint open sets $U_s \supseteq F_s$. Show that each metrizable space is collectionwise normal. (For $x \in F_s$, use the distance from $x$ to the union of the sets $F_t$ with $t \ne s$.) Then show that a collectionwise normal space is normal.
:::
