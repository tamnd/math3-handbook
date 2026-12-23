---
title: "Set systems: Sperner, Erdős-Ko-Rado and Kruskal-Katona"
---

How many subsets of a set with four elements can you choose such that no chosen set contains another one? The six pairs are a good choice. @fig:sset-opening shows all 16 subsets in five levels, and the pairs are the level in the middle. Can a clever mix of small and large sets do better?

::: figure fig:sset-opening {fig=d7-sset-opening width=1}
The 16 subsets of $\{1, 2, 3, 4\}$, one level for each size from 0 to 4. A line joins two sets when the upper one has one element more. The levels have $1, 4, 6, 4, 1$ sets. The six marked pairs are a largest family in which no set contains another one.
:::

This is the first of three questions about families of sets. In each one a rule limits the family, and we ask how large it can be. The second rule is that every two sets have a common element. The third question turns the direction around. A family of $m$ sets of size $k$ covers many sets of size $k - 1$. How few can they be?

All three questions have exact answers, for every size of the ground set, and the best families are easy to describe. The proofs use three tools that you will meet again. The first is a double count along chains or circles. The second is a partition of all subsets into chains. The third is compression: we change a family step by step until it has a simple form, and no step makes it worse.

## Goals

After this chapter you can:

- bound a family without inclusions by the LYM inequality, and say which families are largest;
- split all subsets of $[n]$ into symmetric chains, and use such a partition to count sums that lie close together;
- prove the theorem of Erdős, Ko and Rado with a circle, and find the largest family without a common element;
- write a number as a cascade of binomial coefficients, and read the smallest shadow from it;
- prove the theorem of Kruskal and Katona by compressions;
- find a shattered set in a large family, and bound the edges inside a set of vertices of the cube;
- list sets in colex order with a few operations on bits.

## Prerequisites

You need binomial coefficients and double counting from D1, and [[power-set|power sets]] from F1. From D4 Chapter 1 you need the inequality for pairs of sets (@eq:fmm-lym), which gives a second proof in @sec:sset-sperner. From D4 Chapter 8 you need [[down-set|down-sets]] and one result on unions of intersecting families (@prop:corr-kleitman-union). One exercise uses the ratio bound of D3 (@thm:gmx-ratio-bound). No other chapter of this volume is needed. Chapter 7 and Chapter 8 use the results of this chapter.
