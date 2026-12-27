---
title: The Bergman kernel and CR geometry
---

Take all holomorphic functions $f$ on a domain $\Omega$ with $\int_\Omega \lvert f \rvert^2 \, d\lambda \le 1$, and fix a point $a \in \Omega$. How large can $\lvert f(a) \rvert$ be? On the unit disc and for real $a$, the best function is
$$ f_a(z) = \frac{1 - a^2}{\sqrt\pi \, (1 - a z)^2} , \qquad f_a(a) = \frac{1}{\sqrt\pi \, (1 - a^2)} . $$ {#eq:berg-disc-best}
@fig:berg-extremal shows two of these functions. No function with integral at most 1 can go above the dashed curve, and each $f_a$ touches it at the point $a$.

::: figure fig:berg-extremal {fig=n15-berg-extremal width=0.75}
The unit disc, on the real axis: the best function for $a = 0$, the best function for $a = \frac12$, and the largest possible value at each point $x$ (dashed).
:::

The square of the largest value is the *Bergman kernel* $K_\Omega(a, a)$. A biholomorphic map changes it by one factor, the square of its Jacobian determinant. So the kernel carries the geometry of $\Omega$: it gives a metric that all automorphisms keep, and it grows at the boundary at a rate that the Levi form fixes.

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

PREREQ
