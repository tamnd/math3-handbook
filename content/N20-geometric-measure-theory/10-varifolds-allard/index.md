---
title: Varifolds and Allard's regularity theorem
---

Dip a wire frame into soap water and lift it out. The film that spans the frame often consists of several smooth sheets, and three of them meet along an edge. Such a film pulls equally hard in all directions, so it is at rest. @fig:vrfd-opening shows the same in one dimension less. This chapter studies surfaces at rest in a form that allows edges, multiplicities and limits.

::: figure fig:vrfd-opening {fig=n20-vrfd-opening width=0.95}
(a) Three segments from one point with angles of $120°$. (b) The diagonals of the unit square, four segments that meet at right angles. The unit vectors along the segments have the sum $0$ in both pictures. (c) A shorter network with the same four end points.
:::

The object is a *varifold*: a measure that records where the surface is, how often it is there, and in which directions its tangent planes point. The first part of the chapter finds what follows from balance or from a bound on the curvature. The second part proves the theorem of Allard. If such a surface looks nearly like one plane in one ball, then it is a graph of class $C^{1,\alpha}$ in a smaller ball.

## Goals

After this chapter you can:

- find the varifold of a surface with multiplicities, and the limit of a sequence of varifolds;
- compute the first variation of segments, networks, smooth surfaces and cones;
- decide whether a network or a cone is stationary;
- prove the monotonicity formula, and use it to find densities and lower bounds for the area;
- extract a convergent sequence of varifolds, and say what its limit keeps;
- bound the tilt of the tangent planes by the height of the surface;
- approximate a nearly flat varifold by the graph of a Lipschitz function and then by a harmonic function;
- prove the regularity theorem of Allard from the decay of the excess;
- find the regular and the singular points of examples;
- run a descent method for networks and triangulated surfaces, and test its result.

## Prerequisites

From N6: the convergence theorems (@thm:mct-fatou, @thm:mct-dominated) and the covering lemma of Vitali (@thm:ldiff-vitali-lemma). From N11: the theorem of Rellich and Kondrachov (@thm:esm-rellich-kondrachov) and the inequality of Poincaré (@cor:esm-sobolev-poincare). From N9: harmonic functions, with their mean values (@thm:plp-mean-value), bounds for their derivatives (@prop:plp-gradient) and the lemma of Weyl (@thm:plp-weyl).

From Chapter 1: Radon measures, weak-star limits and compactness (@prop:hcov-weak-limits, @thm:hcov-weak-compactness), the representation theorem of Riesz for vector measures (@thm:hcov-vector-riesz), Lebesgue points (@cor:hcov-lebesgue-points), and densities (@def:hcov-density, @thm:hcov-density-comparison). From Chapter 2: the extension of Lipschitz maps (@thm:lipf-kirszbraun) and their derivatives (@thm:lipf-rademacher). From Chapter 3: the area formula (@thm:arco-area) and the area of a graph (@prop:arco-surfaces). From Chapter 4: rectifiable sets (@def:rcfb-rectifiable), their tangent planes (@thm:rcfb-tangent, @cor:rcfb-locality) and the area formula on them (@thm:rcfb-area).

The text compares varifolds with sets of finite perimeter (Chapter 6) and with currents (Chapter 8), but no proof uses these chapters.

"Section 10.3" and the like refer to this chapter. Always $U$ is an open subset of $\mathbb{R}^n$, and $m$ is an integer with $1 \le m \le n$. In Sections 10.6 to 10.8 we take $m < n$. The ball $B(x, r)$ is open, and $\overline{B}(x, r)$ is closed. The volume of the unit ball of $\mathbb{R}^m$ is $\omega_m$, and $\mu \llcorner A$ is the restriction of a measure $\mu$ to a set $A$. The letter $C$ stands for a constant that can change from line to line; we say on what it depends.
