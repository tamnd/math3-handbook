---
title: Finite sets have no infinite sums
---

The category $\mathsf{FinSet}$ of finite sets is not a Grothendieck topos. It has no sum of countably many points (@prop:gira-non-examples), so it fails Giraud's conditions. All the same, one can do all of finite combinatorics inside it. A count of graphs, a truth table, a quotient and a set of functions are all finite sets. A few constructions make them from finite sets.

Which constructions are these? A product $X \times Y$ holds the pairs. An equalizer $\{ x : f(x) = g(x) \}$ cuts out the solutions of an equation. A power set $PX$ holds the subsets of $X$, and a function $Y \to PX$ is the same as a relation between $Y$ and $X$. Four more constructions need no axioms of their own: the set of functions $Y^X$, a quotient, a union of two subsets and a sum. Each one is a part of a power set or the image of a map, as this chapter shows.

In 1969 and 1970 Lawvere and Tierney asked for exactly this: finite limits and power objects. They did not ask for infinite sums or for a set of generators, and Chapter 4 needed both of these for Giraud's theorem. The result is the notion of an elementary topos. From this chapter on, the word *topos* without a qualifier means an elementary topos, and the toposes of Chapters 1 to 4 are Grothendieck toposes.
