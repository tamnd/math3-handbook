---
title: Newton and quasi-Newton methods
---

Rosenbrock's function @eq:kkt-rosenbrock [@rosenbrock1960] has its minimum at the bottom of a long curved valley. Gradient descent with backtracking starts at $(-1.2, 1)$ and needs $19435$ steps to bring the norm of the gradient below $10^{-8}$. Newton's method with the same line search needs $21$ steps, and the BFGS method of this chapter needs $33$ (`TestRosenbrock`).

The reason is the information that each step uses. Gradient descent sees only the slope, so it cannot tell a steep wall from the floor of the valley. Newton's method also uses the second derivatives: it fits a quadratic to $f$ at the current point and jumps to the minimizer of that quadratic. Near a minimizer this doubles the number of correct digits at each step. Quasi-Newton methods get most of this gain without second derivatives: they learn the curvature from the change of the gradient between two steps. @fig:qnwt-opening compares the two paths.

::: figure fig:qnwt-opening {fig=c4-qnwt-opening width=1}
Damped Newton and gradient descent on Rosenbrock's function from $x_0 = (-1.2, 1)$. (a) The level curves $f = 0.5, 2, 8, 32, 128$ and the two paths. Newton's method follows the valley around its bend and reaches $x^* = (1, 1)$ in $21$ steps. Gradient descent zigzags near $(-1, 1)$ for $30$ steps, jumps across the valley at step $31$, and then crawls along the floor toward $(1, 1)$. (b) The norm $\lVert \nabla f(x_k) \rVert$ against $k$, both on logarithmic scales. Newton's method falls below $10^{-8}$ at $k = 21$. Gradient descent falls below $10^{-2}$ at $k = 2435$ and below $10^{-8}$ at $k = 19435$.
:::

The price is the cost of a step. A Newton step needs the Hessian matrix and the solution of a linear system, about $n^3/3$ operations for $n$ variables. Far from the minimizer the step can also go the wrong way. The chapter makes the method safe, then makes it cheap.

@sec:qnwt-newton derives the Newton step from the quadratic model and proves that the method converges quadratically near a minimizer. @sec:qnwt-damped adds a line search, defines the Newton decrement, and proves the two phases of the damped method. @sec:qnwt-modified repairs a Hessian that is not positive definite, and replaces the line search by a trust region. @sec:qnwt-bfgs builds the BFGS method from the secant equation and the Wolfe conditions. @sec:qnwt-lbfgs keeps only a few pairs of vectors, so that the method works with millions of variables. @sec:qnwt-gauss-newton treats least squares problems with the Gauss-Newton and Levenberg-Marquardt methods. @sec:qnwt-link-c1 relates these methods to Newton's method for systems of equations in C1.

The programs are in `examples/C4/newton/` and reuse `examples/C4/gradient/` from Chapter 6. Each figure is drawn by a program in `figs/C4/` that checks its numbers.

## Goals

After this chapter you can:

- derive the Newton step from the quadratic model, compute it by a Cholesky factorization, and say what it costs;
- prove the local quadratic convergence of Newton's method, and show by examples why it can fail far from the minimizer;
- use the Newton decrement as a stopping test, and explain the damped and the pure phase of Newton's method with backtracking;
- modify an indefinite Hessian, and run a trust region method with the dogleg step;
- derive the BFGS update from the secant equation, keep it positive definite with the Wolfe conditions, and compute the step of L-BFGS by the two-loop recursion;
- solve nonlinear least squares problems by the Gauss-Newton and Levenberg-Marquardt methods;
- choose between gradient descent, Newton's method and a quasi-Newton method for a given problem.

## Prerequisites

You need Chapter 2: strongly convex functions (@def:cvxf-strongly-convex), L-smooth functions (@def:cvxf-l-smooth) and their tests by the Hessian (@prop:cvxf-hessian-bounds). You need Chapter 3: the conditions of the second order (@prop:kkt-second-order-unconstrained) and Rosenbrock's function @eq:kkt-rosenbrock. You need Chapter 6: descent directions (@def:gdes-descent-direction) and the backtracking line search (@alg:gdes-backtracking). From N1 you need [[newton-method|Newton's method]] for one equation (@alg:newton), and from N2 its form for systems (@alg:newton-rn). From A1 you need [[positive-definite|positive definite]] matrices, the [[cholesky-factorization|Cholesky factorization]] (@def:cholesky-factorization) and the normal equations of least squares (@thm:normal-equations).
