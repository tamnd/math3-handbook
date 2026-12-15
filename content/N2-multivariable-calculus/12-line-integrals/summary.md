---
title: Summary
---

- A vector field on an open set $U \subseteq \mathbb{R}^n$ is a map $\mathbf{F} \colon U \to \mathbb{R}^n$ that puts an arrow at each point (@def:vector-field). A flow line is a curve whose velocity at each time is the arrow at its position (@def:flow-line). Gravity is a central field: it points to the center and its length depends only on the distance (@ex:li-gravity).
- A curve is piecewise smooth if it is continuous and of class $C^1$ on each piece of a partition (@def:piecewise-smooth-curve). The line integral with respect to arc length is $\int_{\boldsymbol{\gamma}} f \, ds = \int_a^b f(\boldsymbol{\gamma}(t)) \lVert \boldsymbol{\gamma}'(t) \rVert \, dt$ (@def:line-integral-scalar). It gives the area of a fence and the mass of a wire.
- The line integral of a vector field is $\int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r} = \int_a^b \mathbf{F}(\boldsymbol{\gamma}(t)) \cdot \boldsymbol{\gamma}'(t) \, dt$ (@def:line-integral-vector). It is the work of the force $\mathbf{F}$ along the curve. It is linear in $\mathbf{F}$ and adds over pieces of the curve (@prop:li-rules). Two paths with the same ends can give different values (@ex:li-two-paths). Do not mix $ds$ and $d\mathbf{r}$ (@pit:li-ds-or-dr).
- A change of parameter that keeps the direction does not change either integral. A change that reverses the direction changes the sign of $\int \mathbf{F} \cdot d\mathbf{r}$ but not of $\int f \, ds$ (@thm:line-integral-reparametrization). Two different curves with the same trace need not give the same value (@pit:li-not-reparametrization).
- The gradient theorem: $\int_{\boldsymbol{\gamma}} \nabla f \cdot d\mathbf{r} = f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a))$ (@thm:gradient-theorem). A central field $g(\lVert \mathbf{x} \rVert) \, \mathbf{x} / \lVert \mathbf{x} \rVert$ is a gradient (@prop:li-central). For a force with a potential, kinetic energy plus potential energy stays the same (@rem:li-energy).
- A field is conservative if it is the gradient of a potential function (@def:conservative-field). On a path-connected open set this holds exactly when line integrals depend only on the ends, or when every closed curve gives 0 (@thm:conservative-iff-path-independent). A conservative field of class $C^1$ is closed: $\partial F_i / \partial x_j = \partial F_j / \partial x_i$ (@prop:li-conservative-closed). On a star-shaped set a closed field is conservative, and the integral along segments from the center gives a potential (@thm:poincare-lemma).
- The angle field $\mathbf{A} = (-y, x) / (x^2 + y^2)$ is closed on the punctured plane, but its integral around the unit circle is $2\pi$, so it is not conservative (@prop:angle-form-not-exact). A closed field need not be conservative when the set has a hole (@pit:li-closed-not-enough).
- The winding number $w(\boldsymbol{\gamma}, \mathbf{p}) = \frac{1}{2\pi} \oint_{\boldsymbol{\gamma}} \mathbf{A}_{\mathbf{p}} \cdot d\mathbf{r}$ counts how many times a closed curve goes around $\mathbf{p}$ (@def:winding-number). It is an integer (@thm:winding-integer). It changes sign when the curve is reversed, and it is 0 for points far from the curve (@prop:li-winding-rules).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $ds$ | the arc length element of a curve, as in $\int_{\gamma} f \, ds$, the line integral of $f$ along $\gamma$ with respect to arc length | @sec:li-integrals |
| $d\mathbf{r}$ | the vector line element of a curve, as in $\int_{\gamma} \mathbf{F} \cdot d\mathbf{r}$, the line integral of the vector field $\mathbf{F}$ along $\gamma$ | @sec:li-integrals |
| $\oint$ | a line integral along a closed curve | @sec:li-reparametrization |
| $\mathbf{A}$ | the angle field $(-y, x)/(x^2 + y^2)$ on the punctured plane | @sec:li-winding |
| $w(\gamma, \mathbf{p})$ | the winding number of the closed curve $\gamma$ around the point $\mathbf{p}$ | @sec:li-winding |
