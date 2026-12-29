---
title: Summary
---

- Freivalds' algorithm checks $AB = C$ for $n \times n$ matrices with three products of a matrix and a vector, $O(n^2)$ steps. For $r$ uniform in $\{0, 1\}^n$, a wrong $C$ passes with probability at most $\frac{1}{2}$, and $k$ runs leave at most $2^{-k}$ (@thm:fing-freivalds).
- A string $a$ of $n$ bits is the polynomial $A(z) = \sum_i a_i z^{n-i}$. Two different strings agree at a random point of $\mathbb{F}_p$ with probability at most $(n - 1)/p$ (@prop:fing-poly-fingerprint).
- Fingerprinting for equality with a prime $p \in (n^2, 2n^2]$ sends $2\lceil \log_2 p \rceil + 1$ bits and errs, only on unequal strings, with probability less than $\frac{1}{n}$. Every deterministic protocol needs $n + 1$ bits, by the fooling set of the pairs $(x, x)$ (@prop:fing-equality-lower).
- An arithmetic circuit of size $s$ computes a polynomial of degree at most $2^{s-1}$ (@sec:fing-pit). Its value at a point of $\{1, \dots, K\}^k$ is at most $K^{2^{s-1}}$ in absolute value.
- Polynomial identity testing asks whether a circuit computes the zero polynomial (@def:fing-pit). The test at a random point of $\{1, \dots, 2^{s+1}\}^k$ modulo a random prime of at most $2s + 7$ bits errs with probability below $0.45$, and only on nonzero circuits (@prop:fing-circuit-test).
- For $t \ge 1$, $\pi(2^t) \ge (2^t - t - 1)/t$ (@lem:fing-many-primes).
- The Edmonds matrix of a bipartite graph has $\det E(G) \ne 0$ exactly when $G$ has a perfect matching, over every field (@prop:fing-edmonds). Random values from $\mathbb{F}_p$ miss a matching with probability at most $n/p$.
- The isolation lemma: with weights uniform in $\{1, \dots, N\}$ on $m$ elements, any nonempty family has a unique set of minimum weight with probability at least $1 - m/N$ (@thm:fing-isolation). The proof bounds, for each element, the chance that its weight hits its threshold $\alpha_x = \lambda_0 - \lambda_1$, the least weight of a set without $x$ minus that of the rest of a set with $x$.
- With $B_{ij} = 2^{w(ij)}$ and a unique matching $M$ of minimum weight $W$, $2^W$ is the largest power of $2$ that divides $\det B$, and $u_i v_j \in M$ exactly when $|\det B^{(ij)}| 2^{w(ij)}/2^W$ is odd (@thm:fing-mvv-matching).
- The RNC matching algorithm, with weights in $\{1, \dots, 2m\}$, finds a perfect matching with probability at least $\frac{1}{2}$ and never outputs a wrong one (@alg:fing-mvv, @prop:fing-mvv-success).
- On 2026-12-29 no deterministic polynomial-time algorithm for polynomial identity testing is known. Bipartite and general perfect matching are in quasi-NC. A preprint of 2026 claims that bipartite perfect matching is in NC; for general graphs this is open (@sec:fing-known).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A(z)$ | the polynomial $\sum_i a_i z^{n-i}$ of a string $a$ of $n$ bits | @sec:fing-fingerprints |
| $\mathrm{EQ}(x, y)$ | $1$ if $x = y$ and $0$ otherwise | @sec:fing-fingerprints |
| $\pi(N)$ | the number of primes $p \le N$ | @sec:fing-pit |
| $s$ | the size of a circuit, its number of gates | @sec:fing-pit |
| $E(G)$ | the Edmonds matrix of a bipartite graph $G$ | @sec:fing-matching-test |
| $w(S)$ | the weight $\sum_{x \in S} w(x)$ of a set $S$ | @sec:fing-isolation |
| $\alpha_x$ | the threshold $\lambda_0 - \lambda_1$ of an element $x$ in the isolation lemma | @sec:fing-isolation |
| $B$ | the matrix with $B_{ij} = 2^{w(ij)}$ on the edges | @sec:fing-mvv |
| $B^{(ij)}$ | $B$ without row $i$ and column $j$ | @sec:fing-mvv |
| $W$ | the weight of the unique perfect matching of minimum weight | @sec:fing-mvv |
