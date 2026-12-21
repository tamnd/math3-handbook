---
title: Summary
---

- An up-set of subsets of $[n]$ holds each superset of each of its sets, and a down-set each subset.
- Harris's inequality: under a product measure $\mu_p$, two increasing functions, or two decreasing ones, have $\mathbb{E}[fg] \ge \mathbb{E}[f] \, \mathbb{E}[g]$. An increasing and a decreasing function have the opposite inequality.
- Two up-sets or two down-sets of subsets of $[n]$ have $2^n \, |\mathcal{A} \cap \mathcal{B}| \ge |\mathcal{A}| \, |\mathcal{B}|$, and the union of $k$ intersecting families has at most $2^n - 2^{n-k}$ sets.
- The four functions theorem: if $\alpha(S) \, \beta(T) \le \gamma(S \cup T) \, \delta(S \cap T)$ for all $S, T$, then $\alpha(\mathcal{A}) \, \beta(\mathcal{B}) \le \gamma(\mathcal{A} \vee \mathcal{B}) \, \delta(\mathcal{A} \wedge \mathcal{B})$. With all four functions equal to $1$ it gives $|\mathcal{A}| \, |\mathcal{B}| \le |\mathcal{A} \vee \mathcal{B}| \, |\mathcal{A} \wedge \mathcal{B}|$.
- The FKG inequality extends Harris's inequality to log-supermodular measures, such as the Ising model with positive interactions; it can fail without this condition, as in $G(3, 2)$. Holley's inequality compares two measures.
- Two increasing events occur on disjoint sets of points with probability at most the product of their probabilities, by the inequality of van den Berg and Kesten.
- The edges of a uniform spanning tree are negatively correlated, and the edges of a random perfect matching have no fixed sign of correlation.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mu_p$ | the product measure on the subsets of $[n]$ with the probabilities $p_i$ | @sec:corr-opening |
| $\mathcal{A} \vee \mathcal{B}$ | the family of the unions $S \cup T$ with $S \in \mathcal{A}$, $T \in \mathcal{B}$ | @sec:corr-four-functions |
| $\mathcal{A} \wedge \mathcal{B}$ | the family of the intersections $S \cap T$ with $S \in \mathcal{A}$, $T \in \mathcal{B}$ | @sec:corr-four-functions |
| $\square$ | the disjoint occurrence of two families of sets | @sec:corr-bk |
