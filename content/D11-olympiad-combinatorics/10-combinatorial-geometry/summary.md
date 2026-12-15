---
title: Summary
---

- A point of a finite set in general position is a corner of the convex hull exactly when it lies in no triangle of three other points (@prop:cgeo-corner). So sets of four decide convex position (@cor:cgeo-four). The monotone chain computes the hull after a sort with the sign of a cross product (@alg:cgeo-hull).
- $n$ lines in general position make $2n$ unbounded and $\binom{n-1}{2}$ bounded regions (@prop:cgeo-bounded). For $n$ red and $n + 1$ blue points, $n$ lines separate the colours, and points on a circle show that $n - 1$ lines are not enough; this settles IMO 2013 (@prop:cgeo-colombian).
- A line that turns about a point changes its count on the left by one at a time. A change of pivot keeps the count (@lem:cgeo-swap), so a windmill started with $\lfloor (n-1)/2 \rfloor$ points on the left uses every point as a pivot infinitely often, which settles IMO 2011 (@prop:cgeo-windmill). A walk over the points sorted by angle finds a line through a red and a blue point that halves both colours (@prop:cgeo-red-blue).
- Every polygon has a diagonal (@lem:cgeo-diagonal), and every triangulation of a polygon with $n$ corners has $n - 3$ diagonals and $n - 2$ triangles (@thm:cgeo-triangulation). Three colours on the corners put $\lfloor n/3 \rfloor$ guards in every gallery, and the comb needs that many (@thm:cgeo-art-gallery). In a dissection of a regular $2m$-gon at most $m$ triangles are isosceles with two good sides, which gives 1003 in IMO 2006 (@prop:cgeo-isosceles).
- A segment between lattice points holds $\gcd(a, b) + 1$ lattice points (@lem:cgeo-segment). The area of a lattice polygon is $I + B/2 - 1$, since both sides add up when the polygon is cut and agree on rectangles and right triangles (@thm:cgeo-pick). A lattice point is visible from the origin exactly when its coordinates are coprime (@prop:cgeo-visible).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I$ | the number of lattice points inside a lattice polygon | @sec:cgeo-lattice |
| $B$ | the number of lattice points on the boundary of a lattice polygon | @sec:cgeo-lattice |
