---
title: Notes
---

## History

Minkowski studied convex bodies with linear inequalities in his book of 1896 [@minkowski1896]. Farkas proved in 1902 that a homogeneous linear inequality follows from others exactly when it is a nonnegative combination of them [@farkas1902]. Weyl showed in 1935 that a cone with finitely many generators is cut out by finitely many linear inequalities, and the converse [@weyl1935]. Hermite brought integer matrices to a triangular form in 1851 [@hermite1851], and the form of @exr:pldy-hermite has his name.

Edmonds described the polytope of a matroid in 1971 [@edmonds1971]. Hoffman gave in 1974 a general theorem of the type "largest flow, smallest cut" [@hoffman1974]. Edmonds and Giles proved in 1977 a min-max relation with integer optimal solutions for a large class of linear programs [@edmondsgiles1977]. The two theorems of Sections 2.6 and 2.7 stand in the book of Schrijver [@schrijver1986, Chapter 22].

Khachiyan showed in 1979 with the ellipsoid method that linear programs with integer data can be solved in polynomial time [@khachiyan1979]. Grötschel, Lovász and Schrijver saw in 1981 what this means for combinatorial problems [@grotschellovaszschrijver1981], and their book of 1988 has the full theory [@grotschellovaszschrijver1988].

## Where it goes

Chapter 3 applies the chapter to routes and trees, and Chapter 6 to matchings. Chapter 7 studies the matrices $A$ for which $Ax \le b$ gives an integral polyhedron for *each* integer $b$, and general ways to find new inequalities. Chapters 6 and 8 prove total dual integrality for matchings and matroids, and Chapter 9 goes on to submodular functions. The volume C33 Integer Programming treats cutting planes and the integer hull in general.

The number of steps of the ellipsoid method depends on the size of the numbers in the data. In a strongly polynomial algorithm (@def:gopt-strongly-polynomial) the number of steps is bounded by a polynomial in $m$ and $n$ only. No strongly polynomial algorithm for linear programs is known in a refereed paper. A preprint of November 24, 2026 claims one [@openai2026stronglp]. Its page also reports a proof in Lean for rational data, which we did not check. We looked at its page on December 27, 2026. The claim has not been refereed, and nothing in this volume uses it.

## Other books

Schrijver's book [@schrijver1986] is the standard source for this chapter: Chapters 7 and 8 for Farkas and faces, 13 and 14 for the ellipsoid method and separation, 22 for total dual integrality. Korte and Vygen [@kortevygen2018, Chapters 3 to 5] go through the same material with an eye on combinatorial algorithms. Bertsimas and Tsitsiklis [@bertsimas1997] is a slower introduction to linear programs.

In Mathlib [@mathlib2026], `IsExposed` is the notion of a face that is defined by a continuous linear function, and `exposedPoints_subset_extremePoints` says that an exposed point is extreme. `Set.extremePoints` is the set of the corners. The lemma of Farkas is there in the form `ProperCone.hyperplane_separation`, for closed convex cones.
