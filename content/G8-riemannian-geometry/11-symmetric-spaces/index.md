---
title: Symmetric spaces
---

Take a point $p$ of a surface and turn each geodesic through $p$ round: $\exp_p(v) \mapsto \exp_p(-v)$. On an ellipsoid this map changes the distances near most points $p$. On the sphere, the plane and the hyperbolic plane it is an isometry for each $p$, as @fig:rsym-opening shows. A symmetric space is a Riemannian manifold with this property. The curvature tensor has the sign $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$, so spheres have $K > 0$.

::: figure fig:rsym-opening {fig=g8-rsym-opening width=1.0}
The symmetry at $p$ takes each flag to the other one: (a) on the sphere $S^2$, seen from outside, (b) in the plane, (c) in the disc model of the hyperbolic plane. Each blue geodesic through $p$ goes to itself with its ends exchanged.
:::

The condition looks like one on distances only. It has much algebra in it. The symmetries generate a group that moves each point to each other point, and the curvature tensor does not change under parallel transport. So all of the geometry is in the tangent space at one point, with one tensor. The space is a quotient $G/K$ of Lie groups, and its curvature is a product of matrices:
$$ R(X, Y)Z = -[[X, Y], Z] . $$

Sections 11.2 and 11.3 stay in Riemannian geometry: homogeneity, translations along geodesics, and parallel curvature. Section 11.4 goes to pairs of groups, and Section 11.5 computes the curvature by brackets. Section 11.6 shows that each simply connected symmetric space is a product of a flat space, a compact one and one with $K \le 0$, and relates the last two kinds by a duality. Section 11.7 studies one space in full, the positive definite matrices. Section 11.8 finds the flat subspaces, and Section 11.9 uses the theory: maximal compact groups of matrices, and a mean of positive definite matrices.

## Goals

After this chapter you can:

- decide if a given Riemannian manifold is symmetric, and find its symmetries;
- prove that a symmetric space is homogeneous, and move along a geodesic by isometries;
- show that a manifold is locally symmetric exactly if $\nabla R = 0$;
- build a symmetric space from a Lie group with an involution, and compute its curvature by brackets;
- tell the compact and the noncompact type apart, and pass from one to the other;
- compute distances, geodesics and means of positive definite matrices;
- find the maximal flats of a symmetric space, and its rank;
- prove that each compact subgroup of $\mathrm{SL}(n, \mathbb{R})$ is conjugate to a subgroup of $\mathrm{SO}(n)$.

## Prerequisites

Chapter 1 of this book: the model spaces, $\mathbb{CP}^n$, and bi-invariant metrics. Chapter 2: the curvature tensor, parallel transport and Killing fields. Chapter 3: rigidity of isometries, normal balls and totally geodesic submanifolds. Chapter 5: Jacobi fields and Cartan's local theorem. Chapter 6: complete manifolds and local isometries. Section 7.6: the theorem of Bonnet and Myers. Chapter 8: Hadamard manifolds and Cartan's fixed point theorem. From G4: Lie groups, their exponential map, and homogeneous spaces. From G5: coverings.
