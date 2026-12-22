---
title: Summary
---

- Every function $\mathbb{F}_2^m \to \mathbb{F}_2$ is one polynomial of degree at most 1 in each variable. $\operatorname{RM}(r, m)$ consists of those of total degree at most $r$.
- It is a $[2^m, \sum_{i \le r} \binom{m}{i}, 2^{m-r}]$ code. Its dual is $\operatorname{RM}(m - r - 1, m)$.
- The code of all $(u, u + v)$ has distance $\min(2d_1, d_2)$, and it builds $\operatorname{RM}(r, m)$ from two codes of half the length.
- A nonzero polynomial of total degree $d$ over $\mathbb{F}_q$ has at most $d q^{m-1}$ zeros in $\mathbb{F}_q^m$.
- For $r < m$, Reed's algorithm finds each coefficient by a majority vote and corrects $2^{m-r-1} - 1$ errors.
- The Walsh-Hadamard transform gives the distances to all words of $\operatorname{RM}(1, m)$. The fast form needs $m 2^m$ additions and subtractions.
- In the Hadamard code, two letters give one bit of the message with probability at least $1 - 2\delta$.
- Reed-Muller codes are not asymptotically good, but they achieve the capacity of the binary erasure channel.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x_S$, $a_S$ | the product of the variables $x_i$ with $i \in S$, and its coefficient | @sec:rmc-opening |
| $\operatorname{RM}(r, m)$ | the Reed-Muller code of order $r$ and length $2^m$ | @sec:rmc-definition |
| $(u, u + v)$ | the word with the halves $u$ and $u + v$ | @sec:rmc-plotkin |
| $e_i$ | the point with a single 1 in place $i$ | @sec:rmc-definition |
| $Q_S(b)$ | the subcube through $b$ in which the coordinates in $S$ are free | @sec:rmc-majority |
| $H_m$ | the Sylvester matrix of order $2^m$ | @sec:rmc-hadamard |
| $a \cdot x$ | the dot product $a_1 x_1 + \dots + a_m x_m$ in $\mathbb{F}_2$ | @sec:rmc-hadamard |
| $\widehat{F}$ | the Walsh-Hadamard transform of $F$ | @sec:rmc-hadamard |
