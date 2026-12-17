---
title: Stable and unstable manifolds
---

The Hénon map $H(x, y) = (1 - 1.4 x^2 + y, \, 0.3 x)$ has a saddle at $p_+ = (0.6314, 0.1894)$. Chapter 2 showed that near $p_+$ the map is conjugate to its derivative, so the points that tend to $p_+$ form a curve through it. Follow that curve and the curve of points that tend to $p_+$ backwards far from $p_+$, as in @fig:stm-opening. The two curves are smooth, they fold, and they cross. Every crossing is a point whose orbit tends to $p_+$ both forwards and backwards, and near such a point the dynamics is as complicated as the dynamics of a coin toss.

::: figure fig:stm-opening {fig=n10-stm-opening panels=2 width=1.0}
The Hénon map with $a = 1.4$, $b = 0.3$ and its saddle $p_+$. (a) The unstable manifold of $p_+$ (accent), computed by @alg:stm-unstable, with $400$ points of the attractor (grey); the manifold lies along the attractor. (b) A piece of the stable manifold of $p_+$ (dashed) and the unstable manifold, near $p_+$. They cross transversally, at homoclinic points.
:::

This chapter proves that the two curves are manifolds, in any dimension and for maps and flows. N4 proved the stable manifold theorem for a planar saddle of a flow, by a contraction on bounded solutions, and stated the general case. Here we prove it twice. Hadamard's graph transform pushes a graph forward and shows that the images converge; it gives the unstable manifold and an algorithm that draws it. Perron's method solves an integral equation for the orbits that stay near the fixed point; it gives the stable manifold of a flow directly. We then show that the manifolds are as smooth as the map, extend the theorem to periodic orbits, and study what happens when a stable and an unstable manifold meet. The Melnikov function detects such meetings in a perturbed system. The last section treats the centre manifold, which carries the dynamics in the directions that are neither expanded nor contracted.

## Goals

After this chapter you can:

- find the stable and unstable sets of a fixed point of a simple map and verify that they are invariant;
- prove the unstable manifold theorem for maps by invariant cones and the graph transform, and the stable manifold theorem for flows by Perron's method;
- prove that the local manifolds are $C^1$ and tangent to the eigenspaces;
- compute an unstable manifold of a map of the plane by a fundamental segment, as in @alg:stm-unstable;
- describe the stable and unstable manifolds of a hyperbolic periodic orbit, and decide whether they are annuli or Möbius bands;
- define homoclinic and heteroclinic points, and explain why one transverse homoclinic point forces infinitely many;
- compute the Melnikov function of a periodic perturbation of a planar Hamiltonian system and use its zeros to predict transverse homoclinic points;
- compute a centre manifold by power series and use it to decide the stability of a non-hyperbolic equilibrium.

## Prerequisites

From Chapter 2 you need hyperbolic fixed points (@def:hgr-hyperbolic-fixed-point), the adapted norm (@thm:hgr-adapted-norm), the cut-off (@prop:hgr-cutoff), the time-one map (@prop:hgr-time-one) and the Floquet multipliers of a periodic orbit (@prop:hgr-cycle-multipliers). From N4 you need the stable set and the planar stable manifold theorem (@def:lzn-stable-set, @thm:lzn-stable-manifold, @prop:lzn-planar-saddle), Grönwall's inequality (@thm:dep-gronwall), differentiable dependence on initial conditions (@thm:dep-differentiable) and Liouville's formula (@thm:dep-liouville). From N3 you need the contraction mapping theorem (@thm:cmap-banach), the Banach space of bounded continuous functions (@thm:nsp-ck-banach) and the inverse function theorem (@thm:bder-inverse-function).
