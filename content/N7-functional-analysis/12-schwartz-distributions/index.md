---
title: "Locally convex spaces and distributions"
---

The function $f(x) = \frac12 |x|$ has a corner at $0$. Its derivative is $-\frac12$ to the left of $0$ and $\frac12$ to the right, and its second derivative is $0$ at each point $x \ne 0$. Smooth the corner, for example by $f_\varepsilon(x) = \frac12 \sqrt{x^2 + \varepsilon^2}$. Then $f_\varepsilon''$ is a narrow bump near $0$, and its integral is $f_\varepsilon'(\infty) - f_\varepsilon'(-\infty) = 1$ for each $\varepsilon$. @fig:lcvx-opening shows the three functions.

::: figure fig:lcvx-opening {fig=n7-lcvx-opening width=0.95}
Left: $f(x) = \frac12 |x|$ and its smoothed version $f_\varepsilon$ for $\varepsilon = 0.3$. Middle: the derivatives, a step from $-\frac12$ to $\frac12$ and a smooth ramp. Right: $f_\varepsilon''$ for $\varepsilon = 0.3$ and $0.1$. Each bump has the area $1$, and it grows narrower and taller as $\varepsilon$ decreases.
:::

As $\varepsilon \to 0$ the bumps have no limit as functions. Their effect on a smooth function $\varphi$ has a limit: $\int f_\varepsilon'' \varphi \, dx \to \varphi(0)$. So the second derivative of $f$ should be the map $\varphi \mapsto \varphi(0)$. A distribution is a continuous linear functional on smooth test functions, and each distribution has derivatives of all orders.

The space of test functions has no norm that gives its convergence. So the chapter first studies spaces whose topology comes from a family of seminorms.

## Goals

After this chapter you can:

- decide whether a linear map between locally convex spaces is continuous, by an inequality of seminorms;
- show that a space with a countable family of seminorms is metric, and recognize Fréchet spaces;
- build test functions and mollifiers, and approximate functions by smooth functions with compact support;
- differentiate a distribution, compute derivatives of functions with jumps and corners, and find limits of distributions;
- compute the fundamental solution of the Laplacian in the plane and in space, and solve $\Delta u = f$;
- say why the space of test functions has no norm that gives its convergence.

## Prerequisites

From this book you need Chapters 1 to 5, above all the Hahn-Banach theorem with separation (@thm:hahn-complex, @lem:hahn-point-open) and the open mapping theorem (@thm:omap-open-mapping). One example uses the weak and the weak-star topology of Chapter 7 (@def:wtop-weak, @def:wtop-weak-star), and one exercise uses the dual of $L^1$ of Chapter 6 (@thm:refl-l1-dual). From N6 you need dominated convergence (@thm:mct-dominated, @thm:mct-parameter-derivative), mollifiers (@prop:lsp-mollify) and Radon measures (@def:rmk-radon). From N2 you need multi-indices with Taylor's formula (@thm:taylor-higher-order-rn), and the theorems of Green and Gauss (@thm:green-general, @thm:gauss-general). From N3 you need the Baire category theorem (@thm:baire-category), and from G1 the topology of compact convergence (@def:fsp-compact-convergence). Section 12.8 uses N5.

The scalars are complex. $\Omega$ is a nonempty open subset of $\mathbb{R}^n$, and $|x|$ is the Euclidean norm. For a multi-index $\alpha = (\alpha_1, \dots, \alpha_n)$, $|\alpha| = \alpha_1 + \dots + \alpha_n$, $\partial^\alpha = \partial_1^{\alpha_1} \cdots \partial_n^{\alpha_n}$, $x^\alpha = x_1^{\alpha_1} \cdots x_n^{\alpha_n}$ and $\alpha! = \alpha_1! \cdots \alpha_n!$, as in N2. A distribution is written $u$, a test function $\varphi$, $\chi$ or $\theta$, a differential operator $L$, and a fundamental solution $E$.
