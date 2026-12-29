---
title: Notes
---

## History

W. M. Hirsch communicated his conjecture to G. B. Dantzig in 1957, and Dantzig put it in his book of 1963 [@dantzig1963, p. 160; @santos2012, Section 1]. Klee and Walkup disproved the unbounded form in 1967 with a polyhedron of dimension $4$ with $8$ facets and diameter $5$. In the same paper they showed that the bound for all $n$ and $d$ follows from the case $n = 2d$, and they proved this case for $d \le 5$ [@kleewalkup1967; @santos2012, Section 1]. Klee had proved the bound for $d = 3$ before [@santos2012, Section 1].

Hoffman proved his bound in 1952 [@hoffman1952]. The theorem on strictly complementary pairs is due to Goldman and Tucker [@goldmantucker1957]. Klee and Minty showed in 1972 that Dantzig's rule makes exponentially many pivots on the [[klee-minty-cube|Klee-Minty cube]] [@klee1972]. Khachiyan used the ellipsoid method to give the first polynomial algorithm for linear programs in 1979 [@khachiyan1979]. Karmarkar found a polynomial interior method in 1984 [@karmarkar1984], and Renegar a method based on Newton's method [@renegar1988]. Grötschel, Lovász and Schrijver made the ellipsoid method work with rounded numbers and with a separation procedure in place of a list of rows [@grotschellovaszschrijver1988].

Tardos found an algorithm whose number of operations depends on the matrix and not on $b$ and $c$ [@tardos1986]. Spielman and Teng introduced smoothed analysis to explain why the simplex method usually takes polynomial time [@spielman2004]. Problem 9 on Smale's list for the twenty-first century asks for a polynomial algorithm over the real numbers for the feasibility of $A x \ge b$ [@smale1998]. Smale names a strongly polynomial algorithm as a similar problem.

Kalai and Kleitman proved the quasi-polynomial bound in 1992 with a short proof [@kalaikleitman1992], and Todd sharpened it to $(n - d)^{\log_2 d}$ in 2014 [@todd2014]. Naddef proved the bound $n - d$ for $0/1$-polytopes in 1989 [@naddef1989]. Santos disproved the Hirsch conjecture in 2012 with the strong $d$-step theorem and a $5$-spindle with $48$ facets [@santos2012]. His survey describes the later counterexamples and the open questions [@santos2013].

## Where it goes

Chapter 8 of this volume replaces the orthant of a linear program by a cone. The ellipsoid method of @sec:lpcx-ellipsoid needs only a half-space that contains the set and misses the center, so it extends to many convex sets. The volume on combinatorial optimization (C7) uses this to show that separation and optimization over a polyhedron are problems of the same difficulty. It also studies integral polyhedra and extended formulations. The volume on convex geometry (G26) treats the combinatorics of polytopes beyond the graph.

The polynomial Hirsch conjecture asks whether $\Delta(d, n)$ is bounded by a polynomial in $n$. Santos builds from his spindle an infinite family of polytopes of a fixed dimension with diameters above $(1 + \varepsilon) n$ for a fixed $\varepsilon > 0$ [@santos2012, Theorem 1.8]. Such lower bounds are linear in $n$, and the upper bound of @thm:lpcx-diameter is quasi-polynomial. @sec:lpcx-strongly-polynomial reports the two preprints of November 2026 on this question and on strongly polynomial linear programming.

## Other books

Schrijver's book covers polyhedra, sizes of numbers and Khachiyan's method in its Chapters 7, 8, 10 and 13 [@schrijver1986]. The book of Grötschel, Lovász and Schrijver is the standard text on the ellipsoid method with rounding [@grotschellovaszschrijver1988]. Chvátal's book is a first course on the simplex method and duality [@chvatal1983]. Santos's survey and Todd's note are short and readable accounts of the diameter problem [@santos2013; @todd2014]. In Mathlib, `Set.extremePoints` gives the extreme points of a set, and `Matrix.det_apply` expands the determinant into products of one entry from each row, as in the proof of @eq:lpcx-det-bound.
