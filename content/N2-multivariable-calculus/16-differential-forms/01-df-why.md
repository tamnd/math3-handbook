---
title: Why forms
---

Four theorems of this volume have the same shape. Here they are, from dimension 1 to dimension 3:
$$ \begin{aligned} \int_{\boldsymbol{\gamma}} \nabla f \cdot d\mathbf{r} &= f(\boldsymbol{\gamma}(b)) - f(\boldsymbol{\gamma}(a)) , \\ \iint_D \Big( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \Big) \, dA &= \oint_{\partial D} P \, dx + Q \, dy , \\ \iint_S \operatorname{curl} \mathbf{F} \cdot d\mathbf{S} &= \oint_{\partial S} \mathbf{F} \cdot d\mathbf{r} , \\ \iiint_E \operatorname{div} \mathbf{F} \, dV &= \iint_{\partial E} \mathbf{F} \cdot d\mathbf{S} . \end{aligned} $$ {#eq:df-four-theorems}
They are the gradient theorem (@thm:gradient-theorem), Green's theorem (@thm:green-general), Stokes's theorem (@thm:stokes-surface) and Gauss's theorem (@thm:gauss-general). The fundamental theorem of calculus, $\int_a^b G' = G(b) - G(a)$, is the gradient theorem on the real line.

## One pattern

In each line the left side integrates a derivative over a set $M$ of dimension $k$: a curve, a plane region, a surface or a solid. The right side integrates the object before the derivative over the boundary $\partial M$, a set of dimension $k - 1$. The boundary of a curve is the pair of its end points, and an integral over a pair of points is a difference of two values. The end point counts with the sign $+$ and the start point with the sign $-$.

| $k$ | the set $M$ | the boundary $\partial M$ | the object | its derivative |
| --- | --- | --- | --- | --- |
| 1 | a curve | two points | a function $f$ | $\nabla f$ |
| 2 | a plane region | closed curves | a field $(P, Q)$ | $Q_x - P_y$ |
| 2 | a surface in space | closed curves | a field $\mathbf{F}$ | $\operatorname{curl} \mathbf{F}$ |
| 3 | a solid | closed surfaces | a field $\mathbf{F}$ | $\operatorname{div} \mathbf{F}$ |

The table hides a problem. The same field $\mathbf{F}$ has the derivative $\operatorname{curl} \mathbf{F}$ in the third line and $\operatorname{div} \mathbf{F}$ in the fourth line. The difference comes from the integral: in the third line we integrate $\mathbf{F}$ along curves, and in the fourth line we integrate it across surfaces. So the right object to differentiate is not the field. It is the expression under the integral sign: $\mathbf{F} \cdot d\mathbf{r}$ in one case and $\mathbf{F} \cdot d\mathbf{S}$ in the other.

These expressions are the differential forms of this chapter. Chapter 12 wrote line integrals as $\int P \, dx + Q \, dy + R \, dz$, and the expression $P \, dx + Q \, dy + R \, dz$ is a form of degree 1. The flux of $\mathbf{F} = (P, Q, R)$ will be the integral of a form of degree 2, written $P \, dy \wedge dz + Q \, dz \wedge dx + R \, dx \wedge dy$, and a triple integral is the integral of a form of degree 3, $f \, dx \wedge dy \wedge dz$. One operator $d$, the exterior derivative, replaces the gradient, the curl and the divergence. Then the four theorems become one:
$$ \int_M d\omega = \int_{\partial M} \omega . $$ {#eq:df-stokes-general}
In this chapter we prove @eq:df-stokes-general when $M$ is the image of a cube $[0, 1]^k$ under a smooth map (@thm:stokes-cube).

## Signs and dimensions

Forms have two more advantages. The first is the sign. In a double integral, $dx \, dy$ and $dy \, dx$ give the same number by Fubini's theorem, and the change of variables formula @eq:cov-formula has the absolute value $|\det J_{\boldsymbol{\Phi}}|$. But the line integral in Green's theorem depends on the direction of the curve, and the flux depends on the side of the surface. Forms keep track of the direction: the product of forms satisfies $dy \wedge dx = -dx \wedge dy$, and the change of variables for forms has $\det J_{\boldsymbol{\Phi}}$ without the absolute value (@sec:df-pullback).

The second advantage is the dimension. The curl of a field is a vector field only in $\mathbb{R}^3$. In $\mathbb{R}^4$ the analogue of the curl has six components, one for each pair of coordinate axes, and six is not four. Forms of degree $k$ on $\mathbb{R}^n$ have $\binom{n}{k}$ components, and $d$ works in each dimension. In $\mathbb{R}^3$ the numbers are 1, 3, 3 and 1. This is why functions and vector fields each appear twice in the table above.

::: check chk:df-why
1. Write the fundamental theorem of calculus for $G$ on $[a, b]$ in the shape @eq:df-stokes-general. What are $M$, $\partial M$ with its signs, $\omega$ and $d\omega$?
2. How many components does a form of degree 2 on $\mathbb{R}^5$ have? For which $n$ is the number of components of a form of degree 2 on $\mathbb{R}^n$ equal to $n$?
:::
