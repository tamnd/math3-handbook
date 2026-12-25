---
title: The Nagata-Smirnov theorem
---

Urysohn's theorem asks for a countable basis. A metric space has a basis that can be uncountable but is still countable in a weaker sense: it is a countable union of locally finite families.

::: definition def:metz-sigma-locally-finite ($\sigma$-locally finite family)
A family of subsets of a space is **σ-locally finite** when it is the union of countably many locally finite families.
:::

::: lean def:metz-sigma-locally-finite
:::

A countable family $\{ A_1, A_2, \dots \}$ is σ-locally finite, since each one-set family $\{ A_n \}$ is locally finite. So a second countable space has a σ-locally finite basis.

::: proposition prop:metz-metric-basis (Bases of metric spaces)
A metrizable space has a σ-locally finite basis.
:::

::: proof
Fix a compatible metric. For each $n \ge 1$ the balls of radius $1/n$ cover $X$, and by @thm:metz-stone this cover has a locally finite open refinement $\mathcal{B}_n$. Let $\mathcal{B}$ be the union of the families $\mathcal{B}_n$. Let $W$ be open and $x \in W$, and choose $n$ with $B(x, 2/n) \subseteq W$. Some $V \in \mathcal{B}_n$ contains $x$, and $V \subseteq B(y, 1/n)$ for some $y$. Each point of $V$ has distance less than $2/n$ from $x$, so $x \in V \subseteq W$. So $\mathcal{B}$ is a basis.
:::

## The theorem

::: theorem thm:metz-nagata-smirnov (Nagata-Smirnov metrization theorem)
A space is metrizable exactly when it is regular and has a σ-locally finite basis.
:::

One direction is @prop:metz-metric-basis, with regularity from @prop:metz-necessary. For the other, let $X$ be regular with a basis $\mathcal{B} = \bigcup_n \mathcal{B}_n$, each $\mathcal{B}_n$ locally finite. The proof follows the proof of @thm:metz-urysohn, in three steps.

1. Each open set of $X$ is a countable union of closed sets, and $X$ is normal. The proof is that of @thm:sax-lindelof-normal, with unions of locally finite families of closed sets in place of countable unions; @lem:metz-closure-union keeps these unions closed.
2. For each $B \in \mathcal{B}_n$ there is a continuous $f_B \colon X \to [0, 1/n]$ that is positive exactly on $B$.
3. Let $J = \mathcal{B}$, and map $X$ to $[0, 1]^J$ by $F(x) = (f_B(x))_{B \in J}$. Give $[0, 1]^J$ the metric $\rho(s, t) = \sup_{B \in J} |s_B - t_B|$. Local finiteness and the bound $1/n$ make $F$ continuous for $\rho$, and the argument of @lem:metz-embedding makes it an embedding.

The metric $\rho$ gives $[0, 1]^J$ a topology finer than the product topology. For countable $J$ the product topology is metrizable and step 3 can use it, but for uncountable $J$ it is not, by @prop:metz-uncountable-product. Munkres, Section 40, gives the details.

## Bing's theorem and Smirnov's theorem

A family is *discrete* when each point has a neighbourhood that meets at most one set of the family. Rudin's proof of @thm:metz-stone gives families $\{ V_{\alpha, n} \}_\alpha$ with sets more than $2^{-n}$ apart. Such a family is discrete, and with the proof of @prop:metz-metric-basis this gives a σ-discrete basis. Bing proved the converse in 1951.

::: theorem thm:metz-bing (Bing's metrization theorem)
A space is metrizable exactly when it is regular and has a basis that is a countable union of discrete families.
:::

A discrete family is locally finite, so Bing's condition is stronger than that of Nagata and Smirnov, and the two theorems give the same class of spaces. The third theorem builds a metric from local metrics.

::: definition def:metz-locally-metrizable (Locally metrizable space)
A space is *locally metrizable* when each point has an open neighbourhood that is metrizable as a subspace.
:::

::: lean def:metz-locally-metrizable
:::

::: theorem thm:metz-smirnov (Smirnov's metrization theorem) {lean="none: this library has only one direction, that a metrizable space has these properties, not the converse"}
A paracompact Hausdorff space is metrizable exactly when it is locally metrizable.
:::

::: proof
A metrizable space is locally metrizable. For the converse, let $X$ be paracompact Hausdorff and locally metrizable. The metrizable open sets cover $X$. Let $\mathcal{C}$ be a locally finite open refinement; each $C \in \mathcal{C}$ lies in a metrizable open set, so it is metrizable, with a metric $d_C$. For $m \ge 1$ let $\mathcal{A}_m$ be the cover of $X$ by all the balls $B_C(y, 1/m)$ with $C \in \mathcal{C}$ and $y \in C$. These balls are open in $C$, so they are open in $X$. Let $\mathcal{D}_m$ be a locally finite open refinement of $\mathcal{A}_m$, and $\mathcal{D}$ the union of the families $\mathcal{D}_m$. Then $\mathcal{D}$ is σ-locally finite.

It is a basis. Let $W$ be open and $x \in W$. Only finitely many sets $C_1, \dots, C_k$ of $\mathcal{C}$ contain $x$. For each $l$, the set $W \cap C_l$ is open in $C_l$, so there is $\varepsilon_l > 0$ with $B_{C_l}(x, \varepsilon_l) \subseteq W$. Choose $m$ with $2/m < \varepsilon_l$ for all $l$. Some $D \in \mathcal{D}_m$ contains $x$, and $D \subseteq B_C(y, 1/m)$ for some $C$ and $y$. Then $x \in C$, so $C = C_l$ for some $l$, and $D \subseteq B_{C_l}(x, 2/m) \subseteq W$. By @thm:metz-paracompact-normal the space $X$ is normal, so regular, and @thm:metz-nagata-smirnov shows that it is metrizable.
:::

@fig:metz-theorems collects the four metrization theorems of this chapter.

::: figure fig:metz-theorems {fig=g1-metz-theorems width=0.95}
Four routes to a metric. Urysohn needs a countable basis, Nagata and Smirnov a σ-locally finite basis, and Bing a σ-discrete basis, each with regularity. Smirnov's local theorem needs paracompactness and local metrics. The last three conditions also hold for each metrizable space.
:::

## The long line

The paracompactness in @thm:metz-smirnov is necessary. Let $L = [0, \omega_1) \times [0, 1)$ with the lexicographic order: $(\alpha, s) < (\beta, t)$ when $\alpha < \beta$, or $\alpha = \beta$ and $s < t$. With its order topology, $L$ is the long line. It is a copy of $[0, 1)$ for each countable ordinal, laid end to end (@fig:metz-long-line).

::: figure fig:metz-long-line {fig=g1-metz-long-line width=1.0}
The long line: one copy of $[0, 1)$ for each countable ordinal, in order. Each point lies below some $(\alpha + 1, 0)$, and the points below $(\alpha + 1, 0)$ form a copy of $[0, 1)$. The points $(\alpha, 0)$ form a closed copy of $[0, \omega_1)$, and they have no upper bound in $L$.
:::

::: proposition prop:metz-long-line (The long line)
The long line $L$ is Hausdorff and locally metrizable. It is not metrizable, and so it is not paracompact.
:::

::: proof
Let $p < q$ in $L$. If some $r$ lies between them, the rays below $r$ and above $r$ separate $p$ and $q$; if not, the rays below $q$ and above $p$ do. So $L$ is Hausdorff. Each point lies in the open set of points below some $(\alpha + 1, 0)$, and @exr:metz-long-line shows that this set is homeomorphic to $[0, 1)$. So $L$ is locally metrizable.

The set $S$ of the points $(\alpha, 0)$ is closed: its complement is the union of the open intervals between $(\alpha, 0)$ and $(\alpha + 1, 0)$. With the subspace topology, $S$ is homeomorphic to $[0, \omega_1)$, by the map $(\alpha, 0) \mapsto \alpha$. The space $[0, \omega_1)$ is not metrizable (Section 1), so $S$ is not, and neither is $L$. By @thm:metz-smirnov, $L$ is not paracompact.
:::

The same argument shows that $[0, \omega_1)$ is not paracompact. Each interval $[0, \alpha]$ with $\alpha$ countable is open, compact and Hausdorff. It is countable and first countable (@exr:sax-well-ordered-1c), so the neighbourhood bases of its points together form a countable basis, and it is metrizable by @exr:metz-compact. So $[0, \omega_1)$ is locally metrizable and not metrizable. The long line is the standard example of a space that looks like an interval of $\mathbb{R}$ near each point and still is not metrizable. The second countability in the definition of a manifold (@def:ury-manifold) excludes it.

::: check chk:metz-nagata-smirnov
1. Is the family of all singletons of $\mathbb{R}$ discrete? Is it σ-locally finite in $\mathbb{R}$?
2. Give a σ-locally finite basis of an uncountable discrete space.
3. Which condition of @thm:metz-smirnov fails for the line with two origins?
:::
