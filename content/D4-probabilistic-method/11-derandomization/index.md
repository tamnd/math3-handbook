---
title: "Derandomization by conditional expectations"
---

The Petersen graph has 15 edges. A random set of vertices cuts each edge with probability $1/2$, so D1 concluded that some cut has at least 8 edges (@prop:large-cut). The proof names no such cut. Can we find one without random bits, and without a look at all $2^{10}$ sets?

::: figure fig:drnd-opening {fig=d4-drnd-opening width=1}
The method of conditional expectations on the Petersen graph. (a) The vertices are placed in the order $0, 1, \dots, 9$; each goes to the side opposite to most of its placed neighbors, with a tie to the light side. The 12 thick edges are cut. (b) The conditional mean of the cut size after each step: it starts at $7.5$, never falls, and ends at the size 12 of the cut found. No cut of the Petersen graph has more than 12 edges.
:::

The answer is yes, and the tool is the mean itself. Place the vertices one at a time. The mean of the cut size, given the sides chosen so far, is the average of the two means after the next step, so one choice does not lower it. At the end the mean is the size of the cut.

This chapter turns proofs by the first moment method into algorithms. The method of conditional expectations finds large cuts, assignments that satisfy most clauses, and colorings of $K_n$ with few monochromatic cliques. In a game it gives Breaker a strategy. When the conditional mean is hard to compute, an upper bound with the same averaging property does the work. If a proof uses only $k$-wise independence, a search of a small sample space replaces the random choice. The chapter ends with a lower bound on the size of such spaces.

## Goals

After this chapter you can:

- run the method of conditional expectations on cuts, formulas of $k$-SAT and colorings of $K_n$;
- prove the theorem of Erdős and Selfridge and apply it to the Ramsey game;
- build a pessimistic estimator, and balance a set system with discrepancy less than $\sqrt{2n \ln(2m)}$ by a deterministic algorithm;
- construct $k$-wise independent variables from polynomials over a prime field, and search such a space;
- prove that a $k$-wise independent space of $n$ nonconstant variables has at least $\sum_{i \le k/2} \binom{n}{i}$ points;
- run the algorithms of the chapter as programs.

## Prerequisites

From D1: [[graph-cut|cuts]] (@def:dp-cut, @prop:large-cut), the [[expectation-finite|expectation]] on a finite space (@def:expectation-finite, @thm:linearity-expectation-finite), [[indicator-variable|indicator variables]] (@def:indicator-variable), [[ramsey-number|Ramsey numbers]] (@def:ramsey-number) and [[monochromatic|monochromatic]] cliques (@def:monochromatic). From P1: [[conditional-probability|conditional probability]] (@def:conditional-probability), the [[conditional-expectation|conditional expectation]] given a value (@def:conditional-expectation-value), [[independent-random-variables|independent random variables]] (@def:independent-random-variables, @thm:expectation-product-independent), [[pairwise-independent|pairwise independence]] (@prop:pairwise-not-mutual), the union bound (@thm:union-bound) and Markov's inequality (@thm:markov-inequality). From A1: [[field|fields]] (@def:field), [[linear-independence|linear independence]] (@thm:exchange) and [[orthonormal|orthonormal]] lists (@def:inner-product, @thm:orthogonal-independent). From Chapter 1: the [[first-moment-method|first moment method]] (@rem:fmm-method) and the mean number of monochromatic cliques (@eq:fmm-ramsey-mean). From Chapter 2: independent sets by deletion (@thm:altr-independent). From Chapter 10: [[discrepancy|discrepancy]] (@def:dsc-discrepancy) and the random coloring (@thm:dsc-random).
