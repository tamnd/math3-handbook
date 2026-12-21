---
title: Exercises
---

::: exercise exr:fil-directed-which {level=1}
Which of these are directed sets?

1. $\mathbb{Z}$ with its order.
2. The subsets of $\{ 1, 2, 3 \}$ with at most two elements, ordered by inclusion.
3. The nonempty open sets of $\mathbb{R}$, with $U \le V$ when $V \subseteq U$.
4. $\mathbb{R} \setminus \{ 0 \}$, with $x \le y$ when $|x| \le |y|$.
:::

::: exercise exr:fil-tails {level=1}
Describe the filter of tails of each sequence in $\mathbb{R}$, and say whether it converges.

1. $x_n = 1/n$.
2. $x_n = 5$ for each $n$.
3. $0, 1, 0, 1, \dots$
:::

::: exercise exr:fil-finite-nbhd {level=1}
Let $X = \{ a, b, c \}$ with the topology $\{ \emptyset, \{ a \}, \{ a, b \}, X \}$. Write the neighbourhood filters $\mathcal{N}(a)$, $\mathcal{N}(b)$ and $\mathcal{N}(c)$ as principal filters (@def:club-principal). To which points does the principal ultrafilter at $a$ converge?
:::

::: exercise exr:fil-open-nets {level=2}
Show that a set $U$ of a space $X$ is open exactly when each net that converges to a point of $U$ is eventually in $U$. Use this to prove again that a map that keeps the limits of all nets is continuous.
:::

::: exercise exr:fil-unique-limit {level=2}
Prove that in a Hausdorff space a net has at most one limit. Then let $\mathbb{R}_c$ be the cocountable line and build, as in the proof of @thm:fil-hausdorff-nets, a net that converges to $0$ and to $1$.
:::

::: exercise exr:fil-image-ultra {level=2}
Prove @prop:fil-image-ultrafilter. Show that the image of the principal ultrafilter at $a$ is the principal ultrafilter at $f(a)$.
:::

::: exercise exr:fil-riemann {level=2}
Let $f(x) = x$ on $[0, 1]$, and let $S(P) = \sum_i s_i (t_i - t_{i-1})$ be the Riemann sum of a tagged partition $P$ (@sec:fil-nets).

1. Show that $|S(P) - \tfrac12| \le \tfrac12 \max_i (t_i - t_{i-1})$. (Compare each tag with the midpoint of its interval.)
2. Show that the net $(S(P))$, indexed by the tagged partitions ordered by refinement, converges to $\tfrac12$.
3. Let $g$ be $1$ on the rational numbers and $0$ on the others. Show that the net of Riemann sums of $g$ has no limit.
:::

::: exercise exr:fil-cocountable-net {level=2}
Let $D$ be the family of the countable subsets of $\mathbb{R}$, ordered by inclusion. For each $C \in D$ choose a point $x_C \in [0, 1] \setminus C$. Show that $D$ is a directed set, and that the net $(x_C)_{C \in D}$ converges in the cocountable line $\mathbb{R}_c$ to each point of $\mathbb{R}$.
:::

::: exercise exr:fil-universal-sequence {level=2}
Prove that a universal sequence is constant from some index on. (If the sequence takes no value infinitely often, choose indices $n_1 < n_2 < \dots$ with distinct values, and look at the set of the values $x_{n_1}, x_{n_3}, x_{n_5}, \dots$)
:::

::: exercise exr:fil-lean {level=2 lean=true}
Prove in Lean that a sequence in a Hausdorff space has at most one limit, with `tendsto_nhds_unique`. Then prove that a set $s$ is compact when each ultrafilter $\mathcal{U}$ with $s \in \mathcal{U}$ converges to a point of $s$, with `isCompact_iff_ultrafilter_le_nhds`.
:::

::: lean exr:fil-lean
:::

::: exercise exr:fil-nets-filters-proof {level=3}
1. Prove part 4 of @thm:fil-nets-filters.
2. Let $(x_d)_{d \in D}$ be a net, and let $\mathcal{G}$ be a filter that contains its filter of tails. Let $E$ be the set of the pairs $(d, A)$ with $A \in \mathcal{G}$ and $x_d \in A$, with $(d, A) \le (d', A')$ when $d \le d'$ and $A' \subseteq A$. Show that $E$ is directed, and that $y_{(d, A)} = x_d$ is a subnet whose filter of tails is $\mathcal{G}$.
:::

::: exercise exr:fil-compact-proof {level=3}
Prove that statement 3 of @thm:fil-compact-ultrafilters implies statement 1. (Let $\mathcal{C}$ be a family of closed sets with the finite intersection property. Extend the filter that it generates to an ultrafilter, and use @thm:tcpt-fip.)
:::

::: exercise exr:fil-universal-subnet {level=3}
Use @exr:fil-nets-filters-proof and @thm:club-ultrafilter-exists to show that each net has a universal subnet. Then prove that a space is compact exactly when each universal net in it converges.
:::

::: exercise exr:fil-arens {level=3 source=arens1950}
The Arens space $X$ has the points $\infty$, $a_n$ and $a_{n, m}$ for $n, m \ge 1$. A set $U \subseteq X$ is open when two conditions hold: if $a_n \in U$, then $a_{n, m} \in U$ for all large $m$; and if $\infty \in U$, then $a_n \in U$ for all large $n$.

1. Check that these sets form a topology.
2. Let $A$ be the set of the points $a_{n, m}$. Show that $\infty \in \overline{A}$, and that no sequence of points of $A$ converges to $\infty$.
3. Show that $X$ is a sequential space.
4. Conclude that $X$ is not first countable.
:::

::: exercise exr:fil-product-convergence {level=3}
Let $X = \prod_i X_i$ with the projections $p_i$.

1. Show that a net $(x_d)$ in $X$ converges to $x$ exactly when $p_i(x_d) \to p_i(x)$ for each $i$.
2. Show that a filter $\mathcal{F}$ on $X$ converges to $x$ exactly when $p_i(\mathcal{F}) \to p_i(x)$ for each $i$.
:::

::: exercise exr:fil-moore-smith {level=4 source=moore1922}
Read the first sections of the paper of Moore and Smith [@moore1922]. Write their definition of a directed system and compare it with @def:fil-directed-set. Then prove the Cauchy test for nets of real numbers: a net $(x_d)$ in $\mathbb{R}$ converges exactly when for each $\varepsilon > 0$ there is a $d_0$ with $|x_d - x_e| < \varepsilon$ for all $d, e \ge d_0$.
:::

::: exercise exr:fil-cartan {level=4 source=cartan1937}
Read the two notes of Cartan from 1937 [@cartan1937]. Compare his definition of a filter with @def:club-filter, and his convergence of a filter with @def:fil-filter-limit. Then prove with ultrafilters only that a continuous image of a compact space is compact.
:::
