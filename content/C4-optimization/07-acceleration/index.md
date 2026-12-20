---
title: Nesterov acceleration
---

Chapter 6 ended with a slow method. On the valley @eq:gdes-valley with $\kappa = 100$, that is $f(x, y) = \frac12 (x^2 + 100 y^2)$, gradient descent with the step $1/L$ needs $653$ steps from $(1, 1)$ to bring $f$ below $10^{-6}$. Each decimal digit of accuracy costs about $\kappa$ steps (@cor:gdes-iteration-count).

In 1964 B. T. Polyak proposed to give the iterates a memory [@polyak1964]. A rolling ball keeps its speed, and the slope only changes that speed. In the same way the new step can repeat part of the last step, $x_{k+1} - x_k \approx \beta (x_k - x_{k-1})$, and add a gradient step to it. In 1983 Yu. Nesterov found a variant of this idea that works for every smooth convex function [@nesterov1983]. His method needs about $\sqrt{\kappa}$ steps per digit instead of $\kappa$, as @fig:nest-opening shows.

::: figure fig:nest-opening {fig=c4-nest-opening width=0.8}
Three methods on the valley $\frac12 (x^2 + 100 y^2)$ from $(1, 1)$, all with gradient steps of size $1/L = 1/100$. A step of this size removes $y$ at once, so the figure plots the first coordinate $x_k$, the position along the floor of the valley, against $k$. Gradient descent crawls: $x_{100} = 0.99^{100} = 0.366$. Nesterov's method with the constant momentum $\frac{9}{11}$ of @sec:nest-strong falls fast and smoothly. Nesterov's method with the momentum $(t_k - 1)/t_{k+1}$ of @sec:nest-method overshoots the minimum, down to $-0.107$ at $k = 49$, and then settles. The three methods bring $f$ below $10^{-6}$ after $653$, $84$ and $100$ steps (`TestCounts`).
:::

Two questions follow. First, how fast can any method be that sees only gradients? We prove that no such method can beat the order $1/k^2$ on convex $L$-smooth functions, and we construct the function that shows it. Second, which method reaches this order? Nesterov's method does, up to a constant factor.

@sec:nest-heavy-ball studies the heavy ball method of Polyak. On a quadratic its rate is $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$, but on other functions it can fail to converge. @sec:nest-lower-bounds defines the methods that see only gradients and proves the lower bounds with Nesterov's worst function. @sec:nest-method gives Nesterov's method and its rate. @sec:nest-strong treats strongly convex functions with a constant momentum. @sec:nest-restart restarts the method when $f$ rises, discusses the effect of errors in the gradient, and relates the method to a differential equation. @sec:nest-link-c1 explains the rate $\sqrt{\kappa}$ by the Chebyshev polynomials of C1, and compares the methods with conjugate gradients.

The programs are in `examples/C4/accel/` and reuse `examples/C4/gradient/` from Chapter 6. Each figure is drawn by a program in `figs/C4/` that checks its numbers.

## Goals

After this chapter you can:

- write the heavy ball method and Nesterov's method, and say what each step costs;
- find the rate of the heavy ball on a quadratic from the eigenvalues of a $2 \times 2$ matrix, and choose its parameters;
- state the model of a method that sees only gradients, and prove the lower bound $3L \lVert x_0 - x^* \rVert^2 / (32 (k + 1)^2)$ with Nesterov's worst function;
- prove the rate $2L \lVert x_0 - x^* \rVert^2 / (k + 1)^2$ of Nesterov's method with a function that decreases along the iterates;
- prove the rate $(1 - 1/\sqrt{\kappa})^k$ for strongly convex functions, and count the steps for a tolerance;
- restart the method when $f$ rises, and explain why acceleration is sensitive to errors in the gradient;
- relate momentum to the Chebyshev polynomials and to conjugate gradients.

## Prerequisites

You need Chapter 2: $L$-smooth functions (@def:cvxf-l-smooth), strongly convex functions (@def:cvxf-strongly-convex), the condition of the first order (@thm:cvxf-first-order) and the descent lemma (@thm:cvxf-descent-lemma) with its consequence @eq:cvxf-sufficient-decrease. You need Chapter 6: gradient descent with a fixed step, its rate $L \lVert x_0 - x^* \rVert^2 / (2k)$ for convex functions (@thm:gdes-convex-rate) and its linear rate under strong convexity (@thm:gdes-strong-rate). From A2 you need the [[spectral-radius|spectral radius]] and Gelfand's formula (@thm:man-gelfand), and the [[krylov-subspace|Krylov subspaces]] (@def:nla-krylov-subspace). The Link section uses the [[chebyshev-polynomial|Chebyshev polynomials]] of N3 and the bound @thm:itm-cg-chebyshev of C1.
