---
title: Choosing the parameters
---

A Bloom filter has two parameters: the number $c = m/n$ of bits per key, and the number $k$ of hash functions. More functions give a query more chances to find a $0$, but they also fill the array faster. This section finds the best $k$ for the approximation $(1 - e^{-kn/m})^k$ of @prop:hash-bloom-rate. Then it compares the space of the filter with the least space that any structure needs.

::: proposition prop:hash-bloom-best (The best number of functions) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Let $c > 0$, and let $f(k) = (1 - e^{-k/c})^k$ for real $k > 0$. Then $f$ decreases on $(0, k^*]$ and increases on $[k^*, \infty)$, where $k^* = c\ln 2$, and
$$ f(k^*) = 2^{-c\ln 2} = \bigl(2^{-\ln 2}\bigr)^c \approx 0.6185^c . $$
So the best integer $k$ is $\lfloor k^* \rfloor$ or $\lceil k^* \rceil$. For a target rate $\varepsilon$, the value $f(k^*) = \varepsilon$ needs $c = \log_2(1/\varepsilon)/\ln 2 \approx 1.4427\log_2(1/\varepsilon)$ bits per key.
:::

::: proof
Substitute $p = e^{-k/c}$, so that $k = -c\ln p$, and $p$ runs from $1$ down to $0$ as $k$ runs from $0$ to $\infty$. Then
$$ \ln f(k) = k\ln(1 - p) = -c\,g(p) , \qquad g(p) = \ln p \,\ln(1 - p) . $$
So $f$ is small where $g$ is large. For $0 < p < 1$,
$$ g'(p) = \frac{\ln(1 - p)}{p} - \frac{\ln p}{1 - p} = \frac{\psi(p)}{p(1 - p)} , \qquad \psi(p) = (1 - p)\ln(1 - p) - p\ln p . $$
We have $\psi(1 - p) = -\psi(p)$ and $\psi(\frac{1}{2}) = 0$, and $\psi(p) \to 0$ as $p \to 0$. Further $\psi'(p) = -\ln(1 - p) - \ln p - 2$ and
$$ \psi''(p) = \frac{1}{1 - p} - \frac{1}{p} = -\frac{1 - 2p}{p(1 - p)} < 0 \quad \text{for } 0 < p < \tfrac{1}{2} . $$
A strictly concave function on $(0, \frac{1}{2}]$ with limit $0$ at both ends is positive inside. So $\psi > 0$ on $(0, \frac{1}{2})$, and $\psi < 0$ on $(\frac{1}{2}, 1)$ by the symmetry. Hence $g$ increases on $(0, \frac{1}{2}]$ and decreases on $[\frac{1}{2}, 1)$.

The map $k \mapsto p$ is decreasing, and $p = \frac{1}{2}$ exactly at $k = c\ln 2$. So $\ln f = -cg$ decreases in $k$ up to $k^*$ and increases after it. At $k^*$, $f(k^*) = (\frac{1}{2})^{c\ln 2} = 2^{-c\ln 2}$. A function that decreases up to $k^*$ and increases after it takes its least value over the integers at $\lfloor k^* \rfloor$ or $\lceil k^* \rceil$. Finally, $2^{-c\ln 2} = \varepsilon$ means $c\ln 2 = \log_2(1/\varepsilon)$, and $1/\ln 2 = 1.4427$ to four places.
:::

At the best $k$ we have $p = \frac{1}{2}$, so about half of the bits remain $0$.

::: example ex:hash-bloom-numbers (Eight and ten bits per key)
For $c = 8$ the best real number is $k^* = 8\ln 2 = 5.545$, with $f(k^*) = 2^{-8\ln 2} = 0.02142$. The integers give
$$ f(4) = 0.02397 , \quad f(5) = 0.02168 , \quad f(6) = 0.02158 , \quad f(7) = 0.02293 , $$
so $k = 6$ is best, and it loses almost nothing against $k^*$. For $c = 10$ we get $k^* = 6.931$ and $f(k^*) = 0.008193$, and
$$ f(6) = 0.008436 , \quad f(7) = 0.008194 , \quad f(8) = 0.008455 . $$
@fig:hash-bloom-rate shows both curves. For the rate $\varepsilon = 0.01$ the filter needs $1.4427\log_2 100 = 9.585$ bits per key, with $k^* = \log_2 100 = 6.64$.
:::

::: figure fig:hash-bloom-rate {fig=d15-hash-bloom-rate width=0.8}
The approximate rate $(1 - e^{-k/c})^k$ against $k$ from $1$ to $14$, on a log scale, for $c = m/n = 8$ (solid) and $c = 10$ (dashed). The dots mark the integers. The thin lines mark the least values $0.02142$ at $k^* = 5.545$ and $0.008193$ at $k^* = 6.931$.
:::

Is $1.44\log_2(1/\varepsilon)$ bits per key good? No structure can do much better. Think of any structure for sets of $n$ keys from a universe $U$ of $u$ keys as two rules. One writes a string $\sigma(S)$ of $B$ bits for each set $S$, and the other answers a query for $y$ from the string only. For a string $w$, let $Q(w)$ be the set of $y \in U$ that get the answer "yes".

::: proposition prop:hash-space-lower (The least space for a filter) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Let $1 \le n < u$ and $0 < \varepsilon < 1$. Suppose that for every set $S \subseteq U$ of $n$ keys, $S \subseteq Q(\sigma(S))$ and $|Q(\sigma(S)) \setminus S| \le \varepsilon(u - n)$. Then, with $M = n + \varepsilon(u - n)$,
$$ 2^B \binom{M'}{n} \ge \binom{u}{n} \quad \text{for } M' = \lfloor M \rfloor , \qquad \text{so} \qquad B \ge n\log_2\frac{u}{n + \varepsilon(u - n)} . $$
As $u/n \to \infty$, the right side divided by $n$ tends to $\log_2(1/\varepsilon)$.
:::

::: proof
Fix a string $w$ that is $\sigma(S)$ for at least one $S$. Each $S$ with $\sigma(S) = w$ is a subset of $Q(w)$ with $n$ keys, and $Q(w)$ has at most $M$ keys, hence at most $M'$. So at most $\binom{M'}{n}$ sets $S$ have $\sigma(S) = w$. There are at most $2^B$ strings, and every one of the $\binom{u}{n}$ sets has its string, which gives the count. Next,
$$ \frac{\binom{u}{n}}{\binom{M'}{n}} = \prod_{i=0}^{n-1} \frac{u - i}{M' - i} \ge \Bigl(\frac{u}{M'}\Bigr)^n \ge \Bigl(\frac{u}{M}\Bigr)^n , $$
because $(u - i)/(M' - i) \ge u/M'$ is the same as $iu \ge iM'$, which holds since $M' \le u$. Here $M' \ge n$, since $M \ge n$. Taking $\log_2$ gives the bound on $B$. Finally $u/(n + \varepsilon(u - n)) \to 1/\varepsilon$ as $u/n \to \infty$.
:::

The proof only counts, so it applies to every structure. A Bloom filter is random, so the comparison needs a randomized form of the bound, which @exr:hash-space-random proves. It loses about $\log_2(n+1) + 1.45$ bits in all, less than $22$ bits for $n = 10^6$. For $u = 2^{32}$, $n = 10^6$ and $\varepsilon = 0.01$ the bound is $6.61$ bits per key, against $9.585$ for the Bloom filter (@fig:hash-space). The factor $1/\ln 2 = 1.4427$ can be removed, up to an additive term per key. @exr:hash-fingerprints does this with short fingerprints, if a perfect hash function for $S$ into $n$ cells takes a constant number of bits per key.

::: figure fig:hash-space {fig=d15-hash-space width=0.8}
Bits per key against the false positive rate $\varepsilon$, from $10^{-1}$ to $10^{-6}$ on a log scale. The upper solid line is the Bloom filter with the best $k$, $1.4427\log_2(1/\varepsilon)$ bits. The lower solid line is $\log_2(1/\varepsilon)$. The dashed curve is the bound $\log_2\bigl(u/(n + \varepsilon(u - n))\bigr)$ of @prop:hash-space-lower for $u = 2^{32}$ and $n = 10^6$, which bends below $\log_2(1/\varepsilon)$ for small $\varepsilon$ and ends near $12$ bits.
:::

::: pitfall pit:hash-bloom-best-k (The best k is for the approximation)
@prop:hash-bloom-best optimizes the approximate rate. For a small array the exact rate can be much larger, as for $m = 8$, $n = 1$ and $k = 6$ in @sec:hash-bloom. Compute the exact law when $m$ is small.
:::

::: check chk:hash-bloom-best

1. What is the best integer $k$ for $c = 12$?
2. About what share of the bits is $0$ in a filter with the best $k$?
3. Why does the lower bound of @prop:hash-space-lower not depend on how the structure answers queries?
:::
