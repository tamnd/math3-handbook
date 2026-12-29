---
title: Notes
---

## History

Steiner found the formula of @sec:mixv-steiner in 1840 for convex polyhedra [@steiner1840]. He rolls a ball of radius $h$ over the surface. Its centre traces a parallel surface made of copies of the faces, pieces of cylinders along the edges and pieces of spheres at the corners. So the volume between the two surfaces is a polynomial in $h$. Its coefficients are the sum of the edges times their outer dihedral angles and the sum of the polar solid angles of the corners. This is the computation of @ex:mixv-tetrahedron. Steiner then passes to curved surfaces with the principal radii of curvature, as in @exr:mixv-curvatures.

Hug and Weil say that Minkowski first proved the inequality of @thm:mixv-first, which carries his name (Theorem 3.4.3 of their open course notes, which we name below). In his earlier book on the geometry of numbers, Minkowski studied lattice points with convex bodies and found that each convex body with a centre gives a norm [@minkowski1896]. We did not open his paper of 1903 on volume and surface area, so this chapter does not say what it contains.

Bonnesen and Fenchel surveyed the theory of convex bodies as it stood in 1934 [@bonnesenfenchel1934]. Mondal names Kushnirenko, Bernstein and Khovanskii as the pioneers of the 1970s in the count of zeros on the torus [@mondal2021, Preface]. His book proves Bernstein's theorem over every algebraically closed field [@mondal2021, Theorem VII.5].

## Where it goes

Chapter 7 proves the Alexandrov-Fenchel inequality for mixed volumes. It uses @thm:mixv-area-measure, @thm:mixv-smooth and the mixed discriminant of @def:mixv-mixed-discriminant. Chapter 8 compares the surface area $S(K)$ with the Minkowski content and proves the inequality of Urysohn for the mean width. The volume G39 on toric varieties returns to @thm:mixv-bernstein. For smooth sets, the Steiner formula has its home in the volume N20.

Mathlib [@mathlib2026] has the permanent `Matrix.permanent`, homogeneous polynomials `MvPolynomial.IsHomogeneous`, the Haar measure `MeasureTheory.Measure.haarMeasure` and the volume of a ball `EuclideanSpace.volume_ball`. A search of the pinned Mathlib for mixed volume, Steiner, Kubota, quermass and intrinsic volume finds none of these words. So @exr:mixv-lean-polar proves the algebra of polarization in degree $2$.

## Other books

Hug and Weil also wrote open course notes, "A Course on Convex Geometry", for the University of Karlsruhe; the revised version that we opened is dated January 24, 2011. They prove the polynomial theorem for polytopes as Theorem 3.3.3, with the inversion formula as Corollary 3.3.4, and for convex bodies as Theorem 3.3.5. Steiner's formula is their Theorem 3.3.6, and the mixed area measures are their Theorem 3.5.2. Their Theorem 4.2.1 is the formula of Cauchy and Kubota. They prove the case of hyperplanes with Steiner's formula one dimension lower, as in @sec:mixv-projections, and reach the smaller subspaces by a recursion. Their Lemma 4.1.1 builds an invariant probability measure on the rotations of determinant $1$ with the Gram-Schmidt process, applied to $n$ random unit vectors. @lem:mixv-rotation-measure applies the same process to a random matrix from a ball. Their book [@hugweil2020] is a first course on convex bodies.

Section 15.2 of the Handbook chapter of Henk, Richter-Gebert and Ziegler [@henkrichtergebertziegler2017] states the summation formula of Schneider as its Theorem 15.2.3. It writes a mixed volume of polytopes as a sum over sums of faces, and these sums of faces cut $P_1 + \dots + P_r$ into pieces, as the mixed cells of @sec:mixv-examples do. The same section gives the formula of @thm:mixv-zonotope for the volume of a zonotope.

Mondal [@mondal2021] gives complete proofs of Bernstein's theorem and of its extension to the affine space.
