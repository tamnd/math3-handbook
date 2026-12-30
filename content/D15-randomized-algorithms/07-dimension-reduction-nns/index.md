---
title: Dimension reduction and nearest neighbour search
---

Data often come as points in a space of high dimension. A document is the set of its words, and an image is a long list of pixels. Many algorithms slow down as the dimension grows. This chapter gives two remedies, both random. The first multiplies the points by a random matrix with few rows. The lemma of Johnson and Lindenstrauss says that $O(\log n/\varepsilon^2)$ rows keep all squared distances among $n$ points within the factors $1 \pm \varepsilon$, whatever the dimension. The second remedy puts the points into hash tables in which near points share a bucket more often than far points. Then a query for a near point looks at far fewer than $n$ points. The answer may be any point within $c$ times the asked distance $r$, as @fig:dimr-ann shows.

::: figure fig:dimr-ann {fig=d15-dimr-ann width=0.6}
The approximate near neighbour problem in the plane, with $c = 2$. The point $p$ lies within the distance $r$ of the query $q$, so an answer must exist. It may be $p$ or one of the three points between the circles, but never a hollow point outside the radius $cr$.
:::

## Goals

After this chapter you can:

- prove that a Gaussian matrix with $k \ge 4 \ln n/(\varepsilon^2/2 - \varepsilon^3/3)$ rows keeps all squared distances among $n$ points within $1 \pm \varepsilon$, and compute $k$;
- prove the upper tail of the same bound for a matrix of random signs, by a comparison of moments;
- bound the change of inner products and angles under such a map;
- define locality-sensitive hashing, and build tables that answer an approximate near neighbour query with about $n^\rho$ distance computations;
- use bit sampling, MinHash and SimHash for Hamming distance, for sets and for angles.

## Prerequisites

From P1 you need the [[normal-distribution|normal law]] (@thm:normal-affine), the chi-squared law (@def:cl-chi-squared), polar coordinates of a normal pair (@ex:jd-polar-normal) and the [[moment-generating-function|moment generating function]] (@thm:mgf-sum-independent). Also from P1 you need the union bound (@thm:union-bound), the mean of the geometric law (@prop:dl-geometric-mean-variance), and the inequalities of Markov and Chebyshev (@thm:markov-inequality, @thm:chebyshev-inequality). From P3 you need that a linear image of a Gaussian vector is Gaussian (@prop:lind-gaussian-linear), and that uncorrelated coordinates of a Gaussian vector are independent (@prop:lind-uncorrelated-independent). From A1 you need the [[inner-product|inner product]] and the parallelogram law (@prop:parallelogram-law). From D12 you need [[hash-table|hash tables]], and from N3 the [[hamming-distance|Hamming distance]]. From Chapter 1 you need the random RAM (@def:mcut-random-ram) and amplification (@prop:mcut-amplify), and from Chapter 3 perfect hashing (@thm:hash-fks). The volumes C5 Data Analysis and P8 High-Dimensional Probability are named only in words.
