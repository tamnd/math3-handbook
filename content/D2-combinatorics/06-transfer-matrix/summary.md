---
title: Summary
---

- A generating function $P(x)/Q(x)$ whose denominator has only roots of unity as roots has a quasipolynomial as its coefficients, a polynomial in $n$ that depends on the residue of $n$. The ways to pay $n$ with coins and the partitions into at most three parts are examples.
- For a square matrix $A$, $\sum_n A^n x^n = (I - xA)^{-1}$, and each entry is a quotient of determinants with the common denominator $Q(x) = \det(I - xA) = x^m p_A(1/x)$.
- The closed walks with a marked start have the generating function $-xQ'(x)/Q(x)$, the series of the traces of the powers of $A$. Newton's identities give the coefficients of $Q$ from the traces, and the recurrence of Faddeev and Le Verrier computes them.
- The transfer matrix method counts objects built one step at a time as walks in a weighted graph of states. Words with no two adjacent ones, colourings of a path and a cycle, and words with runs of odd length are examples.
- The domino tilings of an $m \times n$ board are the closed walks at the empty state in a graph of $2^m$ cut states. For $m = 3$ the generating function is $(1 - x^2)/(1 - 4x^2 + x^4)$.
- Kasteleyn, Temperley and Fisher gave a product of cosines for the number of tilings of each board, with 12,988,816 for the chessboard.
- A regular language, the set of words accepted by a finite automaton, has a rational generating function with the denominator $\det(I - xA)$.
- The automaton of a pattern has the failure links of Knuth, Morris and Pratt. The words that avoid a pattern $w$ of length $k$ have the generating function $c_w(x)/(x^k + (1 - qx) c_w(x))$, where $c_w$ is the correlation polynomial.
- The mean waiting time for a pattern is $q^k c_w(1/q)$, and Conway's rule gives the odds in Penney's game, in which each pattern of length 3 has a better reply.
- When some power of a nonnegative matrix is positive, its largest eigenvalue $\rho$ is simple and dominant, and the counts of walks grow like $\rho^n$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $c_{w}(x)$ | the correlation polynomial $c_w(x)$ of a word $w$, the sum of the $x^i$ over the shifts $i$ at which $w$ agrees with itself | @sec:tfm-automata |
