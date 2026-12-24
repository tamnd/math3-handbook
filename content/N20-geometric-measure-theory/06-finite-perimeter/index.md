---
title: Sets of finite perimeter
---

The set of the black pixels of a picture, the region that a liquid fills, and the inside of a crystal all have a volume and a surface. A volume makes sense for each measurable set. This chapter gives each measurable set a surface too. @fig:fper-opening shows that this needs care: a disc and its pictures on a screen are nearly the same set, and their boundaries have different lengths.

::: figure fig:fper-opening {fig=n20-fper-opening width=0.95}
A disc of radius $1$, and the pixels with their centers in the disc for the sides $h = \frac14$ and $h = \frac18$. The disc has a boundary of the length $2\pi = 6.283$. Both sets of pixels have boundaries of the length $8$.
:::

The perimeter is defined by a supremum over vector fields. This definition behaves well under limits, so we can find sets of least perimeter. Then the structure theorem of De Giorgi tells us that the perimeter is an area after all.

## Goals

After this chapter you can:

- compute the perimeter of a set from the definition, and with the area of its boundary;
- prove that the perimeter of a limit is at most the lower limit of the perimeters;
- approximate a set of finite perimeter by smooth sets, and find limits of sets with bounded perimeters;
- use the coarea formula for a function of bounded variation;
- bound the volume of a part of a ball by the perimeter inside the ball;
- find the reduced boundary, the points of density $\frac12$ and the essential boundary of a set;
- prove that a set looks like a half-space near a point of its reduced boundary;
- use the Gauss-Green formula for sets without a smooth boundary;
- prove that sets of least perimeter exist, and compute one on a grid.

## Prerequisites

From N6: Tonelli's theorem (@thm:fub-tonelli), the convergence theorems (@thm:mct-fatou, @thm:mct-dominated), points of density (@thm:ldiff-density, @thm:ldiff-lebesgue-differentiation), and the measure of Cantor (@prop:omeas-cantor-measure). From N11: mollified functions and weak derivatives (@prop:esb-constant), Lipschitz domains (@def:esb-lipschitz-domain, @lem:esb-one-chart), the theorem of Rellich and Kondrachov (@thm:esm-rellich-kondrachov), and the inequalities of Sobolev and Poincaré for $p = 1$ (@cor:esm-sobolev-poincare, @prop:esm-isoperimetric). From N3: the function of Cantor (@prop:bv-cantor-function), the implicit function theorem (@thm:bder-implicit-function), and the theorem of Stone and Weierstrass (@thm:sw-stone-weierstrass). From G4: the theorem of Sard (@thm:pou-sard).

From Chapter 1: vector measures, their total variation and their weak-star limits (@sec:hcov-vector-measures), Lebesgue points for a Radon measure (@cor:hcov-lebesgue-points), and densities (@thm:hcov-density-comparison, @cor:hcov-density-bounds). From Chapter 3: the area of a graph (@prop:arco-surfaces), the level sets of a Lipschitz function (@prop:arco-level-sets), and polar coordinates (@eq:arco-polar). From Chapter 4: rectifiable sets (@def:rcfb-rectifiable), approximate tangent planes (@def:rcfb-tangent-plane), and the theorem that flat blow-ups imply rectifiability (@thm:rcfb-measure).

The measure $\mathcal{H}^{n-1}$ has the normalization of @def:hcov-hausdorff, and for $n = 1$ it counts points. We write $|A|$ for the Lebesgue measure, $A \Delta B$ for the symmetric difference, and $1_A$ for the function that is $1$ on $A$ and $0$ elsewhere. $B(x, r)$ is the open ball and $\overline{B}(x, r)$ the closed one. The volume of the unit ball is $\omega_n$, and $\mu \llcorner A$ is the restriction of a measure $\mu$ to $A$. A mollifier $\rho_\varepsilon$ is a smooth even function $\rho_\varepsilon \ge 0$ with integral $1$ and support in $\overline{B}(0, \varepsilon)$. We say *a set of least perimeter* for a set whose perimeter is the minimum in a class.
