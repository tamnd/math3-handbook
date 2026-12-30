---
title: The second moment
---

Alon, Matias and Szegedy found a way to estimate $F_2$ with one counter and a short random seed [@alonmatiasszegedy1999, Theorem 2.2]. Give each item $i$ a random sign $s_i \in \{-1, +1\}$, and keep
$$
Z = \sum_{i=1}^{n} s_i f_i .
$$
This counter is the **AMS sketch**. It starts at $0$, and an update $(a_j, c_j)$ adds $c_j s_{a_j}$ to it. So $Z$ is a linear function of $f$, and it works in the turnstile model. The signs are not stored: a short seed computes $s_i$ again when $i$ arrives. Squaring removes the signs on the diagonal: $Z^2 = \sum_i f_i^2 + \sum_{i \ne j} s_i s_j f_i f_j$. The cross terms have mean $0$ if the signs are pairwise independent, so $\mathbb{E}Z^2 = F_2$.

::: example ex:skch-ams-signs (Two sign vectors on the stream)
Take the stream of @sec:skch-opening, with $f = (9, 4, 3, 2, 2)$. The signs $(+, +, -, -, +)$ give $Z = 9 + 4 - 3 - 2 + 2 = 10$ and $Z^2 = 100$. The signs $(+, -, -, -, -)$ give $Z = 9 - 4 - 3 - 2 - 2 = -2$ and $Z^2 = 4$. Both are far from $F_2 = 114$, so one value of $Z^2$ is a poor estimate. @fig:skch-signs shows the two sums.
:::

::: figure fig:skch-signs {fig=d15-skch-signs width=0.85}
The counts $f = (9, 4, 3, 2, 2)$ with two sign vectors. A bar points up for the sign $+1$ and down for $-1$. Left: the signs $(+, +, -, -, +)$ give $Z = 10$. Right: the signs $(+, -, -, -, -)$ give $Z = -2$. The mean of $Z^2$ over all seeds of the family is $F_2 = 114$.
:::

The next lemma computes the variance. It shows exactly where four signs at a time enter.

::: lemma lem:skch-ams-moments (Moments of the AMS sketch) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Let the signs $s_1, \dots, s_n$ be 4-wise independent (@def:drnd-k-wise), each uniform on $\{-1, +1\}$, and let $Z = \sum_i s_i f_i$ for a fixed vector $f \in \mathbb{Z}^n$. Then
$$
\mathbb{E}Z^2 = F_2, \qquad
    \mathrm{Var}(Z^2) = 4\sum_{i<k} f_i^2 f_k^2 \le 2F_2^2 .
$$
:::

::: proof
By linearity of expectation (@thm:linearity-expectation),
$$
\mathbb{E}Z^4 = \sum_{i, j, k, l} f_i f_j f_k f_l \,
    \mathbb{E}[s_i s_j s_k s_l] ,
$$
over all $(i, j, k, l) \in [n]^4$, and in the same way $\mathbb{E}Z^2 = \sum_{i, j} f_i f_j \mathbb{E}[s_i s_j]$. A product of at most four signs has at most four distinct indices, so its distinct signs are independent. Hence the mean of the product is the product of the means $\mathbb{E}[s^\mu]$, one for each distinct index that occurs $\mu$ times. Since $\mathbb{E}[s^\mu]$ is $1$ for even $\mu$ and $0$ for odd $\mu$, a term survives exactly when each index occurs an even number of times.

For $\mathbb{E}Z^2$ this leaves $i = j$, so $\mathbb{E}Z^2 = F_2$. For $\mathbb{E}Z^4$ it leaves two kinds of terms. If $i = j = k = l$, the term is $f_i^4$. If two distinct indices occur twice each, the four places split into two pairs in $3$ ways, and each way gives $\sum_{i \ne k} f_i^2 f_k^2$. So
$$
\mathbb{E}Z^4 = \sum_i f_i^4 + 6\sum_{i<k} f_i^2 f_k^2 .
$$
Since $F_2^2 = \sum_i f_i^4 + 2\sum_{i<k} f_i^2 f_k^2$, we get $\mathrm{Var}(Z^2) = \mathbb{E}Z^4 - F_2^2 = 4\sum_{i<k} f_i^2 f_k^2$. This is at most $2F_2^2$, because $2F_2^2 - 4\sum_{i<k} f_i^2 f_k^2 = 2\sum_i f_i^4 \ge 0$.
:::

The terms with an index three times and another once, or with one index twice and two others once, vanish already under pairwise independence. Only the terms $s_i s_j s_k s_l$ with four distinct indices need four signs at a time. @exr:skch-three-wise shows that 3-wise independence does not suffice.

Signs with this property come from @prop:hash-polynomial, which holds for every finite field $F$ with $q$ elements. Let $F$ be a field with $q = 2^u$ elements, $q \ge \max(n, 4)$, and fix a bijection between $F$ and the strings of $u$ bits. Fix an injective map from $[n]$ into $F$, and draw a seed $\omega = (\omega_0, \omega_1, \omega_2, \omega_3) \in F^4$ uniformly. Let $h_\omega(x) = \omega_0 + \omega_1 x + \omega_2 x^2 + \omega_3 x^3$, and let $s_i = +1$ if the last bit of $h_\omega(i)$ is $0$, and $s_i = -1$ otherwise. By @prop:hash-polynomial the values $h_\omega(i)$ are uniform on $F$ and 4-wise independent. Exactly half of the $2^u$ strings end in $0$, so each $s_i$ is uniform, and functions of independent values are independent. The seed has $4u$ bits.

::: example ex:skch-ams-field (All seeds over eight elements)
Take $F = \mathbb{F}_2[x]/(x^3 + x + 1)$, with $8$ elements, and send the letters $\mathtt{a}, \dots, \mathtt{e}$ to the elements written $001, \dots, 101$ in binary. The seeds $(3, 5, 0, 0)$ and $(1, 2, 3, 4)$, written as numbers, give the two sign vectors of @ex:skch-ams-signs. Over all $8^4 = 4096$ seeds, the mean of $Z^2$ is exactly $114$ and its variance is exactly $12\,132 = 4\sum_{i<k} f_i^2 f_k^2$. So one copy has a standard deviation of about $110$.

The mean of $\ell$ copies with independent seeds has the variance $12\,132/\ell$. The table counts, in $1000$ runs, how often this mean is off from $114$ by more than $57$, half of $F_2$. The runs for $\ell$ copies use the generator PCG of Go with the seed $(6, \ell)$. With $1000$ runs, each share is within about $\pm 0.03$ of its true value, at two standard errors. Chebyshev's inequality bounds the true share by $12\,132/(57^2 \ell) = 3.734/\ell$.

| copies $\ell$ | $1$ | $4$ | $16$ | $64$ |
| --- | --- | --- | --- | --- |
| share of runs off by more than $57$ | $0.630$ | $0.285$ | $0.044$ | $0$ |
| Chebyshev bound | $3.734$ | $0.934$ | $0.233$ | $0.058$ |

For $\ell = 1$ the law of $Z$ gives the exact share $0.625$.
:::

The averages make the error small, and the median makes the failure probability small. The proof of the next theorem has four steps.

1. One copy has the mean $F_2$ and a variance of at most $2F_2^2$ (@lem:skch-ams-moments).
2. A mean of $\ell = \lceil 16/\varepsilon^2 \rceil$ copies is within $\varepsilon F_2$ with probability at least $7/8$, by Chebyshev.
3. The median of $g$ independent means fails with probability at most $e^{-g/8} \le \delta$, by the median trick.
4. The memory is $g\ell$ seeds and $g\ell$ counters.

::: theorem thm:skch-ams (The AMS estimate of the second moment) {lean="none: planned for Math3/D15/Ch06Streaming.lean, which is not written yet"}
Let $0 < \varepsilon < 1$ and $0 < \delta < 1$, and let a field $F$ with $q = 2^u \ge \max(n, 4)$ elements be given. Let $\ell = \lceil 16/\varepsilon^2 \rceil$, and let $g$ be the least odd integer with $g \ge 8\ln(1/\delta)$. Keep $g\ell$ sketches $Z_{t,v}$, for $1 \le t \le g$ and $1 \le v \le \ell$, with independent uniform seeds in $F^4$ of the polynomial family above. Let $Y$ be the median over $t$ of the means $M_t = \frac{1}{\ell}\sum_v Z_{t,v}^2$. Then for every stream of updates,
$$
\mathbb{P}\bigl(|Y - F_2| > \varepsilon F_2\bigr) \le \delta .
$$
For plain streams of length at most $N$, the memory is $g\ell\,(4u + 1 + \lceil \log_2(N + 1) \rceil)$ bits. If $u = \lceil \log_2 \max(n, 4) \rceil$, this is $O(\varepsilon^{-2}\log(2/\delta)(\log n + \log N))$.
:::

::: proof
If $F_2 = 0$, then $f = 0$, every $Z_{t,v}$ is $0$, and $Y = 0 = F_2$. Let $F_2 > 0$.

Step 1 is @lem:skch-ams-moments, since each $Z_{t,v}$ has 4-wise independent uniform signs.

Step 2. The $\ell$ values $Z_{t,v}^2$ for a fixed $t$ are independent, so by @thm:variance-of-sum
$$
\mathrm{Var}(M_t) = \frac{\mathrm{Var}(Z^2)}{\ell} \le \frac{2F_2^2}{\ell}
    \le \frac{\varepsilon^2 F_2^2}{8} .
$$
Chebyshev's inequality (@thm:chebyshev-inequality) gives $\mathbb{P}(|M_t - F_2| \ge \varepsilon F_2) \le \mathrm{Var}(M_t)/(\varepsilon F_2)^2 \le 1/8$.

Step 3. The means $M_1, \dots, M_g$ use disjoint sets of seeds, so they are independent. Each is good with probability at least $7/8 \ge 3/4$. By @prop:bins-median-trick with $\theta = F_2$, accuracy $\varepsilon F_2$ and $2k + 1 = g$, the median fails with probability at most $e^{-g/8}$. This is at most $\delta$, since $g \ge 8\ln(1/\delta)$.

Step 4. Each sketch keeps a seed of $4u$ bits and the counter $Z$. For a plain stream of length at most $N$ we have $|Z| \le N$, so a sign bit and $\lceil \log_2(N + 1) \rceil$ bits hold $Z$. Finally $g \le 8\ln(1/\delta) + 2 \le 11\ln(2/\delta)$ and $\ell \le 17/\varepsilon^2$.
:::

A field with $2^u$ elements exists for every $u \ge 1$: by A4 Rings, $\mathbb{F}_2[x]$ has an irreducible polynomial of degree $u$, and the residues modulo it form such a field. No proof in this chapter uses this fact. For $u = 3$, $16$ and $31$ the chapter names the polynomials $x^3 + x + 1$, $x^{16} + x^{12} + x^3 + x + 1$ and $x^{31} + x^3 + 1$. The tests of the chapter check by the test of Rabin that each one is irreducible. Then the residues modulo it form a field of $2^u$ elements. Indeed, the division algorithm in $\mathbb{F}_2[x]$ gives Euclid's lemma for an irreducible polynomial. So the $2^u$ residues form a finite ring with no zero divisors. In such a ring, multiplication by a nonzero element is injective, hence onto, so every nonzero element has an inverse.

Step 2 gives the probability $7/8$, more than the median trick needs. The constant $8$ in place of $16$ would give $3/4$ and halve the memory. We keep $16$, the constant of Alon, Matias and Szegedy. For $\varepsilon = 0.1$ and $\delta = 0.01$ the theorem asks for $\ell = 1600$ and $g = 37$, that is $59\,200$ counters. @exr:skch-copies compares this with one mean and Chebyshev's inequality.

::: check chk:skch-ams

1. Compute $Z$ for the signs $(-, +, +, +, -)$ and the counts $f = (9, 4, 3, 2, 2)$.
2. Which terms of $\mathbb{E}Z^4$ need 4-wise independence, and which need only pairwise independence?
3. Find $\ell$ and $g$ of @thm:skch-ams for $\varepsilon = 0.2$ and $\delta = 0.05$.
:::
