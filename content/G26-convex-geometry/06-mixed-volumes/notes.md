---
title: Notes
---

## History

Steiner found the formula of @sec:mixv-steiner in 1840 for convex polyhedra [@steiner1840]. He rolls a ball of radius $h$ over the surface. Its centre traces a parallel surface made of copies of the faces, pieces of cylinders along the edges and pieces of spheres at the corners. So the volume between the two surfaces is a polynomial in $h$. Its coefficients are the sum of the edges times their outer dihedral angles and the sum of the polar solid angles of the corners. This is the computation of @ex:mixv-tetrahedron. Steiner then passes to curved surfaces with the principal radii of curvature, as in @exr:mixv-curvatures.

Bonnesen and Fenchel surveyed the theory of convex bodies as it stood in 1934 [@bonnesenfenchel1934]. Mondal names Kushnirenko, Bernstein and Khovanskii as the pioneers of the 1970s in the count of zeros on the torus [@mondal2021, Preface]. His book proves Bernstein's theorem over every algebraically closed field [@mondal2021, Theorem VII.5].

## Where it goes

Chapter 7 proves the Alexandrov-Fenchel inequality for mixed volumes. It uses @thm:mixv-area-measure, @thm:mixv-smooth and the mixed discriminant of @def:mixv-mixed-discriminant. Chapter 8 compares the surface area $S(K)$ with the Minkowski content and proves the inequality of Urysohn for the mean width. The volume G39 on toric varieties returns to @thm:mixv-bernstein. For smooth sets, the Steiner formula has its home in the volume N20.

Mathlib [@mathlib2026] has the permanent `Matrix.permanent`, homogeneous polynomials `MvPolynomial.IsHomogeneous`, the Haar measure `MeasureTheory.Measure.haarMeasure` and the volume of a ball `EuclideanSpace.volume_ball`. A search of the pinned Mathlib for mixed volume, Steiner, Kubota, quermass and intrinsic volume finds none of these words. So @exr:mixv-lean-polar proves the algebra of polarization in degree $2$.

## Other books

The book of Hug and Weil [@hugweil2020] is a first course on convex bodies. Mondal [@mondal2021] gives complete proofs of Bernstein's theorem and of its extension to the affine space.
