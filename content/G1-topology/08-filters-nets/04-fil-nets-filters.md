---
title: Nets and filters are one theory
---

The last two sections proved the same theorems twice. This section shows why: each net gives a filter, each filter gives a net, and the two have the same limits and the same cluster points.

*The filter of a net.* Let $(x_d)_{d \in D}$ be a net in $X$. Its *tails* are the sets $T_d = \{ x_e : e \ge d \}$. They are not empty, and if $f$ is an upper bound of $d$ and $d'$, then $T_d \cap T_{d'} \supseteq T_f$. So the tails form a filter base, and its filter is the *filter of tails* of the net. A set $A$ is in it exactly when $A$ contains a tail, that is, when the net is eventually in $A$. @fig:fil-tails shows the tails of a sequence in the plane.

::: figure fig:fil-tails {fig=g1-fil-tails width=0.85}
The tails of the sequence $x_n = (1/n) (\cos n, \sin n)$, which spirals in to the origin. The tails $T_1$, $T_3$ and $T_6$ are drawn in darker tints from the outside in, each with its convex hull. Each tail contains the next, and each disc about the origin contains a tail; the dashed disc contains $T_6$.
:::

*The net of a filter.* Let $\mathcal{F}$ be a filter on $X$. Let $D_{\mathcal{F}}$ be the set of the pairs $(x, A)$ with $A \in \mathcal{F}$ and $x \in A$, and put $(x, A) \le (y, B)$ when $B \subseteq A$. This relation is reflexive and transitive. Two pairs $(x, A)$ and $(y, B)$ have an upper bound $(z, A \cap B)$, for any $z$ in the set $A \cap B$, which is not empty. So $D_{\mathcal{F}}$ is a directed set. The *net of* $\mathcal{F}$ is the net $x_{(x, A)} = x$ indexed by $D_{\mathcal{F}}$. Its index carries a point and a large set that holds it, and a later index has a smaller large set.

::: theorem thm:fil-nets-filters (Nets and filters) {lean="none: this library has only the filter of a net, not the net of a filter"}
1. A net converges to $x$ exactly when its filter of tails converges to $x$, and $x$ is a cluster point of the net exactly when it is a cluster point of its filter of tails.
2. The filter of tails of the net of a filter $\mathcal{F}$ is $\mathcal{F}$.
3. A filter converges to $x$ exactly when its net converges to $x$, and the two have the same cluster points.
4. The filter of tails of a subnet contains the filter of tails of the net.
:::

::: proof
1. The net converges to $x$ when it is eventually in each $N \in \mathcal{N}(x)$, that is, when each $N$ is in the filter of tails. The net has the cluster point $x$ when each $N$ meets each tail $T_d$. Each member of the filter contains a tail, so this holds exactly when each $N$ meets each member of the filter.

2. The tail of the net of $\mathcal{F}$ at the index $(x, A)$ is the set of the points $y$ with $y \in B \subseteq A$ for some $B \in \mathcal{F}$. With $B = A$, it is $A$. So the tails are exactly the members of $\mathcal{F}$, and they generate $\mathcal{F}$.

3. This follows from parts 1 and 2.

4. This is @exr:fil-nets-filters-proof.
:::

So the two languages say the same things, and each theorem in one has a proof in the other. @fig:fil-correspondence draws the two maps between them. The map from filters to nets and back gives the same filter by part 2. The map from nets to filters and back gives a new net, with new indices, that has the same filter of tails and so the same limits.

::: figure fig:fil-correspondence {fig=g1-fil-correspondence width=0.9}
The two maps between nets and filters. A net goes to its filter of tails, and a filter goes to its net, indexed by the pairs $(x, A)$ with $x \in A \in \mathcal{F}$. Filters to nets and back is the identity. Nets to filters and back gives a net with the same filter of tails.
:::

The table lists the words of the two languages, for a net $(x_d)_{d \in D}$ and its filter of tails $\mathcal{F}$.

| Nets | Filters |
| --- | --- |
| the net is eventually in $A$ | $A \in \mathcal{F}$ |
| the net is frequently in $A$ | $A$ meets each member of $\mathcal{F}$ |
| $x_d \to x$ | $\mathcal{N}(x) \subseteq \mathcal{F}$ |
| $x$ is a cluster point | $x \in \overline{A}$ for each $A \in \mathcal{F}$ |
| a subnet | a finer filter |
| the net $(f(x_d))$ | the image filter $f(\mathcal{F})$ |
| a universal net (@sec:fil-ultrafilters) | an ultrafilter |

Each language has its uses. Nets look like sequences, so a proof from N3 often becomes a proof with nets when $n$ is read as $d$. Filters are subsets of $\mathcal{P}(X)$, so the filters on $X$ form a set, ordered by inclusion, and Zorn's lemma finds maximal ones. The nets in $X$ do not form a set, since their index sets can be as large as we like. Filters also need fewer choices: @thm:fil-closure-nets chose a point in each neighbourhood, and part 1 of @thm:fil-closure-filters chose nothing. For these reasons Bourbaki, and later Mathlib, took filters as the language of limits, while many analysts use nets.

::: check chk:fil-nets-filters
1. What is the filter of tails of the net $(\alpha)_{\alpha < \omega_1}$ in $[0, \omega_1]$? Does it converge?
2. Find the filter of tails of a net that is constant from some index on, with the value $a$.
3. Let $\mathcal{F} = \mathcal{N}(0)$ in $\mathbb{R}$. Give an index of the net of $\mathcal{F}$ after the index $(1, (-2, 2))$.
:::
