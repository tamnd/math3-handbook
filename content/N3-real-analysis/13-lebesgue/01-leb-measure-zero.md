---
title: Sets of measure zero
---

A finite set of points can be covered by intervals of total length as small as we like. So can some infinite sets, if we let the intervals become shorter fast enough. This section gives such sets a name, and shows that an interval of positive length is not one of them.

## Covers of small total length

We write $|I| = d - c$ for the length of an interval $I$ with ends $c < d$.

::: definition def:leb-measure-zero (Measure zero)
A set $A \subseteq \mathbb{R}$ has **measure zero** if for each $\varepsilon > 0$ there are open intervals $I_1, I_2, \dots$ with
$$ A \subseteq \bigcup_{k \ge 1} I_k \qquad \text{and} \qquad \sum_{k \ge 1} |I_k| < \varepsilon . $$
:::

::: lean def:leb-measure-zero
:::

The list of intervals may be finite or infinite. A subset of a set of measure zero has measure zero, since the same intervals cover it. A single point $c$ has measure zero: the interval $(c - \varepsilon/3, c + \varepsilon/3)$ covers it. Closed intervals or half-open intervals would give the same notion (@exr:leb-interval-kinds).

::: proposition prop:leb-countable-union (Countable unions)
If each of the sets $A_1, A_2, \dots$ has measure zero, then their union $A = \bigcup_n A_n$ has measure zero. In particular every countable set has measure zero.
:::

::: proof
Let $\varepsilon > 0$. For each $n$ choose open intervals $I_{n, 1}, I_{n, 2}, \dots$ that cover $A_n$ with total length less than $\varepsilon / 2^{n}$. Together these intervals form a countable family, since $\mathbb{N} \times \mathbb{N}$ is countable. They cover $A$, and the sum of all their lengths is less than $\sum_n \varepsilon / 2^n = \varepsilon$. A countable set is a countable union of points, and each point has measure zero.
:::

::: lean prop:leb-countable-union
:::

So the rationals have measure zero, although they are dense in $\mathbb{R}$. This is the cover of @fig:leb-opening. Uncountable sets can have measure zero too.

::: example ex:leb-cantor-null (The Cantor set)
The Cantor set $C$ is the intersection of the sets $C_n$, where $C_n$ is the union of $2^n$ closed intervals of length $3^{-n}$ (@def:cpt-cantor-set). So $C \subseteq C_n$, and $C_n$ has total length $(2/3)^n$. Enlarge each of the $2^n$ intervals to an open interval of twice its length. This covers $C$ with total length $2 (2/3)^n$, which is less than $\varepsilon$ for large $n$. So $C$ has measure zero, but it is uncountable (@thm:cpt-cantor-set).
:::

## Intervals do not have measure zero

The covers above use countably many intervals. For an interval $[a, b]$ compactness reduces each cover by open intervals to a finite one, and finite covers cannot be short.

::: theorem thm:leb-interval-not-null (Covers of an interval)
Let $a < b$. If open intervals $I_1, I_2, \dots$ cover $[a, b]$, then $\sum_k |I_k| \ge b - a$. In particular $[a, b]$ does not have measure zero.
:::

::: proof
By the Heine-Borel theorem (@thm:cpt-heine-borel) the interval $[a, b]$ is compact, so finitely many of the $I_k$ cover it. It is enough to prove the inequality for these. We prove by induction on $m$ that $m$ open intervals that cover $[a, b]$ have total length at least $b - a$. For $m = 1$ the interval $(c, d)$ contains $[a, b]$, so $d - c > b - a$.

Let $m \ge 2$. Some interval $(c, d)$ of the cover contains $a$, so $c < a < d$. If $d > b$, this interval has length more than $b - a$. Otherwise $a < d \le b$, and the points of $[d, b]$ do not lie in $(c, d)$. So the other $m - 1$ intervals cover $[d, b]$, and by induction their lengths add up to at least $b - d$. The total is at least $(d - c) + (b - d) > b - a$.

If $[a, b]$ had measure zero, a cover of total length less than $b - a$ would exist. The inequality excludes it.
:::

::: lean thm:leb-interval-not-null
:::

A set of measure zero contains no interval of positive length, so it has no interior points. The converse is false: the set of irrationals in $[0, 1]$ has no interior points, but it does not have measure zero. If it had, its union with the rationals of $[0, 1]$ would have measure zero, and this union is $[0, 1]$.

The proof needs compactness. The rationals of $[0, 1]$ have covers by countably many intervals of small total length. They have no such covers by finitely many intervals: the union of finitely many closed intervals is closed, so if it contains the rationals of $[0, 1]$, it contains $[0, 1]$.

::: check chk:leb-measure-zero
1. Cover the set $\{1, \frac12, \frac13, \dots\}$ by intervals of total length less than $\varepsilon$, using finitely many intervals.
2. Show that $\mathbb{Z}$ and the set of the numbers $\sqrt{q}$ for rational $q > 0$ have measure zero.
3. Show that a set $A$ has measure zero exactly when $A \cap [-n, n]$ has measure zero for each $n$.
:::
