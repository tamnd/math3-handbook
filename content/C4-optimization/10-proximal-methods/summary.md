---
title: Summary
---

- The subgradient method $x_k = x_{k-1} - \alpha_k g_{k-1}$ is not a descent method. With the fixed step $R/(G\sqrt{k})$ for a number $k$ of steps chosen in advance, the best value is within $RG/\sqrt{k}$ of $f^*$. No method that uses only subgradients can do better than a constant times this (@def:cvxf-subgradient, @alg:prox-subgradient, @thm:prox-subgradient-rate).
- The proximal operator $\operatorname{prox}_{\lambda f}(v)$ minimizes $f(x) + \lVert x - v \rVert^2/(2\lambda)$. It is characterized by $(v - p)/\lambda \in \partial f(p)$, and its fixed points are the minimizers of $f$. For an indicator it is the projection, and for the 1-norm it is soft thresholding (@def:prox-operator, @prop:prox-well-defined, @prop:prox-characterization, @prop:prox-fixed-points, @prop:prox-indicator-projection, @def:prox-soft-thresholding, @prop:prox-soft-thresholding, @prop:prox-separable).
- Proximal operators are firmly nonexpansive. The Moreau envelope $M_{\lambda f}$ is $\frac{1}{\lambda}$-smooth with the gradient $(v - \operatorname{prox}_{\lambda f}(v))/\lambda$ and has the minimizers of $f$. Also $v = \operatorname{prox}_f(v) + \operatorname{prox}_{f^*}(v)$ (@def:prox-firmly-nonexpansive, @thm:prox-firmly-nonexpansive, @def:prox-moreau-envelope, @thm:prox-moreau-smooth, @prop:prox-huber, @prop:prox-moreau-decomposition).
- For $F = f + g$ with $f$ L-smooth, the proximal gradient method takes a gradient step on $f$ and a proximal step on $g$, with the rate $L \lVert x_0 - x^* \rVert^2/(2k)$. For the lasso it is ISTA, and the solution is $0$ exactly when $\lambda \ge \lambda_{\max}$ (@def:prox-gradient-method, @thm:prox-gradient-rate, @def:prox-lasso, @prop:prox-lasso-zero, @alg:prox-ista, @alg:prox-lasso-path).
- FISTA adds the momentum of Nesterov and has the rate $2L \lVert x_0 - x^* \rVert^2/(k + 1)^2$, the best possible order (@def:prox-fista, @thm:prox-fista-rate, @alg:prox-fista).
- ADMM minimizes $f(x) + g(z)$ subject to $Ax + Bz = c$ by one sweep over $x$ and $z$ and an update of the multiplier. It converges for every $\rho > 0$ when the Lagrangian has a saddle point (@def:prox-admm, @prop:prox-scaled-admm, @thm:prox-admm-convergence, @alg:prox-admm).
- With orthonormal columns, ridge regression multiplies the least squares estimate by $1/(1 + \lambda)$, and the lasso applies $S_\lambda$ to it and so selects variables.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\alpha_k$ | the step $\alpha_k$ of the subgradient method at step $k$ | @sec:prox-subgradient |
| $\operatorname{prox}_{\lambda f}$ | the proximal operator of $\lambda f$, the minimizer of $f(x) + \lVert x - v \rVert^2/(2\lambda)$ | @sec:prox-operator |
| $S_\lambda$ | soft thresholding at $\lambda$, $S_\lambda(v) = \operatorname{sign}(v) \max(\lvert v \rvert - \lambda, 0)$ | @sec:prox-operator |
| $H_\lambda$ | hard thresholding $H_\lambda(v)$, equal to $v$ when $\lvert v \rvert > \lambda$ and to $0$ otherwise | @sec:prox-operator |
| $M_{\lambda f}$ | the Moreau envelope of $f$ with the parameter $\lambda$ | @sec:prox-moreau |
| $G_{1/L}(x)$ | the gradient mapping $L (x - \operatorname{prox}_{g/L}(x - \nabla f(x)/L))$ of the proximal gradient method | @sec:prox-gradient |
| $\lambda_{\max}$ | the smallest weight of the lasso with the solution $0$, $\lVert A^{\mathsf T} b \rVert_\infty$ | @sec:prox-gradient |
| $x^\circ$ | the vector $x^\circ$ with few nonzero entries that generates the data $b$ of a lasso | @sec:prox-gradient |
| $t_k$ | the sequence $t_k$ of FISTA, $t_0 = 1$ and $t_{k+1} = (1 + \sqrt{1 + 4 t_k^2})/2$ | @sec:prox-fista |
| $E_k$ | the energy $E_k$ of Nesterov's method from Chapter 7 | @sec:prox-fista |
| $\rho$ | the parameter $\rho > 0$ of the augmented Lagrangian in ADMM | @sec:prox-admm |
| $\mathcal{L}_\rho$ | the augmented Lagrangian $\mathcal{L}_\rho(x, z, y)$ of the ADMM problem, and $\mathcal{L}_0$ its Lagrange function | @sec:prox-admm |
| $u_k$ | the scaled multiplier $u_k = y_k/\rho$ of ADMM | @sec:prox-admm |
| $r_k$ | the primal residual $r_k = Ax_k + Bz_k - c$ of ADMM | @sec:prox-admm |
| $s_k$ | the dual residual $s_k = \rho A^{\mathsf T} B (z_k - z_{k-1})$ of ADMM | @sec:prox-admm |
| $V_k$ | the energy $V_k$ of the convergence proof of ADMM | @sec:prox-admm |
