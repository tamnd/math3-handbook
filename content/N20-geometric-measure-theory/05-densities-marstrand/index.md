---
title: "Densities and Marstrand's theorem"
---

A small ball around a point of a smooth curve contains almost exactly the length $2r$. A small ball around a point of the Cantor set has no such rule. @fig:mdns-opening shows the mass of the ball divided by $(2r)^s$, where $s$ is the dimension of the set. This number swings between two values for ever. No set of this dimension with positive finite measure has a limit at almost every point.

::: figure fig:mdns-opening {fig=n20-mdns-opening width=0.95}
The quotient $q(0, r) = \nu(\overline{B}(0, r))/(2r)^s$ for the Cantor measure $\nu$ against $\log r$. It runs between $4^{-s}$ and $2^{-s}$ in each period.
:::

The tool is a magnifying glass for measures. The same bounds for the mass of balls tell in the second half how large a set is, and how large its projections are.

## Goals

After this chapter you can:

- compute densities of sets and tangent measures of measures;
- prove that a positive finite density makes the tangent measures uniform;
- prove that such a density exists only in whole dimensions;
- give a uniform measure that is not a plane, and state the theorem of Preiss;
- build a measure with small mass on small balls, by Frostman's lemma;
- find the dimension of a set by energies, and prove that almost every projection keeps it;
- say what is known about exceptional directions and Furstenberg sets.

## Prerequisites

From N3: the sets of Hutchinson (@thm:cmap-hutchinson) and separable spaces of functions (@cor:sw-separable). From N6: the theorems of Tonelli and Riesz (@thm:fub-tonelli, @thm:rmk-riesz), the layer-cake formula (@prop:fub-layer-cake), and measures from distribution functions (@thm:omeas-stieltjes). Also from N6: Hausdorff measure (@prop:haus-scaling, @prop:haus-countable-stability), self-similar sets (@thm:haus-self-similar, @exr:haus-hausdorff) and the mass distribution principle (@thm:haus-mass-distribution).

From Chapter 1: densities (@def:hcov-density, @thm:hcov-density-comparison, @cor:hcov-density-bounds) with the Cantor set as an example (@ex:hcov-cantor-value, @exr:hcov-different-densities, @exr:hcov-cantor-densities). Also from Chapter 1: derivatives of measures (@lem:hcov-derivative-bounds, @thm:hcov-differentiation, @cor:hcov-lebesgue-points) and weak-star limits (@prop:hcov-weak-limits, @thm:hcov-weak-compactness). From Chapter 3: the area of a graph (@prop:arco-surfaces). From Chapter 4, for examples and comparison: @thm:rcfb-tangent, @pit:rcfb-factor, and the four-corner set (@def:rcfb-four-corner, @thm:rcfb-four-corner).

"Section 5.4" and the like refer to this chapter, and "Section 4.6" to Chapter 4. The measure $\mathcal{H}^s$ and the content $\mathcal{H}^s_\infty$ have the constant $\omega_s 2^{-s}$ of Chapter 1. The closed ball is $\overline{B}(x, r)$, the open ball is $B(x, r)$, and $\dim_H$ is the Hausdorff dimension. The support $\operatorname{supp} \mu$ is the set of the $x$ with $\mu(B(x, r)) > 0$ for all $r > 0$.
