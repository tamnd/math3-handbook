---
title: Summary
---

- A chain is a set of elements that are pairwise comparable, and an antichain is a set of elements that are pairwise incomparable. The interval $[s, t]$ is the set of the $u$ with $s \le u \le t$, and a poset is locally finite when each interval is finite. A graded poset has a rank function that goes up by one along each cover.
- A lattice is a poset in which each pair has a least upper bound and a greatest lower bound. The main examples are the Boolean lattice $B_n$, the divisor lattice $D_n$, the lattice $L_n(p)$ of the subspaces of $\mathbb{F}_p^n$ and the partition lattice $\Pi_n$. Each interval of $\Pi_n$ is a product of smaller partition lattices.
- The incidence algebra of a locally finite poset holds the functions on its intervals, with the product $(f g)(s, t) = \sum_{s \le u \le t} f(s, u) \, g(u, t)$. A function has an inverse exactly when its values on the diagonal are nonzero, and the inverse follows by a recursion along the intervals.
- The Möbius function $\mu$ is the inverse of the zeta function $\zeta$, which is $1$ on each interval. It satisfies $\mu(s, s) = 1$ and $\mu(s, t) = -\sum_{s \le u < t} \mu(s, u)$, and it inverts the sums over a poset from below and from above.
- The Möbius function of a product of posets is the product of the Möbius functions. In $B_n$ it is $(-1)^{\lvert T \setminus S \rvert}$, and inversion there is inclusion-exclusion. In the divisors it is the Möbius function of number theory.
- In $L_n(p)$, $\mu(U, W) = (-1)^k p^{\binom{k}{2}}$ when $\dim W - \dim U = k$. In $\Pi_n$, $\mu(\hat{0}, \hat{1}) = (-1)^{n-1} (n - 1)!$, and inversion over $\Pi_n$ counts the connected graphs.
- Hall's theorem: $\mu(s, t)$ is the alternating sum $-c_1 + c_2 - c_3 + \dots$ of the numbers of chains from $s$ to $t$.
- The number of Lyndon words of length $n$ over $k$ letters is $\frac{1}{n} \sum_{d \mid n} \mu(d) \, k^{n/d}$, and it is also the number of primitive necklaces. Each word factors in one way as a nonincreasing product of Lyndon words, and Duval's algorithm finds the factors in linear time. With $k = p$, the same number counts the monic irreducible polynomials of degree $n$ over $\mathbb{F}_p$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\hat{0}$ | the least element of a poset; $\hat{1}$ is the greatest element | @sec:mob-posets |
| $\Pi_n$ | the lattice of the set partitions of $[n]$, ordered by refinement | @sec:mob-lattices |
| $\zeta(s, t)$ | the zeta function of a poset, equal to $1$ when $s \le t$ | @sec:mob-incidence-algebra |
| $\mu(s, t)$ | the Möbius function of a locally finite poset | @sec:mob-mobius-function |
