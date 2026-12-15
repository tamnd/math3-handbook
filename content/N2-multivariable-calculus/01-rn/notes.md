---
title: Notes
---

## History

Points with three coordinates go back to Descartes and Fermat, but spaces of more dimensions came late. Hermann Grassmann built in 1844 a theory of quantities of any number of dimensions from sums and multiples [@grassmann1844]. Few readers understood it at the time. In the second half of the nineteenth century, mechanics with many particles and the theory of quadratic forms made lists of $n$ numbers a common object, and the length $\sqrt{x_1^2 + \dots + x_n^2}$ came with them.

The inequality of @prop:rn-cauchy-schwarz-sums has three names. Augustin-Louis Cauchy proved it for sums in his course of 1821 [@cauchy1821]. Viktor Bunyakovsky proved the version for integrals in 1859, and Hermann Amandus Schwarz found it again in 1888 for double integrals. The history and many proofs are in [@steele2004, Chapter 1].

Norms other than the Euclidean one came from the geometry of numbers. Hermann Minkowski saw in 1896 that each convex body with a centre defines a size of vectors, with its own unit ball, and that the triangle inequality is the convexity of that ball [@minkowski1896]. Maurice Fréchet defined in 1906 a distance on an abstract set by its properties, the rules of @prop:rn-distance-rules [@frechet1906]. This started the theory of metric spaces. Stefan Banach and Norbert Wiener gave the axioms of a normed space around 1920, and the operator norm of a linear map became a standard tool in the next decade.

## Where it goes

Chapter 2 defines open balls with the norm, and with them open and closed sets, limits and continuity. @thm:norms-equivalent shows that each norm gives the same open sets, the same limits and the same continuous functions. Chapter 4 defines the derivative of a map $f$ as a linear map $Df(\mathbf{a})$ with $\lVert f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) - Df(\mathbf{a})\mathbf{h} \rVert$ small compared with $\lVert \mathbf{h} \rVert$. The operator norm measures how much $Df(\mathbf{a})$ can stretch, and it gives the mean value inequality and the proof of the inverse function theorem in Chapter 8. Hyperplanes return as the tangent planes of graphs and level sets. In later volumes on analysis, the norms on spaces of functions of @rem:rn-infinite-dimension are the subject itself.

## Other books

[@spivak1965, Chapter 1] treats $\mathbb{R}^n$, its norm and the Cauchy-Schwarz inequality in a few pages, with good exercises. [@rudin1976, Chapters 1 and 9] defines Euclidean spaces at the end of Chapter 1 and the norm of a linear map at the start of Chapter 9. [@lebl2023, Chapter 8] is free and covers the same ground as this chapter, with the operator norm and the equivalence of norms. Mathlib calls the Euclidean space `EuclideanSpace ℝ (Fin n)` and states the results of this chapter for each normed space [@mathlib2026].
