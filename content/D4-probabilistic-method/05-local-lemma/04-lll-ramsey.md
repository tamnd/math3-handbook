---
title: Ramsey numbers and arithmetic progressions
---

A random coloring of the edges of $K_n$ gives one event for each $k$-set of vertices. Two such events share an edge of $K_n$ only when the $k$-sets share two vertices, and that is rare. J. Spencer used this in 1977 to improve the lower bounds for [[ramsey-number|Ramsey numbers]] [@spencer1977].

## The diagonal Ramsey numbers

::: theorem thm:lll-ramsey (Spencer's bound for $R(k, k)$) {lean="none: rests on the local lemma, and Ramsey numbers are not in Mathlib"}
Let $k \ge 3$ and $n \ge k$. If
$$ e \Big( \binom{k}{2} \binom{n}{k - 2} + 1 \Big) 2^{1 - \binom{k}{2}} \le 1 , $$ {#eq:lll-ramsey}
then $R(k, k) > n$. As a consequence, $R(k, k) \ge \big( \sqrt{2}/e + o(1) \big) \, k \, 2^{k/2}$ as $k \to \infty$.
:::

::: proof
Color each edge of $K_n$ red or blue, independently and uniformly. For a set $S$ of $k$ vertices let $A_S$ be the event that the $\binom{k}{2}$ edges inside $S$ have one color. Then $\mathbb{P}(A_S) = 2^{1 - \binom{k}{2}}$. The event $A_S$ is determined by the colors of the edges inside $S$, and two sets $S$ and $T$ share an edge exactly when $|S \cap T| \ge 2$. A set $T \ne S$ with $|S \cap T| \ge 2$ contains a pair of $S$ and $k - 2$ other vertices, so there are at most $\binom{k}{2} \binom{n}{k-2}$ such sets. By @lem:lll-variables and @cor:lll-symmetric, @eq:lll-ramsey gives a coloring of $K_n$ with no monochromatic $K_k$, so $R(k, k) > n$ by @def:ramsey-number.

For the asymptotic bound fix $c < \sqrt{2}/e$ and let $n = \lfloor c \, k \, 2^{k/2} \rfloor$. We use $\binom{k}{2} \le k^2/2$, $\binom{n}{k-2} \le n^{k-2}/(k-2)!$ and $m! \ge (m/e)^m$. Then $n^{k-2} \le c^{k-2} k^{k-2} 2^{k(k-2)/2}$, and the exponents of 2 add up to $k(k-2)/2 + 1 - k(k-1)/2 = 1 - k/2$. So
$$ e \binom{k}{2} \binom{n}{k-2} 2^{1 - \binom{k}{2}} \le e \, k^2 \, (ce)^{k-2} \Big( \frac{k}{k-2} \Big)^{k-2} 2^{-k/2} \le \frac{e^3}{2} \, k^2 \Big( \frac{ce}{\sqrt{2}} \Big)^{k-2} , $$
since $(1 + 2/(k-2))^{k-2} \le e^2$. As $ce/\sqrt{2} < 1$, the right side tends to 0. The term $e \, 2^{1 - \binom{k}{2}}$ tends to 0 too. So @eq:lll-ramsey holds for all large $k$, and $R(k, k) > n \ge c \, k \, 2^{k/2} - 1$.
:::

The first moment gives $R(k, k) > (1 + o(1)) \, k \, 2^{k/2}/(e \sqrt{2})$ (@prop:fmm-ramsey-sharper), and deletion gives $(1 + o(1)) \, k \, 2^{k/2}/e$ (@cor:altr-ramsey-asymptotic). The local lemma gains a factor 2 over the first and $\sqrt{2}$ over the second. The upper bound $\binom{2k-2}{k-1}$ of @thm:ramsey-upper-bound is exponentially larger, so the factor is small next to the gap.

::: example ex:lll-ramsey-twenty (The bounds for $k = 20$)
For $k = 20$ the exact number of other 20-sets that share at least two vertices with a given one is
$$ d = \sum_{i=2}^{19} \binom{20}{i} \binom{n - 20}{20 - i} . $$
With this $d$ in @eq:lll-symmetric the largest $n$ is 7753. The first moment @eq:fmm-ramsey-mean gives 5817, and the deletion bound @eq:altr-ramsey-deletion gives $R(20, 20) > 7446$. For $k = 10$ the local lemma, the first moment and deletion give 104, 100 and 115, and deletion is the best. @fig:lll-ramsey shows that the local lemma gives the best bound for $17 \le k \le 100$.
:::

::: figure fig:lll-ramsey {fig=d4-lll-ramsey width=1}
Three lower bounds $n < R(k, k)$ for $4 \le k \le 100$, divided by $k \, 2^{k/2}$: the first moment (@eq:fmm-ramsey-mean), deletion (@eq:altr-ramsey-deletion) and the local lemma. The local lemma uses the exact number $d$ of other $k$-sets that share two or more vertices with a given one. The dashed lines are the limits $1/(e\sqrt{2}) \approx 0.260$, $1/e \approx 0.368$ and $\sqrt{2}/e \approx 0.520$. The local lemma gives the largest bound for $17 \le k \le 100$, and at $k = 100$ the ratios are 0.267, 0.370 and 0.478.
:::

## The numbers R(3, k)

For $R(3, k)$ the two kinds of bad events have different sizes: a triangle has 3 edges and a $k$-set has $\binom{k}{2}$. The general lemma gives them different weights. Chapter 2 proved $R(3, k) > \frac{1}{300} (k/\ln k)^{3/2}$ by deletion (@prop:altr-r3k). The local lemma raises the exponent to 2.

::: proposition prop:lll-r3k (The local lemma for $R(3, k)$) {lean="none: rests on the local lemma"}
For every integer $n \ge 3$, $R(3, \lceil 20 \sqrt{n} \ln n \rceil) > n$. As a consequence, $R(3, k) > k^2/(1700 \ln^2 k)$ for every $k \ge 2$ with $k^2/(1700 \ln^2 k) \ge 3$.
:::

::: proof
Let $k = \lceil 20 \sqrt{n} \ln n \rceil$. If $k \ge n$, color one edge of $K_n$ red and the others blue. There is no red triangle, and no blue $K_k$, since $k \ge n$ and one edge is red. So let $k < n$.

Color each edge of $K_n$ red with probability $p = 1/(5 \sqrt{n})$, independently. For a set $T$ of 3 vertices let $A_T$ be the event that $T$ spans a red triangle. For a set $S$ of $k$ vertices let $B_S$ be the event that all edges inside $S$ are blue. Then
$$ \mathbb{P}(A_T) = p^3 , \qquad \mathbb{P}(B_S) = (1 - p)^{\binom{k}{2}} \le e^{-p \binom{k}{2}} . $$
Join two events when their sets share two or more vertices; by @lem:lll-variables this is a dependency graph of events. An event $A_T$ has fewer than $3n$ neighbors $A_{T'}$, and at most $N = \binom{n}{k}$ neighbors $B_S$. A triangle that shares two or three vertices with $S$ has two vertices in $S$ and the third outside, or all three in $S$. So an event $B_S$ has at most $\binom{k}{2}(n - k) + \binom{k}{3} \le \binom{k}{2} n < k^2 n/2$ neighbors $A_T$, and at most $N$ neighbors $B_{S'}$.

Give each $A_T$ the weight $y = 5p^3$ and each $B_S$ the weight $z = 1/N$. Since $k < n$ we have $N \ge n \ge 3$, so $(1 - z)^N \ge 1/4$. By Bernoulli's inequality $(1 - y)^{3n} \ge 1 - 15 p^3 n = 1 - \frac{3}{25 \sqrt{n}} \ge \frac{4}{5}$. So the condition @eq:lll-general for $A_T$ holds:
$$ y (1 - y)^{3n} (1 - z)^N \ge 5p^3 \cdot \frac{4}{5} \cdot \frac{1}{4} = p^3 . $$
For $B_S$ we use $1 - y \ge e^{-2y}$, valid for $0 \le y \le 1/2$, and $N \le n^k$:
$$ z (1 - y)^{k^2 n/2} (1 - z)^N \ge \frac{1}{4} \, n^{-k} e^{-y k^2 n} = \frac{1}{4} \exp\Big( -k \ln n - \frac{k^2}{25 \sqrt{n}} \Big) . $$
This is at least $e^{-p \binom{k}{2}} = \exp\big( -k(k - 1)/(10 \sqrt{n}) \big)$ when
$$ \frac{k(k - 1)}{10 \sqrt{n}} - \frac{k^2}{25 \sqrt{n}} \ge k \ln n + \ln 4 , \quad \text{that is} \quad \frac{3k/50 - 1/10}{\sqrt{n}} \ge \ln n + \frac{\ln 4}{k} . $$
Since $k \ge 20 \sqrt{n} \ln n$, the term $(3k/50)/\sqrt{n}$ is at least $1.2 \ln n$. For $n \ge 3$ we have $k \ge 39$ and $0.2 \ln n \ge 0.21 > 1/(10 \sqrt{n}) + \ln 4/k$. So the inequality holds, and @thm:lll-general gives a coloring with no red triangle and no blue $K_k$. Hence $R(3, k) > n$.

For the consequence let $X = k^2/(1700 \ln^2 k) \ge 3$ and $n = \lfloor X \rfloor \ge 3$. Since $X \le k^2$, we have $\ln n \le 2 \ln k$, and
$$ 20 \sqrt{n} \ln n \le 20 \cdot \frac{k}{\sqrt{1700} \ln k} \cdot 2 \ln k = \frac{40 k}{\sqrt{1700}} < k . $$
So $k' = \lceil 20 \sqrt{n} \ln n \rceil \le k$. A coloring with no blue $K_{k'}$ has no blue $K_k$, so $R(3, k) \ge R(3, k') > n$, and $R(3, k) \ge n + 1 > X$.
:::

The constant 1700 is far from the best, and the true order of $R(3, k)$ is $k^2/\ln k$ [@alon2016]. The proof shows why the general lemma helps: one symmetric bound $p$ for all events would have to cover the triangles, whose events are many and likely.

## Van der Waerden numbers

Write $W(k)$ for the least $n$ such that every coloring of $[n] = \{1, \dots, n\}$ in two colors has a monochromatic $k$-term arithmetic progression. It exists by @thm:van-der-waerden.

::: proposition prop:lll-van-der-waerden (A lower bound for $W(k)$) {lean="none: rests on the local lemma"}
For every $k \ge 2$,
$$ W(k) > \Big\lfloor \frac{2^{k - 1} (k - 1)}{e k^2} \Big\rfloor . $$
:::

::: proof
Let $n$ be the integer on the right; if $n = 0$ there is nothing to prove. Color $[n]$ in two colors, independently and uniformly, and for each $k$-term progression $P \subseteq [n]$ let $A_P$ be the event that $P$ is monochromatic, so $\mathbb{P}(A_P) = 2^{1 - k}$. A progression $a, a + r, \dots, a + (k - 1) r$ inside $[n]$ has $r \le (n - 1)/(k - 1)$. A fixed number $x$ is the term number $t$ of at most one progression for each $r$, so $x$ lies in at most $k(n - 1)/(k - 1)$ progressions. The $k$ terms of $P$ lie in at most $k^2 (n - 1)/(k - 1)$ progressions, $P$ among them. By @lem:lll-variables the graph that joins progressions that meet is a dependency graph of events, with $d + 1 < k^2 n/(k - 1)$. Then
$$ e \, 2^{1 - k} (d + 1) < \frac{e k^2 n}{2^{k - 1} (k - 1)} \le 1 , $$
and @cor:lll-symmetric gives a coloring of $[n]$ with no monochromatic $k$-term progression.
:::

The bound grows like $2^k/(2ek)$. The first moment method gives a bound of the order $2^{k/2} \sqrt{k}$ (@chk:lll-ramsey). For small $k$ the first moment is better: the largest $n$ with fewer than one monochromatic progression on average is 100 for $k = 10$, while @prop:lll-van-der-waerden gives 16. The local lemma wins from $k = 18$ on; for $k = 20$ the two bounds are 4473 and 9161. For $k = 4$ the proposition gives 0, while $W(4) = 35$ (@fig:lll-vdw).

::: figure fig:lll-vdw {fig=d4-lll-vdw width=1}
A coloring of $[34]$ in two colors with no monochromatic 4-term arithmetic progression, in two rows of 17. It is the first coloring that a backtracking search finds when it gives 1 the first color and tries the first color before the second. The same search finds no such coloring of $[35]$, so $W(4) = 35$.
:::

::: check chk:lll-ramsey
1. Why does @thm:lll-ramsey give nothing for $k = 4$?
2. In the proof of @prop:lll-r3k, why is the weight of $B_S$ so much smaller than that of $A_T$?
3. Show that the number of $k$-term progressions in $[n]$ is less than $n^2/(2(k - 1))$, and deduce from the first moment that $W(k) > \sqrt{(k - 1) \, 2^{k}}$.
:::
