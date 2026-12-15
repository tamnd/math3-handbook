---
title: Summary
---

- A formal power series $A(x) = \sum a_n x^n$ is a sequence with the rules of polynomials for sums and products (@def:formal-power-series). The product is the convolution $c_n = \sum_k a_k b_{n-k}$ (@prop:convolution-product). The ordinary generating function of a sequence is its series (@def:ordinary-generating-function), and $[x^n] A(x)$ is its coefficient of $x^n$.
- A series has an inverse exactly when its constant term is not 0 (@prop:gf-inverse). The geometric series gives $\frac{1}{1 - x} = \sum x^n$ (@thm:geometric-series-formal), and $\frac{1}{(1 - cx)^k}$ has the coefficients $\binom{n + k - 1}{k - 1} c^n$ (@prop:gf-negative-powers). Substitute only a series with the constant term 0 (@pit:gf-substitute).
- A sequence satisfies a linear recurrence with constant coefficients exactly when its series is $P(x)/Q(x)$ with $Q(x) = 1 - c_1 x - \dots - c_k x^k$ (@thm:gf-rational). Partial fractions then give $a_n$ (@rem:gf-partial-fractions). The series of the ways to pay with coins of values $d_1, \dots, d_m$ is $\prod_i \frac{1}{1 - x^{d_i}}$ (@prop:gf-change).
- The Catalan numbers obey $C_{n+1} = \sum_k C_k C_{n-k}$ (@def:catalan-number). Their series solves $C(x) = 1 + x C(x)^2$ (@prop:gf-catalan-equation), and $C_n = \frac{1}{n + 1} \binom{2n}{n}$ (@thm:catalan-formula). They count binary trees, Dyck paths (@prop:gf-dyck-count), bracketings and the triangulations of a convex polygon (@prop:gf-triangulations).
- An integer partition of $n$ is a nonincreasing list of positive integers with the sum $n$ (@def:integer-partition), and $p(n)$ is their number. Euler's product gives $\sum p(n) x^n = \prod_{k \ge 1} \frac{1}{1 - x^k}$ (@thm:euler-partition-product). The partitions into odd parts are as many as those into distinct parts (@thm:odd-equals-distinct), by the series or by Glaisher's bijection.
- @alg:partition-numbers computes $p(0), \dots, p(n)$ with about $n^2/2$ additions, one factor of Euler's product at a time. The numbers $p(n)$ grow like $\exp(\pi \sqrt{2n/3})$ up to a factor of order $1/n$.
- The exponential generating function of $(a_n)$ is $\sum a_n \frac{x^n}{n!}$ (@def:exponential-generating-function). Its product counts the ways to split a labelled set into two parts with a structure on each (@prop:gf-binomial-convolution). The series $E(x) = \sum \frac{x^n}{n!}$ satisfies $E(ax) E(bx) = E((a + b) x)$ (@prop:gf-exp-add). It gives the series $\frac{E(-x)}{1 - x}$ of the derangements and the series of the surjections (@prop:gf-surjection-egf).
- Use an ordinary series for objects without labels, as coins and partitions, and an exponential series for labelled objects, as permutations and set partitions. With the tools of N1, a series with a positive radius of convergence is a function, and the radius tells how fast its coefficients grow.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $[x^n]$ | the coefficient of $x^n$ in a formal power series, as $[x^n] A(x)$ | @sec:formal-power-series |
| $C_n$ | the Catalan number $C_n$, the number of binary trees with $n$ nodes | @sec:catalan-numbers |
| $p(n)$ | the number of integer partitions of $n$, as $p(n)$ | @sec:integer-partitions |
| $E(x)$ | the exponential series, the sum of $x^n/n!$ over $n$ | @sec:exponential-gf |
