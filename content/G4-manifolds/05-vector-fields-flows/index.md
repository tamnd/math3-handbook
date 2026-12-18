---
title: Vector fields and flows
---

Turn a globe about its axis at a steady speed. Each point of the sphere moves along its circle of latitude, and at each moment it has a velocity, a tangent vector at the point. These velocities form a vector field on $S^2$: one tangent vector at each point, varying smoothly, as in panel (a) of @fig:vff-opening. Conversely, the field tells each point where to go next. Following the arrows for the time $t$ moves the whole sphere by a map $\theta_t$, here the rotation by the angle $t$.

::: figure fig:vff-opening {fig=g4-vff-opening width=1.0}
(a) The field $(-y, x, 0)$ on $S^2$, whose arrows turn the sphere about its axis. They are long at the equator and vanish at the poles. (b) A field on the torus that is constant in the angles, $\partial/\partial u + \frac{1}{2} \partial/\partial v$. It has no zero. (c) The torus cut open into a square, with the field of slope $\sqrt{2}$ and one of its integral curves, which never closes.
:::

This chapter does the same on every smooth manifold. A vector field is a smooth choice of a tangent vector at each point, a section of the tangent bundle of Chapter 2. Its integral curves solve a system of differential equations in each chart, so they exist and are unique by the theorems of N1 and N3. Together they form the flow of the field, a family of diffeomorphisms $\theta_t$ with $\theta_s \circ \theta_t = \theta_{s + t}$. On a compact manifold the flow is defined for all times. On the torus the flow of a constant field can wind densely, and on the line the field $x^2 \, \partial/\partial x$ throws its points to infinity in finite time.

Two vector fields $X$ and $Y$ have a Lie bracket $[X, Y]$, a third field. It measures how far the flows of $X$ and $Y$ fail to commute. Go along $X$, then $Y$, then back along $X$ and back along $Y$, each for the time $t$, and you miss the start by about $t^2 [X, Y]$. On $S^2$ the rotations about the three axes give fields whose brackets follow the cross product of $\mathbb{R}^3$. The chapter ends with the flow box theorem: near a point where a field is not zero, a chart turns it into the constant field $\partial/\partial x^1$.

## Goals

After this chapter you can:

- define smooth vector fields on a manifold, and give nowhere zero fields on $S^1$, $T^2$ and every odd sphere;
- treat a vector field as a derivation of $C^\infty(M)$;
- find the integral curves and the flow of a field, and prove their existence, uniqueness and smoothness from the theorems on differential equations;
- decide whether a field is complete, and prove that every field on a compact manifold is complete;
- push fields forward by diffeomorphisms, and use related fields to move flows between manifolds;
- compute Lie brackets in coordinates, and use them to test whether two flows commute;
- straighten a field near a regular point with the flow box theorem;
- integrate a flow by the Runge-Kutta method, and measure the gap of four flows with a program.

## Prerequisites

From Chapter 2 you need smooth maps and diffeomorphisms (@def:tgt-smooth-map, @def:tgt-diffeomorphism), derivations and tangent spaces (@def:tgt-derivation, @def:tgt-tangent-space), the differential and the chain rule (@def:tgt-differential, @thm:tgt-chain-rule), velocities of curves (@def:tgt-velocity) and the tangent bundle (@def:tgt-tangent-bundle). You also need the inverse function theorem (@thm:tgt-inverse-function). From Chapter 3 you need embedded submanifolds (@def:sie-embedded-submanifold) and the dense line on the torus (@prop:sie-dense-line). From N1 you need the [[initial-value-problem|initial value problem]] (@def:solution-ivp). From N3 you need the existence of local solutions (@thm:cmap-picard-local), the global theorem for [[lipschitz-map|Lipschitz maps]] (@thm:cmap-picard-lindelof) and the dependence on the initial values (@thm:cmap-dependence). From N2 you need [[vector-field|vector fields]] in $\mathbb{R}^n$ and their [[flow-line|flow lines]] (@def:vector-field, @def:flow-line). From A1 you need the [[cross-product|cross product]] (@def:cross-product).
