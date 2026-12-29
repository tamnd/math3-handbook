---
title: Two theorems on the coefficients
---

The numbers $W_k$ and $\lvert w_k \rvert$ of this chapter show two patterns. This section states two theorems about them. Their proofs use algebra far beyond this book, so we give no proofs.

## The coefficients

A sequence $a_0, a_1, \dots, a_n$ of positive numbers is *log-concave* if $a_{k-1} a_{k+1} \le a_k^2$ for $1 \le k \le n - 1$. Then the ratios $a_{k+1} / a_k$ do not increase. So the sequence does not decrease up to some index, and it does not increase after it.

::: theorem thm:glt-log-concave (The coefficients are log-concave) {lean="none: stated without proof; the proof needs a ring and a theory that Mathlib does not have"}
Let $M$ be a matroid of rank $r$ without loops, with $\chi(M, t) = \sum_{k} w_k t^{r-k}$. Then for $1 \le k \le r - 1$,
$$ \lvert w_{k-1} \rvert \, \lvert w_{k+1} \rvert \le \lvert w_k \rvert^{2} . $$
:::

Each $\lvert w_k \rvert$ with $0 \le k \le r$ is positive. Indeed, by @cor:glt-nbc-mobius each flat $F$ of rank $k$ gives at least one NBC set with closure $F$, and so $\lvert w_k \rvert \ge W_k \ge 1$. For $K_6$ the right panel of @fig:glt-levels shows the shape: $1, 15, 85, 225, 274, 120$.

The theorem was a conjecture of Heron, Rota and Welsh. K. Adiprasito, J. Huh and E. Katz put a proof on arXiv on 9 November 2015, and it appeared in 2018 [@adiprasitohuhkatz2018]. They build a ring from the lattice of flats of $M$. For this ring they prove the hard Lefschetz theorem and the Hodge-Riemann relations, two properties of the cohomology of smooth projective varieties. The volume Combinatorial Hodge Theory of this handbook, which is not written yet, studies this ring.

## The Whitney numbers

::: theorem thm:glt-top-heavy (Top heavy) {lean="none: stated without proof; the proof needs a module and a theory that Mathlib does not have"}
Let $L$ be a geometric lattice of rank $r$. Then $W_k \le W_{r-k}$ for $0 \le k \le r/2$.
:::

For $k \le r/2$, the sum of the cases $1, \dots, k$ gives @eq:glt-levels, and the case $k = 1$ is the case $k = 1$ of @thm:glt-levels. For $\Pi_6$ the new case is $W_2 = 65 \le 90 = W_3$. T. A. Dowling and R. M. Wilson stated the theorem as a conjecture in 1974, and it is also called the top heavy conjecture [@bradenmatherneproudfoot2024]. J. Huh and B. Wang proved it in 2017 for the matroids that come from vectors [@bradenmatherneproudfoot2024].

T. Braden, J. Huh, J. P. Matherne, N. Proudfoot and B. Wang put a proof for all matroids on arXiv on 13 October 2020 [@bradenhuhmatherneproudfootwang2026]. On 29 December 2026, Crossref lists this paper in the Journal of the American Mathematical Society, with no volume and no pages yet. The proof builds a module over a ring of the lattice of flats, the intersection cohomology of the matroid, and proves the hard Lefschetz theorem for it. The volume Combinatorial Hodge Theory also takes up this module.

## A table

The table gives both sequences for five matroids. The wheel is the graph with a cycle on four vertices and a fifth vertex joined to all of them. The test `TestValues` computes the table. The test `TestCoefficients` checks both theorems for every matroid of the tests.

| Matroid | $r$ | $W_0, \dots, W_r$ | $\lvert w_0 \rvert, \dots, \lvert w_r \rvert$ |
| --- | --- | --- | --- |
| $M(K_4)$ | $3$ | $1, 6, 7, 1$ | $1, 6, 11, 6$ |
| $F_7$ | $3$ | $1, 7, 7, 1$ | $1, 7, 14, 8$ |
| Vámos | $4$ | $1, 8, 28, 41, 1$ | $1, 8, 28, 51, 30$ |
| wheel | $4$ | $1, 8, 20, 13, 1$ | $1, 8, 24, 31, 14$ |
| $M(K_{3,3})$ | $5$ | $1, 9, 36, 57, 24, 1$ | $1, 9, 36, 75, 78, 31$ |

The Whitney numbers are far from symmetric: the Vámos matroid has $W_1 = 8$ and $W_3 = 41$. This matroid comes from no vectors [@bradenmatherneproudfoot2024], and Chapter 10 proves it. So the theorem of Huh and Wang does not cover it.

::: check chk:glt-coefficients

1. Check @thm:glt-log-concave for the row of the wheel in the table.
2. Which case of @thm:glt-top-heavy for $M(K_{3,3})$ does @thm:glt-levels not give?
3. Show that the numbers $\binom{n}{k}$ with $0 \le k \le n$ are log-concave. Which lattice of this chapter has them as the numbers $\lvert w_k \rvert$?
:::

## What comes next

In a graph drawn in the plane, the edges outside a spanning tree cross to the faces and form a spanning tree of the dual graph. Chapter 10 makes this a theorem on matroids. The complements of the bases of $M$ are the bases of a second matroid on the same set, the dual $M^*$. It also deletes and contracts elements, and the flats of a contraction form an interval of the lattice of flats.
