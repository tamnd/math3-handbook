---
title: Summary
---

- A bijective proof explains an identity, keeps track of the objects, and gives an algorithm. A weighted set has the generating function $\sum_a x^{w(a)}$, and a bijection that keeps the weight proves an identity of series.
- A signed set gives each element the sign $1$ or $-1$, and its signed sum counts the positive elements minus the negative ones.
- An involution satisfies $\iota(\iota(a)) = a$. If it reverses the sign off its fixed points, the signed sum equals the signed sum over the fixed points, and the same holds with weights that the involution keeps.
- An involution must change the element at a place that the change does not move: the toggle of $n$, or the toggle of the least bad property.
- Inclusion and exclusion is one sign-reversing involution on the pairs $(x, T)$ with $T \subseteq P(x)$. It counts derangements and surjections, and it proves the identity behind binomial inversion.
- A determinant is a signed sum over the permutations. Gessel's involution exchanges the first two players with equal scores in a tournament, and it proves the Vandermonde determinant.
- The involution principle of Garsia and Milne turns two sign-reversing involutions and a bijection that keeps signs into a bijection between the sets of fixed points.
- Dyck paths, plane trees, binary trees, triangulations and noncrossing partitions are counted by $C_n$, and explicit maps join them.
- The cycle lemma: a sequence of integers, each at most 1, with the sum $k \ge 1$ has exactly $k$ rotations with all partial sums positive. It gives $C_n = \frac{1}{2n+1}\binom{2n+1}{n}$ and the ballot theorem.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{sgn} a$ | the sign of an element of a signed set | @sec:invol-signed-sets |
| $\operatorname{Fix} \iota$ | the set of the fixed points of an involution | @sec:invol-signed-sets |
