---
title: "Link: inclusion and exclusion"
---

This section relates Möbius inversion to the counting methods of D1. The later chapters do not depend on it.

## Möbius inversion as inclusion and exclusion {#sec:arf-inclusion link=D1}

Let $n$ have the distinct prime factors $p_1, \dots, p_r$. To count the $k \leq n$ that are coprime to $n$, let $A_i$ be the set of the multiples of $p_i$ in $\{1, \dots, n\}$. For a set $S$ of indices, the intersection of the $A_i$ with $i \in S$ is the set of the multiples of $d_S = \prod_{i \in S} p_i$, and it has $n/d_S$ elements. The [[inclusion-exclusion|principle of inclusion and exclusion]] gives
$$
\varphi(n) = \sum_{S \subseteq \{1, \dots, r\}} (-1)^{|S|} \frac{n}{d_S} = \sum_{d \mid n} \mu(d) \frac{n}{d} ,
$$
since the numbers $d_S$ are exactly the squarefree divisors of $n$, and $\mu(d_S) = (-1)^{|S|}$. This is @prop:arf-phi-mobius again; D1 proves it this way.

The match is general. The divisors of a squarefree $n = p_1 \cdots p_r$ correspond to the subsets of $\{1, \dots, r\}$, and $d \mid e$ exactly when the subset of $d$ lies in that of $e$. Under this match, Möbius inversion on the divisors of $n$ is the inclusion and exclusion formula for subsets. For an $n$ with square factors, the divisors form a grid, as in @fig:arf-divisor-lattice, and $\mu$ is the product of the functions for each prime. So $\mu(e/d)$ is nonzero only when $e/d$ is squarefree, that is, when $d$ lies at most one step below $e$ in each direction of the grid.

Rota saw in 1964 that both are cases of one idea. Every finite [[partial-order|partially ordered set]] has a Möbius function, defined by an inverse like that of @thm:arf-convolution-group, and an inversion formula. For the subsets of a set it gives inclusion and exclusion, and for the divisors of $n$ it gives the classical $\mu$.

D1 counts all necklaces, primitive or not, with the rotations of a circle. The count is
$$
\frac{1}{n} \sum_{d \mid n} \varphi(d) \, a^{n/d} ,
$$
by Burnside's lemma: the rotation by $k$ fixes $a^{\gcd(k, n)}$ strings, and $\gcd(k, n) = n/d$ for exactly $\varphi(d)$ values of $k$. For $a = 2$ and $n = 4$ it gives $(16 + 4 + 2 \cdot 2)/4 = 6$: the 3 primitive necklaces of @sec:arf-mobius, together with $0000$, $1111$ and $0101$.
