---
title: The shift
---

Deleting the first symbol of a sequence is a map of $\Sigma_N$ to itself. This map, the shift, is the model of all the chaotic maps of the chapter. Its periodic points can be listed, and one of its orbits can be written down that comes close to every point.

## The shift map

::: definition def:symb-shift (The shift)
The **shift map** $\sigma \colon \Sigma_N \to \Sigma_N$ deletes the first symbol of a sequence:
$$ \sigma(s_0 s_1 s_2 \ldots) = s_1 s_2 s_3 \ldots . $$
:::

So $\sigma^n(s)_i = s_{i + n}$: the iterate $\sigma^n$ deletes the first $n$ symbols. The binary form @eq:orb-doubling-binary of the doubling map of Chapter 1 is the shift on $\Sigma_2$, read through the binary digits; @sec:symb-markov makes this precise. Through the homeomorphism $h$ of @prop:symb-cantor, the shift on $\Sigma_2$ becomes the map $g$ of the Cantor set with $g(x) = 3x$ on $[0, \frac13]$ and $g(x) = 3x - 2$ on $[\frac23, 1]$, as in @fig:symb-shift. Indeed, $h(\sigma(s)) = 3 h(s) - 2 s_0$.

::: figure fig:symb-shift {fig=n10-symb-shift panels=2 width=1.0}
The shift on a sequence and on the Cantor set. (a) The sequence $s = 10110010\ldots$ and its image $\sigma(s) = 0110010\ldots$: every symbol moves one place to the left, and the first one is lost. (b) Through $h$ of @prop:symb-cantor, $\sigma$ becomes $g(x) = 3x \bmod 1$ on the Cantor set $C$, drawn over the $16$ intervals of the fourth stage of $C$. On $C \cap [0, \frac13]$ it is $y = 3x$, and on $C \cap [\frac23, 1]$ it is $y = 3x - 2$. Each interval of the third stage is the image of two intervals of the fourth, so $g$ is two to one.
:::

::: theorem thm:symb-shift (The shift)
1. For all $s, t \in \Sigma_N$, $d(\sigma(s), \sigma(t)) \le 2\, d(s, t)$. In particular $\sigma$ is continuous.
2. The shift maps $\Sigma_N$ onto itself, and every point has exactly $N$ preimages. It maps each cylinder $[w_0 w_1 \ldots w_{n-1}]$ with $n \ge 2$ onto $[w_1 \ldots w_{n-1}]$, and each cylinder $[w_0]$ onto $\Sigma_N$.
3. For each $n \ge 1$ there are exactly $N^n$ points $s$ with $\sigma^n(s) = s$.
4. The periodic points of $\sigma$ are dense in $\Sigma_N$.
5. If $s \ne t$, then $d(\sigma^n(s), \sigma^n(t)) \ge 1$ for some $n \ge 0$.
:::

::: proof
For part 1,
$$ d(\sigma(s), \sigma(t)) = \sum_{i \ge 0} \frac{\delta(s_{i+1}, t_{i+1})}{2^i} = 2 \sum_{i \ge 1} \frac{\delta(s_i, t_i)}{2^i} \le 2\, d(s, t) . $$
For part 3, $\sigma^n(s) = s$ means $s_{i + n} = s_i$ for all $i$. Then $s$ is the word $s_0 \ldots s_{n-1}$ repeated forever, $s = \overline{s_0 \ldots s_{n-1}}$, and each of the $N^n$ words gives one such point. For part 4, let $s \in \Sigma_N$ and $n \ge 1$. The point $t = \overline{s_0 \ldots s_{n-1}}$ is periodic and lies in $[s_0 \ldots s_{n-1}]$, so $d(s, t) \le 2^{-(n-1)}$ by @prop:symb-cylinders. Parts 2 and 5 are @exr:symb-shift-proof.
:::

Part 5 says that two different orbits separate by a fixed distance, a property called expansiveness. Part 1 says that they separate at most by the factor $2$ in one step. Points of $[s_0 \ldots s_{n-1}]$ stay within $2^{-(n-1-k)}$ of each other for $k < n$ steps, and then they can be anywhere. This is the sensitive dependence of the doubling map of Chapter 1, in symbols.

By part 3 and @eq:orb-divisor-sum, the full shift on $\Sigma_2$ has $P_1 = 2$, $P_2 = 2$, $P_3 = 6$ and $P_4 = 12$ points of prime period $1, 2, 3, 4$. The two fixed points are $\overline{0}$ and $\overline{1}$, and the points of prime period $2$ are $\overline{01}$ and $\overline{10}$, which form one orbit. In general $P_n = \sum_{d \mid n} \mu_M(n/d) N^d$, with the Möbius function $\mu_M$.

## A dense orbit

The orbit of a sequence visits the cylinder $[w]$ each time the word $w$ appears in the sequence. So a sequence in which every word appears has a dense orbit.

::: proposition prop:symb-dense-orbit (A dense orbit)
Let $s^*$ be the sequence that lists all the words of length $1$, then all the words of length $2$, then those of length $3$ and so on, each length in the lexicographic order. For $N = 2$,
$$ s^* = 0\, 1\, 00\, 01\, 10\, 11\, 000\, 001\, 010\, \ldots . $$
The orbit of $s^*$ under $\sigma$ is dense in $\Sigma_N$.
:::

::: proof
Let $U$ be a nonempty open set of $\Sigma_N$. By @prop:symb-cylinders it contains a cylinder $[w]$. The word $w$ appears in $s^*$, starting at some place $k$. Then $\sigma^k(s^*)$ begins with $w$, so $\sigma^k(s^*) \in U$.
:::

Every word appears in $s^*$ infinitely often, as a part of longer words. So the orbit of $s^*$ visits each open set infinitely many times.

## The two-sided shift

The shift deletes the first symbol, so it forgets the past. Sequences indexed by all of $\mathbb{Z}$ keep it. Let $\Sigma_N^{\mathbb{Z}}$ be the set of the two-sided sequences $s = \ldots s_{-2} s_{-1} . s_0 s_1 s_2 \ldots$, where the point marks the place $0$, with the distance
$$ d(s, t) = \sum_{i \in \mathbb{Z}} \frac{\delta(s_i, t_i)}{2^{|i|}} . $$
The cylinders now fix the symbols at the places from $-n$ to $n$. The **two-sided shift** is the map $\sigma(s)_i = s_{i+1}$, which moves the point one place to the right.

::: proposition prop:symb-two-sided (The two-sided shift)
The space $\Sigma_N^{\mathbb{Z}}$ is compact, totally disconnected and without isolated points. The two-sided shift is a homeomorphism of it, it has exactly $N^n$ points with $\sigma^n(s) = s$, its periodic points are dense, and it has a dense orbit.
:::

::: proof
The proofs of @prop:symb-cantor and @prop:symb-cylinders carry over, with the places $|i| \le n$ in the place of $i < n$. The two-sided shift is a bijection, with the inverse $\sigma^{-1}(s)_i = s_{i-1}$. As in part 1 of @thm:symb-shift, $d(\sigma(s), \sigma(t)) \le 2\, d(s, t)$ and $d(\sigma^{-1}(s), \sigma^{-1}(t)) \le 2\, d(s, t)$, so both maps are continuous. A point with $\sigma^n(s) = s$ repeats a block $s_0 \ldots s_{n-1}$ in both directions. For the density, repeat the block $s_{-n} \ldots s_{n}$. For a dense orbit, put the sequence $s^*$ of @prop:symb-dense-orbit at the places $i \ge 0$, and $0$ at the places $i < 0$.
:::

The one-sided shift is not one to one, so it is not conjugate to the two-sided shift, although both have the same numbers of periodic points. Chapter 9 finds the two-sided shift inside a map of the plane, the horseshoe of Smale.

::: check chk:symb-shift
1. List the points $s \in \Sigma_2$ with $\sigma^3(s) = s$, and group them into orbits.
2. Find the three preimages of $s = \overline{0}$ under the shift of $\Sigma_3$.
3. At which place $k$ does $\sigma^k(s^*)$ first enter the cylinder $[11]$, for the sequence $s^*$ of @prop:symb-dense-orbit with $N = 2$?
:::
