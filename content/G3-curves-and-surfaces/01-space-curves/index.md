---
title: "Space curves: torsion and the fundamental theorem"
---

The curve of @fig:scv-opening lies on a sphere of radius 2, and it crosses itself once, at the point $(2, 0, 0)$. At each of four points it carries its Frenet frame: the tangent $\mathbf{T}$, the principal normal $\mathbf{N}$ and the binormal $\mathbf{B}$. The plot beside it gives two functions of the parameter. They are the curvature $\kappa$, which says how fast the curve bends, and the torsion $\tau$, which says how fast it leaves the plane in which it bends. This chapter proves that these two functions are all the information there is. A curve with $\kappa > 0$ is fixed by $\kappa$ and $\tau$, up to a rotation and a translation, and every pair of functions with $\kappa > 0$ comes from a curve.

::: figure fig:scv-opening {fig=g3-scv-opening width=1.0}
Viviani's curve $(1 + \cos t, \sin t, 2\sin(t/2))$ on the sphere of radius 2, with its Frenet frame at four points, and its curvature $\kappa$ (solid) and torsion $\tau$ (dashed) as functions of $t$. The dotted lines mark the four parameters of the frames.
:::

N2 met the frame, the curvature and the torsion of a curve by arc length, and the Frenet equations that tie them together. Here we compute them for any parameter, look at the shape of a curve near one point, and then prove the fundamental theorem of curves. Its proof needs a theorem on linear differential equations, which we prove too. The last sections use the theorem: on curves on a sphere, on helices and on pairs of curves with common normals, and in a program that draws a curve from its curvature and torsion.

## Goals

After this chapter you can:

- compute $\mathbf{T}$, $\mathbf{N}$, $\mathbf{B}$, $\kappa$ and $\tau$ of a curve in any regular parameter;
- write the Taylor expansion of a curve in its Frenet frame and read off the shapes of its three projections;
- prove that $\kappa$ is invariant under rigid motions and that $\tau$ changes sign under a reflection;
- prove existence and uniqueness for a linear system of differential equations by Picard iteration;
- prove the fundamental theorem of curves, and recognize a helix from constant $\kappa$ and $\tau$;
- test whether a curve lies on a sphere or is a generalized helix, and compute involutes and evolutes;
- rebuild a curve from $\kappa$ and $\tau$ by the Runge-Kutta method and keep its frame orthonormal.

## Prerequisites

From N2 you need [[regular-curve|regular curves]], [[arc-length|arc length]] and [[reparametrization|reparametrization]] by arc length (@thm:arc-length-parametrization), and the [[curvature|curvature]], the [[frenet-frame|Frenet frame]] and the [[torsion|torsion]] of a space curve with the Frenet equations (@thm:frenet-equations), all in Chapter 3. From A1 you need the [[cross-product|cross product]] (@prop:cross-rules and @prop:cross-orthogonal), the [[determinant|determinant]] and [[orthogonal-matrix|orthogonal matrices]] (@prop:orth-matrix-group). From N1 you need [[uniform-convergence|uniform convergence]], the Weierstrass M-test (@thm:weierstrass-m-test) and [[picard-iteration|Picard iteration]] for one equation (@thm:picard-lindelof).
