---
title: The Bergman kernel and CR geometry
---

Take all holomorphic functions $f$ on a domain $\Omega$ with $\int_\Omega \lvert f \rvert^2 \, d\lambda \le 1$, and fix a point $a \in \Omega$. How large can $\lvert f(a) \rvert$ be? On the unit disc and for real $a$, the best function is
$$ f_a(z) = \frac{1 - a^2}{\sqrt\pi \, (1 - a z)^2} , \qquad f_a(a) = \frac{1}{\sqrt\pi \, (1 - a^2)} . $$ {#eq:berg-disc-best}
@fig:berg-extremal shows two of these functions. No function with integral at most 1 can go above the dashed curve, and each $f_a$ touches it at the point $a$.

::: figure fig:berg-extremal {fig=n15-berg-extremal width=0.75}
The unit disc, on the real axis: the best function for $a = 0$, the best function for $a = \frac12$, and the largest possible value at each point $x$ (dashed).
:::

The square of the largest value is the *Bergman kernel* $K_\Omega(a, a)$. A biholomorphic map changes it by one factor, the square of the absolute value of its Jacobian determinant. So the kernel carries the geometry of $\Omega$: it gives a metric that all automorphisms keep, and it grows at the boundary at a rate that the Levi form fixes.

The second half of the chapter is about the boundary itself. A real hypersurface in $\mathbb{C}^n$ keeps a part of the Cauchy-Riemann equations. Their solutions are the CR functions, and under suitable hypotheses they are the boundary values of holomorphic functions. One of these equations, with a smooth right side, has no solution at all.

## Goals

After this chapter you can:

- explain why the space of square integrable holomorphic functions has a reproducing kernel, and compute the kernel from an orthogonal basis;
- use the transformation rule to show that two domains are not biholomorphic;
- define the Bergman metric and prove that it is invariant and, on suitable domains, complete;
- find the growth of the kernel at a strongly pseudoconvex boundary point;
- write down the tangential Cauchy-Riemann equations of a hypersurface and test whether a function is a CR function;
- extend CR functions from a whole boundary, and from a piece with a positive Levi form;
- prove that Lewy's equation has no solution for some smooth right sides.

## Prerequisites

From Chapter 1 we use:

- mean values and estimates: @eq:hsev-mean, @eq:hsev-l2-mean, @eq:hsev-l2-bound, @prop:hsev-estimates;
- limits and uniqueness: @thm:hsev-weierstrass, @thm:hsev-montel, @thm:hsev-identity, @thm:hsev-maximum, @prop:hsev-osgood;
- maps: @prop:hsev-jacobian, @thm:hsev-inverse, @prop:hsev-automorphisms, @thm:hsev-cartan, @thm:hsev-poincare.

From Chapter 2 we use @thm:hart-laurent, @prop:hart-transform, @eq:hart-pompeiu-compact and @thm:hart-compact. From Chapter 4 we use:

- the Levi form, @prop:plsh-levi-form, with @eq:plsh-levi-map, @lem:plsh-change and the example @eq:plsh-ball;
- @prop:plsh-calculus, strongly pseudoconvex points, @def:plsh-strong, with @lem:plsh-strong and @eq:plsh-second-order.

Chapter 5 gives smooth solutions of the $\bar\partial$-equation with a bound, @thm:dbar-smooth, and further @lem:dbar-vanish and @def:dbar-minimal.

From N7 we use Hilbert spaces: @thm:hilb-riesz-frechet, @thm:hilb-parseval, @thm:hilb-decomposition. From N6 we use @thm:lsp-riesz-fischer, @thm:mct-fatou, @thm:fub-fubini and @thm:cvar-change-of-variables. From N5 we use @prop:cint-green, @thm:harm-schwarz-reflection, @prop:gz-beta-gamma and @thm:rmt-riemann-mapping. G4 gives smooth cut-off functions, @prop:pou-cutoff.

As before, $\Delta$ is the unit disc, $B_n$ is the unit ball in $\mathbb{C}^n$, $\langle z, w \rangle = \sum z_j \bar w_j$, and $\lambda$ is the Lebesgue measure. The inner product $(g, f)$ of functions is linear in $f$. The programs are in `examples/N15/bergman/`.
