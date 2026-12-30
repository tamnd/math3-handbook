---
title: "The compactness theorem of Federer and Fleming"
---

Cut the unit square into thin horizontal wires. Take $k$ wires, and let each carry the share $\frac1k$ of one unit of flow. In @fig:fefl-opening the wires become more and thinner, and the total length, with the shares, is always $1$. In the limit there is no wire any more, only a flow through the whole square. A limit of curves can be something that is no curve.

::: figure fig:fefl-opening {fig=n20-fefl-opening width=0.95}
Parallel segments with the multiplicity $\frac1k$ for $k = 2, 5, 14$. The thickness shows the multiplicity. The mass is $1$ in each square, and the limit is spread over the square.
:::

This cannot happen if each wire carries a whole number. Federer and Fleming proved in 1960 that a bounded sequence of integral currents has a subsequence whose limit is an integral current again. This chapter proves their theorem. It then solves the problem of Plateau for currents: each closed boundary has a filling of least mass. For some surfaces, such as the zero sets of complex polynomials, one differential form proves that they are the best.

## Goals

After this chapter you can:

- push a current onto a grid with control of all masses, and fill a cycle with an isoperimetric bound;
- compute slices by coordinate projections, and read from them if a current is rectifiable;
- state and prove the closure theorem, the boundary theorem and the compactness theorem;
- find currents of least mass with a given boundary, and say what this does not give;
- prove by a calibration that a surface has least area, and compute least chains on a grid.

## Prerequisites

From A2: the normal form of real normal operators (@cor:spec-real-normal-form). From N6: Tonelli's theorem (@thm:fub-tonelli), Fatou's lemma (@thm:mct-fatou) and the theorem of Radon and Nikodym (@thm:radn-radon-nikodym). From Chapter 1: coverings, densities and weak limits (@thm:hcov-besicovitch, @thm:hcov-density-comparison, @thm:hcov-weak-compactness). From Chapter 2: extension of Lipschitz maps (@thm:lipf-kirszbraun). From Chapter 4: rectifiable sets with their tangent planes and the coarea formula (@def:rcfb-rectifiable, @thm:rcfb-tangent, @thm:rcfb-coarea). From Chapter 6: compactness and the inequality of Poincaré in $BV$ (@thm:fper-compactness, @thm:fper-poincare).

Chapter 8 is used on every page. We need currents and their mass (@def:curr-current, @prop:curr-finite-mass), images and cones (@prop:curr-lipschitz-image, @cor:curr-cone), normal and integral currents (@def:curr-normal, @def:curr-integral), slices (@thm:curr-slicing) and the flat norm (@def:curr-flat-norm).

"Section 9.3" and the like refer to this chapter. The unit cubes with corners in $\mathbb{Z}^n$ and their multiples by $\varepsilon$ form the grids. A *face* is always closed, with its natural orientation.
