---
title: Filters
---

A net carries an index set that has nothing to do with the space. A filter keeps only what matters for limits: the family of the sets that the net is eventually in. In this section $X$ is a topological space, and we write filters in script letters, as $\mathcal{F}$ and $\mathcal{G}$.

Recall from F3 (@def:club-filter) that a filter on a set $X$ is a family $\mathcal{F}$ of subsets of $X$ with four properties. They are $X \in \mathcal{F}$, $\emptyset \notin \mathcal{F}$, a superset of a member is a member, and the intersection of two members is a member. Read $A \in \mathcal{F}$ as "$A$ is large". Most filters are too large to list, and a smaller family gives them.

::: definition def:fil-filter-base (Filter base)
A **filter base** on $X$ is a nonempty family $\mathcal{B}$ of nonempty subsets of $X$ such that the intersection of two members of $\mathcal{B}$ contains a member of $\mathcal{B}$. The filter *generated* by $\mathcal{B}$ is the family of the sets $A \subseteq X$ that contain a member of $\mathcal{B}$.
:::

::: lean def:fil-filter-base
:::

The generated family is a filter. It contains $X$, and not $\emptyset$, since the members of $\mathcal{B}$ are not empty. A superset of a set that contains $B$ contains $B$. If $A \supseteq B$ and $A' \supseteq B'$ with $B, B' \in \mathcal{B}$, then $A \cap A'$ contains $B \cap B'$, which contains a member of $\mathcal{B}$. These are filter bases:

- for a sequence $(x_n)$, the tails $T_n = \{ x_m : m \ge n \}$, since $T_n \cap T_m \supseteq T_{\max(n, m)}$;
- on $\mathbb{R}$, the open intervals $(x - \varepsilon, x + \varepsilon)$ with $\varepsilon > 0$;
- on $\mathbb{R}$, the rays $(a, \infty)$, which generate the filter of the sets that contain a ray.

## The neighbourhood filter

::: definition def:fil-neighbourhood-filter (Neighbourhood filter)
The **neighbourhood filter** of a point $x$ is the family $\mathcal{N}(x)$ of the neighbourhoods of $x$.
:::

::: lean def:fil-neighbourhood-filter
:::

It is a filter by properties 1 to 3 of the family $\mathcal{N}(x)$ in @def:tsp-neighbourhood: each neighbourhood holds $x$, so none is empty. The open sets about $x$ form a filter base that generates it. So does a neighbourhood basis at $x$, as the balls $B(x, 1/n)$ in a metric space. @fig:fil-neighbourhood-filter draws a few members.

::: figure fig:fil-neighbourhood-filter {fig=g1-fil-neighbourhood-filter width=0.9}
Members of the neighbourhood filter of a point $x$ of the plane. (a) Three discs about $x$, a filter base. (b) A square about $x$. (c) A disc with a slit that does not reach $x$. (d) The intersection of the sets of (b) and (c). Each set of (b) to (d) contains the dashed disc about $x$, so it is a member of the filter, but it is not a disc.
:::

::: definition def:fil-filter-limit (Limit of a filter)
A filter $\mathcal{F}$ on $X$ **converges** to $x$, written $\mathcal{F} \to x$, when $\mathcal{N}(x) \subseteq \mathcal{F}$. A point $x$ is a *cluster point* of $\mathcal{F}$ when each neighbourhood of $x$ meets each member of $\mathcal{F}$, that is, when $x \in \overline{A}$ for each $A \in \mathcal{F}$.
:::

::: lean def:fil-filter-limit
:::

A filter converges to $x$ when each neighbourhood of $x$ is large. A filter base $\mathcal{B}$ converges to $x$ when its filter does, that is, when each neighbourhood of $x$ contains a member of $\mathcal{B}$. A sequence converges to $x$ exactly when its tails converge to $x$: both say that each neighbourhood contains all the terms from some index on. Three facts follow from the definition.

- $\mathcal{N}(x) \to x$, and it is the smallest filter that converges to $x$.
- If $\mathcal{F} \to x$ and $\mathcal{F} \subseteq \mathcal{G}$, then $\mathcal{G} \to x$. A larger filter is called *finer*.
- If $\mathcal{F} \to x$, then $x$ is a cluster point of $\mathcal{F}$, since a neighbourhood $N$ and a member $A$ are both in $\mathcal{F}$, so $N \cap A \in \mathcal{F}$ is not empty.

::: lemma lem:fil-cluster-finer (Cluster points and finer filters)
A point $x$ is a cluster point of a filter $\mathcal{F}$ exactly when some filter $\mathcal{G} \supseteq \mathcal{F}$ converges to $x$.
:::

::: proof
Let $x$ be a cluster point. The sets $N \cap A$ with $N \in \mathcal{N}(x)$ and $A \in \mathcal{F}$ are not empty, and $(N \cap A) \cap (N' \cap A') = (N \cap N') \cap (A \cap A')$ is again of this form. So they form a filter base. Its filter $\mathcal{G}$ contains each $A = X \cap A$ and each $N = N \cap X$, so $\mathcal{G} \supseteq \mathcal{F}$ and $\mathcal{G} \to x$. Conversely, if $\mathcal{G} \supseteq \mathcal{F}$ converges to $x$, then $x$ is a cluster point of $\mathcal{G}$, and so of the smaller family $\mathcal{F}$.
:::

::: lean lem:fil-cluster-finer
:::

This is @thm:fil-cluster-subnet in the language of filters, with a finer filter for a subnet. The proof is shorter, since it needs no new index set.

A map carries a filter forward. Let $f \colon X \to Y$ and let $\mathcal{F}$ be a filter on $X$. The *image filter* is
$$ f(\mathcal{F}) = \{ B \subseteq Y : f^{-1}(B) \in \mathcal{F} \} . $$ {#eq:fil-image-filter}
It is a filter: $f^{-1}(Y) = X$, $f^{-1}(\emptyset) = \emptyset$, and preimages keep inclusions and intersections. The sets $f(A)$ with $A \in \mathcal{F}$ form a base of $f(\mathcal{F})$, since $f^{-1}(B) \in \mathcal{F}$ gives $f(f^{-1}(B)) \subseteq B$, and $A \subseteq f^{-1}(f(A))$. For a sequence $x \colon \mathbb{N} \to X$, the image of the Fréchet filter of $\mathbb{N}$ (@def:club-frechet) is the filter of the tails.

## Closure, continuity and limits

The three theorems of the last section have filter forms, and the proofs need no choice.

::: theorem thm:fil-closure-filters (Closure, continuity and limits by filters)
1. A point $x$ lies in $\overline{A}$ exactly when some filter that contains $A$ converges to $x$.
2. A map $f \colon X \to Y$ is continuous at $x$ exactly when $f(\mathcal{N}(x)) \to f(x)$, and then $f(\mathcal{F}) \to f(x)$ for each filter $\mathcal{F} \to x$.
3. A space $X$ is a Hausdorff space exactly when each filter on $X$ has at most one limit.
:::

::: proof
1. Let $x \in \overline{A}$. Then each neighbourhood of $x$ meets $A$, so $x$ is a cluster point of the filter $\{ B : B \supseteq A \}$, and @lem:fil-cluster-finer gives a filter $\mathcal{G}$ that contains $A$ and converges to $x$. Conversely, if $A \in \mathcal{F}$ and $\mathcal{F} \to x$, then each neighbourhood $N$ of $x$ is in $\mathcal{F}$, so $N \cap A \ne \emptyset$.

2. The map $f$ is continuous at $x$ when for each $V \in \mathcal{N}(f(x))$ some neighbourhood $U$ of $x$ has $U \subseteq f^{-1}(V)$, that is, when $f^{-1}(V) \in \mathcal{N}(x)$. This says $\mathcal{N}(f(x)) \subseteq f(\mathcal{N}(x))$. If $\mathcal{F} \supseteq \mathcal{N}(x)$, then $f(\mathcal{F}) \supseteq f(\mathcal{N}(x)) \supseteq \mathcal{N}(f(x))$.

3. Let $X$ be a Hausdorff space, and let $\mathcal{F}$ converge to $x$ and to $y \ne x$. Disjoint open sets $U \ni x$ and $V \ni y$ are in $\mathcal{F}$, and so is $U \cap V = \emptyset$, which is false. Conversely, if no disjoint open sets separate $x \ne y$, then the sets $N \cap M$ with $N \in \mathcal{N}(x)$ and $M \in \mathcal{N}(y)$ are not empty and form a filter base. Its filter contains $\mathcal{N}(x)$ and $\mathcal{N}(y)$, so it converges to both points.
:::

::: lean thm:fil-closure-filters
:::

## Filters in Mathlib

Mathlib states each limit with filters [@mathlib2026]. A filter on a type `X` is a term of `Filter X`. Mathlib drops the condition $\emptyset \notin \mathcal{F}$, so the family of all subsets is a filter too, and the class `Filter.NeBot` asks for a filter without $\emptyset$. Mathlib orders the filters by reverse inclusion: $\mathcal{F} \le \mathcal{G}$ means $\mathcal{G} \subseteq \mathcal{F}$, so a finer filter is a smaller one. The neighbourhood filter is `nhds x`, written `𝓝 x`, and $\mathcal{F} \to x$ is `F ≤ 𝓝 x`. The image filter is `Filter.map f F`.

One definition then covers all limits. `Filter.Tendsto f F G` means `Filter.map f F ≤ G`: the preimage under $f$ of each member of $\mathcal{G}$ is a member of $\mathcal{F}$. A sequence $u$ converges to $x$ when `Tendsto u atTop (𝓝 x)`, where `Filter.atTop` on `ℕ` is the filter of the tails. The same form with `atTop` on any directed set gives the limit of a net. A function $f$ is continuous at $x$ when `Tendsto f (𝓝 x) (𝓝 (f x))`, which is `ContinuousAt f x` and part 2 of @thm:fil-closure-filters. A limit of $f(t)$ as $t \to a$ with $t \ne a$ uses the filter `nhdsWithin a {a}ᶜ` of the sets that contain $N \setminus \{ a \}$ for a neighbourhood $N$ of $a$. With filters, one lemma on `Tendsto` serves sequences, functions at a point, functions at infinity and sums over finite sets.

::: check chk:fil-filters
1. Is the family of the intervals $[x, x + \varepsilon)$ with $\varepsilon > 0$ a filter base on $\mathbb{R}$? Which neighbourhood filter does it generate in the Sorgenfrey line?
2. Let $\mathcal{F}$ be the filter of the subsets of $\mathbb{R}$ that contain a ray $(a, \infty)$. Does it converge in $\mathbb{R}$? Does it have a cluster point?
3. Let $f(x) = x^2$ on $\mathbb{R}$. Find a filter base of $f(\mathcal{N}(0))$.
:::
