---
title: Nested closed sets
---

In N1, a sequence of closed bounded intervals, each inside the one before, has a common point (@prop:reals-nested-intervals). The common point is found as a supremum, which needs the order of the line. In a metric space there is no order, but a nested sequence of closed sets whose diameters shrink to $0$ still has a common point when the space is complete.

::: theorem thm:cmpl-cantor-intersection (Cantor's intersection theorem)
Let $X$ be a complete metric space, and let $F_1 \supseteq F_2 \supseteq F_3 \supseteq \cdots$ be nonempty closed sets of $X$ with $\operatorname{diam} F_n \to 0$. Then the intersection $\bigcap_{n} F_n$ consists of exactly one point.
:::

::: proof
For each $n$ choose a point $x_n \in F_n$. For $m \ge n$ both $x_m$ and $x_n$ lie in $F_n$, since $F_m \subseteq F_n$. So $d(x_m, x_n) \le \operatorname{diam} F_n$. Given $\varepsilon > 0$, choose $N$ with $\operatorname{diam} F_N < \varepsilon$. For $m, n \ge N$ we get $d(x_m, x_n) \le \operatorname{diam} F_{\min(m, n)} \le \operatorname{diam} F_N < \varepsilon$. So $(x_n)$ is a Cauchy sequence, and it has a limit $x$ since $X$ is complete.

Fix $n$. The terms $x_m$ with $m \ge n$ lie in $F_n$, and they converge to $x$. Since $F_n$ is closed, $x \in F_n$ by @thm:mtop-closed-sequential. This holds for each $n$, so $x$ lies in the intersection. If $y$ is a second point of the intersection, then $d(x, y) \le \operatorname{diam} F_n$ for each $n$, so $d(x, y) = 0$ and $y = x$.
:::

::: lean thm:cmpl-cantor-intersection
:::

The closed balls of @fig:cmpl-nested-balls are a typical case. Each ball lies inside the one before and has half its radius, and the centres form a Cauchy sequence that converges to the common point.

::: figure fig:cmpl-nested-balls {fig=n3-cmpl-nested-balls width=0.5}
Closed balls $B_1 \supseteq B_2 \supseteq B_3 \supseteq \cdots$ of the plane, each with half the radius of the one before. By Cantor's intersection theorem they have exactly one common point $x$.
:::

For a nested sequence of closed bounded intervals $[a_n, b_n]$ with lengths $b_n - a_n \to 0$, the theorem gives the case of @prop:reals-nested-intervals with one common point. The proposition of N1 holds without the condition on the lengths. That extra strength comes from the compactness of the closed bounded intervals, and Chapter 4 proves a version for compact sets in each metric space.

## The conditions are needed

Each of the three conditions of the theorem is needed: completeness, closed sets and diameters that tend to $0$.

::: example ex:cmpl-nested-empty (Nested closed sets with no common point)
1. In $\mathbb{R}$, the sets $F_n = [n, \infty)$ are nonempty, closed and nested. Their intersection is empty, since a real number $x$ misses $F_n$ for each $n > x$ (@fig:cmpl-nested-empty). Here $\operatorname{diam} F_n = \infty$.
2. On $\mathbb{N}$ take the discrete metric, so that the space is complete and each set is closed. The sets $F_n = \{ n, n + 1, n + 2, \dots \}$ are nonempty and nested with an empty intersection. Each has diameter $1$, so the diameters do not tend to $0$.
3. In the incomplete space $\mathbb{Q}$, the sets $F_n = \{ q \in \mathbb{Q} : |q - \sqrt 2| \le \tfrac1n \}$ are closed in $\mathbb{Q}$, nonempty by the density of $\mathbb{Q}$, nested, and of diameter at most $\tfrac2n$. Their intersection is empty, since its only candidate $\sqrt 2$ is not rational.
4. In $\mathbb{R}$, the intervals $(0, \tfrac1n)$ are nested and their lengths tend to $0$, but they are not closed, and their intersection is empty.
:::

::: figure fig:cmpl-nested-empty {fig=n3-cmpl-nested-empty width=0.7}
The closed sets $F_n = [n, \infty)$ of the line, drawn as rays above it. Each lies inside the one before, and the point $x$ misses the rays that start to the right of it. So no point lies in all of them.
:::

The theorem also has a converse. If each nested sequence of nonempty closed sets with diameters tending to $0$ has a common point, then the space is complete (@exr:cmpl-nested-converse). So Cantor's intersection theorem is another form of completeness, one that speaks of sets in place of sequences. This form is the one that Chapter 9 uses to prove the theorem of Baire: in a complete space, a countable intersection of dense open sets is dense.

## A use: points that avoid a sequence

Here is one use of the theorem, in the style of Chapter 9. Let $X$ be a complete metric space in which no point is an isolated point of $X$. We show that no sequence $(a_n)$ lists all the points of $X$. Let $B_0$ be any closed ball of positive radius. Given a closed ball $B_{n-1} = \overline{B}(c, r)$ with $r > 0$, the open ball $B(c, r)$ contains a point other than $c$, since $c$ is not isolated. So it contains at least two points, and one of them, $c'$, differs from $a_n$. Choose a radius $r'$ with $0 < r' \le r/2$, with $r' < d(c', a_n)$ and with $r' < r - d(c, c')$. Then $B_n = \overline{B}(c', r')$ lies in $B_{n-1}$ and misses $a_n$. The balls $B_n$ are nested and closed with radii tending to $0$, so they have a common point. That point differs from each $a_n$, since it lies in $B_n$.

With $X = \mathbb{R}$ this is a new proof that $\mathbb{R}$ is uncountable (@thm:reals-uncountable). It also shows that the nonempty closed subsets of $\mathbb{R}$ without isolated points, such as the Cantor set of @exr:mtop-cantor-set, are uncountable.

::: check chk:cmpl-nested
1. Find nonempty closed sets $F_1 \supseteq F_2 \supseteq \cdots$ of $(0, 1)$, with its usual metric, whose diameters tend to $0$ and whose intersection is empty.
2. In $\ell^\infty$, let $F_n$ be the set of the sequences $x$ with $|x_k| \le 1$ for each $k$ and $x_k = 1$ for $k \le n$. Are the $F_n$ closed and nested? What is their intersection, and what are their diameters?
3. Why does the proof of the theorem need the sets $F_n$ to be nested?
:::
