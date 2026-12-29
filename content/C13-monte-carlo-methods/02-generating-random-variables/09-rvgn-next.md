---
title: Testing generators, and what comes next
---

Every proof of this chapter assumes independent exact uniforms, the ideal of @rem:sim-ideal. A generator is a deterministic program, so no proof can show that it meets the ideal. We can only test it for particular defects.

## Two tests

The cube test cuts $[0, 1)^3$ into $k^3$ equal cells and counts the triples $(u_{3j}, u_{3j+1}, u_{3j+2})$ in each cell. For an ideal generator the counts are multinomial, and the statistic $X^2$ of @def:sim-chi-squared has the mean $k^3 - 1$ (@prop:sim-chi-squared-mean). We take $10^6$ triples from RANDU with the seed $1$ and from SplitMix64 with the seed $2026$. The bound is the point that the chi-squared law exceeds with a probability below $2 \cdot 10^{-8}$.

| $k$ | RANDU | SplitMix64 | bound |
| --- | --- | --- | --- |
| $10$ | $7390.1$ | $979.4$ | $1264.8$ |
| $20$ | $730350.8$ | $8129.5$ | $8714.3$ |
| $30$ | $1608177.1$ | $26702.3$ | $28296.6$ |

RANDU fails at every $k$: its 15 planes miss many cells and crowd the others. SplitMix64 passes.

The gap test watches one interval $[\alpha, \beta)$ with $p = \beta - \alpha$. The number of outputs between two visits to the interval is geometric: it equals $j$ with the probability $p (1 - p)^j$. We count $10^5$ gaps in the classes $0, 1, \dots, 19$ and $\ge 20$, and the bound for $20$ degrees of freedom is $77.20$. For $[0, 0.1)$, RANDU gives $22.68$ and SplitMix64 gives $12.07$. For $[0, 0.5)$, they give $24.05$ and $29.90$. Both generators pass. The gap test looks at one coordinate at a time, so it cannot see planes in three dimensions. A test finds only the defects that it looks for.

## Batteries of tests

L'Ecuyer and Simard collect many such tests in the library TestU01, with predefined batteries for uniform numbers and for bits, and they apply the batteries to a long list of widely used generators [@lecuyer2007]. Salmon and his coauthors report that Philox and Threefry pass the battery BigCrush of TestU01 [@salmon2011]. These are empirical reports. This volume does not prove them, and a pass is evidence, not a theorem.

## What comes next

So the theory of this volume rests on a model: exact independent uniforms, and samplers that are exact under that model. This chapter proved the second half for every sampler that we use. The first half is an assumption, and @prop:rvgn-float-uniform measures its cost in rounding. Two habits protect a computation: use a generator that passes the batteries, and repeat an important result with a second generator of a different design.

Chapter 3 takes the samplers as given and makes the estimates more precise for the same number of samples. The use of random bits inside algorithms, for example for hashing and for primality tests, belongs to the volume on randomized algorithms.

::: check chk:rvgn-next

1. Why does the cube test take disjoint triples and not the overlapping triples $(u_j, u_{j+1}, u_{j+2})$?
2. For the gap test with $p = 0.1$, what is the probability of the class $\ge 20$?
:::
