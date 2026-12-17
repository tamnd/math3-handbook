---
title: Smooth maps and tangent spaces
---

On the sphere $S^2$ in $\mathbb{R}^3$ we can draw a tangent plane at each point, as in @fig:tgt-opening. It is the plane of the velocities of the curves through the point, and N2 found it as the plane orthogonal to the point. On $\mathbb{R}P^2$ we cannot draw such a plane. There is no space around $\mathbb{R}P^2$ for the plane to live in, only the manifold and its charts. Still, $\mathbb{R}P^2$ looks like a piece of the plane near each point, so it should have a tangent plane of dimension $2$ there.

::: figure fig:tgt-opening {fig=g4-tgt-opening width=1.0}
(a) The sphere $S^2$ with its tangent planes at three points, each orthogonal to its point. (b) The projective plane as a disc with opposite boundary points glued. No plane can be drawn at its points in the same way, since $\mathbb{R}P^2$ does not sit in $\mathbb{R}^3$.
:::

This chapter defines smooth maps between manifolds, and a tangent space at each point of a manifold, with no surrounding space. The idea is to keep only what a tangent vector does: it differentiates functions. A tangent vector at $p$ is a linear map on the smooth functions that obeys the product rule at $p$. These maps form a vector space $T_pM$ of dimension $n$, and a smooth map $F$ has a linear differential $dF_p$ between tangent spaces. For a sphere in $\mathbb{R}^3$ we get the old tangent plane back. The tangent spaces fit together into the tangent bundle $TM$, a manifold of dimension $2n$. The inverse function theorem of N2 then works on manifolds, and it proves the invariance of dimension that Chapter 1 used.

## Goals

After this chapter you can:

- test whether a map between manifolds is smooth in charts, and give examples of smooth maps and diffeomorphisms on $S^2$, $\mathbb{R}P^2$ and $SO(3)$;
- define tangent vectors as derivations at a point, and prove that the tangent space of an $n$-manifold has dimension $n$;
- compute the differential of a smooth map in charts, with the chain rule and the change of coordinates rule;
- compute the velocity of a curve and relate it to the tangent space of a level set in N2;
- build the tangent bundle and the cotangent bundle with their charts;
- use the inverse function theorem on manifolds, and show that $S^2 \to \mathbb{R}P^2$ is a local diffeomorphism;
- compute differentials and test the product rule with a program.

## Prerequisites

From Chapter 1 you need smooth manifolds, their charts and transition maps (@def:smf-smooth-manifold, @def:smf-transition), and the test spaces $S^2$, $\mathbb{R}P^2$ and $SO(3)$ (@thm:smf-sphere, @thm:smf-projective, @thm:smf-so3). From N2 you need the [[total-derivative|total derivative]] (@def:total-derivative), the [[jacobian-matrix|Jacobian matrix]] (@def:jacobian-matrix), the [[chain-rule|chain rule]] (@thm:chain-rule-rn), the [[directional-derivative|directional derivative]] (@def:directional-derivative), the [[tangent-space-level-set|tangent space]] of a level set (@def:tangent-space-level-set) and the inverse function theorem (@thm:inverse-function). From A2 you need the [[dual-space|dual space]] (@def:dual-space) and the [[dual-basis|dual basis]] (@def:dual-basis).
