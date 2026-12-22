---
title: Notes
---

## History

Christoffel asked in 1869 when a change of variables takes one quadratic form in differentials to another [@christoffel1869]. The symbols that carry his name appear there, together with the combinations of their derivatives that measure curvature. Ricci built a calculus of tensors on these symbols, and with his student Levi-Civita he wrote an account of it in 1900 [@riccilevicivita1900]. In that account the covariant derivative is an algebraic operation on components.

The geometric meaning came in 1917. Levi-Civita considered a manifold inside a Euclidean space and moved a vector along a curve so that its derivative stays normal to the manifold [@levicivita1917]. This is the picture of @fig:lcc-opening. He showed that the result depends only on the metric, and he read the curvature from transport around a small parallelogram. One year later Weyl separated the two notions. He took the transport as the first object and asked which transports fit a metric, or only a metric up to a factor [@weyl1918] (@exr:lcc-weyl). Cartan used moving frames and forms, as in @thm:lcc-cartan-first, and connections with torsion. Koszul gave the definition by the two rules in @def:lcc-connection around 1950. Ambrose and Singer proved their theorem on holonomy in 1953 [@ambrosesinger1953].

## Where it goes

Chapter 3 studies the curves with $D_t c' = 0$ and Chapter 4 the tensor $R$ of the Levi-Civita connection. Chapter 5 differentiates along families of curves with @eq:lcc-symmetry. Chapter 11 finds the connection of a symmetric space from its Lie algebra, as in @prop:lcc-biinvariant. G11 builds characteristic classes from the curvature. C15 uses @thm:lcc-levi-civita for metrics that are not positive, by @rem:lcc-nondegenerate. In physics a connection on a complex bundle is called a gauge field, and its curvature is the field strength.

## Other books

[@lee2018, Chapters 4 and 5] has connections on vector bundles, transport and the Levi-Civita connection, with many worked details. [@docarmo1992, Chapter 2] is a short account on the tangent bundle. [@kobayashinomizu1963, Chapters 2 and 3] starts from principal bundles and proves the theorem of Ambrose and Singer in full. Be careful with signs and indices when you compare books: some take the lower first index of $\Gamma$ as the index of the field, and some define $R$ with the opposite sign.

Mathlib has connections on vector bundles as `CovariantDerivative`, with the local condition `IsCovariantDerivativeOn` [@mathlib2026]. The difference of two connections is the tensor `CovariantDerivative.difference`, as in @prop:lcc-affine. It has `CovariantDerivative.torsion`, and the Levi-Civita connection as `CovariantDerivative.leviCivitaConnection`. Its uniqueness is `CovariantDerivative.IsLeviCivitaConnection.uniqueness`. Mathlib does not yet have parallel transport or the curvature of a connection.
