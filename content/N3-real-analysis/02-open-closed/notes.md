---
title: Notes
---

## History

Limit points came before open sets. In 1872 Georg Cantor studied the points where a trigonometric series may fail to converge without losing its uniqueness [@cantor1872]. For this he called a point a limit point of a set of numbers when each interval about it holds infinitely many points of the set, as in @prop:mtop-limit-point-sequence. He also formed the derived set $A'$ of the limit points, and the derived sets $A''$, $A'''$ and so on, as in @exr:mtop-derived-sets. His theorem of uniqueness allowed exceptional sets with some derived set empty.

Cantor returned to these sets in a series of papers on sets of points. In the part of 1883 he named the perfect sets, the sets equal to their derived set [@cantor1883]. He also stated that a derived set splits into a perfect set and a countable set. Ivar Bendixson, in a letter printed in the same year, proved that each uncountable closed set is a perfect set together with a countable set [@bendixson1883]. This is the theorem of @exr:mtop-cantor-bendixson. In 1884 Cantor defined a closed set as a set that contains all its limit points [@cantor1884b], and proved that a nonempty perfect set has as many points as the line [@cantor1884], which is @exr:mtop-perfect-uncountable.

The open sets came later. Henri Lebesgue used them in his thesis of 1902 [@lebesgue1902], for the measure of sets on the line and in space. Maurice Fréchet, in his thesis of 1906 on abstract spaces with a distance, defined the limit points and the closed sets there [@frechet1906]. He also called a space separable when it has a countable set whose limit points fill the space, close to @def:mtop-separable. Felix Hausdorff in 1914 built his spaces from neighbourhoods [@hausdorff1914]. He defined the open sets in these spaces, and proved that a union of open sets and a finite intersection of open sets are open, as in @thm:mtop-open-set-algebra. Later authors took these rules as the axioms of a topology. Gregory Moore traces how the open sets grew into the base of topology [@moore2008].

## Where it goes

Chapter 3 asks when a sequence whose terms come close together has a limit, and builds the completion of a metric space. Chapter 4 studies the sets in which each sequence has a convergent subsequence, and shows that the closed bounded sets of $\ell^\infty$ and $C[0, 1]$ can fail this. Chapter 5 defines continuous maps by open sets and by sequences, and Chapter 6 uses the sets that are open and closed in a subspace to define connectedness. The dense sets return in Chapter 9, where the theorem of Baire says that a complete metric space is not a countable union of closed sets with empty interior. Chapter 13 measures open sets of the line as countable unions of intervals, as in @exr:mtop-open-sets-of-r. G1 takes the rules of @thm:mtop-open-set-algebra as the axioms of a topology. The separable complete metric spaces, the Polish spaces, are the setting of descriptive set theory [@kechris1995].

## Other books

[@rudin1976, Chapter 2] defines limit points, closed sets and dense sets in a few pages, with the derived set as the main tool. [@pugh2015, Chapter 2] gives many pictures of open and closed sets, and proves the results of this chapter with sequences. [@tao2016b, Chapter 1] proves each step with care and treats relatively open sets in full. [@searcoid2006] gives whole chapters to open sets, closures and separable spaces. [@kechris1995, Chapter 1] proves the theorem of Cantor and Bendixson and studies the Polish spaces. Mathlib states these results for a type with the class `MetricSpace`, with `IsOpen`, `IsClosed`, `closure`, `interior`, `frontier`, `Dense` and `TopologicalSpace.SeparableSpace` [@mathlib2026].
