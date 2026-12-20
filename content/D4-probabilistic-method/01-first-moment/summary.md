---
title: Summary
---

- The first moment method: write the number of bad features of a random object as a sum of indicators $X$. Then $\mathbb{E} X = \sum_i P(A_i)$ with no independence, $P(X > 0) \le \mathbb{E} X$, and some outcome has $X \ge \mathbb{E} X$ and some has $X \le \mathbb{E} X$.
- Erdős: a tournament on $n$ players with property $S_k$ exists when $\binom{n}{k} (1 - 2^{-k})^{n-k} < 1$, in particular when $n \ge 2k^2 2^k$. Property $S_2$ needs 7 players, and the quadratic residue tournament $Q_7$ has it.
- Ramsey numbers: $k! > (k/e)^k$ sharpens Erdős's bound to $R(k,k) > (1 + o(1)) k 2^{k/2}/(e\sqrt 2)$. The mean number of monochromatic $K_4$ in $K_{17}$ is $74.375$, but some coloring has none.
- Property B: a $k$-uniform hypergraph with fewer than $2^{k-1}$ edges has a coloring with no monochromatic edge, so $m(k) \ge 2^{k-1}$. Random edges on $k^2$ or $k^2 + 1$ points defeat all colorings at once, so $m(k) < k^2 2^k$. The Fano plane gives $m(3) = 7$, and $m(2) = 3$.
- Bollobás: pairs $(A_i, B_i)$ of sizes $a$ and $b$ with $A_i \cap B_j = \emptyset$ exactly when $i = j$ number at most $\binom{a+b}{a}$, by the disjoint events of a random order. The same order proves the Caro-Wei bound.
- List coloring: $K_{n,n}$ is $k$-choosable when $n < 2^{k-1}$, by a random split of the colors, and not $k$-choosable when $n \ge m(k)$, from a hypergraph without property B. So $\operatorname{ch}(K_{n,n}) = (1 + o(1)) \log_2 n$.
- Erdős: every set of $n$ nonzero integers has a sum-free subset of more than $n/3$ elements, by a random multiplier into the middle third modulo a prime $p = 3k + 2$. The constant $1/3$ is best possible.
- Szele: some tournament has at least $n!/2^{n-1}$ Hamiltonian paths. A count can have a large mean and be zero with probability near 1, so positive counts need the second moment.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S_k$ | the property of a tournament that every $k$ players are beaten by one other player | @sec:fmm-opening |
| $Q_p$ | the quadratic residue tournament on the residues modulo a prime $p$ | @sec:fmm-opening |
| $m(k)$ | the least number of edges of a $k$-uniform hypergraph without property B | @sec:fmm-property-b |
