---
title: Outer measure
---

We start on the line. An interval with ends $a \le b$ has the length $\ell = b - a$, whether it is open, closed or half open. A set that is not an interval gets its size from covers. Cover the set by a sequence of open intervals, add up their lengths, and take the smallest total you can reach. @fig:omeas-opening did this for one set by hand. This section makes the idea exact and finds its first properties. Sections 3.1 to 3.6 work in $\mathbb{R}$, and @sec:omeas-rn moves everything to $\mathbb{R}^n$.

## Covers by intervals

A cover of $E \subseteq \mathbb{R}$ by open intervals is a sequence $I_1, I_2, \dots$ of open intervals with $E \subseteq \bigcup_k I_k$. We allow the empty interval $(a, a)$ of length $0$, so a finite list of intervals is a cover too: fill it up with empty intervals.

::: definition def:omeas-lebesgue-outer (Lebesgue outer measure)
The **Lebesgue outer measure** of a set $E \subseteq \mathbb{R}$ is
$$ m^*(E) = \inf \Big\{ \sum_{k=1}^{\infty} \ell(I_k) : I_1, I_2, \dots \text{ open intervals with } E \subseteq \bigcup_{k=1}^{\infty} I_k \Big\}. $$ {#eq:omeas-outer}
It is a number in $[0, \infty]$, and it is defined for every subset of $\mathbb{R}$.
:::

The sum of lengths may be $\infty$, and then the cover gives no information. Every set has a cover, for example the intervals $(-k, k)$, so the infimum is over a nonempty family.

::: example ex:omeas-opening-set
Take the set $E$ of @fig:omeas-opening, the interval $[0.2, 0.5]$ together with the points $p_n = 0.9 - 0.3 \cdot 2^{-n}$ for $n \ge 0$ and their limit $0.9$. Fix $\delta > 0$. Cover $[0.2, 0.5]$ by $(0.2 - \delta, 0.5 + \delta)$, the point $p_n$ by an open interval of length $\delta 2^{-n}$, and the point $0.9$ by an open interval of length $\delta$. The total length is
$$ 0.3 + 2\delta + \sum_{n=0}^{\infty} \delta 2^{-n} + \delta = 0.3 + 5\delta. $$
So $m^*(E) \le 0.3 + 5\delta$ for every $\delta > 0$, and $m^*(E) \le 0.3$. @thm:omeas-interval below shows that $m^*([0.2, 0.5]) = 0.3$, and since every cover of $E$ also covers $[0.2, 0.5]$, we get $m^*(E) = 0.3$. The points add nothing.
:::

The same trick works for any sequence of points. @fig:omeas-rationals lists the rationals of $[0, 1]$ by denominator, as Chapter 1 did, and puts an interval of length $\varepsilon 2^{-n}$ around the $n$th one.

::: figure fig:omeas-rationals {fig=n6-omeas-rationals width=0.85}
Open intervals around the first eight rationals of $[0, 1]$. Row $n$ is the interval of length $\varepsilon/2^n$ centred at $r_n$, drawn for $\varepsilon = 1$. The lengths halve from row to row, so all the intervals together have the total length $\varepsilon$, however many rationals there are.
:::

::: proposition prop:omeas-countable-null
Every countable set $E \subseteq \mathbb{R}$ has $m^*(E) = 0$. A set $E$ has measure zero in the sense of N3 (@def:leb-measure-zero) if and only if $m^*(E) = 0$.
:::

::: proof
List $E$ as $x_1, x_2, \dots$ (if $E$ is finite, the list is finite). For $\varepsilon > 0$ let $I_n = (x_n - \varepsilon 2^{-n-1}, x_n + \varepsilon 2^{-n-1})$. These intervals cover $E$ and their lengths add up to $\sum_n \varepsilon 2^{-n} = \varepsilon$. So $m^*(E) \le \varepsilon$ for every $\varepsilon > 0$, and $m^*(E) = 0$.

N3 says that $E$ has measure zero if for every $\varepsilon > 0$ there is a cover of $E$ by open intervals of total length less than $\varepsilon$. This says exactly that the infimum in @eq:omeas-outer is $0$.
:::

So $m^*(\mathbb{Q}) = 0$, although $\mathbb{Q}$ is dense in $\mathbb{R}$. Outer measure does not see density. It sees how many intervals a set needs and how long they must be.

## Three properties

::: proposition prop:omeas-outer-properties
The Lebesgue outer measure has these properties.

1. $m^*(\varnothing) = 0$.
2. If $A \subseteq B$, then $m^*(A) \le m^*(B)$.
3. For every sequence of sets $E_1, E_2, \dots$,
$$ m^*\Big(\bigcup_{j=1}^{\infty} E_j\Big) \le \sum_{j=1}^{\infty} m^*(E_j). $$ {#eq:omeas-subadditive}
:::

::: proof
1. The empty interval covers $\varnothing$.
2. Every cover of $B$ is a cover of $A$, so the infimum for $A$ is over a larger family.
3. If some $m^*(E_j) = \infty$, there is nothing to prove. Otherwise fix $\varepsilon > 0$. For each $j$ choose a cover $I_{j,1}, I_{j,2}, \dots$ of $E_j$ with $\sum_k \ell(I_{j,k}) \le m^*(E_j) + \varepsilon 2^{-j}$. All the intervals $I_{j,k}$ together form a countable family that covers $\bigcup_j E_j$. List them in one sequence. A sum of nonnegative terms does not depend on the order, so
$$ m^*\Big(\bigcup_j E_j\Big) \le \sum_j \sum_k \ell(I_{j,k}) \le \sum_j \big(m^*(E_j) + \varepsilon 2^{-j}\big) = \sum_j m^*(E_j) + \varepsilon. $$
Let $\varepsilon \to 0$.
:::

Property 3 is countable subadditivity. The proof spends the error $\varepsilon$ in pieces $\varepsilon 2^{-j}$, one for each set. This pattern comes back many times in the chapter.

Covers move with the set. If $I_k$ covers $E$, then $I_k + x$ covers $E + x = \{e + x : e \in E\}$, with the same lengths, and $r I_k$ covers $r E$ for $r \ne 0$, with lengths multiplied by $|r|$. Both maps can be undone, so
$$ m^*(E + x) = m^*(E), \qquad m^*(rE) = |r| \, m^*(E). $$ {#eq:omeas-translate}

## The outer measure of an interval

Outer measure was built from lengths of open intervals. We still have to check that it gives an interval its length. The bound $m^*([a, b]) \le b - a$ is easy: the single interval $(a - \varepsilon, b + \varepsilon)$ covers $[a, b]$. The other bound says that no clever cover by many intervals can beat one interval, and for that we need compactness.

::: theorem thm:omeas-interval (The outer measure of an interval is its length)
For every interval $I$ with ends $a \le b$, open, closed or half open, $m^*(I) = b - a$. Every unbounded interval has outer measure $\infty$.
:::

::: proof
First let $I = [a, b]$. The cover $(a - \varepsilon, b + \varepsilon)$ gives $m^*([a, b]) \le b - a + 2\varepsilon$ for every $\varepsilon > 0$.

For the other bound let $I_1, I_2, \dots$ be open intervals that cover $[a, b]$. We show $\sum_k \ell(I_k) \ge b - a$. The interval $[a, b]$ is compact, so by the theorem of Heine and Borel (@thm:heine-borel) finitely many of the $I_k$ already cover it. It is enough to show that these finitely many have total length at least $b - a$.

Pick among them an interval $(a_1, b_1)$ that contains $a$. If $b_1 > b$, stop. Otherwise $b_1 \in [a, b]$, so some interval $(a_2, b_2)$ of the finite family contains $b_1$. Then $a_2 < b_1 < b_2$. If $b_2 > b$, stop; otherwise pick $(a_3, b_3)$ that contains $b_2$, and so on. The right ends increase, $b_1 < b_2 < \cdots$, so no interval is picked twice, and the process stops after at most as many steps as the family has intervals, at some $(a_N, b_N)$ with $b_N > b$. Since $a_{i+1} < b_i$ for each $i$,
$$ \sum_{i=1}^{N} (b_i - a_i) = b_N - a_1 + \sum_{i=1}^{N-1} (b_i - a_{i+1}) > b_N - a_1 > b - a. $$
The picked intervals are some of the $I_k$, so $\sum_k \ell(I_k) \ge b - a$. This gives $m^*([a, b]) \ge b - a$.

If $I$ is any bounded interval with ends $a < b$, then $[a + \varepsilon, b - \varepsilon] \subseteq I \subseteq [a, b]$ for small $\varepsilon > 0$, and by monotonicity $b - a - 2\varepsilon \le m^*(I) \le b - a$. An unbounded interval contains intervals $[c, c + n]$ for every $n$, so its outer measure is at least $n$ for every $n$.
:::

N3 proved the bound $\sum_k \ell(I_k) \ge b - a$ as @thm:leb-interval-not-null, by the same chain of intervals. Here it is the step that ties outer measure to length. For example, the interval $[0, 1]$ has outer measure $1$, its rationals have outer measure $0$ (@prop:omeas-countable-null), and by @eq:omeas-subadditive its irrationals have outer measure at least $1 - 0 = 1$. So the irrationals of $[0, 1]$ cannot be covered by intervals of total length less than $1$, although they contain no interval.

## Outer measure is not additive

Outer measure is defined on every set, but it is not a measure. Chapter 1 built a Vitali set $V \subseteq [0, 1)$ with one point from each class of $\mathbb{R}$ modulo $\mathbb{Q}$, and showed that its translates $V + q$ for the rationals $q \in [-1, 1]$ are pairwise disjoint and lie between $[0, 1)$ and $[-1, 2)$. If $m^*$ were countably additive on these sets, then by @eq:omeas-translate all of them would have the same outer measure $m^*(V)$, and
$$ 1 \le \sum_{q} m^*(V + q) = \sum_q m^*(V) \le 3, $$
which is impossible: a sum of countably many copies of one number is $0$ or $\infty$. So there are disjoint sets $A_1, A_2, \dots$ with $m^*(\bigcup A_j) < \sum m^*(A_j)$. The next section finds a large family of sets on which $m^*$ is additive.

## Outer measures in general

The three properties of @prop:omeas-outer-properties are all the next section uses. So we give them a name.

::: definition def:omeas-outer-measure (Outer measure)
An **outer measure** on a set $X$ is a function $\mu^*$ from all subsets of $X$ to $[0, \infty]$ such that $\mu^*(\varnothing) = 0$, $\mu^*(A) \le \mu^*(B)$ whenever $A \subseteq B$, and $\mu^*(\bigcup_j E_j) \le \sum_j \mu^*(E_j)$ for every sequence of subsets $E_j$.
:::

::: example ex:omeas-outer-examples
1. The Lebesgue outer measure $m^*$ is an outer measure on $\mathbb{R}$.
2. The counting function, $\mu^*(E)$ the number of points of $E$ (or $\infty$), is an outer measure on any set.
3. On a set $X$ with at least two points, let $\mu^*(\varnothing) = 0$ and $\mu^*(E) = 1$ for every nonempty $E$. This is an outer measure: a union of sets is empty only if all of them are.
4. On $\mathbb{R}$, let $\mu^*(E) = 0$ if $E$ is countable and $\mu^*(E) = 1$ if not. A countable union of countable sets is countable, so subadditivity holds.
:::

The construction of $m^*$ works for any family of covering sets. Let $\mathcal{C}$ be a family of subsets of $X$ that contains $\varnothing$, and let $\rho : \mathcal{C} \to [0, \infty]$ with $\rho(\varnothing) = 0$. Suppose that every set $E \subseteq X$ is covered by some sequence in $\mathcal{C}$. Set
$$ \mu^*(E) = \inf \Big\{ \sum_{k} \rho(C_k) : C_k \in \mathcal{C}, \ E \subseteq \bigcup_k C_k \Big\}. $$ {#eq:omeas-outer-from-cover}

::: proposition prop:omeas-outer-from-cover
The function $\mu^*$ of @eq:omeas-outer-from-cover is an outer measure on $X$, and $\mu^*(C) \le \rho(C)$ for every $C \in \mathcal{C}$.
:::

::: proof
The proof of @prop:omeas-outer-properties uses only that covers can be put together and that every set has a cover; replace $\ell$ by $\rho$. The set $C$ covers itself, so $\mu^*(C) \le \rho(C)$.
:::

The inequality $\mu^*(C) \le \rho(C)$ can be strict: if $\rho$ is too large on some set, covers by smaller sets win. For intervals and length, @thm:omeas-interval says that equality holds. @sec:omeas-extension finds a condition on $\rho$ that gives equality in general.

::: check chk:omeas-outer
1. Use covers to show that $m^*(\{1/n : n \ge 1\} \cup [2, 5]) = 3$.
2. Why does the proof of @thm:omeas-interval need the finite subcover? Where would the chain of intervals break for an infinite family?
3. Let $\mu^*(E) = 0$ for finite $E \subseteq \mathbb{N}$ and $\mu^*(E) = 1$ for infinite $E$. Is $\mu^*$ an outer measure on $\mathbb{N}$?
:::
