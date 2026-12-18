---
title: Bifurcations of equilibria and periodic orbits
---

Chapter 4 showed that a hyperbolic fixed point survives every small change of the map. In a family of maps $f_\mu$ the parameter $\mu$ can still carry a fixed point to a place where it stops being hyperbolic, and there the portrait can change. For a fixed point of a map in the plane there are three ways to leave the hyperbolic maps. A real multiplier reaches $1$, a real multiplier reaches $-1$, or a pair of complex multipliers reaches the unit circle. For an equilibrium of a flow an eigenvalue reaches $0$, or a pair reaches the imaginary axis. @fig:bif-opening shows four of the resulting bifurcation diagrams.

::: figure fig:bif-opening {fig=n10-bif-opening panels=4 width=1.0}
Four bifurcation diagrams, with the parameter $\mu$ across and the state $x$ up; attracting branches are solid (accent) and repelling ones dashed. (a) The fold of $x' = \mu - x^2$. (b) The transcritical bifurcation of $x' = \mu x - x^2$. (c) The pitchfork of $x' = \mu x - x^3$. (d) The flip of the logistic map $x \mapsto \mu x(1 - x)$ at $\mu = 3$: the fixed point $1 - 1/\mu$ and the two points of the new $2$-cycle.
:::

Each of these bifurcations has a test in terms of a few derivatives at the critical point, and a model family to which every family that passes the test is equivalent near that point. This chapter proves the tests. It starts with the bifurcations of one real variable: the fold, where a multiplier passes through $1$, and the transcritical bifurcation. A change of variables then removes the Taylor terms that do not matter, and what remains is the normal form. In the normal form the Hopf bifurcation of N4 has a short proof, with a sign that decides on which side of the critical parameter the periodic orbit lies. The flip, at a multiplier $-1$, doubles the period, and the first flip of the logistic map is proved. A pair of complex multipliers on the unit circle gives an invariant circle, the Neimark-Sacker bifurcation. The last section leaves the neighbourhood of the fixed point: periodic orbits can also be born or die at a homoclinic loop or on an invariant circle.

## Goals

After this chapter you can:

- decide by the derivatives at a point whether a family has a fold, a transcritical, a flip or a Hopf bifurcation there, and on which side the new points or orbits lie;
- prove the saddle-node theorem for maps and the flip theorem, and compute the multipliers of the new fixed points and cycles;
- remove the non-resonant terms of a Taylor expansion by a change of variables, and name the normal forms of the bifurcations;
- compute the first Lyapunov coefficient of a planar system, by hand and with @alg:bif-lyapunov-coefficient, and predict the size and stability of the periodic orbit of a Hopf bifurcation;
- follow a branch of fixed points with @alg:bif-continuation, and locate its folds and flips;
- recognise a Neimark-Sacker bifurcation and the global bifurcations at a homoclinic loop and on an invariant circle.

## Prerequisites

From N4 you need bifurcations of the phase line (@def:foe-bifurcation, @prop:foe-saddle-node, @eq:foe-pitchfork) and the Hopf bifurcation theorem as stated there (@thm:lzn-hopf). From Chapter 1 you need multipliers of cycles (@prop:orb-cycle-derivative) and the Poincaré map (@thm:orb-poincare-map). From Chapter 2 you need hyperbolic fixed points (@def:hgr-hyperbolic-fixed-point), resonances (@def:hgr-resonance) and the Hartman-Grobman theorem (@thm:hgr-hartman-grobman). From Chapter 3 you need the centre manifold (@thm:stm-center-manifold), and from Chapter 4 the persistence of hyperbolic fixed points (@thm:sst-persistence). From N3 you need the implicit function theorem (@thm:bder-implicit-function).
