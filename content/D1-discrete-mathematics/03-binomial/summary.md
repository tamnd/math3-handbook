---
title: Summary
---

- The binomial coefficient $\binom{n}{k}$ of Pascal's rule counts the $k$-subsets of an $n$-set (@thm:choose-counts-subsets). The proof fixes an element and asks whether a subset contains it. So $\binom{n}{k} = n!/(k!\,(n-k)!)$, and row $n$ sums to $2^n$ (@cor:bin-row-sum).
- A binomial coefficient has three readings: a count, an entry of Pascal's triangle, and the coefficient of $x^k$ in $(1+x)^n$ (@prop:bin-expansion). Each reading gives a style of proof.
- Counting proves symmetry (@prop:bin-symmetry), the hockey stick $\sum_{j=k}^{n}\binom{j}{k} = \binom{n+1}{k+1}$ (@thm:hockey-stick) and Vandermonde's identity $\sum_j \binom{m}{j}\binom{n}{k-j} = \binom{m+n}{k}$ (@thm:vandermonde), with the sum of squares $\sum_j \binom{n}{j}^2 = \binom{2n}{n}$ as a case.
- Values of $x$ and derivatives in $(1 + x)^n$ give the alternating sums (@prop:bin-partial-alternating) and $\sum_k k\binom{n}{k} = n 2^{n-1}$ (@prop:bin-moments). A row has its weight at $n/2$, in a window of width about $\sqrt{n}$.
- Each row rises to its middle and then falls (@prop:bin-unimodal). The central binomial coefficient $\binom{2n}{n}$ (@def:central-binomial) lies between $4^n/(2n+1)$ and $4^n$ (@prop:central-binomial-bounds), and is about $4^n/\sqrt{\pi n}$.
- The reflection principle matches the lattice paths from $A$ to $B$ that touch a line with all paths from the mirror image of $A$ to $B$ (@def:lattice-path, @thm:reflection-principle). It counts the paths below the diagonal (@cor:bin-paths-below) and solves the ballot problem: $A$ stays ahead with chance $(a - b)/(a + b)$ (@thm:ballot).
- Modulo a prime $p$, $(1 + x)^p \equiv 1 + x^p$ (@prop:bin-prime-row). Modulo 2 the triangle repeats in blocks of $2^j$ rows (@prop:pascal-mod-2), and row $n$ has $2^{s(n)}$ odd entries (@cor:bin-odd-entries). Lucas's theorem gives $\binom{n}{k}$ modulo $p$ from the base $p$ digits of $n$ and $k$ (@thm:lucas).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\binom{n}{k}$ | the binomial coefficient, the number of $k$-subsets of an $n$-set, 0 when $k < 0$ or $k > n$ | @sec:two-meanings |
| $\binom{2n}{n}$ | the central binomial coefficient | @sec:central-binomial |
| $a \equiv b \pmod{n}$ | $a$ and $b$ are congruent modulo $n$; for polynomials, coefficient by coefficient | @sec:binomial-mod-p |
