---
title: Sunflowers
---

Draw edges between points, as many as you like, but obey one rule. No three edges may share one point, and no three edges may be pairwise disjoint. How many edges can you draw? @fig:sunf-opening shows a picture with six edges.

::: figure fig:sunf-opening {fig=d7-sunf-opening width=1}
(a) Two triangles without a common point. No three of the six edges share a point, and no three of them are pairwise disjoint. (b) Three sets with four points each. Every two of them have exactly the marked point in common, so they form a sunflower with three petals.
:::

A seventh edge is not possible, on any number of points. The next section proves this in a few lines. The forbidden pictures, three edges at one point and three disjoint edges, are the two kinds of sunflowers with three petals that edges can form. In a sunflower every two sets have the same intersection.

For edges the exact answer is easy. For sets with $w$ points the question is old and hard. Erdős and Rado proved in 1960 that a large family of $w$-sets always holds a sunflower, and asked how large it must be. Their bound grows like $w!$. They asked for a bound of the form $C^w$. This chapter proves a bound that is close to this form, shows what can be done with sunflowers, and says what is known about the question.

The last part of the chapter is about another old question on families of sets. A finite family contains the union of every two of its sets. Must some point lie in half of the sets? The question is open since 1979. We prove a weaker bound, more than 38 percent, with the entropy of random sets. The first bound of this kind is from 2022.

## Goals

After this chapter you can:

- find the largest families of pairs without a sunflower, and build large families of $w$-sets from small ones;
- pass from a large family to a link that is spread, and find a sunflower in it with a random partition;
- compare two bounds with exact numbers, and say for which $w$ each of them is better;
- replace a family by the kernels of its sunflowers, and bound families in which every two sets share $t$ points;
- explain how a bound for $w$-sets gives a bound for all subsets of $[n]$;
- use four rules for the entropy of random variables;
- prove that in a finite family closed under unions some point lies in at least the share $\frac{3 - \sqrt 5}{2}$ of the sets;
- find a sunflower in a large family with a fast program.

## Prerequisites

From D4 Chapter 12 you need the definition of a [[sunflower]] (@def:kkc-sunflower) and the bound of Erdős and Rado (@thm:kkc-erdos-rado). @sec:sunf-spread uses spread families (@def:kkc-spread) and the bound for thresholds (@cor:kkc-fknp) from the same chapter. We recall both there. From Chapter 6 you need the notation $[n]$, $\mathcal{P}([n])$ and $\binom{[n]}{k}$, and @thm:sset-ahlswede-khachatrian for a comparison. From P1 you need Jensen's inequality (@thm:jensen). Everything about entropy is explained in @sec:sunf-entropy.

All sets that are members of a family are finite. A family has no repeated members. The function $\log$ is the natural logarithm, and $\log_2$ is the logarithm to the base 2.
