---
title: Summary
---

- Gradient descent moves along a descent direction, the negative gradient, by a step size that is fixed, exact or found by a line search. For an $L$-smooth function a fixed step $t$ lowers $f$ by at least $t(1 - Lt/2) \lVert \nabla f \rVert^2$, so every step in $(0, 2/L)$ makes $f$ fall, and $t = 1/L$ gives the best bound (@def:gdes-descent-direction, @def:gdes-step-size, @prop:gdes-one-step, @alg:gdes-fixed).
- For a convex $L$-smooth function with the step $1/L$ the iterates do not move away from the minimizers, and $f(x_k) - f^* \le L \lVert x_0 - x^* \rVert^2 / (2k)$, a sublinear rate. The proof adds a one-step inequality over the steps, and the sum telescopes. Without convexity the smallest squared gradient falls like $1/k$ (@prop:gdes-monotone-distance, @thm:gdes-convex-rate, @thm:gdes-nonconvex-rate).
- Under strong convexity the gap falls by the factor $1 - \mu/L$ per step. The step is a contraction, the best fixed step $2/(\mu + L)$ gives the factor $(\kappa - 1)/(\kappa + 1)$ for the distance, and about $\kappa \log(1/\varepsilon)$ steps reach the tolerance $\varepsilon$ (@thm:gdes-strong-rate, @prop:gdes-contraction, @prop:gdes-optimal-step, @cor:gdes-iteration-count).
- For least squares $L = \sigma_{\max}^2$ and $\mu = \sigma_{\min}^2$, so the condition number of the problem is the square of that of the matrix. Gradient descent is the Landweber iteration, and on an ill-conditioned problem with noisy data stopping early gives a better answer than the exact solution (@prop:gdes-least-squares-constants).
- Exact line search on a quadratic lowers the gap by the factor $((\kappa - 1)/(\kappa + 1))^2$. Backtracking with the Armijo condition finds a step of at least $\min(t_0, \beta/L)$ and keeps the rates with $L$ replaced by $L/\beta$, without knowing $L$ (@prop:gdes-exact-line-search, @def:gdes-armijo, @alg:gdes-backtracking, @prop:gdes-armijo-step-bound, @thm:gdes-backtracking).
- On a closed convex set the projected gradient method projects each step back onto the set. The gradient mapping takes the place of the gradient, and the rates of the unconstrained method hold. The Frank-Wolfe method needs only linear minimization over the set and has the rate $2LD^2/(k + 2)$ (@def:gdes-projected-gradient, @alg:gdes-projected, @def:gdes-gradient-mapping, @prop:gdes-gradient-mapping, @thm:gdes-projected-rate, @alg:gdes-frank-wolfe, @prop:gdes-frank-wolfe).
- A small gradient bounds the gap under strong convexity. Scaling changes $\kappa$, and the rounding errors of a contraction do not accumulate. Random coordinate descent on a quadratic lowers the expected gap by the factor $1 - \mu/(n L_{\max})$ per step, and a cyclic sweep is a step of Gauss-Seidel (@alg:gdes-coordinate, @prop:gdes-coordinate).
- Gradient descent with a fixed step on a linear system is Richardson iteration, and with exact line search it is the steepest descent method of C1. Conjugate gradients reach the factor $(\sqrt\kappa - 1)/(\sqrt\kappa + 1)$, which Chapter 7 reaches for general strongly convex functions.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\kappa$ | the condition number $L/\mu$ of an $L$-smooth, $\mu$-strongly convex function | @sec:gdes-strong |
| $G_t(x)$ | the gradient mapping $(x - P_C(x - t \nabla f(x)))/t$ of the projected gradient method | @sec:gdes-projected |
