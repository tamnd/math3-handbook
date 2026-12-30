---
title: Hamming space
---

The simplest locality-sensitive family lives on words of bits. Let $M = \{0, 1\}^d$ with the Hamming distance $\operatorname{dist}(x, y)$, the number of positions in which $x$ and $y$ differ. For $i \in \{1, \dots, d\}$ let $h_i(x) = x_i$, the bit at position $i$, and draw $i$ uniformly. Sampling a uniform position in this way is **bit sampling** [@harpeledindykmotwani2012, Proposition 3.8]. Two words collide when they agree at the drawn position, so
$$ \mathbb{P}\bigl(h_i(x) = h_i(y)\bigr)
    = 1 - \frac{\operatorname{dist}(x, y)}{d} . $$

::: proposition prop:dimr-bit-sampling (Bit sampling) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Let $r \ge 1$, $c > 1$ and $cr < d$. Bit sampling is $(r, cr, 1 - r/d, 1 - cr/d)$-sensitive, and its exponent satisfies $\rho \le 1/c$.
:::

::: proof
The collision probability $1 - \operatorname{dist}(x, y)/d$ falls as the distance grows. So it is at least $1 - r/d$ for distances at most $r$, and less than $1 - cr/d$ for distances more than $cr$. Let $a = r/d$, so $0 < a < ca < 1$. Both $\ln(1 - a)$ and $\ln(1 - ca)$ are negative, so
$$ \rho = \frac{\ln(1 - a)}{\ln(1 - ca)} \le \frac1c \iff c \ln(1 - a)
    \ge \ln(1 - ca) \iff (1 - a)^c \ge 1 - ca . $$
Let $\varphi(t) = (1 - t)^c - 1 + ct$. Then $\varphi(0) = 0$ and $\varphi'(t) = c\bigl(1 - (1 - t)^{c-1}\bigr) \ge 0$ for $0 \le t < 1$, since $c - 1 > 0$. So $\varphi(a) \ge 0$.
:::

With @thm:dimr-lsh, bit sampling answers a query with $O(n^{1/c} \log n)$ hash evaluations and $O(n^{1/c})$ distance computations. Each hash evaluation reads one bit.

::: example ex:dimr-bits-16 (Words of 16 bits)
Let $d = 16$, $n = 1000$, $r = 2$ and $c = 2$. Then $p_1 = 7/8$, $p_2 = 3/4$ and $\rho = \ln(8/7)/\ln(4/3) = 0.4642$. Next, $\log_{4/3} 1000 = 24.01$, so $k = 25$, and $1000^\rho/p_1 = 28.22$, so $L = 29$. A word at the distance $2$ from $q$ shares a bucket with $q$ in some table with probability at least $1 - (1 - (7/8)^{25})^{29} = 0.6494$. For a word at the distance $5$ this is at most $1 - (1 - (11/16)^{25})^{29} = 0.0025$. @fig:dimr-lsh plots both curves against the distance.
:::

::: figure fig:dimr-lsh {fig=d15-dimr-lsh width=0.85}
Bit sampling on words of $16$ bits. The probability that a word at the distance $t$ from $q$ shares a bucket with $q$ in some table: dashed for one function $h_i$, solid for $k = 25$ and $L = 29$. Vertical lines mark $r = 2$ and $cr = 4$.
:::

We ran the tables on $1000$ random words of $16$ bits, with $1000$ random queries; the seeds are $(2026, 16)$ for the words, $(2026, 17)$ for the positions and $(2026, 18)$ for the queries. Of the $1000$ queries, $880$ had a word within the distance $2$, and the tables found a word within $4$ for $865$ of them. No answer was farther than $4$. A query computed on average $0.99$ distances and at most $2$, and on average $155$ hash values, against $1000$ distances for a full search. The theorem promises only success with probability $0.38$; here the share was $865/880 = 98.3\%$ ($95\%$ interval $\pm 0.9\%$).

::: check chk:dimr-bit-sampling

1. In the example, what is the collision probability of one function $h_i$ for two words at the distance $5$?
2. Why does @prop:dimr-bit-sampling ask for $cr < d$?
:::
