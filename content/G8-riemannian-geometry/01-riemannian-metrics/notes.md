---
title: Notes
---

## History

Riemann gave his lecture on the foundations of geometry in Göttingen in June 1854, and it was printed in 1868 [@riemann1868]. He described a space of $n$ dimensions by $n$ numbers and a length element, the square root of a quadratic form in the differentials. He also wrote down the metric of constant curvature $\alpha$ as a multiple of the flat metric. The ball model is its case $\alpha = -1$, up to a factor $2$ in the coordinates. Gauss had already studied maps between surfaces that keep the shape of small figures [@gauss1825].

In 1868 Beltrami showed that the geometry of Lobachevsky holds on a surface of constant negative curvature [@beltrami1868]. Clifford found in the 1870s that the sphere $S^3$ contains a flat torus, a scaled copy of the torus in @sec:rmet-opening. Fubini in 1904 and Study in 1905 found the metric on $\mathbb{C}P^n$ that carries their names [@study1905]. Hopf's map from $S^3$ to $S^2$ is of 1931 [@hopf1931]. O'Neill in 1966 computed the curvatures of the two sides of a Riemannian submersion [@oneill1966], and Section 4.8 proves his formula.

Whitney proved in 1936 [@whitney1936] that each smooth manifold embeds in some $\mathbb{R}^N$. That map does not keep a given metric. Nash proved that for each smooth Riemannian metric $g$ on $M$ some embedding in some $\mathbb{R}^N$ induces $g$ [@nash1956]. We do not use this theorem.

## Where it goes

Chapter 2 constructs the Levi-Civita connection of each metric of this chapter, and it explains the turn in @ex:rmet-hopf-lift. Chapter 4 computes the curvature of warped products, of Riemannian submersions and of $\mathbb{C}P^n$. Chapter 5 writes each metric near a point in polar form $dr^2 + g_r$, where $g_r = f(r)^2 ds^2$ for a rotational metric. Chapter 10 classifies the complete manifolds of constant curvature as quotients of $\mathbb{R}^n$, $S^n$ and $\mathbb{H}^n$. Chapter 11 applies @thm:rmet-quotient-metric to symmetric spaces.

## Other books

Lee treats the model spaces, submersions and invariant metrics in [@lee2018, Chapters 2 and 3]. Petersen starts from many examples, with warped products and submersions, in [@petersen2016, Chapter 1]. Do Carmo has a short treatment with the bi-invariant metric on a compact group [@docarmo1992, Chapter 1], and Gallot, Hulin and Lafontaine many examples with solved exercises [@gallot2004, Chapter 2].

Mathlib has smooth metrics on vector bundles as `Bundle.ContMDiffRiemannianMetric`, and the distance as `Manifold.riemannianEDist`, with the class `IsRiemannianManifold` [@mathlib2026]. The process of @prop:rmet-frames is `InnerProductSpace.gramSchmidt`, in one inner product space. For the half-plane, `UpperHalfPlane.dist_eq` gives the distance $2\operatorname{arsinh} \frac{|z - w|}{2\sqrt{\operatorname{Im} z \, \operatorname{Im} w}}$, which agrees with @eq:rmet-half-space-distance. The invariant integral of @prop:rmet-biinvariant is a case of `MeasureTheory.Measure.haar`. We found no Riemannian submersions in Mathlib.
