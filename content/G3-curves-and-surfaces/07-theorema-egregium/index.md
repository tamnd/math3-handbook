---
title: "The Theorema Egregium"
---

A sheet of paper can be rolled into a cylinder or a cone without stretching or tearing, but it cannot be wrapped around a ball. The principal curvatures change when the sheet bends: the flat sheet has $k_1 = k_2 = 0$, and the cylinder of radius $r$ has $k_1 = 0$ and $k_2 = -1/r$. Their product does not change. Gauss proved in 1827 that this is a general law. The Gauss curvature depends only on the first fundamental form, so a bending that keeps all lengths keeps $K$. He called the result a most excellent theorem, the Theorema Egregium. @fig:egr-opening shows the sheet in three shapes with $K = 0$.

::: figure fig:egr-opening {fig=g3-egr-opening width=1.0}
A rectangle of paper (left) rolled into a piece of a cylinder (middle) and of a cone (right) without stretching. The same grid lines are drawn on all three. The principal curvatures change, but $K = 0$ at all points of all three.
:::

The proof looks at the derivatives of the frame $\mathbf{x}_u$, $\mathbf{x}_v$, $\mathbf{N}$ of a chart. Their tangent parts are given by the Christoffel symbols, which depend only on $E$, $F$, $G$. The mixed third derivatives of $\mathbf{x}$ must agree, and this gives three equations between the two fundamental forms: the Gauss equation and the two Codazzi-Mainardi equations. The Gauss equation expresses $K$ through the Christoffel symbols. The chapter then proves Brioschi's formula, which writes $K$ with $E$, $F$, $G$ and their derivatives and nothing else. The equations of Gauss and of Codazzi and Mainardi are also the only conditions: by Bonnet's theorem, six functions that satisfy them are the two forms of a surface, unique up to a rigid motion. This is the analogue for surfaces of the fundamental theorem of curves of Chapter 1.

## Goals

After this chapter you can:

- write the derivatives of $\mathbf{x}_u$, $\mathbf{x}_v$ and $\mathbf{N}$ in the frame of a chart, and compute the Christoffel symbols from $E$, $F$, $G$;
- derive the Gauss equation and the Codazzi-Mainardi equations from the equality of mixed derivatives;
- prove the Theorema Egregium, and compute $K$ from $E$, $F$, $G$ with Brioschi's formula and with its forms for orthogonal and for isothermal coordinates;
- prove that no map of a piece of the sphere onto the plane keeps lengths, and give two surfaces with the same $K$ at corresponding points that are not isometric;
- state Bonnet's theorem and prove that the two forms determine a surface up to a rigid motion;
- sort the quantities of Chapters 3 to 6 into intrinsic and extrinsic ones, and work with a surface given only by $E$, $F$, $G$.

## Prerequisites

You need the first fundamental form and local isometries (@def:ffm-first-fundamental-form, @thm:ffm-isometry-criterion) and isothermal coordinates (@def:ffm-isothermal) from Chapter 4. You need the Weingarten equations (@thm:gmap-weingarten) from Chapter 5, and the Gauss curvature with its formula in a chart (@def:gcv-gauss-curvature, @thm:gcv-formulas) from Chapter 6. The uniqueness proof follows the proof of @thm:scv-fundamental and uses @thm:scv-linear-ode. From N2 you need [[mixed-partial-derivative|mixed partial derivatives]] and Schwarz's theorem (@thm:schwarz), the [[laplacian|Laplacian]] and [[path-connected|path-connected]] sets. From A1 you need the [[determinant|determinant]] of a $3 \times 3$ matrix and the [[orthogonal-matrix|orthogonal matrices]].
