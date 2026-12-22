---
title: Notes
---

## History

Riemann spread a many-valued function over the plane in his thesis of 1851 [@riemann1851]. His surface lies over the $z$-plane, with sheets that meet at the branch points. In his memoir on Abelian functions of 1857 [@riemann1857] he built the surfaces of algebraic functions in this way. He counted the cuts that make each one simply connected, the count from which the genus comes. For Riemann the surface was a picture over the plane. Weyl gave the abstract definition by charts in his book of 1913 [@weyl1913], with a countable base among the axioms. Radó proved in 1925 that the countable base follows from the others [@rado1925], in the same paper in which he triangulated each surface.

Klein found the quartic of Section 1.7 in 1879 while studying the transformation of elliptic functions of order $7$ [@klein1879]. He showed that it has $168$ automorphisms and drew its tiling by triangles of angles $\pi/2$, $\pi/3$ and $\pi/7$. Euler proved the identity @eq:rsurf-euler for homogeneous functions in his book on the differential calculus [@euler1755].

## Where it goes

Chapter 2 counts the branch points of a holomorphic map, proves the Riemann-Hurwitz formula and finds the genus of the other running surfaces. It also builds the compact Riemann surface of any irreducible polynomial $F(x, y)$, and shows that a smooth projective curve is connected. Chapter 8 proves the converse: each compact Riemann surface is the surface of a polynomial, and it is a smooth curve in some $\mathbb{P}^n$. The tori of Section 1.3 return in Chapter 7, where each surface of genus $1$ is shown to be a torus. Chapter 9 proves the uniformization theorem, that each simply connected Riemann surface is $\mathbb{P}^1$, $\mathbb{C}$ or $\mathbb{D}$.

In Mathlib [@mathlib2026], a Riemann surface is a connected space `M` with `ChartedSpace ℂ M` and `IsManifold 𝓘(ℂ) 1 M`, whose transition maps are complex differentiable. A holomorphic map is `MDifferentiable 𝓘(ℂ) 𝓘(ℂ) f`. On a compact connected complex manifold such a function is constant, by `MDifferentiable.exists_eq_const_of_compactSpace`, which @exr:rsurf-lean uses, and `MDifferentiable.apply_eq_of_compactSpace`. The maximum principle is `MDifferentiableOn.eqOn_of_isPreconnected_of_isMaxOn_norm`. The upper half-plane is `UpperHalfPlane`, a complex manifold on which the inclusion is holomorphic, `UpperHalfPlane.mdifferentiable_coe`. The projective plane is a case of `Projectivization`. The sphere `OnePoint ℂ` has no complex structure in Mathlib yet, and the local normal form and the theorems on plane curves of Sections 1.6 and 1.7 are not there.

## Other books

Forster [@forster1981] starts from the surfaces of analytic continuation, as Section 1.1 does, and proves Radó's theorem in his Section 23. Miranda [@miranda1995] builds most of his examples from plane curves and their charts, as Sections 1.6 and 1.7 do. Donaldson [@donaldson2011] reaches the uniformization theorem by analysis, along the route of Part IV of this book.
