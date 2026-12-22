---
title: First-order nonlinear equations and the Hamilton-Jacobi equation
---

A field of dry grass has the shape of an ellipse with the half axes $2$ and $1$. A fire starts along the whole edge at the same moment. There is no wind, and the front moves inward with the speed $1$ in the direction of its normal. When does the fire reach the point $x$? Let $u(x)$ be this time. Then $u = 0$ on the edge, and the front at the time $t$ is the level set $u = t$. Where $u$ is smooth, it grows at the rate $1$ along the normal of the front, so $|\nabla u| = 1$. @fig:phj-opening shows the fronts.

::: figure fig:phj-opening {fig=n9-phj-opening width=0.85}
Fronts that start from the ellipse $\frac{x^2}{4} + y^2 = 1$ and move with the speed $1$. The fronts at the times $\frac14, \frac12, \frac34$ inside and at the time $\frac12$ outside are thin lines. Outside they stay smooth. Inside, a front has two corners after the time $\frac12$. The corners run along the thick segment from $(-\frac32, 0)$ to $(\frac32, 0)$, and the last point that burns is the center, at the time $1$.
:::

The equation $|\nabla u| = 1$ is of the first order, but it is not linear in the derivatives. Chapter 2 solved quasilinear equations by curves that carry the value of $u$. Here the curves must carry the slope $\nabla u$ too, because the slope tells them where to go. With this change the method works near smooth data.

Then the corners come. The same happens for the equation $u_t + H(\nabla u) = 0$, which describes moving fronts, rays of light and the motion of mechanical systems. Smooth data can lead to corners in a finite time. If corners are allowed, many functions satisfy the equation at almost every point, and only one of them is the time of arrival of the fire. Which one? For convex $H$ a formula with a minimum gives it: the fire takes the shortest path. The central theorems of the chapter prove that this formula solves the equation at almost every point, and that a one-sided bound on its second differences makes it unique.

## Goals

After this chapter you can:

- write the characteristic system of $F(\nabla u, u, x) = 0$ with its $2n + 1$ equations, and solve a problem with it;
- decide whether data on a surface determine a smooth solution near a point;
- build new solutions as envelopes of known ones;
- compute the distance to a smooth curve and the points where its normals first meet;
- find the time at which the smooth solution of $u_t + H(\nabla u) = 0$ ends;
- compute $L$ from $H$, and use the Hopf-Lax formula to solve the Cauchy problem for all times;
- explain why "almost every point" is not enough for uniqueness, and prove uniqueness for semiconcave solutions;
- compute the solution on a grid in linear time, and a distance function by sweeps.

## Prerequisites

From Chapter 2 you need the characteristic system and the local existence theorem (@def:pfo-characteristic-system, @thm:pfo-local) and the time of breaking (@thm:pfo-breaking). From N4 you need the smooth dependence of solutions on the initial value (@cor:dep-ck). From N2 you need the implicit and the inverse function theorem (@thm:implicit-function, @thm:inverse-function) and convex functions of several variables (@def:convex-function-rn, @prop:ext-convex-tangent).

@sec:phj-hopf-lax and @sec:phj-uniqueness use the Lebesgue integral: Fubini's theorem, dominated convergence, and the fact that a Lipschitz function on an interval is differentiable almost everywhere and is the integral of its derivative (@thm:ldiff-ftc). They also use [[mollifier|mollifiers]].

As before, points of $\mathbb{R}^n$ are in plain italic, functions are real, and $\nabla u$ is the gradient in the space variables only. $D_pF$ is the gradient of $F$ in the variable $p$, and $DH$ is the gradient of $H$. A function on $\mathbb{R}^n \times [0, T)$ is of class $C^1$ or $C^2$ if its derivatives up to that order exist and are continuous, one-sided in $t$ at $t = 0$. A function $f$ is Lipschitz with the constant $K$ if $|f(x) - f(y)| \le K|x - y|$ for all $x, y$ (@def:mcont-lipschitz).
