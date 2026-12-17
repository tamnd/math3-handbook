---
title: Regularity
---

A Lebesgue measurable set can be wild, but up to a small error it is a tame set. @fig:omeas-regularity shows the picture. The set $E$ lies between a compact set $K$ inside it and an open set $U$ around it, and the ring $U \setminus K$ between them has small measure. This section proves that every measurable set can be squeezed like this, with a ring as thin as we like.

::: figure fig:omeas-regularity {fig=n6-omeas-regularity width=0.5}
A set $E$ (light, solid edge) between a compact set $K$ (dark) and an open set $U$ (dashed edge). Here $E$ is the region inside $r = 1 + 0.25\cos 3t + 0.1\sin 5t$, and $K$ and $U$ are the regions inside $r - 0.12$ and $r + 0.12$. The ring $U \setminus K$ has area $0.24 \cdot 2\pi \approx 1.51$, and moving the two curves closer to $E$ makes it as small as we like.
:::

The picture is in the plane, where @sec:omeas-rn defines Lebesgue measure. The proofs below are on the line, and they work in $\mathbb{R}^n$ with boxes in place of intervals.

::: definition def:omeas-regular (Regular measure)
Let $\mu$ be a measure on a $\sigma$-algebra of subsets of $\mathbb{R}^n$ that contains the Borel sets, and let $E$ be in that $\sigma$-algebra. The measure $\mu$ is **outer regular** on $E$ if
$$ \mu(E) = \inf \{ \mu(U) : U \supseteq E, \ U \text{ open} \}, $$
and **inner regular** on $E$ if
$$ \mu(E) = \sup \{ \mu(K) : K \subseteq E, \ K \text{ compact} \}. $$
The measure is outer regular or inner regular if it is so on every set of its $\sigma$-algebra.
:::

## Outer regularity

Outer regularity of Lebesgue measure is almost the definition of $m^*$. An open set is a countable union of open intervals, and a cover of $E$ by open intervals has an open union $U \supseteq E$.

::: example ex:omeas-regular-rationals
Let $E = \mathbb{Q} \cap [0, 1]$, of measure $0$. The open set $U$ of @ex:omeas-first-measures, the union of intervals of length $\varepsilon 2^{-n}$ around the rationals, contains $E$ and has $m(U) \le \varepsilon$. So $\inf \{ m(U) \} = 0 = m(E)$, and $m$ is outer regular on $E$. The compact sets inside $E$ are finite sets of rationals, of measure $0$, so $m$ is inner regular on $E$ too.
:::

::: lemma lem:omeas-outer-regular
For every set $E \subseteq \mathbb{R}$, measurable or not,
$$ m^*(E) = \inf \{ m(U) : U \supseteq E, \ U \text{ open} \}. $$ {#eq:omeas-outer-regular}
:::

::: proof
If $U \supseteq E$ is open, $m^*(E) \le m(U)$ by monotonicity. For the other inequality we may assume $m^*(E) < \infty$. Given $\varepsilon > 0$, take a cover of $E$ by open intervals $I_k$ with $\sum_k \ell(I_k) \le m^*(E) + \varepsilon$. Then $U = \bigcup_k I_k$ is open, contains $E$, and $m(U) \le \sum_k m(I_k) \le m^*(E) + \varepsilon$.
:::

## The main theorem

@lem:omeas-outer-regular says that the outer measure of $E$ is approached by open sets from outside. For measurable sets more is true: the open set is close to $E$ in measure, not only in size.

::: theorem thm:omeas-regularity (Regularity of Lebesgue measure)
For a set $E \subseteq \mathbb{R}$ these statements are equivalent.

1. $E$ is Lebesgue measurable.
2. For every $\varepsilon > 0$ there is an open set $U \supseteq E$ with $m^*(U \setminus E) < \varepsilon$.
3. There is a $G_\delta$ set $G \supseteq E$ with $m^*(G \setminus E) = 0$.
4. For every $\varepsilon > 0$ there is a closed set $F \subseteq E$ with $m^*(E \setminus F) < \varepsilon$.
5. There is an $F_\sigma$ set $H \subseteq E$ with $m^*(E \setminus H) = 0$.

If $E$ is measurable, then $m(E) = \sup \{ m(K) : K \subseteq E \text{ compact} \}$. So Lebesgue measure is outer regular and inner regular.
:::

::: proof
*1 implies 2.* First let $m(E) < \infty$. By @lem:omeas-outer-regular there is an open $U \supseteq E$ with $m(U) < m(E) + \varepsilon$. Both sets are measurable and $m(E)$ is finite, so $m(U \setminus E) = m(U) - m(E) < \varepsilon$. If $m(E) = \infty$, cut $E$ into the pieces $E_j = E \cap [j, j + 1)$ for $j \in \mathbb{Z}$, each of finite measure. Number the integers $j$ as $j_1, j_2, \dots$ and choose open sets $U_j \supseteq E_j$ with $m(U_j \setminus E_j) < \varepsilon 2^{-k}$ when $j = j_k$. Then $U = \bigcup_j U_j$ is open, contains $E$, and $U \setminus E \subseteq \bigcup_j (U_j \setminus E_j)$, so $m(U \setminus E) < \sum_k \varepsilon 2^{-k} = \varepsilon$.

*2 implies 3.* Choose open $U_k \supseteq E$ with $m^*(U_k \setminus E) < \frac1k$ and let $G = \bigcap_k U_k$, a $G_\delta$ set. Then $G \setminus E \subseteq U_k \setminus E$ for each $k$, so $m^*(G \setminus E) < \frac1k$ for every $k$, and it is $0$.

*3 implies 1.* $E = G \setminus (G \setminus E)$. The set $G$ is Borel, so measurable, and $G \setminus E$ has outer measure $0$, so it is measurable by @prop:omeas-null-measurable. Hence $E$ is measurable.

*1 implies 4 and 5.* If $E$ is measurable, so is its complement. Apply 2 to $\mathbb{R} \setminus E$: there is an open $U \supseteq \mathbb{R} \setminus E$ with $m(U \setminus (\mathbb{R} \setminus E)) < \varepsilon$. Then $F = \mathbb{R} \setminus U$ is closed, lies in $E$, and $E \setminus F = U \cap E = U \setminus (\mathbb{R} \setminus E)$. This is 4. In the same way 3 for the complement gives 5.

*5 implies 1.* $E = H \cup (E \setminus H)$, a Borel set together with a set of outer measure $0$. And 4 implies 5 as 2 implies 3.

*Inner regularity.* Let $E$ be measurable and $t < m(E)$. The sets $E \cap [-n, n]$ increase to $E$, so by continuity of measures from below $m(E \cap [-n, n]) > t$ for some $n$. The set $E' = E \cap [-n, n]$ is measurable with finite measure, and by 4 there is a closed $F \subseteq E'$ with $m(E' \setminus F) < m(E') - t$, so $m(F) > t$. The set $F$ is closed and bounded, so it is compact.
:::

Statements 3 and 5 say that a Lebesgue measurable set differs from a Borel set by a set of measure $0$. That was the promise of @rem:omeas-l-not-all.

::: corollary cor:omeas-borel-modulo-null
A set $E \subseteq \mathbb{R}$ is Lebesgue measurable if and only if $E = B \cup N$ with $B$ Borel and $N$ contained in a Borel set of measure $0$.
:::

::: proof
If $E$ is measurable, take $B = H$ from statement 5 and $N = E \setminus H$. By statement 3 for $N$, which has outer measure $0$, there is a $G_\delta$ set $G \supseteq N$ with $m(G) = 0$. The converse holds since $\mathcal{L}$ contains the Borel sets and the subsets of null sets.
:::

## Nearly a finite union of intervals

Regularity also gives a way to compute. An open set of finite measure is a countable disjoint union of open intervals, and the tail of the sum of their lengths is small. So a set of finite measure is close to a finite union of intervals. J. E. Littlewood stated this as the first of his three principles of real analysis: every measurable set is nearly a finite union of intervals.

::: example ex:omeas-fat-cantor-intervals
The fat Cantor set $S$ has measure $\frac12$. The stage $S_k$ is a union of $2^k$ closed intervals of total length $\frac12 + 2^{-k-1}$, and $S \subseteq S_k$. So $m(S_k \triangle S) = m(S_k \setminus S) = 2^{-k-1}$, and $S$ is within $2^{-k-1}$ of a union of $2^k$ intervals. To get the error below $0.001$ we need $k = 9$, that is $512$ intervals.
:::

The general statement is @exr:omeas-finite-union. In Chapter 5 the same idea shows that step functions are dense among integrable functions.

## A set that is not regular from inside

Inner regularity uses compact sets, which are closed. One may ask whether closed sets can be replaced by sets with interior, the way Jordan content uses squares inside the set. They cannot. The fat Cantor set $S$ has $m(S) = \frac12$, but $S$ contains no interval, so every open set inside $S$ is empty, and
$$ \sup \{ m(V) : V \subseteq S, \ V \text{ open} \} = 0 < \tfrac12. $$
The inner approximation by compact sets works because compact sets can be as thin as $S$ itself.

::: check chk:omeas-regularity
1. Give an open set $U \supseteq [0, 1]$ with $m(U \setminus [0, 1]) < 0.01$, and a compact $K \subseteq (0, 1)$ with $m((0, 1) \setminus K) < 0.01$.
2. Let $E$ be the set of irrationals in $[0, 1]$. Find a closed $F \subseteq E$ with $m(F) > 0.99$.
3. Where does the proof of *1 implies 2* use that $m(E)$ is finite?
:::
