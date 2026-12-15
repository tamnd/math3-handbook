---
title: Compactness
---

In N1, a continuous function on a closed bounded interval $[a, b]$ has a largest value, and it is uniformly continuous. Both proofs take a sequence in $[a, b]$ and pass to a convergent subsequence, by the theorem of Bolzano and Weierstrass (@thm:bolzano-weierstrass). On an open interval, or on all of $\mathbb{R}$, both results fail. So the interval $[a, b]$ has a property that $(a, b)$ and $\mathbb{R}$ lack, and this chapter names it and studies it in each metric space.

::: figure fig:cpt-opening {fig=n3-cpt-opening width=1}
An open cover of $[0, 1]$ and a finite subcover. Each point $x$ of $[0, 1]$ gets an open interval about it, wider towards the right, and a sample of these intervals is drawn in grey. Twelve of the intervals, drawn in colour, overlap one another and already cover $[0, 1]$.
:::

The property has three forms. A set is compact when each family of open sets that covers it has a finite subfamily that still covers it, as in @fig:cpt-opening. It is sequentially compact when each sequence in it has a subsequence that converges in it. It is totally bounded when for each $\varepsilon > 0$ finitely many balls of radius $\varepsilon$ cover it. The main theorem of the chapter says that compact, sequentially compact, and complete and totally bounded mean the same thing in a metric space.

In $\mathbb{R}^m$ the compact sets are the closed bounded sets. This is the theorem of Heine and Borel, and the chapter proves it twice. In the spaces of sequences and of functions the closed bounded sets need not be compact: the unit vectors of $\ell^2$ form a bounded sequence without a convergent subsequence. A set of sequences whose terms are small far out, such as the Hilbert cube, can still be compact. Compactness passes to finite and countable products. The chapter ends with the Cantor set, a compact subset of $[0, 1]$ that is uncountable and contains no interval.

## Goals

After this chapter you can:

- decide whether a set is compact from open covers, from sequences, or from finite $\varepsilon$-nets;
- prove that a compact set is closed and bounded, and give closed bounded sets that are not compact;
- find a Lebesgue number of an open cover of a compact set, and use it to pass from sequences to covers;
- prove the theorem of Heine and Borel, and show that the closed unit ball of $\ell^2$ is not compact;
- use the finite intersection property, and prove that countable products of compact metric spaces are compact;
- describe the points of the Cantor set by their ternary digits, and prove that the set is compact, perfect and uncountable.

## Prerequisites

From Chapter 1 you need metric spaces, balls, bounded sets, the diameter, the sequence spaces and the product metrics (@def:ms-metric-space, @def:ms-ball, @def:ms-bounded, @def:ms-diameter, @def:ms-sequence-spaces, @def:ms-product-metric). From Chapter 2 you need open and closed sets, limits, isolated points, the interior and separable spaces (@def:mtop-open-set, @def:mtop-closed-set, @def:mtop-limit, @thm:mtop-closed-sequential, @def:mtop-isolated-point, @def:mtop-interior, @def:mtop-separable). From Chapter 3 you need Cauchy sequences, complete spaces and nested closed sets (@def:cmpl-cauchy, @prop:cmpl-cauchy-bounded, @def:cmpl-complete, @thm:cmpl-closed-subspace, @thm:cmpl-cantor-intersection). From N1 you need subsequences and the theorem of Bolzano and Weierstrass (@def:subsequence, @thm:bolzano-weierstrass). From F1 you need countable and uncountable sets and the diagonal argument (@def:countable, @def:uncountable, @thm:cantor-diagonal).
