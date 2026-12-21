---
title: Paracompact spaces
---

A metric space need not have a countable basis, so Urysohn's theorem misses many metric spaces. To go further we need a weaker form of finiteness than compactness. Compactness asks that an open cover have a finite subcover. Paracompactness asks only that each point see finitely many sets of a finer cover.

## Locally finite families

::: definition def:metz-locally-finite (Locally finite family)
A family $(A_i)_{i \in I}$ of subsets of a space $X$ is **locally finite** when each point of $X$ has a neighbourhood that meets $A_i$ for only finitely many $i$.
:::

::: lean def:metz-locally-finite
:::

A finite family is locally finite. In $\mathbb{R}$ the intervals $[n, n + 2]$ with $n \in \mathbb{Z}$ form a locally finite family: the neighbourhood $(x - 1, x + 1)$ of $x$ meets at most four of them. The intervals $[1/(n+1), 1/n]$ with $n \ge 1$ form a locally finite family in $(0, 1]$ but not in $[0, 1]$, since each neighbourhood of $0$ meets infinitely many of them (@fig:metz-locally-finite).

::: figure fig:metz-locally-finite {fig=g1-metz-locally-finite width=1.0}
(a) The intervals $[n, n + 2]$ in $\mathbb{R}$ form a locally finite family: the neighbourhood of $x$ meets only a few of them. (b) The intervals $[1/(n+1), 1/n]$ are not locally finite in $[0, 1]$: each neighbourhood of $0$ meets infinitely many of them.
:::

A union of finitely many closed sets is closed. Local finiteness gives the same for infinite families, and this is its main use.

::: lemma lem:metz-closure-union (Closures of a locally finite family)
Let $(A_i)_{i \in I}$ be locally finite. Then $(\overline{A_i})_{i \in I}$ is locally finite, and
$$ \overline{\bigcup_i A_i} = \bigcup_i \overline{A_i} . $$
In particular, a union of a locally finite family of closed sets is closed.
:::

::: proof
An open set that misses $A_i$ misses $\overline{A_i}$. Each point has an open neighbourhood that meets finitely many sets $A_i$, so it meets finitely many sets $\overline{A_i}$. The inclusion $\supseteq$ holds since each $\overline{A_i}$ lies in the closed set $\overline{\bigcup_i A_i}$. Let $x \notin \bigcup_i \overline{A_i}$. Take an open $W \ni x$ that meets only $A_{i_1}, \dots, A_{i_k}$. Then $W \setminus (\overline{A_{i_1}} \cup \dots \cup \overline{A_{i_k}})$ is an open set that contains $x$ and meets no $A_i$. So $x \notin \overline{\bigcup_i A_i}$.
:::

::: lean lem:metz-closure-union
:::

In $[0, 1]$ the points $1/n$ form a family of closed sets that is not locally finite, and their union is not closed. So the theorem needs the condition.

## Refinements and paracompactness

::: definition def:metz-refinement (Refinement)
Let $\mathcal{U}$ and $\mathcal{V}$ be covers of $X$. Then $\mathcal{V}$ is a *refinement* of $\mathcal{U}$ when each set of $\mathcal{V}$ lies in some set of $\mathcal{U}$. It is an open refinement when its sets are open.
:::

::: lean def:metz-refinement
:::

::: definition def:metz-paracompact (Paracompact space)
A space $X$ is **paracompact** when each open cover of $X$ has a locally finite open refinement.
:::

::: lean def:metz-paracompact
:::

Some books, Engelking among them, put the Hausdorff property into the definition. We keep it out, as Mathlib does, and add it to the theorems that need it. A subcover is a refinement, so a compact space is paracompact. A discrete space is paracompact: the cover by its points refines each cover and is locally finite.

::: example ex:metz-real-line (The real line is paracompact)
Let $\mathcal{U}$ be an open cover of $\mathbb{R}$. For each $n \in \mathbb{Z}$ finitely many sets of $\mathcal{U}$ cover the compact set $[n, n + 1]$. Intersect each of them with $(n - 1, n + 2)$. All these sets for all $n$ form an open refinement of $\mathcal{U}$. A point $x$ has the neighbourhood $(x - 1, x + 1)$, which meets $(n - 1, n + 2)$ for at most five values of $n$, so the refinement is locally finite. @fig:metz-refinement shows a simpler case.
:::

::: figure fig:metz-refinement {fig=g1-metz-refinement width=0.9}
(a) The open cover of $\mathbb{R}$ by the intervals $(-n, n)$ is not locally finite: each point lies in all but finitely many of them. (b) The intervals $(n - 1, n + 1)$ with $n \in \mathbb{Z}$ form a refinement that is locally finite.
:::

## Paracompact Hausdorff spaces are normal

::: theorem thm:metz-paracompact-normal (Dieudonné's theorem)
A paracompact Hausdorff space is normal.
:::

::: proof
First we show that $X$ is regular. Let $C$ be closed and $x \notin C$. For each $y \in C$ the Hausdorff property gives disjoint open sets about $x$ and $y$; call the one about $y$ $U_y$. Then $x \notin \overline{U_y}$. The sets $U_y$ and $X \setminus C$ form an open cover of $X$. Let $\mathcal{V}$ be a locally finite open refinement, and let $\mathcal{V}_C$ be the family of its sets that meet $C$. A set $V \in \mathcal{V}_C$ does not lie in $X \setminus C$, so it lies in some $U_y$, and $x \notin \overline{V}$. The set $W = \bigcup \mathcal{V}_C$ is open and contains $C$. By @lem:metz-closure-union, $\overline{W}$ is the union of the sets $\overline{V}$ with $V \in \mathcal{V}_C$, so $x \notin \overline{W}$. Then $W$ and $X \setminus \overline{W}$ are disjoint open sets about $C$ and $x$. A Hausdorff space is a $T_1$ space, so $X$ is regular.

For normality, repeat the argument with a closed set $D$ disjoint from $C$ in place of $x$. For each $y \in C$, @prop:sax-regular-nbhd gives an open $U_y \ni y$ with $\overline{U_y} \cap D = \emptyset$. The same steps give an open $W \supseteq C$ with $\overline{W} \cap D = \emptyset$.
:::

::: lean thm:metz-paracompact-normal
:::

Chapter 7 built partitions of unity for finite open covers of a normal space. Paracompactness gives them for all open covers. A family $(\varphi_i)_{i \in I}$ of continuous functions $X \to [0, 1]$ is a partition of unity when the supports $\operatorname{supp} \varphi_i$ form a locally finite family and $\sum_i \varphi_i(x) = 1$ for each $x$. Near each point only finitely many terms of the sum are not zero, so the sum is a continuous function. The family is dominated by an open cover $(U_i)_{i \in I}$ when $\operatorname{supp} \varphi_i \subseteq U_i$ for each $i$.

::: theorem thm:metz-partition (Partitions of unity on paracompact spaces)
Let $X$ be a paracompact Hausdorff space, and let $(U_i)_{i \in I}$ be an open cover. Then there is a partition of unity $(\varphi_i)_{i \in I}$ dominated by $(U_i)$.
:::

::: lean thm:metz-partition
:::

The proof follows the proof of @thm:ury-partition, with a shrinking lemma for locally finite covers in place of the finite one; @exr:metz-partition asks for it. In this form partitions of unity glue local objects on a manifold, such as metrics on tangent spaces or local solutions of an equation, into global ones.

## Metric spaces are paracompact

::: theorem thm:metz-stone (Stone's theorem)
Each metrizable space is paracompact.
:::

A. H. Stone proved this in 1948. The short proof below is the proof of M. E. Rudin from 1969.

::: proof
Fix a compatible metric $d$ and an open cover $\mathcal{U}$. By the well-ordering theorem (@thm:cho-well-ordering) we can index the cover as $(U_\alpha)_{\alpha < \kappa}$ by the ordinals below some ordinal $\kappa$. For $n \ge 1$ and $\alpha < \kappa$, call a point $c$ a centre of rank $n$ for $\alpha$ when

1. $\alpha$ is the least index with $c \in U_\alpha$,
2. $c$ lies in no set $V_{\beta, j}$ with $j < n$, and
3. $B(c, 3 \cdot 2^{-n}) \subseteq U_\alpha$,

and let $V_{\alpha, n}$ be the union of the balls $B(c, 2^{-n})$ over these centres. This defines $V_{\alpha, n}$ by induction on $n$. Each $V_{\alpha, n}$ is open, and $V_{\alpha, n} \subseteq U_\alpha$ by condition 3.

The sets $V_{\alpha, n}$ cover $X$. Let $x \in X$, let $\alpha$ be the least index with $x \in U_\alpha$, and choose $n$ with $B(x, 3 \cdot 2^{-n}) \subseteq U_\alpha$. Either $x$ lies in some $V_{\beta, j}$ with $j < n$, or $x$ is a centre of rank $n$ for $\alpha$, and then $x \in V_{\alpha, n}$.

The family is locally finite. Let $x \in X$. Choose $\alpha$ and $n$ with $x \in V_{\alpha, n}$, and $j \ge 1$ with $B(x, 2^{-j}) \subseteq V_{\alpha, n}$. Put $\varepsilon = 2^{-n-j}$. We show that $B(x, \varepsilon)$ meets at most $n + j - 1$ of the sets.

(a) Let $i \ge n + j$. A centre $c$ of rank $i$ is not in $V_{\alpha, n}$, by condition 2, since $n < i$. So $d(x, c) \ge 2^{-j}$. If $B(c, 2^{-i})$ met $B(x, \varepsilon)$, then $d(x, c) < 2^{-i} + \varepsilon \le 2 \varepsilon \le 2^{-j}$, which is false. So $B(x, \varepsilon)$ meets no $V_{\beta, i}$.

(b) Let $i < n + j$, and let $\beta < \gamma$ (@fig:metz-rudin). Let $c$ and $c'$ be centres of rank $i$ for $\beta$ and $\gamma$. By condition 1, $c' \notin U_\beta$, and by condition 3, $B(c, 3 \cdot 2^{-i}) \subseteq U_\beta$. So $d(c, c') \ge 3 \cdot 2^{-i}$, and each point of $B(c, 2^{-i})$ has distance more than $2^{-i}$ from each point of $B(c', 2^{-i})$. Then each point of $V_{\beta, i}$ has distance more than $2^{-i}$ from each point of $V_{\gamma, i}$. Two points of $B(x, \varepsilon)$ have distance less than $2 \varepsilon \le 2^{-i}$. So $B(x, \varepsilon)$ meets $V_{\beta, i}$ for at most one $\beta$.

By (a) and (b), $B(x, \varepsilon)$ meets at most one set for each $i$ from $1$ to $n + j - 1$, and no others.
:::

::: lean thm:metz-stone
:::

::: figure fig:metz-rudin {fig=g1-metz-rudin width=0.85}
Part (b) of Rudin's proof. A centre $c$ for $\beta$ has its large ball $B(c, 3 \cdot 2^{-i})$ inside $U_\beta$, and a centre $c'$ for a later index $\gamma$ lies outside $U_\beta$. So the small balls of radius $2^{-i}$ about $c$ and $c'$ are more than $2^{-i}$ apart.
:::

The proof gives more than local finiteness. For a fixed $n$, the sets $V_{\alpha, n}$ are more than $2^{-n}$ apart from one another. Section 5 uses this.

::: check chk:metz-paracompact
1. Is the family of all intervals $(-1/n, 1/n)$ locally finite in $\mathbb{R}$? In $\mathbb{R} \setminus \{ 0 \}$?
2. Is the cover of $\mathbb{R}^2$ by the open discs of radius $1$ about the points of $\mathbb{Z}^2$ locally finite?
3. In Rudin's proof, why is the ordering of the cover needed?
:::
