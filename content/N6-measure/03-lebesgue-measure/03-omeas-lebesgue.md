---
title: Lebesgue measure on the line
---

We apply the theorem of Carathéodory to the outer measure of intervals. The result is a measure that gives every interval its length. It remains to show that the measurable sets are many: they include every set we can describe by intervals and countable operations, the Borel sets of Chapter 2.

::: definition def:omeas-lebesgue-measure (Lebesgue measure)
A set $E \subseteq \mathbb{R}$ is **Lebesgue measurable** if it is Carathéodory measurable for the Lebesgue outer measure $m^*$. We write $\mathcal{L}$ for the family of Lebesgue measurable sets. The restriction $m$ of $m^*$ to $\mathcal{L}$ is **Lebesgue measure**.
:::

By @thm:omeas-caratheodory, $\mathcal{L}$ is a $\sigma$-algebra and $m$ is a complete measure on it. By @prop:omeas-null-measurable every set of outer measure $0$ is in $\mathcal{L}$, so by @prop:omeas-countable-null every countable set is. The question is whether intervals are in $\mathcal{L}$.

## Half lines pass the test

The right panel of @fig:omeas-split showed one test set cut by a half line. The proof for every test set cuts each interval of a cover in the same way.

::: lemma lem:omeas-half-line
For every $a \in \mathbb{R}$ the half line $(a, \infty)$ is Lebesgue measurable.
:::

::: proof
Let $A = (a, \infty)$ and let $E$ be a test set with $m^*(E) < \infty$. By @eq:omeas-caratheodory-half we must show $m^*(E \cap A) + m^*(E \setminus A) \le m^*(E)$. Fix $\varepsilon > 0$ and a cover of $E$ by open intervals $I_k$ with $\sum_k \ell(I_k) \le m^*(E) + \varepsilon$.

Cut each $I_k$ at $a$: $I_k' = I_k \cap (a, \infty)$ and $I_k'' = I_k \cap (-\infty, a]$. Both are intervals, possibly empty, and $\ell(I_k) = \ell(I_k') + \ell(I_k'')$. The $I_k'$ cover $E \cap A$ and the $I_k''$ cover $E \setminus A$. They need not be open, but by @thm:omeas-interval $m^*(I) = \ell(I)$ for every interval, so subadditivity gives
$$ m^*(E \cap A) + m^*(E \setminus A) \le \sum_k \ell(I_k') + \sum_k \ell(I_k'') = \sum_k \ell(I_k) \le m^*(E) + \varepsilon. $$
Let $\varepsilon \to 0$.
:::

::: proposition prop:omeas-borel-measurable
Every Borel subset of $\mathbb{R}$ is Lebesgue measurable, and $m(I) = \ell(I)$ for every interval $I$.
:::

::: proof
$\mathcal{L}$ is a $\sigma$-algebra that contains every half line $(a, \infty)$ by @lem:omeas-half-line. So it contains the complements $(-\infty, a]$, the intervals $(a, b] = (a, \infty) \cap (-\infty, b]$, and the open intervals $(a, b) = \bigcup_{n} (a, b - \frac1n]$. Every open set $U \subseteq \mathbb{R}$ is a countable union of open intervals: each $x \in U$ lies in some interval with rational ends inside $U$, and there are only countably many such intervals. So $\mathcal{L}$ contains every open set, and therefore the $\sigma$-algebra they generate, which is the Borel $\sigma$-algebra. The measure of an interval is $m(I) = m^*(I) = \ell(I)$ by @thm:omeas-interval.
:::

So Lebesgue measure is a measure on the Borel sets that gives every interval its length. This is half of the answer to the problem of Chapter 1: a length on many sets, though not on all. The other half, that it is the only such measure, comes in @sec:omeas-extension.

::: example ex:omeas-first-measures
1. $m(\mathbb{Q} \cap [0, 1]) = 0$, so the irrationals of $[0, 1]$ have measure $m([0, 1]) - 0 = 1$.
2. An open set $U \subseteq \mathbb{R}$ is the union of its connected components, which are disjoint open intervals, at most countably many. So $m(U)$ is the sum of their lengths. For example $m\big(\bigcup_{n \ge 1} (n, n + 2^{-n})\big) = \sum_n 2^{-n} = 1$.
3. Let $r_1, r_2, \dots$ list the rationals of $[0, 1]$ as in @fig:omeas-rationals, and let $U$ be the union of the open intervals of length $\varepsilon 2^{-n}$ around $r_n$. Then $U$ is open and dense in $[0, 1]$, but $m(U) \le \varepsilon$. Its complement $[0, 1] \setminus U$ is closed, contains no rational, so no interval, and has measure at least $1 - \varepsilon$.
:::

Part 3 shows that measure and topology do not agree. A dense open set can be small, and a set with no interior can be large.

## Translations and dilations

The equalities @eq:omeas-translate for outer measure carry over to measurable sets.

::: proposition prop:omeas-translate-line
If $E \in \mathcal{L}$, $x \in \mathbb{R}$ and $r \ne 0$, then $E + x$ and $rE$ are in $\mathcal{L}$, with $m(E + x) = m(E)$ and $m(rE) = |r| \, m(E)$.
:::

::: proof
Let $\phi(y) = ry + x$. It is a bijection of $\mathbb{R}$ with $m^*(\phi(S)) = |r| \, m^*(S)$ for every set $S$, by @eq:omeas-translate. Let $F$ be a test set. Then $F = \phi(S)$ with $S = \phi^{-1}(F)$, and $\phi$ maps $S \cap E$ onto $F \cap \phi(E)$ and $S \setminus E$ onto $F \setminus \phi(E)$. So
$$ m^*(F \cap \phi(E)) + m^*(F \setminus \phi(E)) = |r| \big( m^*(S \cap E) + m^*(S \setminus E) \big) = |r| \, m^*(S) = m^*(F). $$
So $\phi(E)$ passes the test.
:::

## The Cantor set

The Cantor set of N3 (@def:cpt-cantor-set) is the intersection of the sets $C_n$ of @fig:omeas-cantor. Each $C_n$ is the union of $2^n$ closed intervals of length $3^{-n}$, and $C_{n+1}$ comes from $C_n$ by removing the open middle third of each interval.

::: figure fig:omeas-cantor {fig=n6-omeas-cantor width=0.9}
The stages $C_0, \dots, C_4$ of the Cantor set. The dashed pieces of row $n$ are the $2^{n-1}$ open middle thirds removed at stage $n$, of total length $2^{n-1}/3^n$. On the right these lengths add up to $1$.
:::

::: proposition prop:omeas-cantor
The Cantor set $C$ is a compact set with as many points as $\mathbb{R}$, and $m(C) = 0$. Every subset of $C$ is Lebesgue measurable and has measure $0$.
:::

::: proof
$C$ is compact and has as many points as $\mathbb{R}$ by @thm:cpt-cantor-set. It is closed, so Borel, so measurable. For every $n$, $C \subseteq C_n$ and $m(C_n) = 2^n 3^{-n} = (2/3)^n$, so $m(C) \le (2/3)^n$ for every $n$ and $m(C) = 0$. The removed open intervals have total length
$$ \sum_{n=1}^{\infty} \frac{2^{n-1}}{3^n} = \frac13 \cdot \frac{1}{1 - 2/3} = 1, $$
which gives the same result from the complement: $m(C) = 1 - 1 = 0$. Subsets of $C$ have outer measure $0$, so they are measurable by @prop:omeas-null-measurable.
:::

So a set of measure $0$ need not be countable. The Cantor set also shows how large $\mathcal{L}$ is. Every one of the subsets of $C$ is Lebesgue measurable, so $\mathcal{L}$ has as many members as the family of all subsets of $\mathbb{R}$. A counting argument, which we do not give, shows that there are only as many Borel sets as real numbers, so most subsets of $C$ are Lebesgue measurable and not Borel. @exr:omeas-non-borel builds one such set explicitly.

The fat Cantor set $S$ of N3 (@prop:leb-fat-cantor) is built in the same way, but at stage $k$ it removes from each of the $2^{k-1}$ intervals an open middle interval of length $4^{-k}$ only. The removed lengths add up to $\sum_k 2^{k-1} 4^{-k} = \frac12$, so the same complement argument gives $m(S) = 1 - \frac12 = \frac12$. The set $S$ is closed and contains no interval, but it has positive measure. Henry Smith found such sets in 1875, and they are the reason Jordan content fails, as @sec:omeas-rn shows.

::: remark rem:omeas-l-not-all
Not every set is Lebesgue measurable: a Vitali set is not (@rem:omeas-vitali-fails). So there are strict inclusions
$$ \mathcal{B}(\mathbb{R}) \subsetneq \mathcal{L} \subsetneq \mathcal{P}(\mathbb{R}). $$
In fact every Lebesgue measurable set differs from a Borel set by a subset of a Borel set of measure $0$, so $\mathcal{L}$ is the completion of the Borel $\sigma$-algebra under $m$. We prove this in @sec:omeas-regularity.
:::

::: check chk:omeas-lebesgue
1. Find $m\big(\bigcup_{n \ge 1} [n, n + \frac{1}{n^2}]\big)$.
2. Is the set of numbers in $[0, 1]$ with a decimal expansion that uses only the digits $0$ and $9$ countable? What is its measure?
3. In the proof of @lem:omeas-half-line, why do we need @thm:omeas-interval for intervals that are not open?
:::
