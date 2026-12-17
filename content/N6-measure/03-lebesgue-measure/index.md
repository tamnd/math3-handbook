---
title: "Outer measure and the construction of Lebesgue measure"
---

How long is a set of real numbers that is not an interval? @fig:omeas-opening shows one way to find out. The set $E$ is an interval with a sequence of points that crowd toward $0.9$. We cover $E$ by open intervals and add up their lengths. One interval gives the total $0.80$, two intervals give $0.70$, and a cover that puts a short interval around each point gives $0.41$. Each better cover gives a smaller total, and no cover can do better than $0.3$, the length of the interval part. The best total over all covers is the outer measure of $E$, and this chapter turns it into Lebesgue measure.

::: figure fig:omeas-opening {fig=n6-omeas-opening width=0.9}
The set $E = [0.2, 0.5] \cup \{0.9 - 0.3 \cdot 2^{-n} : n \ge 0\} \cup \{0.9\}$ on the bottom line, and three covers of $E$ by open intervals. From the top, the totals are $0.8$, $0.7$ and $0.40875$. The last cover puts an interval of length $0.04 \cdot 2^{-n}$ around each point $0.9 - 0.3 \cdot 2^{-n}$ for $n \le 5$ and one interval of length $0.01$ around the rest. Shorter intervals around the points push the total down toward $0.3$.
:::

Chapter 1 showed that no length can be defined on all subsets of $\mathbb{R}$, and Chapter 2 gave the frame for a length on some subsets: a $\sigma$-algebra and a measure on it. This chapter fills the frame. Outer measure gives every set a size, but it is not additive (@sec:omeas-outer). The test of Carathéodory picks out the sets on which it is additive, and they form a $\sigma$-algebra (@sec:omeas-caratheodory). For the outer measure of intervals this gives Lebesgue measure, which measures every Borel set (@sec:omeas-lebesgue). Every measurable set lies between a compact set and an open set of almost the same measure (@sec:omeas-regularity). The same construction extends any premeasure on an algebra (@sec:omeas-extension) and gives a measure for every increasing right continuous function (@sec:omeas-stieltjes). In $\mathbb{R}^n$ boxes take the place of intervals (@sec:omeas-rn), and the last section proves the existence of the uniform law that P1 took on trust (@sec:omeas-link-p1).

## Goals

After this chapter you can:

- compute the outer measure of simple sets from covers by intervals, and prove that a countable set has outer measure $0$;
- prove that the outer measure of an interval is its length;
- state the test of Carathéodory and prove that the sets that pass it form a $\sigma$-algebra on which the outer measure is a complete measure;
- prove that every Borel set of $\mathbb{R}$ is Lebesgue measurable, and compute the measure of the Cantor set and of a fat Cantor set;
- squeeze a measurable set between a compact set and an open set, and between an $F_\sigma$ set and a $G_\delta$ set;
- extend a premeasure on an algebra to a measure, and say when the extension is unique;
- build the Lebesgue-Stieltjes measure of an increasing right continuous function, and compute it on unions of intervals;
- count dyadic squares to bound the measure of a planar set, and compare Lebesgue measure with Jordan content;
- prove that Lebesgue measure is the only translation invariant measure on $\mathbb{R}^n$ that gives the unit cube the measure $1$.

## Prerequisites

From Chapter 2 you need $\sigma$-algebras, the Borel sets, measures and their continuity along monotone sequences, and null sets. From N3 you need sets of measure zero (@def:leb-measure-zero), the theorem that an interval is not null (@thm:leb-interval-not-null), the fat Cantor set (@prop:leb-fat-cantor), the Cantor set (@def:cpt-cantor-set, @thm:cpt-cantor-set) and the Cantor function (@prop:bv-cantor-function). From N2 you need the theorem of Heine and Borel (@thm:heine-borel) and Jordan content (@def:content-zero, @def:jordan-measurable). The last section uses distribution functions and quantile functions from P1 (@def:distribution-function, @def:quantile-function).
