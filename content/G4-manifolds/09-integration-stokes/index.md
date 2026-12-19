---
title: Orientation, integration and Stokes's theorem
---

A form of the top degree on a manifold can be integrated, once the manifold has an orientation: a consistent sense of turning at all its points. The sphere has one, and the Möbius band has none. On an oriented manifold with boundary, the integral of $d\omega$ over the manifold is the integral of $\omega$ over its boundary. This is Stokes's theorem. @fig:stk-opening shows the three ideas: a normal that comes back reversed, an outward normal, and a boundary with its arrow.

::: figure fig:stk-opening {fig=g4-stk-opening width=1.0}
Orientation and boundary. (a) The Möbius band, with a unit normal carried once around the central circle. It comes back as its negative. (b) The sphere $S^2$ with the outward normal at a few points and a small circle that turns counterclockwise seen from outside. (c) The closed disc with its boundary circle run counterclockwise, the outward normal first and the tangent second.
:::

Section 9.1 orients vector spaces and manifolds, by charts whose transitions have positive Jacobian determinants. The spheres and tori are orientable, the Möbius band is not, and $\mathbb{R}P^n$ is orientable exactly when $n$ is odd. Section 9.2 shows that an orientation is the same as a volume form up to a positive factor. It builds the orientation double cover and orients the boundary of a manifold by the rule "outward normal first". Section 9.3 proves that each compact hypersurface of $\mathbb{R}^n$ is orientable and separates $\mathbb{R}^n$ into two parts, with the count modulo $2$ of Chapter 4.

Section 9.4 integrates forms. In one chart the integral of a form is the integral of N2 with a sign, and a partition of unity glues the charts. The sphere has the area $4\pi$, and the torus $4\pi^2 R r$. Section 9.5 proves Stokes's theorem in a half-space with the fundamental theorem of calculus, and in general with charts. It follows that the area form of $S^2$ is not exact. Section 9.6 derives the theorems of Green, Gauss and Stokes of N2. Section 9.7 builds the volume form of a Riemannian metric, the divergence and the Laplace operator, with the divergence theorem on a manifold. Section 9.8 reads the proof of the Gauss-Bonnet theorem of G3 as Stokes's theorem for a form on the surface.

## Goals

After this chapter you can:

- decide whether a manifold is orientable, with charts, with a volume form or with a group that acts on a cover;
- find the boundary orientation of a disc, an annulus, a cylinder and a ball;
- prove that compact hypersurfaces of $\mathbb{R}^n$ are orientable and separate $\mathbb{R}^n$;
- integrate forms over oriented manifolds and submanifolds, in charts and with a partition of unity;
- state and prove Stokes's theorem, and use it to show that a closed form is not exact;
- derive the theorems of Green, Gauss and Stokes of vector calculus from one theorem;
- compute volumes, divergences and Laplacians on Riemannian manifolds, and use the divergence theorem and Green's identities;
- check both sides of Stokes's theorem numerically, with quadrature in charts.

## Prerequisites

Chapter 8: forms on manifolds, the pullback, the exterior derivative and Cartan's formula. Chapter 4: partitions of unity and the degree modulo $2$. Chapter 7: Riemannian metrics and the gradient. From N2, the change of variables theorem and the theorems of Green, Gauss and Stokes. From G3, the local and global Gauss-Bonnet theorems, for @sec:stk-link-g3.
