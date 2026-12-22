---
title: Summary
---

- The weight enumerator $W_C(x, y) = \sum_i A_i x^{n-i} y^i$ records the number of codewords of each weight. A binary linear code misses an error with probability $W_C(1 - p, p) - (1 - p)^n$.
- The sum of $\chi(u \cdot v)$ over a linear code is $|C|$ for $v \in C^{\perp}$ and 0 otherwise.
- MacWilliams identity: $W_{C^{\perp}}(x, y) = |C|^{-1} W_C(x + (q - 1)y, x - y)$. In coefficients, $A'_k = |C|^{-1} \sum_i A_i K_k(i)$ with the Krawtchouk polynomials.
- The weights of an MDS code depend only on $n$, $k$ and $q$. The first $r$ power moments of any linear code depend only on $|C|$ and $A'_1, \dots, A'_r$.
- A binary self-dual code with weights divisible by 4 has $8 \mid n$ and $d \le 4\lfloor n/24 \rfloor + 4$.
- Linear programming bound: if $\beta = 1 + \sum_{k \ge 1} \beta_k K_k$ with $\beta_k \ge 0$ and $\beta(i) \le 0$ for $d \le i \le n$, then $A_q(n, d) \le \beta(0)$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A_i$, $A'_i$ | the numbers of words of weight $i$ in $C$ and in $C^{\perp}$ | @sec:macw-opening |
| $W_C(x, y)$ | the weight enumerator of $C$ | @sec:macw-opening |
| $P_{\mathrm{ud}}(C, p)$ | the probability of an undetected error | @sec:macw-opening |
| $\chi_a$ | the additive character $x \mapsto \omega^{\operatorname{Tr}(ax)}$ of $\mathbb{F}_q$ | @sec:macw-characters |
| $K_k(X)$ | the Krawtchouk polynomial of degree $k$ | @sec:macw-krawtchouk |
| $L_t$ | the sum $K_0 + \dots + K_t$ | @sec:macw-krawtchouk |
| $\varphi$, $\xi$ | the two polynomials in Gleason's theorem | @sec:macw-gleason |
