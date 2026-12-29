---
title: Summary
---

- A linear extension of a finite poset $P$ is a list of its elements in which $x < y$ puts $x$ before $y$. Their number is $e(P)$ (@def:lnx-extension). For two incomparable elements, some linear extension has $x$ before $y$ (@prop:lnx-szpilrajn). So $P$ is the intersection of its linear extensions, and $P$ is a chain exactly when $e(P) = 1$ (@cor:lnx-intersection).
- Two linear extensions that differ in $d$ pairs are joined by $d$ swaps of incomparable neighbours, and by no fewer (@prop:lnx-swaps).
- The last element of a linear extension is maximal, so $e(P)$ is the sum of $e(P \setminus \{x\})$ over the maximal elements $x$ (@prop:lnx-last). A table over the down-sets computes $e(P)$ with at most $n$ additions for each down-set (@alg:lnx-count). For example, $e(B_3) = 48$ and $e(B_4) = 1680384$.
- The disjoint union multiplies by a binomial coefficient, and the ordinal sum multiplies the counts (@prop:lnx-sums). The product of a chain with two elements and a chain with $n$ elements has $C_n$ linear extensions (@prop:lnx-catalan).
- For a forest, $e(P) = n! / \prod_x \lvert \mathord{\downarrow} x \rvert$ (@thm:lnx-forest). For every poset this quotient $F(P)$ is a lower bound (@prop:lnx-lower-bound). The direction of the forest matters (@pit:lnx-forest-direction).
- The order polynomial $\Omega(P, m)$ counts the order-preserving maps to $[m]$. It is $\sum_k c_k \binom{m}{k}$, where $c_k$ counts the maps onto $[k]$. Its degree is $n$, and its leading coefficient is $e(P)/n!$ (@thm:lnx-order-polynomial).
- The share $p(x, y)$ is the probability that a random linear extension has $x$ before $y$. A pair is balanced when its share lies in $[1/3, 2/3]$, and $\delta(P)$ is the balance constant (@def:lnx-balance). Each strategy needs at least $\log_2 e(P)$ questions for some linear extension (@prop:lnx-information).
- A poset that is not a chain has two incomparable elements with average positions less than $1$ apart (@prop:lnx-average-heights).
- The $1/3$-$2/3$ conjecture says that $\delta(P) \ge 1/3$ for each finite poset that is not a chain (@rem:lnx-one-third). Linial's theorem proves it for width $2$: a walk of shrinking steps, each less than $1/3$, cannot jump over $[1/3, 2/3]$ (@thm:lnx-width-two).
- The proved bounds for all posets are $3/11$ (1984) and $(5 - \sqrt{5})/10$ (1995). Three preprints of 2026 claim more, and none was refereed on 29 December 2026 (@sec:lnx-known).

| Symbol | Meaning | Section |
| --- | --- | --- |
| $e(P)$ | the number of linear extensions of a finite poset $P$ | @sec:lnx-extensions |
| $r_L(x)$ | the position of $x$ in the linear extension $L$ | @sec:lnx-extensions |
| $P + Q$ | the disjoint union of two posets, with no relation between them | @sec:lnx-counting |
| $P \oplus Q$ | the ordinal sum, with all of $P$ below all of $Q$ | @sec:lnx-counting |
| $\mathord{\downarrow} x$ | the down-set of $x$, the set of the $y$ with $y \le x$ | @sec:lnx-forests |
| $F(P)$ | the quotient $n! / \prod_x \lvert \mathord{\downarrow} x \rvert$ | @sec:lnx-forests |
| $[m]$ | the chain $1 < 2 < \dots < m$ | @sec:lnx-order-polynomial |
| $\Omega(P, m)$ | the order polynomial, the number of order-preserving maps from $P$ to $[m]$ | @sec:lnx-order-polynomial |
| $c_k$ | the number of order-preserving maps from $P$ onto $[k]$ | @sec:lnx-order-polynomial |
| $p(x, y)$ | the share of the linear extensions with $x$ before $y$ | @sec:lnx-balance |
| $\delta(P)$ | the balance constant, the largest $\min(p(x, y), p(y, x))$ | @sec:lnx-balance |
| $\overline{r}(x)$ | the average position of $x$ over all linear extensions | @sec:lnx-balance |
