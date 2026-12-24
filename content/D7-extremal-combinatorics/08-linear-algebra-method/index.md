---
title: "The linear algebra method"
---

A town has six people, and they like to form clubs. The mayor allows only clubs with an odd number of members, and every two clubs must have an even number of common members. How many clubs can there be? A second mayor wants an even number of members in each club, and everything else stays the same. @fig:ldim-opening shows a largest list of clubs for each rule.

::: figure fig:ldim-opening {fig=d7-ldim-opening width=1}
Largest lists of clubs for the six people $1, \dots, 6$. Each row is a club, and a filled cell marks a member. On the left all sizes are odd and every two rows have an even number of common cells. There are 6 clubs. On the right all sizes are even, with the same rule for two rows. There are 8 clubs, and one of them is empty.
:::

The two rules look almost equal, but the answers are of different kinds. With $n$ people the first rule allows at most $n$ clubs, and the second allows $2^{\lfloor n/2 \rfloor}$ of them. For $n = 100$ these are 100 clubs and more than $10^{15}$ clubs.

The proof of the first bound takes three lines. A club becomes a vector with an entry for each person. The rule says that these vectors are linearly independent, and a space of dimension $n$ has at most $n$ independent vectors. This is the whole method of this chapter. We give a vector, a polynomial or a matrix row to each object, we use the rule to prove independence, and we compute a dimension. The method often gives the exact answer where a count gives only the right size.

The same idea reaches far from clubs. It gives explicit graphs with no large clique and no large independent set. It shows that the plane is a poor guide for space of high dimension. A set of diameter 1 in the plane splits into three parts of smaller diameter. In dimension 1325 there is a finite set for which 1326 parts are not enough.

## Goals

After this chapter you can:

- turn a rule on the intersections of sets into linear independence, over $\mathbb{F}_2$, over $\mathbb{F}_p$ or over $\mathbb{R}$;
- prove that $K_n$ is not a union of fewer than $n - 1$ edge-disjoint complete bipartite graphs;
- bound a set of points with two distances by a space of polynomials;
- prove the bounds of Ray-Chaudhuri and Wilson and of Frankl and Wilson with inclusion matrices;
- build Ramsey graphs, sets that need many parts of smaller diameter, and a lower bound for the chromatic number of space;
- bound skew pairs of sets with determinants, and find the smallest weakly saturated graphs;
- compute ranks over a prime field and check all of this for small cases.

## Prerequisites

From A1 you need [[linear-independence|linear independence]], [[dimension|dimension]], the [[rank-of-matrix|rank]] of a matrix, determinants, and vector spaces over the field $\mathbb{F}_p$ (@sec:other-fields). From D1 you need [[ramsey-number|Ramsey numbers]] and the [[chromatic-number|chromatic number]]. From Chapter 6 of this volume you need the language of families of sets, and in @sec:ldim-intersections we compare with @thm:sset-ekr. @sec:ldim-skew-pairs continues the set pairs of D4 (@thm:fmm-set-pairs). No other chapter of this volume is needed.
