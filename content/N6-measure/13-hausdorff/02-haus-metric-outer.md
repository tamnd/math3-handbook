---
title: Metric outer measures
---

From now on $(X, d)$ is a metric space. The [[set-diameter]] of a nonempty set $U \subseteq X$ is $\operatorname{diam} U = \sup\{ d(x, y) : x, y \in U \}$, and $\operatorname{diam} \varnothing = 0$. The distance of two nonempty sets is $\operatorname{dist}(A, B) = \inf\{ d(a, b) : a \in A, b \in B \}$, and $\operatorname{dist}(x, B) = \operatorname{dist}(\{x\}, B)$.

Chapter 3 built Lebesgue measure in two steps: an outer measure on all subsets (@def:omeas-outer-measure), then the test of Carathéodory (@def:omeas-caratheodory). We do the same for the sums of @sec:haus-thin. A measure of sets in a metric space is of no use unless the Borel sets pass the test. The next property makes sure that they do.

::: definition def:haus-metric-outer (Metric outer measure)
An outer measure $\mu^*$ on a metric space $X$ is a **metric outer measure** if $\mu^*(A \cup B) = \mu^*(A) + \mu^*(B)$ for all nonempty $A, B \subseteq X$ with $\operatorname{dist}(A, B) > 0$.
:::

Counting measure is a metric outer measure, since it adds on all disjoint sets. On a set $X$ with at least two points, let $\mu^*(E) = 1$ for nonempty $E$ and $\mu^*(\varnothing) = 0$. This is an outer measure but not a metric one: two points $a \ne b$ give $\mu^*(\{a, b\}) = 1 \ne 2$. With the test set $\{a, b\}$, no set $A$ with $a \in A$ and $b \notin A$ passes the test of Carathéodory. So only $\varnothing$ and $X$ are measurable.

::: theorem thm:haus-metric-borel (Carathéodory)
Let $\mu^*$ be a metric outer measure on a metric space $X$. Then every Borel set of $X$ is $\mu^*$-measurable, and $\mu^*$ is a measure on the Borel sets.
:::

::: proof
By @thm:omeas-caratheodory the measurable sets form a σ-algebra, and $\mu^*$ is a measure on it. So it is enough to show that each closed set $F$ is measurable. As in @fig:omeas-split, take a test set $E$ with $\mu^*(E) < \infty$. Let $E_k = \{ x \in E : \operatorname{dist}(x, F) \ge 1/k \}$. Its distance from $E \cap F$ is at least $1/k$, so
$$ \mu^*(E \cap F) + \mu^*(E_k) = \mu^*\big( (E \cap F) \cup E_k \big) \le \mu^*(E) . $$
It remains to show $\mu^*(E_k) \to \mu^*(E \setminus F)$. Since $F$ is closed, $\operatorname{dist}(x, F) > 0$ for $x \notin F$, so $E \setminus F = E_k \cup \bigcup_{j \ge k} R_j$ with the rings $R_j = \{ x \in E \setminus F : \frac{1}{j+1} \le \operatorname{dist}(x, F) < \frac1j \}$. If $j \ge i + 2$, $x \in R_i$ and $y \in R_j$, then $d(x, y) \ge \operatorname{dist}(x, F) - \operatorname{dist}(y, F) \ge \frac{1}{i+1} - \frac{1}{i+2} > 0$. So the rings with even index are at positive distance from each other, and $\sum_{i \le N} \mu^*(R_{2i}) = \mu^*(\bigcup_{i \le N} R_{2i}) \le \mu^*(E)$. The same holds for odd indices, so $\sum_j \mu^*(R_j) \le 2 \mu^*(E) < \infty$. Then $\mu^*(E \setminus F) \le \mu^*(E_k) + \sum_{j \ge k} \mu^*(R_j)$, and the tail tends to $0$.
:::

This is the proof of @exr:omeas-metric-outer, which used only distances. @exr:haus-metric-converse proves the converse: if all closed sets are measurable, then $\mu^*$ is metric.

::: check chk:haus-metric-outer
1. Find the diameter of the unit square in $\mathbb{R}^2$, and the distance between $[0, 1]$ and $[2, 3]$ in $\mathbb{R}$.
2. The sets $(0, 1)$ and $(1, 2)$ are disjoint. Does @def:haus-metric-outer say anything about them?
3. Where does the proof of @thm:haus-metric-borel use that $F$ is closed?
:::
