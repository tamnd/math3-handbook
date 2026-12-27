---
title: The scalar Riemann-Hilbert problem
---

Find a function $\Phi$ that is holomorphic inside and outside the unit circle, bounded at $\infty$, and satisfies
$$ \Phi^+(t) = \frac{2t - 1}{t + 3} \, \Phi^-(t) \qquad (|t| = 1) , $$
where $\Phi^+$ and $\Phi^-$ are the limits from the inside and from the outside. One solution is $\Phi(z) = \frac{2}{z + 3}$ inside and $\Phi(z) = \frac{2}{2z - 1}$ outside. Another one is $z$ times this function. All solutions are combinations of these two. If we divide by $t$ and write $\frac{2t - 1}{t(t + 3)}$ in the equation, there is only one solution up to a factor. If we divide by $t^2$, only $\Phi = 0$ is left.

Why two, one and none? This chapter finds the answer for each curve and each coefficient $G$ in place of $\frac{2t - 1}{t + 3}$. The number of solutions depends only on how often $G(t)$ goes around 0 when $t$ goes around the curve.

::: figure fig:rhpr-setup {fig=n24-rhpr-setup width=0.72}
The Riemann-Hilbert problem. A holomorphic function lives on each side of the curve $\Gamma$. At each point $t$ of the curve the limits from both sides are connected by the given equation. The inside $D$ is on the left of the curve.
:::

In Chapter 6 the difference $\Phi^+ - \Phi^-$ was given, and the Cauchy integral solved the problem. Now the quotient is given. A logarithm turns the quotient into a difference, but only if $G$ has a continuous logarithm on the curve. The winding number of $G$ says if it has one. If not, a power of $z$ repairs this, and the exponent of the power counts the solutions.

The singular integral equation $a\varphi + bS\varphi = f$ is the same problem in another form, so we can solve it completely. Then we go in four directions. The first is to arcs. The second is a problem of Hilbert, where a combination of the real and the imaginary part is given on the boundary. The third is to systems, and the fourth to coefficients that are close to 1.

## Goals

After this chapter you can:

- find the index of a coefficient by hand and by a program;
- compute the canonical solution, by reading the factors, by a Cauchy integral, or by a fast Fourier transform;
- say how many solutions a problem has, and which conditions the right side must satisfy;
- solve the equation $a\varphi + bS\varphi = f$ on a closed curve in closed form;
- choose a class of solutions at the ends of an arc, and give its index;
- solve Hilbert's boundary value problem in the disc, with the count over the real numbers;
- factor a small matrix function, and explain why its partial indices are not stable;
- solve a problem with a coefficient near the identity by a Neumann series, with a bound for the error.

## Prerequisites

The chapter rests on Chapter 6. You need the class $C^\alpha(\Gamma)$ (@def:plem-hoelder), the jump formulas (@thm:plem-sokhotski-plemelj), Privalov's theorem (@thm:plem-privalov) and the description of boundary values (@thm:plem-boundary-values). You also need gluing along a curve (@lem:plem-glue) and Cauchy integrals over an arc (@prop:plem-ends).

From N5 you need Liouville's theorem for polynomials (@prop:cif-polynomial-growth), removable singularities (@thm:laur-riemann-removable), the argument principle (@thm:argp-argument-principle) and the uniqueness of a harmonic function with given boundary values (@cor:harm-uniqueness). From N2 you need the winding number (@def:winding-number). From N3 you need the Neumann series (@prop:cmap-neumann), from N7 Fredholm operators (@def:fred-operator, @def:fred-index), and from N8 Fourier series in $L^2$ (@thm:ltwo-riesz-fischer).

Dimensions are over the complex numbers, except in @sec:rhpr-hilbert, where they are over the real numbers.
