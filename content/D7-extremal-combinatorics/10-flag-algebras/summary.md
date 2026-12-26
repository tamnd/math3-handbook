---
title: Summary
---

- A flag is a graph with $k$ numbered roots that span a type $\sigma$ (@def:flga-flag). Its density is a probability for a random set of other vertices (@def:flga-density).
- The chain rule writes the density of a small flag with larger flags (@lem:flga-chain). The density of a product is the product of the densities, up to an error of order $\frac1n$ (@lem:flga-product).
- The flags modulo the chain rule form an algebra $\mathcal{A}^\sigma$ with unit $1_\sigma$ (@prop:flga-well-defined). Each sequence of growing graphs has a subsequence whose limit is a positive homomorphism (@prop:flga-limit-homomorphism).
- The average $[\![ \cdot ]\!]_\sigma$ is the mean over random roots (@lem:flga-average). The average of a square is at least 0 in each limit (@thm:flga-cauchy-schwarz).
- One square proves $\rho \le \frac12$ without triangles (@ex:flga-mantel) and $D_0 + D_3 \ge \frac14$ for all limits of graphs (@thm:flga-goodman).
- Positive semidefinite matrices $Q_j$ give an upper bound: the largest $v(L)$ over all $L$ with $m$ vertices (@thm:flga-certificate). A sharp certificate satisfies linear equations from the best construction (@prop:flga-sharp).
- A triangle-free graph with $n$ vertices has at most $(n/5)^5$ pentagons (@thm:flga-pentagons). Seven squares prove the limit form (@lem:flga-pentagon-certificate), and blow-ups give every $n$.
- The least triangle density for a given edge density comes from complete multipartite graphs with one small part (@prop:flga-unequal-parts). The lower bound is the theorem of Razborov (@thm:flga-razborov), stated without proof.
- $\frac59 \le \pi(K_4^{(3)})$, and flag algebras give upper bounds near $0.56$. The exact value is open (@sec:flga-hypergraphs).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{G}$ | the class of graphs | @sec:flga-flags |
| $\sigma$, $1_\sigma$ | a type, and its smallest flag | @sec:flga-flags |
| $\mathcal{F}^\sigma_\ell$ | the $\sigma$-flags of size $\ell$ | @sec:flga-flags |
| $e$, $\alpha_i$ | the flag with a root and a neighbor, the flags of size 3 with one root | @sec:flga-flags |
| $p(F; G)$, $p(F_1, F_2; G)$ | density of a flag, and of a pair of flags | @sec:flga-flags |
| $\mathcal{A}^\sigma$ | the flag algebra | @sec:flga-algebra |
| $[\![ f ]\!]_\sigma$ | the average of $f$ | @sec:flga-averaging |
| $D_i$, $\rho$ | the graph on 3 vertices with $i$ edges, the edge density | @sec:flga-averaging |
| $v(L)$, $B$ | the value of a graph in a certificate, the bound | @sec:flga-semidefinite |
| $L_1, \dots, L_{14}$ | the triangle-free graphs on 5 vertices | @sec:flga-pentagons |
