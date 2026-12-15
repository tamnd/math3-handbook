---
title: Change of variables
---

The area of a disc of radius $R$ is a double integral, and Fubini's theorem gives it as $\int_{-R}^{R} 2\sqrt{R^2 - x^2} \, dx$, an integral that needs a trigonometric substitution. In polar coordinates the disc is the rectangle $0 \le r \le R$, $0 \le \theta \le 2\pi$, and the area is $\int_0^{2\pi} \int_0^R r \, dr \, d\theta = \pi R^2$ in one line. The factor $r$ is the new thing. A small rectangle of sides $dr$ and $d\theta$ in the $(r, \theta)$-plane goes to a small curved box in the $(x, y)$-plane with sides $dr$ and $r \, d\theta$, so its area is $r$ times larger (@fig:cov-polar-area-element).

::: figure fig:cov-polar-area-element {fig=n2-polar-area-element width=0.6}
The grid of polar coordinates, with the circles $r = \text{const}$ and the rays $\theta = \text{const}$. The shaded polar rectangle $r \le \rho \le r + \Delta r$, $\theta \le \phi \le \theta + \Delta\theta$ has the sides $\Delta r$ and about $r \, \Delta\theta$, so its area is about $r \, \Delta r \, \Delta\theta$. Polar rectangles far from the origin are larger, for the same $\Delta r$ and $\Delta\theta$.
:::

In one variable the substitution rule says $\int_{\varphi(a)}^{\varphi(b)} f(x) \, dx = \int_a^b f(\varphi(t)) \, \varphi'(t) \, dt$. The factor $\varphi'(t)$ is the rate at which $\varphi$ stretches lengths near $t$. In several variables a map $\boldsymbol{\Phi}$ stretches small boxes into near parallelograms, and the factor that measures the change of volume is $|\det J_{\boldsymbol{\Phi}}|$, the absolute value of the Jacobian determinant. The theorem of this chapter says that
$$ \int_{\boldsymbol{\Phi}(D)} f = \int_D (f \circ \boldsymbol{\Phi}) \, |\det J_{\boldsymbol{\Phi}}| . $$

We start with linear maps, where A1 already proved that volumes are multiplied by $|\det A|$, and pass to integrals. Then we state the theorem for maps of class $C^1$ with a $C^1$ inverse, and prove it: small boxes go to sets that are close to the parallelograms of the derivative. The rest of the chapter uses the theorem. Polar coordinates give the integral of $e^{-x^2 - y^2}$ over the plane in a few lines, and so a second proof of $\int e^{-x^2} \, dx = \sqrt\pi$. Cylindrical and spherical coordinates handle cylinders, cones and balls. A recursion gives the volume of the ball in $\mathbb{R}^n$, which grows up to the dimension 5 and then falls to 0. Last, linear changes give the integral of $e^{-\mathbf{x} \cdot A \mathbf{x}}$ over $\mathbb{R}^n$, the constant of the normal distribution in $n$ dimensions.

## Goals

After this chapter you can:

- compute the volume of the image of a set under a linear map, and change variables by a linear map in an integral;
- state the change of variables theorem, explain the factor $|\det J_{\boldsymbol{\Phi}}|$, and follow the proof;
- compute double and triple integrals in polar, cylindrical and spherical coordinates;
- compute the integral of $e^{-x^2}$ over the line by a double integral in polar coordinates;
- compute the volume of the unit ball in $\mathbb{R}^n$, and explain why it tends to 0;
- compute Gaussian integrals over $\mathbb{R}^n$ with a symmetric positive definite matrix.

## Prerequisites

You need the integral over Jordan measurable sets and Fubini's theorem (@def:jordan-measurable, @def:integral-over-region, @thm:fubini-box, @thm:fubini-region) and improper integrals (@sec:mult-improper) from Chapter 10. From Chapter 4 you need the Jacobian matrix (@def:jacobian-matrix), and from Chapter 5 the chain rule (@thm:chain-rule-rn) and the polar and spherical maps (@def:polar-map, @def:spherical-map). The proof in @sec:cov-theorem uses the inverse function theorem of Chapter 8 (@thm:inverse-function) and the mean value inequality (@thm:mean-value-inequality). From A1 you need the determinant as a volume (@thm:det-volume) and the diagonal form of a symmetric matrix (@thm:spectral-real).
