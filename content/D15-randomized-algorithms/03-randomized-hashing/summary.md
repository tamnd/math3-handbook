---
title: Summary
---

- If $u > (n - 1)m$, every fixed function $h \colon U \to \{0, \dots, m - 1\}$ sends some $n$ keys to one cell. A random choice of $h$ removes the bad sets, but a fully random function costs $u\log_2 m$ bits (@sec:hash-opening).
- A family is strongly universal if every two distinct keys get every pair of values with probability $1/m^2$ (@def:hash-strongly-universal). The affine maps $ax + b$ over $\mathbb{F}_p$ form such a family (@prop:hash-affine), and polynomials of degree less than $k$ give $k$-wise independence (@prop:hash-polynomial). The reduction modulo $m < p$ with $a \ne 0$ keeps universality, but not uniformity.
- The two levels of Fredman, Komlós and Szemerédi store $n$ keys with $n^2 < p$ in $n$ cells and fewer than $4n$ slots. The expected time is $O(n)$, and a lookup reads one slot in the worst case (@thm:hash-fks).
- The keys of a cuckoo table can be placed exactly when no component of the cuckoo graph has more edges than vertices (@prop:hash-cuckoo-placeable). Long paths and such components are rare when $r \ge (1 + \varepsilon)n$ (@lem:hash-cuckoo-paths).
- With fully random functions and $r \ge (1 + \varepsilon)n$ cells in each table, a cuckoo lookup reads two cells. An insertion makes $O(1)$ placements in expectation, and starts a rehash with probability at most $c_\varepsilon/n^2$ (@thm:hash-cuckoo).
- In a Bloom filter with fully random functions, the number $X$ of zeros has the mean $m(1 - \frac{1}{m})^{kn}$ and is concentrated within $O(\sqrt{kn})$ (@prop:hash-bloom-zeros). The classical rate $(1 - p_0)^k$ is a lower bound for the true rate $\rho$, close to it for large $m$ (@prop:hash-bloom-rate).
- With $c = m/n$ bits per key, the best number of functions is near $k^* = c\ln 2$, and the rate is then about $0.6185^c$. A rate $\varepsilon$ needs about $1.4427\log_2(1/\varepsilon)$ bits per key (@prop:hash-bloom-best).
- Every filter with the rate $\varepsilon$ needs at least $n\log_2(u/(n + \varepsilon(u - n)))$ bits, about $n\log_2(1/\varepsilon)$ for a large universe (@prop:hash-space-lower). So the Bloom filter is within the factor $1.4427$ of the best.
- A greedy method of open addressing disproves the conjecture of Yao, linear probing works with 5-wise independence, and a stash of $s$ cells lowers the failure probability of cuckoo hashing to $O(n^{-s-1})$. Each bound holds only in its own model (@sec:hash-known).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $U$, $u$ | the set of all keys and its size $u = \lvert U \rvert$ | @sec:hash-opening |
| $S$, $n$ | the set of keys to store and its size $n = \lvert S \rvert$ | @sec:hash-opening |
| $m$ | the number of cells of a table, or of bits of a Bloom filter | @sec:hash-opening |
| $\alpha$ | the load factor $\alpha = n/m$ | @sec:hash-opening |
| $\mathbb{F}_p$ | the numbers $0, \dots, p - 1$ with arithmetic modulo a prime $p$ | @sec:hash-families |
| $g_{a,b}$ | the affine map $g_{a,b}(x) = ax + b$ in $\mathbb{F}_p$ | @sec:hash-families |
| $n_c$ | the number of $y \in \mathbb{F}_p$ with $y \equiv c \pmod{m}$ | @sec:hash-families |
| $b_i$ | the number of keys in the cell $i$ of the first level, with $b_i^2$ slots in $T_i$ | @sec:hash-fks |
| $T_1$, $T_2$ | the two tables of cuckoo hashing | @sec:hash-cuckoo-graph |
| $r$ | the number of cells of each cuckoo table | @sec:hash-cuckoo-graph |
| $q$ | the ratio $q = n/r$ of keys to cells of one table | @sec:hash-cuckoo-graph |
| $\varepsilon$ | the margin in $r \ge (1 + \varepsilon)n$, or the false positive rate of a filter | @sec:hash-cuckoo-graph |
| $L$ | the bound $3\lceil 2\log_{1+\varepsilon} r \rceil + 3$ on the placements of one insertion | @sec:hash-cuckoo |
| $c_\varepsilon$ | the constant $2 + 48(1 + \varepsilon)^5/\varepsilon^5$ of the rehash bound | @sec:hash-cuckoo |
| $k$ | the number of functions of a Bloom filter | @sec:hash-bloom |
| $X$ | the number of bits of a Bloom filter that remain $0$ | @sec:hash-bloom |
| $p_0$ | the expected share $(1 - \frac{1}{m})^{kn}$ of zeros | @sec:hash-bloom |
| $\rho$ | the probability that a query for a fixed $y \notin S$ gets the answer "yes" | @sec:hash-bloom |
| $c$ | the number $c = m/n$ of bits per key | @sec:hash-bloom-best |
| $k^*$ | the best real number of functions, $k^* = c\ln 2$ | @sec:hash-bloom-best |
| $B$ | the number of bits that a filter writes | @sec:hash-bloom-best |
| $Q(w)$ | the set of keys with the answer "yes" for the string $w$ | @sec:hash-bloom-best |
| $M$ | the bound $n + \varepsilon(u - n)$ on the size of $Q(w)$ | @sec:hash-bloom-best |
