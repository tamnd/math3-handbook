---
title: "Series solutions, regular singular points and Bessel's equation"
---

Strike a drum and a string, and they sound different even at the same pitch. The string has overtones at two, three and four times its lowest frequency. The drum has overtones at $1.593$, $2.136$ and $2.295$ times its lowest frequency, and these numbers are ratios of zeros of the functions in @fig:frob-opening. They are the Bessel functions, solutions of an equation with variable coefficients that no elementary function solves.

::: figure fig:frob-opening {fig=n4-frob-opening width=1.0}
Three modes of a circular drum, seen from above: the lowest mode $J_0(j_{0,1} r)$ (left), the mode $J_1(j_{1,1} r) \cos\theta$ (middle) and the mode $J_0(j_{0,2} r)$ (right), on the unit disc. The two shades mark where the membrane is above and below its rest position at one instant, and the lines are the nodal lines, where it stays at rest. The inner nodal circle of the right mode has the radius $j_{0,1}/j_{0,2} = 0.4357$.
:::

This chapter solves linear equations of second order by power series. At an ordinary point the coefficients are analytic, and the solutions are power series whose coefficients follow from a recurrence. A proof by majorants shows that the series converge as far as the series of the coefficients. The equations of Legendre, Hermite and Airy are of this kind, and the first two have polynomial solutions for special values of a parameter, with an orthogonality that Chapter 8 places in a general theory.

At a regular singular point the equation is close to an Euler-Cauchy equation, and the solutions are a power $t^r$ times a series, where $r$ is a root of the indicial equation. This is the method of Frobenius. When the two roots differ by an integer, the second solution may need a logarithm. Bessel's equation is the main example: its solutions $J_\nu$ come from the method with the gamma function, and its second solutions $Y_n$ for integer order contain a logarithm. The last section counts the zeros of $J_\nu$ with Sturm's comparison theorem, states the size of $J_\nu$ for large $x$, and finds the tones of the drum.

## Goals

After this chapter you can:

- find the recurrence for the power series solution at an ordinary point, and prove that the series converges where the coefficients do;
- solve the equations of Legendre, Hermite and Airy by series, and derive Rodrigues' formula and the orthogonality of the Legendre polynomials;
- classify singular points as regular or irregular, and find the indicial equation and the exponents;
- prove the theorem of Frobenius, and find the form of the second solution when the exponents differ by an integer;
- derive the series of the Bessel functions, their recurrences and $J_{1/2}$, and compute $J_n$ by the downward recurrence;
- show that $J_\nu$ has infinitely many zeros that interlace with those of $J_{\nu+1}$, and compute the tones of a drum.

## Prerequisites

From N1 you need power series and their radius of convergence, the binomial series and the gamma function, with $\Gamma(s + 1) = s\Gamma(s)$ and $\Gamma(\frac12) = \sqrt{\pi}$. From A2 you need inner products and orthogonal bases. Chapter 3 gave uniqueness (@thm:exu-picard-lindelof), and Chapter 5 gave the Wronskian, reduction of order and the Euler-Cauchy equation (@prop:lvar-reduction, @prop:lvar-euler-cauchy), together with the normal form of @exr:lvar-normal-form.
