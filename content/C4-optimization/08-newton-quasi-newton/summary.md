---
title: Summary
---

- The Newton step minimizes the quadratic model $f(x_k) + \nabla f(x_k)^{\mathsf T} p + \frac12 p^{\mathsf T} \nabla^2 f(x_k) p$. Newton's method is invariant under affine changes of the variables, so the scaling that slows gradient descent does not affect it. Near a minimizer with a positive definite Hessian that is Lipschitz, the error is squared at each step (@def:qnwt-newton-step, @prop:qnwt-affine-invariance, @thm:qnwt-local-quadratic).
- Far from the minimizer the pure method can go up, move toward a maximum or a saddle point, or diverge. With a positive definite Hessian the Newton step is a descent direction, and backtracking makes the method converge. The Newton decrement $\lambda(x)$ measures the distance to the minimizer in the metric of the Hessian, and $\lambda(x)^2/2$ is the decrease the model predicts. For strongly convex functions with a Lipschitz Hessian, damped Newton has a damped phase with a fixed decrease per step and a pure phase with quadratic convergence. It needs about a constant plus $\log_2 \log_2 (1/\varepsilon)$ steps in total (@prop:qnwt-descent, @def:qnwt-decrement, @alg:qnwt-damped-newton, @thm:qnwt-damped).
- An indefinite Hessian can be shifted by a multiple of the identity or modified in its eigenvalues. A trust region method minimizes the model in a ball and changes the radius by the ratio of the actual to the predicted decrease. The Cauchy point gives a guaranteed decrease of the model, and the dogleg improves on it (@def:qnwt-trust-region, @prop:qnwt-cauchy-point, @alg:qnwt-trust-region).
- A quasi-Newton method replaces the Hessian by a matrix $B_k$ that satisfies the secant equation $B_{k+1} s_k = y_k$. The BFGS update changes $B_k$ by a matrix of rank two, its inverse form costs $O(n^2)$ per step, and it keeps positive definiteness when $s_k^{\mathsf T} y_k > 0$. The Wolfe conditions guarantee this, and steps that satisfy them exist. Near a minimizer with a positive definite, Lipschitz Hessian, BFGS converges superlinearly; the proof checks the condition of Dennis and Moré (@def:qnwt-secant-equation, @def:qnwt-bfgs, @prop:qnwt-bfgs-inverse, @prop:qnwt-bfgs-positive, @def:qnwt-wolfe, @thm:qnwt-wolfe-exists, @prop:qnwt-dennis-more, @thm:qnwt-bfgs-superlinear).
- L-BFGS keeps the last $m$ pairs $(s_i, y_i)$ and applies the inverse matrix to a vector by the two-loop recursion in $O(mn)$ operations. It needs only values and gradients, and it is the usual method for smooth problems of medium and large size (@def:qnwt-lbfgs, @prop:qnwt-two-loop, @alg:qnwt-lbfgs).
- For $f = \frac12 \lVert r(x) \rVert^2$ the Gauss-Newton method drops the second derivatives of $r$ and solves a linear least squares problem with the Jacobian matrix $J(x)$ at each step. It converges fast when the residual at the solution is small, quadratically when it is zero. Levenberg-Marquardt adds $\lambda I$ to $J^{\mathsf T} J$, which is Gauss-Newton with a trust region (@def:qnwt-gauss-newton, @thm:qnwt-gauss-newton, @prop:qnwt-levenberg-marquardt, @alg:qnwt-gauss-newton).
- Newton's method for minimization is Newton's method for the system $\nabla f = 0$, and quasi-Newton methods continue the secant method. A Newton step by Cholesky costs about $n^3/3$ operations, a BFGS step $O(n^2)$ and an L-BFGS step $O(mn)$. Inexact Newton solves the Newton system approximately by conjugate gradients.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $m_k$ | the quadratic model $m_k(p)$ of $f$ around the point $x_k$ | @sec:qnwt-newton |
| $\lambda(x)$ | the Newton decrement of $f$ at $x$, the square root of $\nabla f(x)^{\mathsf T} \nabla^2 f(x)^{-1} \nabla f(x)$ | @sec:qnwt-damped |
| $\Delta_k$ | the radius of the trust region at step $k$ | @sec:qnwt-modified |
| $\rho_k$ | the ratio of the actual decrease of $f$ to the decrease predicted by the model at step $k$ | @sec:qnwt-modified |
| $B_k$ | the quasi-Newton approximation to the Hessian matrix at step $k$ | @sec:qnwt-bfgs |
| $H_k$ | the quasi-Newton approximation to the inverse of the Hessian matrix at step $k$ | @sec:qnwt-bfgs |
| $s_k$ | the step $s_k = x_{k+1} - x_k$ of a quasi-Newton method | @sec:qnwt-bfgs |
| $y_k$ | the change $y_k = \nabla f(x_{k+1}) - \nabla f(x_k)$ of the gradient over the step $s_k$ | @sec:qnwt-bfgs |
| $J(x)$ | the Jacobian matrix of the residual map $r$ at $x$ in a least squares problem | @sec:qnwt-gauss-newton |
