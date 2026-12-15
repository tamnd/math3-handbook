---
title: Line integrals and vector fields
---

A boat crosses a river along a curved route, and the current pushes it. Where the boat moves with the current, the current helps; where it moves across or against the current, the current does not help or it brakes the boat. To find the total help of the current, cut the route into short pieces. On each piece multiply the length of the piece by the part of the current along it, and add up. In the limit this sum is a line integral: the integral of a vector field along a curve. In @fig:li-work-along-curve the field pushes right and up, and the curve is a sine wave. On the solid parts the field helps the motion, and on the dashed part it brakes it.

::: figure fig:li-work-along-curve {fig=n2-work-along-curve width=1}
The field $\mathbf{F}(x, y) = (y + 0.4, \, 0.6)$ (grey arrows) and the curve $\boldsymbol{\gamma}(t) = (t, \sin t)$ for $0 \le t \le 2\pi$. At five points the velocity $\boldsymbol{\gamma}'(t)$ (black) and the field $\mathbf{F}(\boldsymbol{\gamma}(t))$ (coloured) start at the point of the curve. Where the angle between them is less than a right angle, $\mathbf{F} \cdot \boldsymbol{\gamma}' > 0$ and the curve is solid. On the dashed part $\mathbf{F} \cdot \boldsymbol{\gamma}' < 0$. The line integral $\int_0^{2\pi} \mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) \, dt$ is $0.8\pi$.
:::

In physics a field of forces does work on a particle that moves along a curve, and the work is the line integral of the force. The same integral gives the flow of a fluid along a closed curve, and the change of a potential between two points. In this chapter we define vector fields and their line integrals, and show that the line integral does not depend on the parametrization of the curve. Then we meet the most useful fact of the chapter, the gradient theorem: if the field is the gradient of a function $f$, the line integral is $f(\text{end}) - f(\text{start})$, for every curve between the two points. Fields of this kind are conservative. We find a test for them, $\partial P / \partial y = \partial Q / \partial x$, and prove that it is enough on convex and star-shaped sets. Last, the angle field $(-y, x) / (x^2 + y^2)$ passes the test on the plane without the origin, but it is not a gradient there. Its line integral counts how many times a closed curve goes around the origin. This winding number gives a proof of the fundamental theorem of algebra in the exercises.

## Goals

After this chapter you can:

- draw a vector field of the plane and find its flow lines in simple cases;
- compute line integrals of functions with respect to arc length, and line integrals of vector fields, along piecewise smooth curves;
- explain why a line integral does not change under a reparametrization, and why it changes its sign when the direction changes;
- state and prove the gradient theorem, and use it to compute work without a parametrization;
- decide if a field is conservative, find a potential, and prove the test $\partial P / \partial y = \partial Q / \partial x$ on star-shaped sets;
- compute the winding number of a closed curve around a point, and explain why the angle field is closed but not a gradient.

## Prerequisites

From Chapter 3 you need parametrized curves, their velocity, reparametrization and arc length (@def:parametrized-curve, @def:cur-velocity, @def:reparametrization, @thm:arc-length-integral). From Chapter 4 you need partial derivatives, the gradient and the class $C^1$ (@def:partial-derivative, @def:gradient, @def:class-c1-rn), from Chapter 5 the chain rule (@thm:chain-rule-rn), and from Chapter 6 Schwarz's theorem on mixed partial derivatives (@thm:schwarz). From Chapter 2 you need open sets, path-connected sets and convex sets (@def:open-set, @def:path-connected), and the theorem of Heine and Cantor on uniform continuity (@thm:uniform-continuity-rn). From N1 you need the two forms of the fundamental theorem of calculus (@thm:ftc-first, @thm:ftc-second) and the substitution rule (@thm:substitution).
