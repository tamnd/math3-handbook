---
title: Notes
---

## History

Künneth computed the Betti numbers and the torsion of a product of manifolds in 1923 [@kunneth1923], the homology form of @thm:cup-kunneth. The product on cohomology came only after cohomology itself. Alexander defined it in 1936 [@alexander1936], with a product of cochains that he called the connectivity ring. Kolmogorov found a product at the same time. Whitney's paper of 1938 [@whitney1938b] gave the formula of @eq:cup-cup with front faces and back faces, the cap product and the name cup product.

Hopf defined his invariant of maps $S^3 \to S^2$ in 1931 [@hopf1931], as the linking number of the preimages of two points. He showed that his map has invariant $1$, the first map between spheres of different dimensions that is not nullhomotopic. The definition by the cup square in $C_f$ came after cup products. Borsuk proved the theorem on antipodal points in 1933 [@borsuk1933], with a remark that Ulam had conjectured it. Stone and Tukey proved the ham sandwich theorem for measures in all dimensions in 1942 [@stonetukey1942]. Adams proved in 1960 that the Hopf invariant $1$ occurs only in the dimensions of the division algebras [@adams1960]. His proof used secondary operations in cohomology.

## Where it goes

Chapter 11 pairs the cup product with the cap product of @exr:cup-whitney1938b and proves Poincaré duality. There the product $H^k \times H^{n-k} \to H^n$ of a closed orientable manifold is a perfect pairing, as @prop:cup-surfaces shows for $M_g$, and the cup product becomes the intersection of cycles of @fig:cup-intersection. On a smooth manifold the wedge product of differential forms induces the cup product with real coefficients [@bott1982].

In Mathlib [@mathlib2026], the exterior algebra of @prop:cup-tn is `ExteriorAlgebra`, and the rule $\alpha_i^2 = 0$ is `ExteriorAlgebra.ι_sq_zero`, which @exr:cup-lean-square uses. Graded rings such as $H^*(X; R)$ fit `GradedAlgebra`. Singular cohomology and the cup product, the Künneth formula and the theorems on projective spaces, antipodal maps and the Hopf invariant are not yet in Mathlib.

## Other books

Hatcher [@hatcher2002, Section 3.2] treats the cup product as this chapter does, and proves the Künneth formula and its Tor form in his Section 3.B. His Section 4.B treats the Hopf invariant. Massey [@massey1991] defines products by cellular chains, with many computations on surfaces and projective spaces. Bott and Tu [@bott1982] build the ring from differential forms, where the products are the wedge products of A2.
