---
title: The theorems of Stokes and Gauss
---

Green's theorem of Chapter 13 has two forms. In the first form, the circulation of a plane field around the boundary of a region equals the integral of the scalar curl over the region. In the second form, the flux of the field across the boundary equals the integral of the divergence. This chapter lifts both forms into space.

The first form becomes the theorem of Stokes. A surface $S$ in space has an edge, a closed curve $\partial S$. The theorem says that the circulation of a field $\mathbf{F}$ around $\partial S$ equals the flux of a new field, the curl of $\mathbf{F}$, through $S$:
$$ \oint_{\partial S} \mathbf{F} \cdot d\mathbf{r} = \iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} . $$
The left side depends only on the edge. So all surfaces with the same edge, such as the hemisphere and the flat disc of @fig:sg-same-boundary, have the same flux of $\operatorname{curl} \mathbf{F}$.

::: figure fig:sg-same-boundary {fig=n2-stokes-same-boundary width=0.7}
Two surfaces with the same boundary circle: the upper half of the unit sphere and the unit disc in the $xy$-plane. Both have the upward normal, drawn at a few points, and the circle runs counterclockwise when seen from above. By the theorem of Stokes, the flux of a curl through the hemisphere equals the flux through the disc.
:::

The second form becomes the theorem of Gauss, also called the divergence theorem. A solid $E$ has a closed surface $\partial E$ as its boundary. The theorem says that the flux of $\mathbf{F}$ out of $E$ equals the triple integral of the divergence over $E$:
$$ \iint_{\partial E} \mathbf{F} \cdot d\mathbf{S} = \iiint_E \operatorname{div} \mathbf{F} \, dV . $$
It explains the numbers of Chapter 14: the flux $4\pi$ of the inverse square field, and the flux 3 out of the unit cube.

We prove the theorem of Stokes for a surface given by one map on a rectangle, from Green's theorem and the chain rule. We prove the theorem of Gauss for a box and for a solid between two graphs, from Fubini's theorem. The general forms, for surfaces and solids made of many pieces, we state with their hypotheses. Their full proofs need the language of manifolds of the volume G4. Then we use the theorems in physics: the law of Gauss for the electric field, and the equations that say that mass and heat are conserved.

## Goals

After this chapter you can:

- compute the curl and the divergence of a field in space, and explain them as a density of circulation and a density of sources;
- state and prove the theorem of Stokes for a surface patch over a rectangle, and orient the boundary of a surface;
- use the theorem of Stokes to replace a line integral by a flux, or a surface by an easier surface with the same edge;
- state and prove the theorem of Gauss for a box and for an elementary solid, and use it to compute fluxes;
- derive Gauss's law for the electric field, the continuity equation and the heat equation;
- prove that $\operatorname{curl} \nabla f = \mathbf{0}$ and $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$, and find a vector potential for a field without divergence.

## Prerequisites

From Chapter 4 you need partial derivatives and the gradient (@def:partial-derivative, @def:gradient), and from Chapter 5 the chain rule (@thm:chain-rule-rn). From Chapter 6 you need Schwarz's theorem on mixed partial derivatives and the Laplacian (@thm:schwarz, @def:harmonic). From Chapter 10 you need Fubini's theorem on boxes and on solids between graphs (@thm:fubini-box, @thm:fubini-region).

From Chapter 12 you need line integrals and gradient fields (@def:line-integral-vector, @thm:gradient-theorem, @thm:poincare-convex). From Chapter 13 you need Green's theorem (@thm:green-rectangle, @thm:green-general, @prop:green-flux-form). From Chapter 14 you need surface patches, orientations and flux integrals (@def:regular-surface-patch, @def:orientation-surface, @def:flux-integral).
