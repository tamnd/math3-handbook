---
title: Proximal methods
---

Let $f(x) = \frac12 (x - c)^{\mathsf T} Q (x - c)$ with $Q$ the $2 \times 2$ matrix with the rows $(1, \frac12)$ and $(\frac12, 1)$, and $c = (2, \frac12)$. Minimize $f$ over the ball $\lVert x \rVert_2 \le 1$, and the minimizer is $(0.8858, 0.4640)$, with both entries nonzero. Minimize $f$ over the ball $\lVert x \rVert_1 \le 1$, and the minimizer is the corner $(1, 0)$: the second entry is exactly zero. The 1-norm has corners, and minimizers of problems with a 1-norm like to sit on them. @fig:prox-opening shows the two problems.

::: figure fig:prox-opening {fig=c4-prox-opening width=1}
The level curves of $f(x) = \frac12 (x - c)^{\mathsf T} Q (x - c)$ around $c = (2, \frac12)$, at $f^*$, $f^*/2$ and $f^*/5$, where $f^*$ is the minimum over the ball. (a) The ball $\lvert x_1 \rvert + \lvert x_2 \rvert \le 1$. The smallest level curve that meets it touches the corner $x^* = (1, 0)$, with $f^* = 7/8$. There $-\nabla f(x^*) = (\frac54, 1)$ lies in the normal cone of the ball. (b) The ball $x_1^2 + x_2^2 \le 1$. The level curve touches it at $x^* = (0.8858, 0.4640)$, with $f^* = 0.6414$, where the boundary is smooth.
:::

A sparse answer, with many entries equal to zero, is often what we want. The price is a function without a gradient at the points we care about, while gradient descent of Chapter 6 needs a gradient.

This chapter takes a gradient step on the smooth part and treats the nonsmooth part exactly, by a small minimization at each step: the proximal operator. For the 1-norm it is soft thresholding, and the methods built on it are as fast as those of Chapters 6 and 7.

@sec:prox-subgradient gives the slow subgradient method. @sec:prox-operator and @sec:prox-moreau define the proximal operator and the Moreau envelope. @sec:prox-gradient and @sec:prox-fista give the proximal gradient method and FISTA, with the rates $O(1/k)$ and $O(1/k^2)$. @sec:prox-admm gives ADMM, and @sec:prox-link-p2 compares the lasso with ridge regression of P2.

The programs are in `examples/C4/proximal/`. Each figure is drawn by a program in `figs/C4/` that checks its numbers.

## Goals

After this chapter you can:

- run the subgradient method, and prove its rate $RG/\sqrt{k}$ with the right choice of steps;
- compute the proximal operator of an indicator function, of the 1-norm and of a quadratic, and test a candidate by the subgradient condition;
- prove that a proximal operator is firmly nonexpansive, and compute the Moreau envelope of a function;
- solve the lasso by the proximal gradient method and by FISTA, choose the step by backtracking, and follow the lasso path;
- split a problem for ADMM, write its scaled form, and stop it by the primal and dual residuals;
- choose between these methods for a problem with a smooth part and a nonsmooth part.

## Prerequisites

You need Chapter 1: the projection onto a closed convex set (@thm:cvxs-projection) and its nonexpansiveness (@prop:cvxs-nonexpansive). You need Chapter 2: the indicator function (@def:cvxf-indicator), L-smooth and strongly convex functions (@def:cvxf-l-smooth, @def:cvxf-strongly-convex) with the descent lemma (@thm:cvxf-descent-lemma), subgradients (@def:cvxf-subgradient) with their rules (@prop:cvxf-subdifferential-rules), and the conjugate (@def:cvxf-conjugate). You need Chapter 4: the dual of the lasso (@eq:ldual-lasso-dual) and Fenchel duality (@thm:ldual-fenchel). You need Chapter 6: the projected gradient method (@def:gdes-projected-gradient) and its rate (@thm:gdes-projected-rate). You need Chapter 7: Nesterov's method (@def:nest-accelerated) and its energy (@prop:nest-lyapunov). Chapter 9 gives the augmented Lagrangian and the method of multipliers, which @sec:prox-admm uses; the section recalls what it needs. From A1 you need the [[cholesky-factorization|Cholesky factorization]].
