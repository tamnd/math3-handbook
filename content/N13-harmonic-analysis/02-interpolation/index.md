---
title: "Interpolation: the theorems of Riesz-Thorin and Marcinkiewicz"
---

The Fourier transform has two bounds that need no work. For $f \in L^1(\mathbb{R}^n)$ the integral gives $\lVert \hat f \rVert_\infty \le \lVert f \rVert_1$. For $f \in L^2(\mathbb{R}^n)$, Plancherel's theorem gives $\lVert \hat f \rVert_2 = \lVert f \rVert_2$. What does the transform do on $L^{4/3}(\mathbb{R}^n)$, which lies between these two spaces?

Take the block $f = 1_{[-1/2, 1/2]}$ on the line. It has $\lVert f \rVert_{4/3} = 1$. Its transform is $\frac{\sin \pi\xi}{\pi\xi}$, and $\int \big( \frac{\sin \pi\xi}{\pi\xi} \big)^4 d\xi = \frac23$, so $\lVert \hat f \rVert_4 = (\frac23)^{1/4} = 0.9036$. This is below $\lVert f \rVert_{4/3}$. The Hausdorff-Young inequality of N8 (@thm:plch-hausdorff-young) says that $\lVert \hat f \rVert_4 \le \lVert f \rVert_{4/3}$ for every $f$. N8 used it without a proof. This chapter proves it from the two bounds, and @fig:hip-opening shows how: a bound is a point of a square, and two known points give the segment between them.

::: figure fig:hip-opening {fig=n13-hip-opening width=0.62}
A bound $\lVert \hat f \rVert_q \le C \lVert f \rVert_p$ is drawn as the point $(\frac1p, \frac1q)$. Two points are known: $L^1 \to L^\infty$ at $(1, 0)$ and $L^2 \to L^2$ at $(\frac12, \frac12)$. The theorem of Riesz and Thorin gives all points of the segment. Its midpoint $(\frac34, \frac14)$ is $L^{4/3} \to L^4$.
:::

The method works for each linear operator with two such bounds, and in a second form also for operators such as the maximal function, which are not linear. A proof in this book often has this shape: a bound on $L^2$, a weak bound on $L^1$, and the theorem of Marcinkiewicz for all exponents between them.

## Goals

After this chapter you can:

- draw the type diagram of an operator, and read from it which bounds follow from two others;
- prove the three lines theorem, and say which growth it allows;
- prove the theorem of Riesz and Thorin, and deduce the inequalities of Hausdorff and Young;
- bound an operator from its kernel by the Schur test, and find the exact norm for the kernel $\frac{1}{x + y}$;
- prove the theorem of Marcinkiewicz for sublinear operators with weak bounds, and say how its constant grows at the end points;
- work with the decreasing rearrangement and with Lorentz spaces, and interpolate a linear operator that is known only on indicator functions;
- prove the inequality of Hardy, Littlewood and Sobolev from the maximal function;
- interpolate a family of operators that depends on a complex number;
- compute the norm of a matrix from $\ell^p$ to $\ell^q$.

## Prerequisites

From Chapter 1 you need the distribution function $d_f$ (@def:hmx-distribution) and weak $L^p$ (@def:hmx-weak-lp). From N6 you need Hölder's inequality (@thm:lsp-holder), the density of simple functions (@thm:lsp-dense), the layer-cake formula (@prop:fub-layer-cake) and Tonelli's theorem (@thm:fub-tonelli). You also need polar coordinates (@prop:cvar-power-integrable) and the bound of the maximal function (@prop:ldiff-maximal-lp). From N5 you need the maximum modulus principle (@cor:cif-maximum-boundary) and the integral of @prop:res-keyhole. From N8 you need Plancherel's theorem (@thm:plch-plancherel).

All functions have complex values unless the text says real. A simple function takes finitely many values. $S(\mu)$ is the space of the simple functions that vanish outside a set of finite measure $\mu$. The number $p'$ is the conjugate exponent of $p$, with $1' = \infty$ and $\infty' = 1$, and $\frac{1}{\infty} = 0$.
