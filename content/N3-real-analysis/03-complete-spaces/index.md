---
title: Completeness and the completion
---

The rational numbers have gaps. The decimal approximations $1$, $1.4$, $1.41$, $1.414$, $\dots$ of $\sqrt 2$ are rational, and from some place on any two of them are as close as we like. Yet no rational number is their limit, since $\sqrt 2$ is not rational. In N1 the completeness axiom fills these gaps, and the Cauchy criterion follows from it: a sequence of real numbers whose terms come close together has a limit.

::: figure fig:cmpl-opening {fig=n3-cmpl-opening width=1}
The decimal approximations of $\sqrt 2$ as a cascade of enlargements. Each row cuts an interval into ten parts and shades the part that contains $\sqrt 2$, and the next row enlarges that part. The left ends $1$, $1.4$, $1.41$, $1.414$ are rational and come close together, but the point they close in on is not rational.
:::

This chapter asks the same question in each metric space. A sequence whose terms come close together is a Cauchy sequence, and a space in which each Cauchy sequence converges is complete. The cascade of @fig:cmpl-opening shows a Cauchy sequence of $\mathbb{Q}$ without a limit in $\mathbb{Q}$. The spaces $\mathbb{R}^m$, $\ell^1$, $\ell^2$, $\ell^\infty$, $B(X)$ and $C[a, b]$ with the uniform distance are complete, and $C[a, b]$ with the $L^1$ distance is not. In a complete space a nested sequence of closed sets with diameters that shrink to $0$ has exactly one common point. Each metric space sits as a dense subset in a complete space, its completion, and a uniformly continuous map extends to the completion. The completion of $\mathbb{Q}$ is $\mathbb{R}$, and the completion of $\mathbb{Q}$ for the $p$-adic distance is a new field, the $p$-adic numbers, in which $-1$ can have a square root.

## Goals

After this chapter you can:

- prove that a sequence in a metric space is a Cauchy sequence, and show that a Cauchy sequence has no limit;
- decide whether a metric space is complete, and use the fact that the closed subsets of a complete space are complete;
- prove that $B(X)$, $C[a, b]$, $\ell^2$ and $\ell^\infty$ are complete, and that $C[a, b]$ with the $L^1$ distance is not;
- use nested closed sets in a complete space to find a point;
- build the completion of a metric space from classes of Cauchy sequences, and extend uniformly continuous maps to it;
- compute the digits of a square root in the $p$-adic numbers.

## Prerequisites

From Chapter 1 you need metric spaces, bounded sets, the diameter, the sequence spaces, $B(X)$, the $L^1$ distance, the $p$-adic distance and isometries (@def:ms-metric-space, @def:ms-bounded, @def:ms-diameter, @def:ms-sequence-spaces, @thm:ms-uniform-distance, @prop:ms-l1-distance, @def:ms-p-adic, @def:ms-isometry). From Chapter 2 you need limits, closed sets and their sequences, closures and dense sets (@def:mtop-limit, @thm:mtop-closed-sequential, @thm:mtop-closure-limits, @def:mtop-dense). From N1 you need Cauchy sequences of real numbers and the Cauchy criterion (@def:cauchy-sequence, @thm:cauchy-criterion), the completeness axiom (@def:reals-complete-field), nested intervals (@prop:reals-nested-intervals), uniform continuity (@def:uniformly-continuous) and uniform limits of continuous functions (@thm:uniform-limit-continuous). From F1 you need equivalence relations and quotient sets (@def:equivalence-relation, @def:quotient-set, @prop:well-defined-quotient-map).
