---
title: Admissible sequences
---

Let $T$ be a nonempty set with a distance $d$, as in Chapter 10. For a finite set $V \subseteq T$ we write $d(t, V) = \min_{s \in V} d(s, t)$.

::: definition def:gnc-gamma (Admissible sequence and $\gamma_2$) {lean="none: a new tie, planned for this chapter"}
An **admissible sequence** of $T$ is a sequence $T_0 \subseteq T_1 \subseteq T_2 \subseteq \cdots$ of subsets of $T$ with
$$ \lvert T_0 \rvert = 1 , \qquad 1 \le \lvert T_n \rvert \le 2^{2^n} \quad (n \ge 1) . $$
The **$\gamma_2$ functional** of $T$ is the number
$$ \gamma_2(T, d) = \inf \, \sup_{t \in T} \, \sum_{n=0}^\infty 2^{n/2} d(t, T_n) \in [0, \infty] , $$ {#eq:gnc-gamma}
where the infimum is over all admissible sequences of $T$.
:::

The index $2$ belongs to the exponent of the tail $e^{-u^2}$. The numbers $2^{2^n}$ satisfy $2^{2^n} \cdot 2^{2^n} = 2^{2^{n+1}}$. So the pairs of points of the level $n$ are not more than the level $n + 1$ allows, and a shift of the index by $1$ costs only the factor $\sqrt2$. @fig:gnc-sequence shows the first sets for a region with a thin part.

::: figure fig:gnc-sequence {fig=p8-gnc-sequence width=1.0 panels=3}
The sets $T_0$, $T_1$ and $T_2$ of an admissible sequence for a region in the plane, with $1$, $4$ and $16$ points. Each segment joins a small point of the region to the nearest point of the set. Only some points of the region are shown.
:::

If $T_0 = \{t_0\}$, the term $n = 0$ of the sum is $d(t, t_0)$. The distance of two points is at most the sum of their distances from $t_0$, so
$$ \Delta(T) \le 2 \, \gamma_2(T, d) . $$ {#eq:gnc-diameter}
If $T$ has one point, or if $d(s, t) = 0$ for all $s, t \in T$, then $\gamma_2(T, d) = 0$. If $T$ is not bounded, then $\gamma_2(T, d) = \infty$.

## The upper bound

::: theorem thm:gnc-upper (Bound by generic chaining) {lean="none: it needs the sub-Gaussian norm, which Mathlib does not have"}
Let $(X_t)_{t \in T}$ have sub-Gaussian increments for $d$ with the constant $K$. Then
$$ \mathbb{E} \sup_{s, t \in T} \lvert X_s - X_t \rvert \le 7 K \, \gamma_2(T, d) . $$ {#eq:gnc-upper-pairs}
If the process is centred, then
$$ \mathbb{E} \sup_{t \in T} X_t \le 3.5 \, K \, \gamma_2(T, d) . $$ {#eq:gnc-upper}
If @eq:chn-exponential holds, then $K$ can be replaced by $\sqrt2$ in both bounds.
:::

For an infinite $T$ the supremum in @eq:gnc-upper-pairs follows the rule @eq:chn-sup-finite: the left side is the supremum of the means over all finite subsets of $T$. For a separable process it is the mean of the supremum. The process in @eq:gnc-upper-pairs need not be centred, and Section 12.7 uses this.

The idea: at the level $n$ all links may be longer than normal by one common factor $u$. The level $n$ has at most $2^{(3/2) 2^n}$ links, and the factor $2^{n/2}$ in the threshold beats this number for all $n$ with one $u$.

::: proof
We may assume that $\gamma_2(T, d) < \infty$. Take an admissible sequence with $S = \sup_t \sum_n 2^{n/2} d(t, T_n) < \infty$. For $t \in T$ let $\pi_n(t)$ be a point of $T_n$ with $d(t, \pi_n(t)) = d(t, T_n)$. So $\pi_0(t) = t_0$ for all $t$.

*The good event.* Let $u > 0$. A link of the level $n \ge 1$ is a pair $(v, w) \in T_n \times T_{n-1}$. There are at most $2^{2^n} \cdot 2^{2^{n-1}} = 2^{(3/2) 2^n}$ such pairs. By @thm:sgv-equivalence
$$ \mathbb{P}\big( \lvert X_v - X_w \rvert > u K 2^{n/2} d(v, w) \big) \le 2 e^{-u^2 2^n} . $$
For $d(v, w) = 0$ this holds because $X_v = X_w$ almost surely. So the probability that one of these inequalities fails for some link of some level is at most
$$ G(u) = 2 \sum_{n=1}^\infty 2^{(3/2) 2^n} e^{-u^2 2^n} = 2 \sum_{n=1}^\infty \exp\Big( - 2^n \big( u^2 - \tfrac32 \log 2 \big) \Big) . $$ {#eq:gnc-failure}

*One point.* Suppose that no link fails. For $t \in T$ and $m \ge 1$
$$ \lvert X_{\pi_m(t)} - X_{t_0} \rvert \le \sum_{n=1}^m \lvert X_{\pi_n(t)} - X_{\pi_{n-1}(t)} \rvert \le u K \sum_{n=1}^m 2^{n/2} \big( d(t, T_n) + d(t, T_{n-1}) \big) \le (1 + \sqrt2) \, u K S , $$ {#eq:gnc-chain}
because $2^{n/2} = \sqrt2 \cdot 2^{(n-1)/2}$. The right side does not depend on $t$ or $m$.

*The limit.* We have $d(t, T_m) \le 2^{-m/2} S$. So $\mathbb{P}( \lvert X_t - X_{\pi_m(t)} \rvert > 2^{-m/4} K S ) \le 2 \exp(-2^{m/2})$, and the sum over $m$ is finite. By @thm:borel-cantelli-first $X_{\pi_m(t)} \to X_t$ almost surely, for each fixed $t$.

*The mean.* Let $F \subseteq T$ be finite and $Z = \max_{t \in F} \lvert X_t - X_{t_0} \rvert$. By the last two steps $\mathbb{P}(Z > (1 + \sqrt2) u K S) \le \min(1, G(u))$. A numerical integration gives
$$ \mathbb{E} Z \le (1 + \sqrt2) K S \int_0^\infty \min(1, G(u)) \, du < 3.4 \, K S . $$
For $s, t \in F$ we have $\lvert X_s - X_t \rvert \le 2Z$. In the centred case $\mathbb{E} \max_F X_t = \mathbb{E} \max_F (X_t - X_{t_0}) \le \mathbb{E} Z$. Take the supremum over $F$ and then the infimum over the admissible sequences.

If @eq:chn-exponential holds, then $\mathbb{P}(\lvert X_v - X_w \rvert \ge \sqrt2 \, x \, d(v, w)) \le 2 e^{-x^2}$ by Chernoff's bound. This is the tail that the proof uses, with $\sqrt2$ in place of $K$.
:::

For the points of @ex:gnc-first-points this gives $\mathbb{E} \max_k X_k \le 3.5 \cdot \sqrt2 \cdot 5.8 < 29$ for every $n$. The union bound of @prop:chn-gap gives $2.1$. The constant is bad, but the bound is finite for all $n$ together.

As in @thm:chn-tails, a large deviation costs only the diameter.

::: corollary cor:gnc-tail (Tail and second moment) {lean="none: it rests on thm:gnc-upper"}
Let $(X_t)_{t \in T}$ be a separable process with sub-Gaussian increments for $d$ with the constant $K$, let $\gamma_2(T, d) < \infty$ and $Y = \sup_{s, t} \lvert X_s - X_t \rvert$. For each $u \ge 0$, with an exception of probability at most $2 e^{-u^2}$,
$$ Y \le 9 K \big( \gamma_2(T, d) + u \, \Delta(T) \big) . $$ {#eq:gnc-tail}
Moreover $( \mathbb{E} Y^2 )^{1/2} \le 40 K \, \gamma_2(T, d)$.
:::

The links of the first levels, with $2^n < u^2$, are replaced by one link from $t_0$ (@exr:gnc-tail).

## Comparison with the entropy integral

::: proposition prop:gnc-dudley ($\gamma_2$ is at most the entropy integral) {lean="none: a tie would need covering numbers with open balls"}
For every nonempty set $T$ with a distance $d$
$$ \gamma_2(T, d) \le 9 \int_0^\infty \sqrt{\log N(T, d, \varepsilon)} \, d\varepsilon . $$
:::

The proof takes nets with $2^{2^n}$ points and the least possible radius (@exr:gnc-dudley). So @thm:gnc-upper contains @thm:chn-dudley, up to the constant. @ex:gnc-first-points shows that the converse is false. For many sets both numbers have the same order.

::: example ex:gnc-equal ($N$ points with equal distances)
Let $T$ have $N \ge 2$ points, and let all distances between two of them be $a$. The entropy integral is $a \sqrt{\log N}$. An admissible sequence can reach all points at the first level $n$ with $2^{2^n} \ge N$, and before this level some point has the distance $a$ from $T_n$. So $\gamma_2(T, d)$ is $a$ times the sum of $2^{n/2}$ over the levels before, which has the order $a \sqrt{\log N}$ (@exr:gnc-equal). For $a = \sqrt2$ the Gaussian process with these distances is $g_1, \ldots, g_N$, and its mean maximum is about $\sqrt{2 \log N}$. For $N = 1{,}000$ the four numbers are
$$ \sqrt{2 \log N} = 3.72 , \quad \sqrt2 \, \sqrt{\log N} = 3.72 , \quad \gamma_2(T, d) = 10.24 , \quad \mathbb{E} \max_{i \le N} g_i = 3.24 . $$
:::

When the set looks the same from each of its points, one radius is right for all of them. The next example is a set with thick and thin parts.

::: example ex:gnc-tree (A tree with leaves of different depth)
Let $h \ge 1$. A tree has the inner nodes $v_0, \ldots, v_h$, and $v_{k+1}$ is a child of $v_k$. In addition $v_k$ has $2^{2^k}$ leaves as children, and $v_h$ has one more leaf $x$. Let $T$ be the set of all leaves. The distance of two leaves is $2^{-k/2}$ if their paths from the root separate at $v_k$.

Let $T_0 = \{x\}$, and for $n \ge 1$ let $T_n$ hold $x$ and the leaves of $v_0, \ldots, v_{n-1}$. Then $\lvert T_n \rvert \le 1 + 2^{2^0} + \cdots + 2^{2^{n-1}} \le 2^{2^n}$. A leaf of $v_k$ has the distance $2^{-k/2}$ from $x$, and it is in $T_n$ for $n > k$. So its sum is
$$ \sum_{n=0}^k 2^{n/2} \, 2^{-k/2} = 1 + 2^{-1/2} + \cdots + 2^{-k/2} < 3.42 . $$
Hence $\gamma_2(T, d) < 3.42$ for every $h$. By @eq:gnc-diameter it is at least $\frac12$, so no sequence is better by more than the factor $7$. The entropy integral grows with $h$: for $2^{-k/2} < \varepsilon \le 2^{-(k-1)/2}$ each leaf of $v_{k-1}$ needs its own ball, so $\sqrt{\log N(\varepsilon)} \ge \sqrt{\log 2} \cdot 2^{(k-1)/2}$, and each $k \le h$ adds at least $\sqrt{\log 2} \, (1 - 2^{-1/2}) = 0.24$.
:::

@fig:gnc-two-sums shows the numbers $2^{n/2} d(t, T_n)$ of this example in a table. The entropy bound adds the largest number of each column. Generic chaining adds each row and takes the largest sum.

::: figure fig:gnc-two-sums {fig=p8-gnc-two-sums width=0.8}
The numbers $2^{n/2} d(t, T_n)$ for a leaf $t$ of $v_k$ in @ex:gnc-tree with $h = 3$. Below the table is the largest number of each column, and on the right is the sum of each row. The sum of the column maxima is $4$, and the largest row sum is $2.56$.
:::

## Partitions

The lower bound of Section 12.5 builds sets from the top down, by cutting. For this the following form is better. An *admissible sequence of partitions* of $T$ is a sequence $\mathcal{A}_0, \mathcal{A}_1, \ldots$ of partitions of $T$ with $\mathcal{A}_0 = \{T\}$ and $\lvert \mathcal{A}_n \rvert \le 2^{2^n}$, such that each part of $\mathcal{A}_{n+1}$ lies in a part of $\mathcal{A}_n$. We write $A_n(t)$ for the part of $\mathcal{A}_n$ that holds $t$.

::: proposition prop:gnc-partitions (Points and partitions) {lean="none: a tie is possible after the one for def:gnc-gamma"}
There is a universal constant $C$ with
$$ \gamma_2(T, d) \le \inf \, \sup_{t \in T} \, \sum_{n=0}^\infty 2^{n/2} \Delta(A_n(t)) \le C \, \gamma_2(T, d) , $$ {#eq:gnc-partitions}
where the infimum is over all admissible sequences of partitions of $T$.
:::

For the left inequality choose one point in each part. A part of $\mathcal{A}_n$ with the chosen point $s$ is cut into parts of $\mathcal{A}_{n+1}$, and the one that holds $s$ keeps $s$. So the chosen sets increase, and $d(t, T_n) \le \Delta(A_n(t))$. The right inequality is @exr:gnc-partitions: the parts are given by the nearest point of $T_n$ and by the size of the distance from it.

::: check chk:gnc-gamma
1. Find $\gamma_2(T, d)$ for the three points $0, 1, 3$ on the line.
2. In the proof of @thm:gnc-upper, where is $\lvert T_n \rvert \le 2^{2^n}$ used? What fails for $\lvert T_n \rvert \le 2^{4^n}$?
3. Does the proof of @thm:gnc-upper use that $T_n \subseteq T_{n+1}$?
:::
