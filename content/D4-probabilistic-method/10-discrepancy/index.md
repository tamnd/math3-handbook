---
title: Discrepancy and Spencer's six standard deviations theorem
---

We have $n$ points and $m$ sets of points. We want to color each point red or blue so that each set has about as many red points as blue points. Write $+1$ for red and $-1$ for blue. Then a coloring is a vector of signs, and the excess of red over blue in a set is the sum of the signs over the set. @fig:dsc-opening shows an example.

::: figure fig:dsc-opening {fig=d4-dsc-opening width=1}
Eight sets on eight points (seed 5). Row $i$ is the set $S_i$, and a shaded cell means that the point of its column lies in $S_i$. Each cell is shaded with probability $1/2$. The signs above the columns give a coloring $\chi$, and the numbers at the right are the sums $\chi(S_i)$. (a) All points are red, so the sums are the sizes of the sets, from 2 to 6. (b) A best coloring, with every sum $-1$, $0$ or $1$. The bound of @thm:dsc-random for these sets is $\sqrt{16 \ln 16} = 6.66$.
:::

A random coloring gives each sum a mean of 0 and a standard deviation of at most $\sqrt{n}$. For many systems of $n$ sets on $n$ points, the largest of the $n$ sums is then of order $\sqrt{n \ln n}$. So a random coloring is good, but not best. Spencer proved in 1985 that $n$ sets on $n$ points always have a coloring with every sum at most $6 \sqrt{n}$, that is, six standard deviations. The proof colors the points in rounds, and each round uses the pigeonhole principle on a large number of colorings.

## Goals

After this chapter you can:

- compute the discrepancy of small set systems, and prove the bound $\sqrt{2 n \ln(2m)}$ of a random coloring;
- prove that the sets of a Hadamard matrix of order $n$ have discrepancy at least $\sqrt{n}/2$, and that most systems of $n$ random sets have discrepancy more than $\sqrt{n}/8$;
- prove the partial coloring lemma with boxes and the pigeonhole principle;
- prove that $n$ sets on $n$ points have discrepancy at most $120 \sqrt{n}$, and state the constant 6 of Spencer;
- prove the bound $2t - 1$ of Beck and Fiala with a floating coloring and linear algebra;
- define hereditary and linear discrepancy, and prove that the linear discrepancy is at most twice the hereditary discrepancy;
- run four coloring algorithms as programs, and compare their colorings.

## Prerequisites

From Chapter 1 you need [[hypergraph|hypergraphs]] (@def:fmm-hypergraph) and [[property-b|property B]] (@def:fmm-property-b). From P1 you need [[independent-random-variables|independent random variables]], Hoeffding's inequality (@thm:hoeffding), the union bound (@thm:union-bound) and Markov's inequality (@thm:markov-inequality). From A1 you need [[orthogonal-matrix|orthogonal matrices]] (@def:orthogonal-matrix, @prop:orthogonal-matrix), the [[rayleigh-quotient|Rayleigh quotient]] (@def:rayleigh-quotient) and the fact that a [[homogeneous-system|homogeneous system]] with more unknowns than equations has a solution other than 0 (@cor:more-unknowns). From F1 you need the [[pigeonhole-principle|pigeonhole principle]] and [[binomial-coefficient|binomial coefficients]], and from D1 the general form of the principle (@thm:pigeonhole-general). From N3 you need the [[hamming-distance|Hamming distance]] (@def:ms-hamming-distance).
