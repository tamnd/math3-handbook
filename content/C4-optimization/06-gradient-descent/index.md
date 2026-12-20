---
title: Gradient descent and its rates
---

In 1847 A. Cauchy wanted to compute the orbits of comets, which led to large systems of equations. He wrote the system as the problem of making a sum of squares equal to zero. Then he proposed to move from a guess in the direction in which the sum falls fastest, the negative gradient [@cauchy1847]. This is gradient descent. Each step is cheap, and the question of this chapter is how many steps it needs.

A small example shows the difficulty. Take the valley
$$ f(x, y) = \frac12 \left( x^2 + \kappa y^2 \right) , \qquad \kappa \ge 1 , $$ {#eq:gdes-valley}
with the minimum $0$ at the origin. For $\kappa = 10$ its level curves are ellipses about three times as wide as high. Start at $(10, 1)$ and at each step go along the negative gradient $-(x, 10 y)$ to the lowest point on that line. The first step has the step size $\frac2{11}$ and ends at $\frac9{11}(10, -1)$. Every later step does the same, so the points are $(\frac9{11})^k (10, (-1)^k)$ and the value falls by the factor $\frac{81}{121}$ per step. @fig:gdes-opening shows the zigzag. The method needs $28$ steps to bring $f$ below $10^{-3}$, although one step along the right line would reach the minimum.

::: figure fig:gdes-opening {fig=c4-gdes-opening width=1}
Gradient descent with exact line search on the valley @eq:gdes-valley with $\kappa = 10$, from $x_0 = (10, 1)$, drawn with true proportions. The iterates are $x_k = (\frac9{11})^k (10, (-1)^k)$, and each one lies on the next smaller level curve. Each step is orthogonal to the step before it. The value $f(x_k) = 55 (\frac{81}{121})^k$ first drops below $10^{-3}$ at $k = 28$.
:::

The gradient points across the valley, not along it. The ratio $\kappa$ of the largest to the smallest curvature controls the speed, and it appears in every rate of this chapter. For a convex function whose gradient is Lipschitz the error falls like $1/k$. If the function is also strongly convex the error falls by a fixed factor near $1 - 1/\kappa$ per step. The chapter proves these rates with the inequalities of Chapter 2, and shows that the choice of the step size does not change them by more than a constant factor.

@sec:gdes-descent defines descent directions and step sizes, and proves the decrease of one step. @sec:gdes-convex proves the rate $1/k$ for convex functions and a rate for the gradient of nonconvex functions. @sec:gdes-strong proves the linear rate under strong convexity and finds the best fixed step. @sec:gdes-least-squares applies the method to least squares, where it is the Landweber iteration and where stopping early regularizes the solution. @sec:gdes-line-search chooses the step by exact line search and by backtracking with the Armijo condition. @sec:gdes-projected treats constraints with the projected gradient method and the Frank-Wolfe method. @sec:gdes-practice discusses stopping rules, scaling, rounding errors and coordinate descent. @sec:gdes-link-c1 relates gradient descent to the steepest descent method and the conjugate gradient method of C1 and C3.

The programs are in `examples/C4/gradient/`. Each figure is drawn by a program in `figs/C4/` that checks its numbers.

## Goals

After this chapter you can:

- write gradient descent with a fixed step, with exact line search and with backtracking, and say what each step costs;
- prove the decrease of one step from the descent lemma, and give the range of fixed steps that make the value fall;
- prove the rate $L \lVert x_0 - x^* \rVert^2 / (2k)$ for convex $L$-smooth functions and the linear rate $(1 - \mu/L)^k$ under strong convexity;
- find the best fixed step $2/(\mu + L)$ and estimate the number of steps from the condition number;
- explain semiconvergence of gradient descent on an ill-conditioned least squares problem, and use early stopping;
- state the Armijo condition and prove that backtracking keeps the rates;
- run the projected gradient method and the Frank-Wolfe method on simple sets, and state their rates;
- choose a stopping rule, and bound the effect of rounding errors on a contraction;
- relate gradient descent to Richardson iteration, steepest descent and conjugate gradients.

## Prerequisites

You need Chapter 2: $L$-smooth functions (@def:cvxf-l-smooth), strongly convex functions (@def:cvxf-strongly-convex), the condition of the first order (@thm:cvxf-first-order) and the descent lemma (@thm:cvxf-descent-lemma) with its consequences @eq:cvxf-sufficient-decrease and @eq:cvxf-pl. You need the projection onto a closed convex set from Chapter 1 (@thm:cvxs-projection) and the variational inequality of Chapter 3 (@thm:kkt-variational). From N2 you need gradient descent (@alg:gradient-descent), and from N3 the contraction mapping theorem (@thm:cmap-banach). From C1 you need the singular value decomposition (@thm:svd) and the steepest descent method (@thm:itm-descent-rate).
