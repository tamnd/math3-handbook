---
title: Line bundles and divisors
---

In $\mathbb{Z}[\sqrt{-5}]$ the ideal $P = (2, 1 + \sqrt{-5})$ has two generators, and no single element generates it. But $6 = (1 + \sqrt{-5})(1 - \sqrt{-5})$. So if $3$ is invertible, then $2$ is a multiple of $1 + \sqrt{-5}$, and one generator is enough. If $2$ is invertible, then $2$ generates the ideal. Each prime of the ring satisfies one of the two conditions. So $P$ has one generator near each point of the spectrum, and it has none on the whole spectrum (@fig:lbd-opening).

::: figure fig:lbd-opening {fig=g13-lbd-opening width=0.95}
The ring $\mathbb{Z}[\sqrt{-5}]$ is drawn as a lattice, with $1$ to the right and $\sqrt{-5}$ upwards. All marks except the small ones are elements of $P = (2, 1 + \sqrt{-5})$. The filled marks are the multiples of $2$ in the left picture, one half of $P$. In the right picture they are the multiples of $1 + \sqrt{-5}$, one third of $P$. So the first generator is enough where $2$ is invertible, and the second where $3$ is invertible.
:::

An object that looks like the ring near each point, but not on the whole space, is a line bundle. This chapter studies line bundles on schemes in three ways. The first way is algebra: they form a group under the tensor product, and for the ring of integers of a number field this group is the class group. The second way is geometry: a line bundle with a section has a set of zeros, a sum of closed subsets of codimension one with integer coefficients. Such sums are divisors. The third way is a use: a line bundle with $n + 1$ sections without a common zero is the same as a map to $\mathbb{P}^n$.

How much do the divisors know about the line bundles? On a smooth curve they know everything. On a quadric cone the line through the vertex is a divisor that comes from no line bundle. The chapter explains the difference by unique factorization in the local rings.

## Goals

After this chapter you can:

- describe a line bundle by units on the overlaps of a cover, and compute Picard groups from this;
- find the divisor of a rational function, and prove that it is a finite sum;
- compute divisor class groups by the removal of a closed subset;
- pass between Cartier divisors, line bundles and Weil divisors, and say when they agree;
- construct every morphism from a scheme to projective space from a line bundle and sections;
- decide whether a line bundle is ample, and use this to embed a scheme;
- use the universal property of the blow-up.

## Prerequisites

You need locally free sheaves, the sheaves $\mathcal{O}(d)$ and the extension of sections from Chapter 8, and Proj, the Segre embedding and the blow-up from Chapter 7. From Chapter 5 you need normal schemes and codimension. From A7 the text uses associated primes (Chapter 4), the principal ideal theorem (Chapter 7), discrete valuation rings and Dedekind domains (Chapter 10). Divisors on curves were the subject of G7 (Chapter 8), and line bundles on varieties of G7 (Section 12.8). They are useful as models, but the proofs here do not depend on them.
