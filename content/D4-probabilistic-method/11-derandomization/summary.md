---
title: Summary
---

- The method of conditional expectations fixes independent random choices in turn without lowering the conditional mean, and ends at a point with $X \ge \mathbb{E} X$.
- It finds a cut with at least $m/2$ edges in time $O(n + m)$, and an assignment that satisfies at least $(1 - 2^{-k}) m$ clauses of a formula of $k$-SAT. It finds a coloring of $K_n$ with at most $\binom{n}{k} 2^{1 - \binom{k}{2}}$ monochromatic $K_k$.
- If $\sum_A 2^{-\lvert A \rvert} < 1/2$, Breaker wins the Maker-Breaker game by claiming a point of largest weight in the potential $\Phi$.
- A pessimistic estimator bounds the conditional probability of a bad event and does not increase for some choice. With exponential moments it gives a deterministic coloring of $m$ sets on $n$ points with all sums less than $\sqrt{2 n \ln(2m)}$.
- Parities of $b$ bits give $2^b - 1$ pairwise independent bits on $2^b$ points, and polynomials of degree less than $k$ over $\mathbb{F}_p$ give $p$ variables that are $k$-wise independent on $p^k$ points.
- A $k$-wise independent space of $n$ nonconstant variables has at least $\sum_{i \le k/2} \binom{n}{i}$ points.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Phi$ | the potential of a position of a Maker-Breaker game, the sum of $2^{-f(A)}$ over the alive winning sets | @sec:drnd-games |
| $\mathbb{F}_p$ | the field of the integers modulo a prime $p$ | @sec:drnd-kwise |
| $Y_S$ | the parity $\sum_{i \in S} B_i \bmod 2$ of the bits in $S$ | @sec:drnd-kwise |
