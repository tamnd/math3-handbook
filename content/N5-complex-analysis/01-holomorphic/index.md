---
title: Complex numbers and holomorphic functions
---

The function $f(z) = z^2$ of a complex variable $z = x + iy$ is the map $(x, y) \mapsto (x^2 - y^2, 2xy)$ of the plane. @fig:hol-opening shows what it does to a square grid. The grid lines go to parabolas, and the parabolas still meet at right angles. Each small square of the grid goes to a curved square, close to a square that is turned and scaled. This is the mark of a function with a complex derivative, and the whole book studies such functions.

::: figure fig:hol-opening {fig=n5-hol-opening width=1}
(a) The grid of lines $x = k/4$ and $y = k/4$, $k = 0, \dots, 6$, in the $z$-plane. (b) Its image under $z \mapsto z^2$. The line $x = a$ goes to the parabola $u = a^2 - v^2/4a^2$, and the line $y = b$ to the parabola $u = v^2/4b^2 - b^2$. The point $1 + i$ goes to $2i$, where the images of $x = 1$ and $y = 1$ meet at a right angle.
:::

The chapter builds the complex numbers as pairs of real numbers, with a product that turns and scales, and adds a point at infinity to make the plane a compact sphere. Then it defines the complex derivative by the difference quotient of N1 with a complex increment. Its existence is equivalent to the Cauchy-Riemann equations, which say that the real derivative is a turn and a scaling.

## Goals

After this chapter you can:

- compute with complex numbers in Cartesian and polar form, find the $n$-th roots of a number, and use the rules of the modulus and the conjugate;
- explain why $\mathbb{C}$ has no order, and why the principal argument cannot be continuous on $\mathbb{C} \setminus \{0\}$;
- use the plane as a metric space, recognise regions, and join points of a region by polygonal paths;
- compute the stereographic projection and the chordal distance, and prove that it maps circles and lines to circles on the sphere;
- decide where a function is complex differentiable with the Cauchy-Riemann equations or the Wirtinger derivative $\partial / \partial \bar z$;
- prove that a holomorphic function on a region with zero derivative, constant modulus or constant real part is constant;
- draw the images of grids and the level curves of a holomorphic function with a program, and explain why the curves meet at right angles.

## Prerequisites

From N3 you need metric spaces, open sets, completeness, compactness and connectedness in $\mathbb{R}^2$ (@def:ms-ball, @def:mtop-open-set, @prop:cmpl-rm-complete, @thm:cpt-heine-borel, @thm:mcon-open-path-connected). From N2 you need the total derivative and the Jacobian matrix, continuous partial derivatives, Schwarz's theorem and harmonic functions (@def:total-derivative, @thm:jacobian-represents-derivative, @thm:c1-implies-differentiable, @thm:schwarz, @def:harmonic). From N1 you need the derivative and its rules, and the sine and cosine with their addition formulas (@def:derivative, @thm:derivative-rules, @thm:chain-rule, @prop:elem-addition, @prop:elem-circle).
