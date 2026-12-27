---
title: Intervals and nested intervals
---

Bisection traps $\sqrt{2}$ in shorter and shorter intervals, each inside the one before. The decimal expansion does the same with intervals of length $1$, $0.1$, $0.01$, and so on. This section proves that such a chain of intervals always closes in on a real number, and on exactly one when the lengths shrink to 0.

## Intervals

::: definition def:reals-interval (Interval)
Let $a \le b$ be real numbers. The bounded **interval** sets with ends $a$ and $b$ are
$$ \begin{gathered} [a, b] = \{ x : a \le x \le b \}, \quad (a, b) = \{ x : a < x < b \}, \\[4pt] [a, b) = \{ x : a \le x < b \}, \quad (a, b] = \{ x : a < x \le b \} . \end{gathered} $$
The first is closed, the second is open, and the length of each is $b - a$. The unbounded intervals are the rays
$$ [a, \infty) = \{ x : x \ge a \}, \quad (a, \infty) = \{ x : x > a \}, \quad (-\infty, b] = \{ x : x \le b \}, \quad (-\infty, b) = \{ x : x < b \}, $$
and $(-\infty, \infty) = \mathbb{R}$.
:::

::: lean def:reals-interval
:::

The symbol $\infty$ is not a real number. In $[a, \infty)$ it only says that the set has no right end. A square bracket says that the end belongs to the set, and a round bracket says that it does not. By @eq:reals-abs-interval, the open interval $(c - r, c + r)$ is the set of $x$ with $\lvert x - c \rvert < r$, and the closed interval $[c - r, c + r]$ is the set with $\lvert x - c \rvert \le r$.

The supremum of $[a, b)$ is $b$, and $b$ is not in the set; the supremum of $[a, b]$ is $b$, and it is the maximum. The interval $(a, a) = \varnothing$ is empty, and $[a, a] = \{a\}$ is one point.

## Nested intervals

A chain of intervals $I_1 \supseteq I_2 \supseteq I_3 \supseteq \dots$, each inside the one before, is called nested.

::: proposition prop:reals-nested-intervals (Nested interval property)
Let $I_n = [a_n, b_n]$, for $n = 1, 2, 3, \dots$, be closed bounded intervals with $I_1 \supseteq I_2 \supseteq I_3 \supseteq \dots$. Then the intersection of all $I_n$ is not empty. It is the interval $[\sup_n a_n, \inf_n b_n]$. If for each $\varepsilon > 0$ some $I_n$ has length less than $\varepsilon$, the intersection is exactly one point.
:::

::: proof
Nested means $a_1 \le a_2 \le a_3 \le \dots$ and $b_1 \ge b_2 \ge b_3 \ge \dots$, with $a_n \le b_n$. First, each left end lies below each right end: for $n$ and $m$ let $k$ be the larger of the two, so that $a_n \le a_k \le b_k \le b_m$.

So the set $\{a_n\}$ is nonempty and each $b_m$ is an upper bound of it. By completeness it has a supremum $s$, and $s \le b_m$ for each $m$, because $s$ is the least upper bound. Also $a_n \le s$ for each $n$. So $a_n \le s \le b_n$, and $s$ lies in every $I_n$.

In the same way $t = \inf_m b_m$ lies in every $I_n$, and $s \le t$ because $s$ is a lower bound of $\{b_m\}$. A point $x$ lies in all $I_n$ when $a_n \le x \le b_n$ for all $n$, that is when $x$ is an upper bound of the $a_n$ and a lower bound of the $b_n$, that is when $s \le x \le t$.

Suppose now that the lengths can be made smaller than any $\varepsilon > 0$. If $s < t$, take $\varepsilon = t - s$: some $I_n$ has $b_n - a_n < t - s$, but $I_n$ contains both $s$ and $t$, so $b_n - a_n \ge t - s$. This is a contradiction, so $s = t$ and the intersection is $\{s\}$.
:::

::: lean prop:reals-nested-intervals
:::

All three conditions are needed. @fig:reals-nested-intervals shows what goes wrong without them.

::: figure fig:reals-nested-intervals {fig=n1-nested-intervals width=1}
Nested intervals. (a) Closed intervals $I_1 \supseteq I_2 \supseteq \dots$; the left ends climb, the right ends come down, and the point $s = \sup a_n$ lies in all of them. (b) The open intervals $(0, 1/n)$ are nested too, but no point lies in all of them: they close in on 0, and 0 is in none.
:::

::: example ex:reals-nested-fail (When the intersection is empty)
1. Open intervals: $(0, 1)$, $(0, \tfrac12)$, $(0, \tfrac13)$ and so on are nested. A point $x$ in all of them has $x > 0$ and $x < 1/n$ for every $n$, which @cor:reals-one-over-n forbids. So the intersection is empty.
2. Unbounded intervals: $[1, \infty) \supseteq [2, \infty) \supseteq [3, \infty) \supseteq \dots$ have an empty intersection, by @thm:reals-archimedean.
3. Rational intervals: the bisection intervals of @alg:reals-bisection-sqrt, taken in $\mathbb{Q}$, are nested closed bounded intervals of $\mathbb{Q}$. Their only common point in $\mathbb{R}$ is $\sqrt{2}$, so in $\mathbb{Q}$ they have no common point. The property fails in $\mathbb{Q}$ because the supremum in the proof may not exist there.
:::

Item 3 shows that the nested interval property is a form of completeness. @exr:reals-nested-implies-complete proves the converse: an Archimedean ordered field with the nested interval property is complete. With the property, bisection gives a second proof of @thm:reals-nth-root for $n = 2$. The bisection intervals for $\sqrt{x}$ are nested, and their lengths $(b - a)/2^k$ become smaller than any $\varepsilon$, so they meet in one point $y$. @exr:reals-bisection-proof shows that $y^2 = x$.

## Decimal expansions

A decimal expansion is a chain of nested intervals with lengths $10^{-k}$. Take $x = \sqrt{2}$. Its integer part is 1, so $x \in [1, 2]$. Its first decimal is the largest digit $d$ with $1 + d/10 \le x$, which is 4, so $x \in [1.4, 1.5]$. The next one is 1, so $x \in [1.41, 1.42]$, and so on.

In general, for $x \ge 0$ let $D_k = \lfloor 10^k x \rfloor / 10^k$, the number $x$ cut off after $k$ decimals. Then
$$ D_k \le x < D_k + 10^{-k} , $$
and the intervals $[D_k, D_k + 10^{-k}]$ are nested, because cutting off after $k + 1$ decimals keeps the first $k$. Their lengths shrink to 0, so $x$ is their only common point. The $k$-th decimal is $d_k = 10^k (D_k - D_{k-1})$, a digit from 0 to 9, and we write $x = d_0 . d_1 d_2 d_3 \dots$, where $d_0 = \lfloor x \rfloor$.

Conversely, each list of digits $d_0 . d_1 d_2 \dots$ is the decimal expansion of a real number: the intervals $[D_k, D_k + 10^{-k}]$ with $D_k = d_0 . d_1 \dots d_k$ are nested, because $D_{k+1} + 10^{-(k+1)} \le D_k + 10^{-k}$ (the digit $d_{k+1}$ is at most 9). So by @prop:reals-nested-intervals they meet in one point. Two lists can give the same point: the intervals for $0.999\dots$ are $[0.9, 1]$, $[0.99, 1]$, $[0.999, 1]$ and so on, and their only common point is 1. So $0.999\dots = 1$, and the cut-off rule above picks the expansion $1.000\dots$.

::: example ex:reals-decimal-intervals (The decimals of 1/7)
For $x = 1/7$, the first cut-offs are $D_1 = 0.1$, $D_2 = 0.14$, $D_3 = 0.142$, $D_4 = 0.1428$, since $10^4/7 = 1428.57\dots$. The digits repeat with period 6: $1/7 = 0.142857\,142857\dots$. F1, Chapter 11 shows that the decimals of each rational number repeat in the end. So a decimal expansion that never repeats is an irrational number. An example is $0.101001000100001\dots$, with one more 0 in each block.
:::

::: check chk:nested-intervals
1. Write the sets $\{x : \lvert x - 3 \rvert \le 0.5\}$ and $\{x : x^2 < 4\}$ as intervals.
2. What is the intersection of the intervals $[-1/n, 1/n]$ for $n = 1, 2, 3, \dots$?
3. Find the first three nested decimal intervals of $x = 2/3$.
:::
