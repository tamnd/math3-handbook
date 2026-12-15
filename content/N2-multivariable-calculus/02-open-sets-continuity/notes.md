---
title: Notes
---

## History

Georg Cantor introduced the limit points of a set of numbers in 1872, in a paper on trigonometric series, and in the following years he studied closed sets and their structure. Eduard Heine proved in 1872 that a continuous function on a closed bounded interval is uniformly continuous, the theorem of @thm:uniform-continuity-rn in one variable.

The version of compactness with covers came from the same circle of ideas. In 1895 Émile Borel proved that each cover of a closed bounded interval by a sequence of open intervals has a finite subcover, as a step in his work on series of functions [@borel1895]. Henri Lebesgue proved it for each family of open intervals in his lectures on integration [@lebesgue1904], with the argument of @exr:top-lebesgue-number. Maurice Fréchet used the word compact in his thesis of 1906 for the sets in which each sequence has a convergent subsequence, the definition of @def:compact-rn [@frechet1906].

Felix Hausdorff took the open sets as the starting point in 1914 [@hausdorff1914]. He defined a space by its neighbourhoods and the axioms they obey, and so started general topology. Path-connected sets came from the study of curves, and the notion of a connected set in the sense of @rem:top-connected goes back to Nels Lennes in 1911 and to Hausdorff.

## Where it goes

Chapter 3 studies paths that have a velocity, the curves of $\mathbb{R}^n$. Chapter 4 defines derivatives at the points of an open set, since a ball around the point is needed to compare $\mathbf{f}(\mathbf{a} + \mathbf{h})$ with $\mathbf{f}(\mathbf{a})$ in each direction. The search for maxima and minima in Chapters 7 and 9 starts from @thm:extreme-value-rn. A continuous function on a compact set has a maximum, and this maximum lies at a critical point in the interior or on the boundary. Chapter 10 uses @thm:uniform-continuity-rn to integrate continuous functions over boxes. Later volumes on analysis and topology define open sets in metric spaces and in topological spaces, where compactness by covers and by sequences no longer agree in general.

## Other books

[@spivak1965, Chapter 1] defines compactness by open covers and proves the theorem of Heine and Borel with them, in a few pages. [@rudin1976, Chapters 2 and 4] treats open sets, compact sets and connected sets in a metric space, then continuity, and proves the results of this chapter in that generality. Mathlib states them for topological and metric spaces, with `IsOpen`, `IsClosed`, `IsCompact` and `IsPathConnected` [@mathlib2026].
