---
title: Open covers and compact sets
---

A set is covered by a family of sets when each of its points lies in one of them. The sets in this section are open sets of a metric space $X$, and the families can be infinite. The question is when finitely many of them already do the work.

::: definition def:cpt-open-cover (Open cover)
Let $A$ be a subset of a metric space $X$. A family $\mathcal{U} = (U_i)_{i \in I}$ of open sets of $X$ is an **open cover** of $A$ when $A \subseteq \bigcup_{i \in I} U_i$. A **subcover** of $\mathcal{U}$ is a subfamily $(U_i)_{i \in J}$, with $J \subseteq I$, that is still an open cover of $A$. The subcover is finite when $J$ is finite.
:::

::: lean def:cpt-open-cover
:::

The index set $I$ can be finite, countable or uncountable. The intervals $(x - 1, x + 1)$, one for each $x \in \mathbb{R}$, form an open cover of $\mathbb{R}$ indexed by $\mathbb{R}$. The intervals $(n - 1, n + 1)$ with $n \in \mathbb{Z}$ form a subcover, and it is countable. No finite subfamily covers $\mathbb{R}$, since a finite union of bounded intervals is bounded.

::: definition def:cpt-compact (Compact set)
A subset $K$ of a metric space $X$ is a **compact set**, or is **compact**, when each open cover of $K$ has a finite subcover. The metric space $X$ is compact when it is a compact set of itself.
:::

::: lean def:cpt-compact
:::

The definition asks for a finite subcover of each open cover. To show that $K$ is not compact, one open cover without a finite subcover suffices. To show that $K$ is compact, we must handle all open covers at once.

::: example ex:cpt-first-examples (Compact sets and sets that are not compact)
1. A finite set $K = \{ x_1, \dots, x_n \}$ is compact. Given an open cover, choose for each $k$ one member $U_{i_k}$ that contains $x_k$. Then $U_{i_1}, \dots, U_{i_n}$ cover $K$.
2. The interval $(0, 1]$ is not compact. The sets $U_n = (1/n, 2)$ with $n \ge 1$ cover it, since each $x > 0$ has $x > 1/n$ for large $n$. The sets grow with $n$, so a finite subfamily has the union $U_N$ with $N$ its largest index. This misses the point $1/N$ of $(0, 1]$ (@fig:cpt-no-subcover).
3. The set $\mathbb{N}$ with the discrete metric is not compact. Each ball $B(n, \tfrac12) = \{n\}$ is open, and these balls cover $\mathbb{N}$. A subcover must keep each of them, so no subcover is finite.
4. The set $K = \{0\} \cup \{ 1/n : n \ge 1 \}$ of $\mathbb{R}$ is compact. Given an open cover, choose a member $U$ that contains $0$. It contains an interval $(-r, r)$, and so it contains $1/n$ for each $n > 1/r$. Each of the finitely many other points lies in some member, and these members together with $U$ cover $K$.
:::

::: figure fig:cpt-no-subcover {fig=n3-cpt-no-subcover width=0.85}
The interval $(0, 1]$, drawn in colour, and some members of its open cover by the intervals $U_n = (1/n, 2)$. Each point of $(0, 1]$ lies in some $U_n$, but the intervals grow with $n$, and any finitely many of them have the union $U_N$, which misses the points near $0$.
:::

Parts 2 and 4 differ in one point. The set $\{ 1/n \}$ without $0$ is not compact: the intervals $(\tfrac{1}{n} - \tfrac{1}{3n^2}, \tfrac1n + \tfrac{1}{3n^2})$ each contain one point of it and cover it. Adding the limit point $0$ makes the set compact. The next proposition explains this.

## Compact sets are closed and bounded

::: proposition prop:cpt-closed-bounded (Compact sets are closed and bounded)
Each compact set $K$ of a metric space $X$ is closed and bounded.
:::

::: proof
If $K$ is empty, there is nothing to prove. Otherwise fix a point $a \in K$. The balls $B(a, n)$ with $n \ge 1$ cover $X$, so they cover $K$. A finite subcover has a largest radius $N$, and the balls grow with $n$, so $K \subseteq B(a, N)$. So $K$ is bounded.

For closedness, take a point $x \notin K$ and put $U_n = \{ y \in X : d(y, x) > 1/n \}$. Each $U_n$ is open: if $d(y, x) > 1/n$, the triangle inequality puts the ball $B(y, d(y, x) - 1/n)$ inside $U_n$. Each $y \in K$ differs from $x$, so $d(y, x) > 0$ and $y \in U_n$ for large $n$. So the sets $U_n$ cover $K$. They grow with $n$, so a finite subcover gives $K \subseteq U_N$ for one $N$. Then the ball $B(x, 1/N)$ misses $K$. So the complement of $K$ is open, and $K$ is closed.
:::

::: lean prop:cpt-closed-bounded
:::

The converse fails in general. In part 3 of @ex:cpt-first-examples the space $\mathbb{N}$ with the discrete metric is closed in itself and bounded, since all distances are at most 1, but it is not compact. @sec:cpt-totally-bounded gives a closed bounded set of $\ell^2$ that is not compact, and there are such sets in $\ell^1$, $\ell^\infty$ and $C[0, 1]$ as well. In $\mathbb{R}^m$ the converse holds, and this is the theorem of Heine and Borel in @sec:cpt-heine-borel.

::: proposition prop:cpt-closed-subset (Closed subsets of compact sets)
Let $K$ be a compact set of a metric space $X$, and let $F \subseteq K$ be a closed set of $X$. Then $F$ is compact.
:::

::: proof
Let $\mathcal{U}$ be an open cover of $F$. The complement $X \setminus F$ is open, and adding it to $\mathcal{U}$ gives an open cover of $X$, so of $K$. A finite subcover of $K$ covers $F$. It may contain $X \setminus F$, which has no point of $F$, so after we remove it the remaining finitely many members of $\mathcal{U}$ cover $F$.
:::

::: lean prop:cpt-closed-subset
:::

## Compactness does not depend on the larger space

Whether a set $K$ is compact depends only on $K$ with its own distances, and not on the space around it. This matters because we often treat a compact set as a metric space of its own.

::: proposition prop:cpt-intrinsic (Compactness is a property of the subspace)
Let $K$ be a subset of a metric space $X$. Then $K$ is a compact set of $X$ exactly when the metric space $K$, with the subspace metric, is compact.
:::

::: proof
By @prop:mtop-relatively-open, the open sets of the space $K$ are the sets $U \cap K$ with $U$ open in $X$. Suppose that $K$ is compact in $X$, and let $(V_i)$ be a cover of $K$ by open sets of $K$. Write $V_i = U_i \cap K$ with $U_i$ open in $X$. The sets $U_i$ form an open cover of $K$ in $X$, so finitely many of them cover $K$, and the corresponding $V_i$ cover $K$. The other direction is the same argument read backwards: from an open cover $(U_i)$ in $X$, pass to the cover $(U_i \cap K)$ of the space $K$.
:::

::: lean prop:cpt-intrinsic
:::

So a compact set of $X$ is a compact metric space in its own right, and a compact metric space is compact in each space that contains it with the same distances. By @prop:cpt-closed-bounded it is then closed in each such space. Compare part 1 of @thm:cmpl-closed-subspace, which says the same for complete spaces. Completeness is not enough to make a set compact, since $\mathbb{R}$ is complete and not compact. Compactness, on the other hand, gives completeness, as the next sections show.

::: check chk:cpt-covers
1. Give an open cover of $[0, \infty)$ with no finite subcover, and an open cover of $(0, 1)$ with no finite subcover.
2. Let $K$ and $L$ be compact sets of $X$. Show that $K \cap L$ is compact.
3. Is the set $\{ 1/n : n \ge 1 \} \cup \{ 1 + 1/n : n \ge 1 \}$ compact? What changes if we add the points $0$ and $1$?
:::
