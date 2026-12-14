---
title: Notes
---

## History

The parallelogram rule is older than the word "vector". Isaac Newton stated it for forces in his *Principia* of 1687, as the first corollary of his laws of motion. A body pushed by two forces at once moves along the diagonal of the parallelogram of the two pushes [@crowe1967]. For two centuries after Newton, forces, velocities and moves were added with this rule, but nobody wrote them as quantities of their own.

Giusto Bellavitis took that step in Italy in the 1830s. He called two segments "equipollent" when they are parallel, equally long and point the same way, which is our @def:vector-of-segment, and he computed with equipollences as with equations [@crowe1967]. In 1844 Hermann Grassmann published a theory of sums of directed segments in any number of dimensions, which few readers understood at the time [@crowe1967]. William Rowan Hamilton introduced the word "vector" in the 1840s, in his work on quaternions [@crowe1967]. The word comes from the Latin *vehere*, to carry: a vector carries one point to another, as in this chapter. The vector algebra that physics and engineering use today was shaped in the 1880s by Josiah Willard Gibbs and Oliver Heaviside [@crowe1967].

The theorem that the medians of a triangle meet at one point is much older than vectors; @thm:medians-meet gives the short vector proof. @exr:ceva-vectors leads to the theorem of Ceva on three lines through the vertices of a triangle, which you can read about with a proof by areas in [@coxeter1967, Section 1.2].

## Where it goes

In the next chapter we put a grid on the plane, and each vector becomes a pair of numbers, its components. Then sums and multiples become sums and multiples of numbers, and the proofs of this chapter become computations. In @thm:two-directions the two directions can be any pair of vectors that are not parallel. This freedom comes back in A1 Linear Algebra, where a vector can be written in many coordinate systems, one for each choice of directions.

The rules of @thm:addition-rules and @prop:multiple-rules are the rules that A1 Linear Algebra takes as the definition of a vector space. There, lists of numbers, polynomials and functions are vectors too, because they obey the same rules.

The library of this book in Lean keeps the difference between a point and a vector that @pit:vector-has-no-place stresses. There the plane is a set of points, the vectors act on it by moves, and $\overrightarrow{AB}$ is written as the difference of two points. Mathematicians call such a set of points with its moves an affine space.

## Other books

Strang and Herman [@strang2016, Section 2.1] treat vectors in the plane with many worked examples from physics. Rusczyk [@rusczyk2009] has a chapter of vector problems at the level of mathematics competitions. Hefferon [@hefferon2020, Chapter One, Section II] connects arrows with lists of numbers and leads on to linear algebra. Coxeter and Greitzer [@coxeter1967] prove the classical facts about triangles without vectors, and comparing their proofs with ours is a good exercise.
