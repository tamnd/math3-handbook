---
title: The Brunn-Minkowski inequality
---

Take a tall rectangle and a wide rectangle of the same area and add them as sets. The sum is a square, and its area is much larger than the sum of the two areas. This chapter proves that the sum of two sets is never small in this sense. For nonempty compact sets $A$ and $B$ in $\mathbb{R}^n$,
$$ \operatorname{vol}(A + B)^{1/n} \ge \operatorname{vol}(A)^{1/n} + \operatorname{vol}(B)^{1/n} , $$
and for convex bodies with interior points equality holds only when $B$ is a dilate of $A$ and a translation. This is the inequality of Brunn and Minkowski. In @fig:brmk-rectangles the two rectangles have the area $4$ each, and their sum has the area $25$.

::: figure fig:brmk-rectangles {fig=g26-brmk-rectangles width=0.9}
(a) The rectangles $A = [0, 1] \times [0, 4]$ and $B = [0, 4] \times [0, 1]$, both of area $4$. (b) Their sum $A + B = [0, 5]^2$ has the area $25$. The dashed lines show the copy of $A$ at the corner $0$ and the translate $B + (1, 4)$; both lie in $A + B$.
:::

The inequality has many faces, and the chapter shows four of them. The parallel sections of a convex body change in a concave way, and this is Brunn's theorem on sections. A hyperplane through the centroid of a body leaves at least the part $(n/(n + 1))^n$ of the volume on each side. The volume of $K + tL$ grows at least linearly in $t$ at $t = 0$, and with a ball for $L$ this gives a lower bound for the content of the boundary. The difference body $K - K$ has at most $\binom{2n}{n}$ times the volume of $K$, and a simplex attains this bound.

The proofs use measure theory in the form of N6, and the convex bodies of Chapter 2 of this book. The proof of the inequality cuts two unions of boxes by parallel hyperplanes. The proof of the case of equality matches the parallel sections of two bodies by their volumes, and it is our own. The last section states without proof a theorem of 2009 that measures how close to homothetic two bodies are when the inequality is almost an equality.

## Goals

After this chapter you can:

- prove the Brunn-Minkowski inequality for boxes, for unions of boxes and for compact sets, and pass between its additive and its multiplicative forms;
- show that the root $v(s)^{1/(n - 1)}$ of the volume of the parallel sections of a convex body is concave, and find the largest section of a symmetric body;
- prove Grünbaum's bound for half-spaces through the centroid, and check it on triangles and cones;
- decide when the inequality is an equality for convex bodies;
- bound the growth of $\operatorname{vol}(K + tL)$ at $t = 0$ and the Minkowski content of a compact set from below;
- bound the volume of the difference body $K - K$ above and below, and compute it for a simplex.

## Prerequisites

From Chapter 1 of this book you need convex combinations (@prop:cvxh-combinations), the relative interior (@prop:cvxh-relative-interior), separation (@thm:cvxh-separation) and the hull of a compact set (@cor:cvxh-hull-compact). From Chapter 2 you need convex bodies, their sums and their support functions (@def:cbod-convex-body, @def:cbod-minkowski-sum, @def:cbod-support-function, @def:cbod-width) and the rules for support functions (@thm:cbod-support, @prop:cbod-support-rules). You also need dilates of a body (@exr:cbod-dilates), the Lipschitz bound for convex functions (@thm:cbod-lipschitz), the sum of a square and a disc (@eq:cbod-square-disc) and the sum of a triangle and its reflection (@ex:cbod-triangle-hexagon).

From N1 you need convex and concave functions of one variable (@def:convex-function, @lem:mvt-three-chords) and the intermediate value theorem (@thm:intermediate-value). You also need inverse functions and their derivatives (@thm:continuous-inverse, @thm:inverse-derivative), functions with the same derivative (@cor:mvt-same-derivative), and integrals by the fundamental theorem and by substitution (@cor:ftc-continuous, @thm:substitution). From N2 you need the inequality of the arithmetic and the geometric mean (@prop:lag-am-gm), the extreme value theorem (@thm:extreme-value-rn) and the volume of the ball (@thm:volume-ball).

From N6 you need Lebesgue measure on $\mathbb{R}^n$ with its dilations (@sec:omeas-rn, @prop:omeas-dilation), its regularity (@thm:omeas-regularity) and the continuity of a measure (@thm:salg-continuity). You also need the convergence theorems (@thm:mct-monotone, @thm:mct-dominated), product measures and the theorems of Tonelli and Fubini (@thm:fub-product-measure, @prop:fub-borel-plane, @ex:fub-product-examples, @thm:fub-tonelli, @thm:fub-fubini, @prop:fub-sections). Further tools are the layer cake formula (@prop:fub-layer-cake), the Riemann integral as a Lebesgue integral (@thm:lint-riemann), linear changes of variables (@thm:cvar-linear) and the fundamental theorem of calculus (@thm:ldiff-ftc).
