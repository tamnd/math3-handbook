---
title: Filters and nets
---

In a metric space, sequences find the closure of a set, test continuity and test compactness. In a general space they cannot do these tasks. Chapters 1 and 2 met the cocountable line, where a set can have points in its closure that no sequence of the set reaches. This chapter replaces the sequence by a family of points indexed by a larger ordered set. @fig:fil-opening shows the main example: the net has one point in each neighbourhood of $p$, and the smaller neighbourhoods come later in the order.

::: figure fig:fil-opening {fig=g1-fil-opening width=0.8}
A net that converges to $p$. Its indices are the neighbourhoods of $p$, and a smaller neighbourhood comes later. In each neighbourhood $U$ the net has a point $x_U$, drawn outside the next, smaller set. The points of the later indices lie in the smaller sets, so they close in on $p$.
:::

There are two ways to make this idea precise. A net is a function from a directed set, as in the figure. A filter is a family of large sets, as in F3, Chapter 9. The two give the same theory, and this chapter proves it. Nets look like sequences, so the proofs of N3 carry over with few changes. Filters are families of sets, so they need no index set, and Mathlib takes them as its language for all limits.

The last section uses ultrafilters. A space is compact exactly when each ultrafilter on it converges. Chapter 9 proves the Tychonoff theorem with this test.

## Goals

After this chapter you can:

- give spaces where sequences do not find the closure, and prove that first countable spaces are sequential;
- find closures, test continuity and test the Hausdorff property with nets and with filters;
- go from a net to its filter of tails and from a filter to its net, and say why the two give the same limits;
- build a convergent subnet from a cluster point;
- prove that a space is compact exactly when each ultrafilter on it converges, and exactly when each net has a convergent subnet.

## Prerequisites

From F3 you need filters, ultrafilters and their existence by Zorn's lemma (@def:club-filter, @def:club-ultrafilter, @prop:club-ultrafilter-char, @thm:club-ultrafilter-exists), and the fact that a countable set of countable ordinals has an upper bound below $\omega_1$ (@thm:cof-successor-regular, @lem:cof-bounded). From N3 you need sequences in metric spaces. From Chapters 1 and 2 you need neighbourhoods, convergent sequences, the order topology, continuity at a point and the closure by open sets (@def:tsp-neighbourhood, @def:tsp-convergence, @def:tsp-order-topology, @def:tmap-continuous-at, @prop:tsp-closure-limit-points). From Chapters 5 and 6 you need compactness by closed sets, Hausdorff spaces and first countable spaces (@thm:tcpt-fip, @def:tcpt-hausdorff, @def:sax-first-countable, @thm:sax-sequence-lemma).
