---
title: Notes
---

## History

Archimedes found the area of the sphere in *On the Sphere and Cylinder*, in the third century BC [@heath1897]. It is four times the area of a great circle, and it equals the area of the side of the cylinder around the sphere. @exr:surf-hat-box gives a proof with the integrals of this chapter.

The definition of area by inscribed polyhedra appears in the course of calculus of Serret of 1868 [@serret1868]. Around 1880 Hermann Amandus Schwarz found that it fails, with the lanterns of @sec:surf-area, and he described them in a letter to Angelo Genocchi. Giuseppe Peano, then a student of Genocchi, found the same example on his own in 1882 [@kennedy1980]. Charles Hermite, who had taught Serret's definition, put the example into the second edition of his lecture notes in 1883. Schwarz printed his own account in his collected works in 1890 [@schwarz1890]. The example led to the search for a definition of area for surfaces that are only continuous, which was not finished until the twentieth century.

The one-sided band carries the name of August Ferdinand Möbius, who described it in a memoir on the volume of polyhedra, printed in 1865 [@mobius1865]. Johann Benedict Listing found it at about the same time, in 1858, and he published it first, in 1862 [@listing1862].

## Where it goes

Chapter 15 uses the flux integral in the two great theorems of vector calculus. The theorem of Stokes says that the flux of the curl of a field through a surface equals the line integral of the field around the edge of the surface. The theorem of Gauss says that the flux out of a closed surface equals the triple integral of the divergence over the solid inside it. This theorem explains the numbers 3 and $4\pi$ of @ex:surf-cube-flux and @ex:surf-inverse-square. Chapter 16 writes the integrand $\mathbf{F}(\mathbf{r}) \cdot (\mathbf{r}_u \times \mathbf{r}_v) \, du \, dv$ as the pull-back of a differential 2-form, and the sign rule of @thm:flux-reparametrization becomes a property of forms. The orientable surfaces and the Möbius band return in topology, and the area of a surface returns in measure theory as the two-dimensional Hausdorff measure.

## Other books

[@spivak1965, Chapter 5] defines manifolds in $\mathbb{R}^n$, their orientations, and the volume element, which contains the surface area of this chapter. [@hubbard2015, Chapter 5] defines the volume of a manifold by parametrizations, and proves that it does not depend on the parametrization. In Mathlib the cross product is `crossProduct` with the notation `⨯₃`, and the facts of @prop:cross-orthogonal are `dot_self_cross` and `cross_dot_cross` [@mathlib2026]. Mathlib has the Hausdorff measure, but it has no surface integral over a parametrized surface yet.
