---
title: Tensors, Riemannian metrics and the Lie derivative
---

A smooth manifold has tangent vectors, but it has no lengths. The torus of Chapter 1 can be the surface of a ring in $\mathbb{R}^3$, or the square with its opposite sides glued, and the two are diffeomorphic, but they measure lengths differently. To measure, we must choose an inner product on each tangent space, and let it vary smoothly with the point. This choice is a Riemannian metric. @fig:tlie-opening draws three metrics through their unit circles: a small circle of one radius about a point, seen in a chart, is an ellipse whose shape depends on the point.

::: figure fig:tlie-opening {fig=g4-tlie-opening width=1.0}
Circles of one small radius $\rho = 0.3$ for three metrics, drawn in charts. (a) The round sphere in the stereographic chart: the circles grow away from the origin, since the metric $4(du^2 + dv^2)/(1 + u^2 + v^2)^2$ shrinks there. (b) The flat torus, the square with opposite sides glued: all circles are equal. (c) The torus of revolution with $a = 2$ and $b = 0.75$, in the angles $(u, v)$: the circles are close to ellipses. They are widest in $u$ on the inner side of the ring, the middle row $v = \pi$, where $a + b\cos v$ is small.
:::

An inner product on $T_pM$ is a bilinear form, a function of two tangent vectors. Bilinear forms on the tangent spaces are covariant tensors, and the chapter starts with them. A covector field takes one tangent vector at each point. The differential $df$ of a function is the first example. The angle form $d\theta$ on the plane without the origin is a covector field that is not the differential of any function on that set. Covariant $k$-tensors take $k$ vectors, and they form vector bundles over $M$, built from the cotangent bundle as in Chapter 6.

A Riemannian metric is a symmetric, positive definite $2$-tensor field. With it we measure the lengths of curves, and the shortest length between two points is a distance on $M$. This distance gives back the topology of $M$. Every manifold has a metric, by a partition of unity, so every manifold is metrizable. A metric also turns the differential of a function into a vector field, its gradient.

The second half of the chapter differentiates tensor fields along a vector field $X$. The flow of $X$ moves a tensor field, and its rate of change at the time $0$ is the Lie derivative. On vector fields it is the bracket of Chapter 5. A field whose flow keeps the metric is a Killing field. The plane has three independent Killing fields, the round sphere has three, the flat torus has two and the torus of revolution has one. So the Killing fields detect a symmetry that the charts do not see.

## Goals

After this chapter you can:

- work with covector fields, their line integrals and their pullbacks, and show that the angle form is not the differential of a function;
- write covariant tensor fields in coordinates, and change their components from one chart to another;
- compute the metrics induced on submanifolds of $\mathbb{R}^N$, such as the round metric of $S^2$ in the stereographic chart and the metrics of the two tori;
- prove that every manifold has a Riemannian metric, and that the Riemannian distance gives the topology of the manifold;
- raise and lower with a metric, and compute gradients on Riemannian manifolds;
- compute Lie derivatives of functions, vector fields and tensor fields, from the flow and from the formulas;
- find the Killing fields of the plane, the sphere and the two tori;
- compute lengths of curves by Simpson's rule, and Lie derivatives of a metric with a program.

## Prerequisites

From Chapter 2 you need the differential, cotangent spaces and the cotangent bundle (@def:tgt-differential, @def:tgt-cotangent-space, @def:tgt-cotangent-bundle), with the formulas @eq:tgt-df-coordinates and @eq:tgt-covector-change. From Chapter 3 you need embedded submanifolds (@def:sie-embedded-submanifold) and immersions (@def:sie-immersion). From Chapter 4 you need partitions of unity (@thm:pou-partition-exists). From Chapter 5 you need vector fields, flows, the Lie bracket and the derivative of a field along a flow (@def:vff-vector-field, @thm:vff-fundamental-flows, @def:vff-lie-bracket, @prop:vff-lie-derivative). From Chapter 6 you need vector bundles, sections and the constructions of @sec:vbd-constructions (@def:vbd-vector-bundle, @def:vbd-section). From A2 you need [[bilinear-form|bilinear forms]], [[dual-space|dual spaces]] and [[tensor-product|tensor products]] (@def:form-bilinear, @def:tp-tensor-product). From N2 you need [[line-integral|line integrals]] and the [[angle-field|angle field]] (@def:line-integral-vector, @def:angle-field). From G1 you need [[metrizable-space|metrizable spaces]] (@def:metz-metrizable).
