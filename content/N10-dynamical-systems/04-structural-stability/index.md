---
title: Structural stability
---

The system $x' = 1 - x^2$, $y' = xy$ has two saddles, at $(-1, 0)$ and $(1, 0)$, and the segment between them is an orbit that leaves one saddle and enters the other. Add a constant $\varepsilon$ to the second equation, as in @fig:sst-opening. For every $\varepsilon \ne 0$, however small, the orbit leaving the first saddle misses the second one, by $\pi\varepsilon$ halfway. The portrait has changed, and orbits that ended above the second saddle now end below it. A model with such an orbit cannot be trusted, since every measured coefficient is slightly wrong. Which systems keep their portrait under every small change?

::: figure fig:sst-opening {fig=n10-sst-opening panels=3 width=1.0}
The system $x' = 1 - x^2$, $y' = xy + \varepsilon$ with its two saddles (dots), the unstable manifold of the left saddle (accent) and the stable manifold of the right saddle (dashed). The vertical lines $x = -1$ and $x = 1$ are the other separatrices: the stable manifold of the left saddle and the unstable manifold of the right one. (b) For $\varepsilon = 0$ they coincide in a saddle connection. (a) For $\varepsilon = -0.15$ and (c) for $\varepsilon = 0.15$ the connection breaks, and the grey orbits between the branches go to different sides of the right saddle.
:::

This chapter answers the question for maps and flows of low dimension. A system is structurally stable when every system near it, with derivatives near it too, is conjugate to it. The first condition is local: hyperbolic fixed points survive small changes, as the contraction of Chapter 2 shows once more. With it we prove that diffeomorphisms of an interval with hyperbolic fixed points are stable. The cat map of the torus and the expanding maps of the circle have infinitely many periodic points, and they are stable too. The cat map is stable by the Hartman-Grobman contraction in a space of periodic maps. Expanding maps are conjugate to $x \mapsto dx$, by a conjugacy built from binary digits. For flows on surfaces, the theorem of Andronov, Pontryagin and Peixoto gives the conditions: hyperbolic equilibria and periodic orbits, no saddle connections and no other recurrence. The Morse-Smale systems extend these conditions to all dimensions. They are stable by the theorem of Palis and Smale, but they are not the only stable systems.

## Goals

After this chapter you can:

- compute the $C^1$ distance of two maps, and explain why the $C^0$ distance is too weak for stability;
- prove that a hyperbolic fixed point persists under small $C^1$ changes, estimate how far it moves, and follow it in a family;
- prove that an increasing diffeomorphism of an interval with hyperbolic fixed points is structurally stable;
- count the periodic points of the cat map and compute its period on an $N \times N$ grid, as in @alg:sst-cat-period;
- prove that the cat map is structurally stable and expansive, and that its stable and unstable lines are dense;
- prove that an expanding map of the circle is conjugate to $x \mapsto dx$, and compute the conjugacy by @alg:sst-circle-conjugacy;
- decide whether a planar flow can be structurally stable, by its equilibria, periodic orbits and saddle connections;
- check whether a gradient flow on the torus is a Morse-Smale system.

## Prerequisites

From Chapter 1 you need conjugacy (@def:orb-conjugacy, @thm:orb-conjugacy-keeps), lifts and degrees of circle maps (@def:orb-lift, @def:orb-degree) and the rotations of the circle (@thm:orb-irrational-rotation). From Chapter 2 you need hyperbolic fixed points (@def:hgr-hyperbolic-fixed-point), the adapted norm (@thm:hgr-adapted-norm), the conjugacy of two perturbations (@lem:hgr-unique) and the multipliers of a periodic orbit (@prop:hgr-cycle-multipliers). From Chapter 3 you need transverse intersections (@def:stm-transverse). From N4 you need conjugacy of flows (@def:lzn-conjugate), limit sets (@def:pbt-omega-limit), the Poincaré-Bendixson theorem (@thm:pbt-poincare-bendixson) and gradient systems (@def:lyap-gradient-system). From N3 you need the contraction mapping theorem (@thm:cmap-banach) and the implicit function theorem (@thm:bder-implicit-function). From G1 you need the torus as a quotient of the square (@fig:spq-torus).
