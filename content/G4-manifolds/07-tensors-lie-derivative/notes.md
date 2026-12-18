---
title: Notes
---

## History

Gauss measured a surface from the inside with the form $E \, du^2 + 2F \, du \, dv + G \, dv^2$. Riemann carried the idea to any number of dimensions in his lecture of 1854 at Göttingen, printed after his death [@riemann1868] (@exr:tlie-riemann). A manifold of $n$ dimensions gets a line element $ds$, the square root of a positive quadratic form in the differentials, and the metric decides the geometry. Riemann also counted the $n(n - 1)/2$ numbers of curvature at each point.

Christoffel and Lipschitz asked in 1869 when two such forms differ only by a change of coordinates. Their answers led to the calculus of tensors of Ricci and Levi-Civita, about 1900, which changes components by rules like @eq:tlie-change-of-components. Einstein used this calculus for his theory of gravity in 1915. The bundles and sections of this chapter came later, with the work of Whitney and others in the 1930s, and they gave the tensor fields a meaning without coordinates.

Killing studied the motions of a space with a line element in 1892 [@killing1892] (@exr:tlie-killing). He wrote the conditions on an infinitesimal motion as a system of linear partial differential equations, the Killing equation @eq:tlie-killing-equation. The Lie derivative of a tensor field was introduced by Ślebodziński in 1931, and van Dantzig gave it its name.

## Where it goes

Chapter 8 studies the alternating covariant tensors, the differential forms, with the exterior derivative that extends $f \mapsto df$. The Lie derivative returns there, in the formula of Cartan $\mathcal{L}_X = d \, i_X + i_X \, d$. Chapter 9 integrates forms, and the volume of a Riemannian manifold is one such integral. Chapter 10 turns the angle form of @prop:tlie-angle-form into the first de Rham cohomology of the circle. Chapter 12 gives each Lie group a metric that its left translations keep, and finds the Lie algebra of $\mathrm{SO}(3)$ of @thm:tlie-killing-sphere again. G8 is the book on Riemannian geometry. It builds the Levi-Civita connection and the curvature tensor from the metric, with geodesics as the curves of shortest length.

## Other books

[@lee2013, Chapters 11 to 13] is the closest source for this chapter: covector fields and line integrals, tensors and the Lie derivative, and Riemannian metrics with the distance and the gradient. [@docarmo2016, Sections 2-5 and 4-2] is the source of G3 for the first fundamental form and the isometries of surfaces, which this chapter extends.

Mathlib defines a Riemannian metric on a vector bundle as the structure `Bundle.RiemannianMetric`, with a symmetric positive definite inner product `inner b` on each fibre [@mathlib2026]. The class `Bundle.RiemannianBundle` registers such a metric, `Bundle.ContMDiffRiemannianMetric` asks that it be smooth, and `IsRiemannianManifold` states that the distance of a manifold comes from a metric on its tangent bundle. The length of a path and the distance of @def:tlie-riemannian-distance are `Manifold.pathELength` and `Manifold.riemannianEDist`, with values in $[0, \infty]$. The theorem `Manifold.metrizableSpace` says that each $\sigma$-compact Hausdorff manifold modelled on a finite-dimensional space is metrizable, but its proof does not use a Riemannian metric. Covariant tensors at a point are `ContinuousMultilinearMap`, and the alternating ones of Chapter 8 are `AlternatingMap`. Mathlib has no existence theorem for Riemannian metrics, no Lie derivative of tensor fields and no Killing fields yet.
