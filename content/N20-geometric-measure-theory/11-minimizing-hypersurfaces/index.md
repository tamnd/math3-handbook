---
title: Regularity of area-minimizing hypersurfaces
---

A hypersurface of least area is found as a weak object: a set of finite perimeter, whose boundary can be wild. How smooth is it in fact? In the plane a boundary with a corner is never the shortest one, since a cut through the corner is shorter. @fig:mnsr-opening shows the cut and the length that it saves. This chapter finds what remains of this argument in higher dimensions.

::: figure fig:mnsr-opening {fig=n20-mnsr-opening width=0.95}
(a) A corner with the angle $\theta$ and a cut at the distance $t$ from the vertex. (b) The saved length per unit of $t$, as a function of $\theta$. It is positive for all $\theta < 180°$.
:::

The plan has three steps. First, a boundary of least area that is nearly flat in *one* ball is smooth in a smaller ball. Second, if we magnify the boundary at any point, we see a cone in the limit, and the point is smooth when one such cone is flat. Third, cones in high dimensions reduce to cones in lower dimensions. So the singular set is small, and one number decides how small: the first dimension with a singular cone of least area.

## Goals

After this chapter you can:

- decide with a competitor that a given set does not have least perimeter;
- prove bounds from both sides for the volume and the perimeter of a minimizer in small balls;
- show that a limit of minimizers is a minimizer, and say what converges;
- pass between minimizers and solutions of the minimal surface equation;
- derive regularity from a small excess with the theorem of Allard;
- find the blow-up cones of a set at a point, and use them to decide if the point is regular;
- prove the bound for the dimension of the singular set by Federer's dimension reduction;
- show that there is no singular minimizing cone in $\mathbb{R}^2$ and in $\mathbb{R}^3$;
- say which sets are almost minimizers, and what is known about them;
- compute a minimal graph with Newton's method, and test the result.

## Prerequisites

From N6: the convergence theorems (@thm:mct-fatou, @thm:mct-dominated). From N11: the smoothness of weak solutions (@thm:edg-smooth, @ex:edg-area), the minimal surface equation (@def:eql-minimal-surface) and the comparison of two solutions (@thm:eql-comparison).

From Chapter 1: Hausdorff measure and content (@def:hcov-hausdorff, @prop:hcov-content-density) and weak-star limits (@prop:hcov-weak-limits). From Chapter 3: the area of a graph (@prop:arco-surfaces). From Chapter 6: perimeter and reduced boundary (@def:fper-perimeter, @def:fper-reduced-boundary), compactness (@thm:fper-compactness), the isoperimetric inequalities (@cor:fper-isoperimetric, @thm:fper-relative), the cut with a ball (@lem:fper-cut), and the theorems of De Giorgi and Federer (@thm:fper-degiorgi, @thm:fper-federer). From Chapter 10: the first variation (@thm:vrfd-first-variation), the monotonicity formula (@thm:vrfd-monotonicity) and the theorem of Allard (@thm:vrfd-allard).

"Section 11.3" and the like refer to this chapter. Always $n \ge 2$, and $U$ is an open subset of $\mathbb{R}^n$. We write $W \Subset U$ if the closure of $W$ is a compact subset of $U$. The ball $B(x, r)$ is open, and $\overline{B}(x, r)$ is closed. The volume of the unit ball of $\mathbb{R}^m$ is $\omega_m$. The letter $C$ stands for a constant or for a cone.
