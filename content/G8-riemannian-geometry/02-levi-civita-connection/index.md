---
title: Connections on vector bundles and the Levi-Civita connection
---

Walk once around a circle of latitude on the unit sphere and carry an arrow with you. You keep the arrow tangent to the sphere, and you do not turn it more than the surface forces you to. When you are back, it points in another direction. On the circle at $60^\circ$ from the north pole it points exactly the opposite way. @fig:lcc-opening shows the calculation behind this: a tangent field is differentiated in $\mathbb{R}^3$, and only the tangent part of the derivative is kept.

::: figure fig:lcc-opening {fig=g8-lcc-opening width=1.0}
A tangent field on the unit sphere and its derivative. (a) The unit field $X$ that points east along the circle at $60^\circ$ from the north pole. (b) Its derivative $X'$ along the circle, taken in $\mathbb{R}^3$. It has length $1$ and points at the axis, so it is not tangent to the sphere. (c) The tangent part of $X'$. It has length $\cos 60^\circ = 0.5$ and points north.
:::

A manifold that does not lie in $\mathbb{R}^N$ has no outer space in which to differentiate and then project. This chapter says what a derivative of a vector field should be, and finds the one that belongs to a Riemannian metric.

The chapter defines a connection on any vector bundle by two rules, and describes it by a matrix of $1$-forms (Sections 2.1 and 2.2). It carries vectors along curves (Section 2.3) and builds new connections from old ones (Section 2.4). The curvature of a connection vanishes exactly when parallel frames exist near each point (Section 2.5). A connection with curvature $0$ is described by a homomorphism from the fundamental group (Section 2.6).

On the tangent bundle of a Riemannian manifold one connection keeps the metric and has no torsion. This is the theorem of Levi-Civita (Section 2.7). Orthonormal frames compute it, and it gives the Hessian and the divergence (Section 2.8). A program computes transport (Section 2.9).

## Goals

After this chapter you can:

- decide whether an operator on sections is a connection, and compute its matrix of $1$-forms in a frame;
- carry a vector along a curve by solving a linear differential equation;
- compute the curvature of a connection by the structure equation, and test whether parallel frames exist;
- describe flat bundles by homomorphisms of the fundamental group;
- prove the theorem of Levi-Civita, and compute Christoffel symbols from a metric;
- find the connection forms of an orthonormal frame from $d\theta^i = -\omega^i_j \wedge \theta^j$;
- use the Hessian, the divergence and the equation of Killing fields in terms of $\nabla$;
- compute parallel transport for any metric by dual numbers and Runge-Kutta steps.

## Prerequisites

Chapter 1 of this book: orthonormal frames, products, quotients, bi-invariant metrics and the density of a metric. From G4: a [[vector-bundle|vector bundle]] with its frames, the [[exterior-derivative|exterior derivative]] and the [[lie-bracket-vector-fields|Lie bracket]], and the theorem of Frobenius. From G5: the [[covering-space|covering spaces]] and the [[fundamental-group|fundamental group]]. From N3: the theorem of Picard and Lindelöf. From G3, as the case of surfaces: Christoffel symbols and the covariant derivative by projection.
